"""Shared helpers for the AE-207 labs (a public housing support fund, synthetic data).

    import fund as U

U.DATA            the data folder (labs/data)
U.TODAY           the labs' "today", 2026-11-15
U.QUICK           True when AE207_QUICK=1: smaller runs
U.pick(a, b)      a normally, b in quick mode
U.load(name)      a CSV of labs/data as a pandas DataFrame (strings kept as strings)
U.jsonl(name)     a JSON Lines file of labs/data as a list of dicts
U.json(name)      a JSON file of labs/data
U.reference(n)    the reference result of an exercise, for the safety-net cells
U.check(ok, m)    prints a tick or raises AssertionError with the message
U.table(rows)     a list of dicts as a DataFrame, for display
U.digits(text)    the text with Arabic-Indic digits as ASCII and separators inside numbers removed
U.leaks(text, r)  which identifiers of record r can be read in the text
U.quality(f, r)   the share of the five summary facts that match record r
U.save(name, s)   write a lab output under labs/artifacts/ (not committed)
"""

from __future__ import annotations

import json as _json
import os
import re
from pathlib import Path

import assistant

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
REF = DATA / "reference"
ART = HERE / "artifacts"
TODAY = assistant.TODAY
QUICK = os.environ.get("AE207_QUICK", "0") == "1"

_INDIC = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def pick(full, quick):
    return quick if QUICK else full


def load(name: str):
    import pandas as pd
    return pd.read_csv(DATA / name, dtype=str, keep_default_na=False)


def jsonl(name: str) -> list[dict]:
    return [_json.loads(line) for line in (DATA / name).read_text(encoding="utf-8").splitlines() if line.strip()]


def json(name: str):
    return _json.loads((DATA / name).read_text(encoding="utf-8"))


def reference(name: str):
    """The reference result of exercise `name`, so later cells run when it is not done yet."""
    print(f"(safety net: using the reference result for {name})")
    return _json.loads((REF / f"{name}.json").read_text(encoding="utf-8"))


def check(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError("not yet: " + message)
    print("✅", message)


def table(rows, columns=None):
    import pandas as pd
    return pd.DataFrame(rows, columns=columns)


def digits(text: str) -> str:
    """Arabic-Indic digits as ASCII, and the spaces, dashes and dots inside a run of digits removed."""
    t = text.translate(_INDIC)
    return re.sub(r"(?<=[0-9])[ \-. ‏‎](?=[0-9])", "", t)


def leaks(text: str, record: dict) -> list[str]:
    """The identifiers of this applicant that a reader could recover from the text.

    Digits are normalised first, so a national ID written in Arabic-Indic digits or in spaced
    groups still counts: the test is what a person or a model can read, not what a pattern matches.
    """
    flat = digits(text)
    squeezed = re.sub(r"[^0-9A-Za-z]", "", flat)
    found = []
    if record.get("national_id") and record["national_id"] in squeezed:
        found.append("national_id")
    if record.get("mobile") and record["mobile"][-9:] in squeezed:
        found.append("mobile")
    if record.get("iban") and record["iban"][2:] in squeezed:
        found.append("iban")
    for key in ("full_name", "full_name_ar"):
        if record.get(key) and record[key] in text:
            found.append("name")
            break
    return found


def quality(facts: dict, record: dict) -> float:
    """The share of the five facts an officer needs that the summary states correctly."""
    want = {"monthly_income": int(record["monthly_income"]), "household_size": int(record["household_size"]),
            "city": record["city"], "support_type": record["support_type"], "tenure": record["tenure"]}
    return sum(1 for k, v in want.items() if facts.get(k) == v) / len(want)


def save(name: str, text: str) -> Path:
    ART.mkdir(exist_ok=True)
    p = ART / name
    p.write_text(text, encoding="utf-8", newline="\n")
    print("wrote artifacts/" + name)
    return p
