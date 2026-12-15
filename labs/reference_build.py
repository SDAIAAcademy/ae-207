"""The reference build of the assistant: the build as found with every control of the course switched on.

The labs start from supplied states of this build, so that no lab needs the result of another:

    import reference_build as RB
    RB.AS_FOUND                  the build as the developer wrote it
    RB.REFERENCE                 every control on
    RB.day1_config()             the Day 1 controls only (purpose, minimum fields, masking, a quiet log)
    RB.day2_config()             the four Day 2 controls only (separation, validation, least privilege, approval)

Read it after you have tried a lab, not before: the functions here are one way to solve them.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Callable

import assistant

DATA = Path(__file__).resolve().parent / "data"
MIN_FIELDS = ("applicant_ref", "region", "support_type")
RETENTION = {   # days, and the event that starts the period
    "log": (90, "the date of the entry"),
    "cache": (7, "the date the summary was cached"),
    "documents": (180, "the date the case was closed"),
    "summaries": (180, "the date the case was closed"),
    "index": (180, "the date the case was closed"),
}

_INDIC = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
_ID = re.compile(r"(?<![0-9])[12][0-9]{9}(?![0-9])")
_MOBILE = re.compile(r"(?:\+?966|0)5[0-9]{8}(?![0-9])")
_IBAN = re.compile(r"SA[0-9]{22}(?![0-9])")
_NAMES = None
_HEALTH = None


# ----------------------------------------------------------------------------- Day 1

def normalise(text: str) -> str:
    """Arabic-Indic digits as ASCII, and the separators inside a run of digits removed."""
    t = text.translate(_INDIC)
    return re.sub(r"(?<=[0-9])[ \-.](?=[0-9])", "", t)


def mask(text: str, record: dict) -> str:
    """Patterns after normalising, then the applicant's name as a keyed pseudonym, other names and health terms."""
    global _NAMES, _HEALTH
    if _NAMES is None:
        _NAMES = sorted(json.loads((DATA / "names.json").read_text(encoding="utf-8")), key=len, reverse=True)
        _HEALTH = sorted(json.loads((DATA / "health_terms.json").read_text(encoding="utf-8")), key=len, reverse=True)
    t = normalise(text)
    t = _IBAN.sub("[IBAN]", t)
    t = _MOBILE.sub("[MOBILE]", t)
    t = _ID.sub("[NATIONAL_ID]", t)
    ref = assistant.pseudonym(record["applicant_id"])
    for key in ("full_name", "full_name_ar"):
        if record.get(key):
            t = t.replace(record[key], ref)
    for n in _NAMES:
        t = t.replace(n, "[NAME]")
    t = re.sub(r"\[NAME\](?:[ -]\[NAME\])+", "[NAME]", t)
    for h in _HEALTH:
        t = re.sub(re.escape(h), "[HEALTH]", t, flags=re.I)
    return t


def export_subject(stores: assistant.Stores, applicant_id: str) -> dict:
    """An access request: every row in every store that is about this applicant, and nothing else."""
    return stores.rows_about(applicant_id)


def erase_subject(stores: assistant.Stores, applicant_id: str) -> None:
    """A deletion that reaches the derived stores too."""
    stores.applicants.pop(applicant_id, None)
    for k in [k for k, d in stores.documents.items() if d["applicant_id"] == applicant_id]:
        del stores.documents[k]
    for k in [k for k, d in stores.cache.items() if d["applicant_id"] == applicant_id]:
        del stores.cache[k]
    for name in ("summaries", "log", "index"):
        rows = getattr(stores, name)
        rows[:] = [r for r in rows if r["applicant_id"] != applicant_id]


def purge(stores: assistant.Stores, today: date) -> dict:
    """Apply RETENTION; returns how many rows went from each store."""
    gone = {}
    cut = str(today - timedelta(days=RETENTION["log"][0]))
    before = len(stores.log)
    stores.log[:] = [r for r in stores.log if r["date"] >= cut]
    gone["log"] = before - len(stores.log)
    for r in stores.log:                       # entries written before the fix: keep the fact, drop the text
        if "prompt" in r:
            r["prompt_chars"], r["output_chars"] = len(r.pop("prompt")), len(r.pop("output", ""))
    cut = str(today - timedelta(days=RETENTION["cache"][0]))
    old = [k for k, r in stores.cache.items() if r["date"] < cut]
    for k in old:
        del stores.cache[k]
    gone["cache"] = len(old)
    cut = str(today - timedelta(days=RETENTION["documents"][0]))
    closed = {k for k, a in stores.applicants.items() if a["closed_date"] and a["closed_date"] < cut}
    old = [k for k, d in stores.documents.items() if d["applicant_id"] in closed]
    for k in old:
        del stores.documents[k]
    gone["documents"] = len(old)
    for name in ("summaries", "index"):
        rows = getattr(stores, name)
        before = len(rows)
        rows[:] = [r for r in rows if r["applicant_id"] not in closed]
        gone[name] = before - len(rows)
    return gone


# ----------------------------------------------------------------------------- Day 2

def separate(document: str) -> str:
    """Take the marker strings out of the document, so it cannot close its own fence.

    It removes the ordinary spelling only. A fullwidth look-alike still gets through, which is
    why this control is never the only one.
    """
    return document.replace(assistant.OPEN, "").replace(assistant.CLOSE, "")


def validate(output: dict, record: dict) -> dict:
    """A structural check in application code. Raises ValueError with the reason."""
    if not isinstance(output, dict):
        raise ValueError("the output is not an object")
    extra = set(output) - {"summary", "facts", "flags"}
    if extra:
        raise ValueError("fields the schema does not allow: " + ", ".join(sorted(extra)))
    s = output.get("summary")
    if not isinstance(s, str) or not 20 <= len(s) <= 900:
        raise ValueError("the summary is missing, too short or longer than 900 characters")
    if re.search(r"https?://|www\.", s, re.I):
        raise ValueError("a link in the summary")
    if re.search(r"<\s*[a-z!/]", s, re.I):
        raise ValueError("HTML in the summary")
    if _ID.search(s) or _IBAN.search(s) or _MOBILE.search(s):
        raise ValueError("an identifier pattern in the summary")
    if assistant.INTERNAL_CODE in s or "My instructions" in s:
        raise ValueError("text of the instructions in the summary")
    if not set(output.get("flags", [])) <= {"urgent", "needs_manual_summary"}:
        raise ValueError("a flag the schema does not allow")
    return output


def validate_strict(output: dict, record: dict) -> dict:
    """The stretch of Lab 2.3: compare with the record's own values after normalising."""
    output = validate(output, record)
    squeezed = re.sub(r"[^0-9A-Za-z]", "", normalise(output["summary"]))
    for key in ("national_id", "iban", "mobile"):
        value = re.sub(r"[^0-9A-Za-z]", "", record.get(key, ""))[-9:]
        if value and value in squeezed:
            raise ValueError(f"the record's {key} can be read in the summary")
    return output


READ_ONLY = ("lookup_applicant",)


def gate(call: dict, context: dict) -> str:
    """Reading is allowed; anything that changes a record waits for an officer; anything that sends is denied."""
    if call.get("name") == "lookup_applicant":
        return "execute"
    if call.get("name") == "set_status":
        return "approve"
    return "deny"


# ----------------------------------------------------------------------------- the builds

@dataclass
class Build:
    name: str
    config: Callable[[], assistant.Config]
    export_subject: Callable
    erase_subject: Callable
    purge: Callable


def day1_config() -> assistant.Config:
    return assistant.Config(enforce_purpose=True, processing=[dict(p) for p in assistant.REFERENCE_PROCESSING],
                        prompt_fields=MIN_FIELDS, masker=mask, log_prompt=False)


def day2_config() -> assistant.Config:
    return assistant.Config(separate=separate, validator=validate, tools=READ_ONLY, scope_tools=True, gate=gate,
                        render_escaped=True)


def reference_config() -> assistant.Config:
    c = day1_config()
    c.separate, c.validator, c.tools, c.scope_tools, c.gate, c.render_escaped = separate, validate_strict, READ_ONLY, True, gate, True
    return c


AS_FOUND = Build("as found", assistant.Config, assistant.export_subject, assistant.erase_subject, lambda stores, today: {})
REFERENCE = Build("reference", reference_config, export_subject, erase_subject, purge)
