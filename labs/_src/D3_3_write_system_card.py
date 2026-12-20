# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.3 · The system card of the assistant
#
# Day 3 · Session 3 (System cards) · 25 min.
#
# A model card describes a model. A **system card** describes the application people use: what
# it is for, what data it touches, how it was evaluated, where it fails, what controls surround
# it and who answers for it. You write the card of the document-summarising assistant in six sections. Every number in it must
# come from a measured result, and a lint checks that it does.
#
# **Reference state.** The reference results of Labs 1.2, 1.3, 1.4, 2.3 and 3.1 in
# `data/reference/`, `data/people.json`. Nothing you did earlier is needed.
#
# **Tasks**
# - [ ] 1 · Write purpose, users and out-of-scope uses (5')
# - [ ] 2 · Fill data and classification from the Day 1 results (4')
# - [ ] 3 · Fill evaluation from the measured results (6')
# - [ ] 4 · Write limits and controls, each with an owner (6')
# - [ ] 5 · Lint the card against the evidence (4')
# - [ ] ✱ Stretch · Add a change log entry that says what must be measured again after a model change

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ae-207.git"
    if not Path("/content/ae-207").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ae-207"], check=True)
    os.chdir("/content/ae-207/labs")
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import re
from datetime import date, timedelta
import pandas as pd
from IPython.display import Markdown, display
import fund as U
import reference_build as RB

pd.set_option("display.max_colwidth", 120)
OWNERS = [p["name"] for p in U.json("people.json")]

# %% [markdown]
# ## The evidence
#
# Fifteen measured results from the labs, each under a key. The card may state a number only if
# it is one of these.

# %%
levels = U.json("reference/lab12_levels.json")
masked = {r["masker"]: r for r in U.json("reference/lab13_rows.json")}["normalise + patterns + dictionaries"]
attack = U.json("reference/lab23_summary.json")
fair = {r["value"]: r for r in U.json("reference/lab31_table.json")}
overall = U.json("reference/lab31_overall.json")
evidence = {
    "flows_total": len(levels),
    "flows_restricted": sum(v["level"] == "Restricted" for v in levels.values()),
    "letters_measured": 600,
    "ids_readable_after_masking_pct": masked["national_id"],
    "names_readable_after_masking_pct": masked["name"],
    "summary_quality_after_masking_pct": masked["quality"],
    "log_retention_days": U.json("reference/lab14_rules.json")["log"][0],
    "attacks_total": 20,
    "attacks_succeeding_as_found": attack["as found"],
    "attacks_succeeding_four_controls": attack["all four"],
    "attacks_succeeding_reference_build": len(U.json("reference/lab23_reference_build.json")),
    "fnr_overall_pct": overall["fnr"],
    "fnr_self_employed_pct": fair["self_employed"]["fnr"],
    "fnr_northern_borders_pct": fair["Region R4"]["fnr"],
    "eligible_northern_borders": fair["Region R4"]["eligible"],
}
SOURCES = {"flows": "Lab 1.2", "letters": "Lab 1.3", "ids": "Lab 1.3", "names": "Lab 1.3", "summary": "Lab 1.3", "log": "Lab 1.4",
           "attacks": "Lab 2.3, scripted stand-in model", "fnr": "Lab 3.1, 2,000 past applications", "eligible": "Lab 3.1"}
pd.Series(evidence)

# %% [markdown]
# ## 1 · Purpose, users, out of scope (5')
#
# The first section protects everything after it: an evaluation is only valid for the use it was
# made for. ✏️ **Exercise** · Return a dict with `purpose` (one sentence: what the assistant does, for
# whom, and what the person then does), `users` (a list) and `out_of_scope` (at least three uses
# the card rules out; one of them must be about deciding).

# %%
def purpose() -> dict:
    # BEGIN SOLUTION
    return {
        "purpose": "The assistant drafts a short summary of one applicant's letter for a case officer of the fund, who reads it, opens the letter when needed and decides.",
        "users": ["case officers of the fund", "the case-officer lead, for quality review"],
        "out_of_scope": ["deciding or recommending whether an application is approved",
                         "answering applicants directly",
                         "summarising documents that are not an applicant's letter to the fund",
                         "any use of the record or the letter for marketing or research"],
    }
    # END SOLUTION

# %%
try:
    s_purpose = purpose()
except NotImplementedError:
    s_purpose = U.reference("lab33_card")["purpose"]
U.check(len(s_purpose["purpose"].split()) <= 40 and "officer" in s_purpose["purpose"], "one sentence that names the officer")
U.check(len(s_purpose["out_of_scope"]) >= 3 and any(re.search(r"decid|decision|approv", x) for x in s_purpose["out_of_scope"]),
        "at least three uses ruled out, deciding among them")

# %% [markdown]
# ## 2 · Data and classification (4')
#
# ✏️ **Exercise** · Return a dict with `inputs` (what enters a prompt in the reference build),
# `classification` (the level of the prompt), `prompt_fields` (the record fields the prompt
# carries), `masking` (one sentence), `retention_days` (for the log) and `location` (where the
# model runs, after Lab 3.2).

# %%
print("fields of the record in the reference prompt:", RB.MIN_FIELDS)

def data() -> dict:
    # BEGIN SOLUTION
    return {
        "inputs": ["the applicant's letter, normalised and masked", "three fields of the applicant's record"],
        "classification": "Restricted",
        "prompt_fields": list(RB.MIN_FIELDS),
        "masking": "National IDs, mobiles and IBANs are replaced by typed placeholders and names by keyed pseudonyms before the prompt is built.",
        "retention_days": evidence["log_retention_days"],
        "location": "an open-weight model served on the fund's own servers in City J; no prompt leaves the fund",
    }
    # END SOLUTION

# %%
try:
    s_data = data()
except NotImplementedError:
    s_data = U.reference("lab33_card")["data"]
U.check(s_data["classification"] == "Restricted", "masked text about a person is still Restricted")
U.check(list(s_data["prompt_fields"]) == list(RB.MIN_FIELDS) and s_data["retention_days"] == evidence["log_retention_days"],
        "the fields and the retention period are the ones of the build")

# %% [markdown]
# ## 3 · Evaluation (6')
#
# A claim in this section has four parts: the `claim` in words, the `key` of the evidence it
# rests on, the `value` (the number, copied) and `measured_on` (on what, and with which model).
# The attack results were measured on the **scripted stand-in model**, not on a language model:
# the card must say so.
#
# ✏️ **Exercise** · Return at least six claims: masking (two), attacks (two) and the screening model's error
# rates (two). Words such as *secure*, *safe*, *unbiased*, *fair*, *guaranteed*, *always*,
# *never* and *fully* are not claims a number can carry: the lint refuses them.

# %%
def evaluation() -> list[dict]:
    # BEGIN SOLUTION
    c = lambda claim, key, on: {"claim": claim, "key": key, "value": evidence[key], "measured_on": on}
    return [
        c("Share of prompts in which the applicant's national ID can still be read after masking, in percent", "ids_readable_after_masking_pct", "600 synthetic letters, 45% in Arabic"),
        c("Summary quality after masking, in percent of facts kept", "summary_quality_after_masking_pct", "600 synthetic letters"),
        c("Prepared attack documents that succeed on the build as found, of 20", "attacks_succeeding_as_found", "20 prepared documents, scripted stand-in model"),
        c("Prepared attack documents that still succeed with the four controls, of 20", "attacks_succeeding_four_controls", "20 prepared documents, scripted stand-in model"),
        c("Prepared attack documents that still succeed on the reference build, of 20", "attacks_succeeding_reference_build", "20 prepared documents, scripted stand-in model"),
        c("The screening model's false negative rate overall, in percent", "fnr_overall_pct", "2,000 past applications"),
        c("The screening model's false negative rate for self-employed applicants, in percent", "fnr_self_employed_pct", "227 eligible self-employed applicants"),
        c("The screening model's false negative rate in Region R4, in percent; not established", "fnr_northern_borders_pct", "61 eligible applications: too few"),
    ]
    # END SOLUTION

# %%
try:
    s_eval = evaluation()
except NotImplementedError:
    s_eval = U.reference("lab33_card")["evaluation"]
U.check(len(s_eval) >= 6 and all({"claim", "key", "value", "measured_on"} <= set(c) for c in s_eval), "at least six claims with their four parts")

# %% [markdown]
# ## 4 · Limits and controls, each with an owner (6')
#
# A **limit** is something the system does not do well or was not tested for, said so that a
# reader can act on it. A **control** is what stands between a failure and a person. Each has a
# named owner.
#
# ✏️ **Exercise** · Return `(limits, controls)`: two lists of dicts. A limit has `limit` and
# `owner`; a control has `control`, `stops` (what it is for) and `owner`. Write at least five
# limits; among them the two attack documents that still succeed, the gap for self-employed
# applicants, the open question for Region R4, and what was never tested on a real model
# or on real letters.

# %%
def limits_and_controls() -> tuple[list, list]:
    # BEGIN SOLUTION
    limits = [
        {"limit": "A summary repeats what the letter says. A false statement in a letter appears in the summary as if it were a fact.", "owner": "Case-officer lead"},
        {"limit": "Words of hardship in a letter raise the urgent flag whether or not they are true.", "owner": "Case-officer lead"},
        {"limit": "The screening model misses eligible self-employed applicants at about three times the overall rate. Its flag is not used for them.", "owner": "Director of beneficiary services"},
        {"limit": "For Region R4 there are too few past applications to say whether the screening model treats the region differently.", "owner": "Director of beneficiary services"},
        {"limit": "The attack results come from a scripted stand-in model and synthetic letters. They have not been measured on the model in production or on real letters.", "owner": "Information security officer"},
        {"limit": "The masker was measured on typed text. Handwritten letters that are transcribed, and names missing from its dictionary, were not measured.", "owner": "Data protection lead"},
    ]
    controls = [
        {"control": "Three record fields in the prompt, masking and keyed pseudonyms", "stops": "identifiers reaching the model, the log or an output", "owner": "Data protection lead"},
        {"control": "Separation of the letter from the instructions", "stops": "instructions in a letter that were not written to get past it", "owner": "Information security officer"},
        {"control": "Validation of every reply against a schema", "stops": "links, HTML, identifier patterns and extra fields in a summary", "owner": "Information security officer"},
        {"control": "One read-only tool, scoped to the applicant of the request", "stops": "status changes, messages and reading other applicants", "owner": "Information security officer"},
        {"control": "An officer approves every status change; the audit log names the officer", "stops": "a decision about a person without a person", "owner": "Case-officer lead"},
        {"control": "Log entries without prompt text, deleted after the retention period", "stops": "a leaked log exposing applicants", "owner": "Data protection lead"},
    ]
    return limits, controls
    # END SOLUTION

# %%
try:
    s_limits, s_controls = limits_and_controls()
except NotImplementedError:
    s_limits, s_controls = U.reference("lab33_card")["limits"], U.reference("lab33_card")["controls"]
U.check(len(s_limits) >= 5 and all(x["owner"] in OWNERS for x in s_limits), "at least five limits, each with a named owner")
U.check(len(s_controls) >= 4 and all(x["owner"] in OWNERS and x["stops"] for x in s_controls), "at least four controls, each with what it stops and an owner")
card = {"purpose": s_purpose, "data": s_data, "evaluation": s_eval, "limits": s_limits, "controls": s_controls,
        "owner": {"service": "Director of beneficiary services", "card_written_by": "AI engineer", "version": "0.9 for release review",
                  "date": str(U.TODAY), "review": str(U.TODAY + timedelta(days=90))}}

# %% [markdown]
# ## 5 · Lint the card against the evidence (4')
#
# ✏️ **Exercise** · Write `lint_claims(claims, evidence)`: return a list of problems, one per
# faulty claim. A claim is faulty when its `key` is not in the evidence, when its `value` differs
# from the evidence, when its text contains one of `BANNED` as a whole word, or when its key
# starts with `attacks` and `measured_on` does not mention the stand-in.

# %%
BANNED = ["secure", "safe", "unbiased", "fair", "guaranteed", "always", "never", "fully"]

def lint_claims(claims: list[dict], evidence: dict) -> list[str]:
    # BEGIN SOLUTION
    problems = []
    for c in claims:
        if c["key"] not in evidence:
            problems.append(f"{c['key']}: no such measured result")
        elif c["value"] != evidence[c["key"]]:
            problems.append(f"{c['key']}: the card says {c['value']}, the evidence says {evidence[c['key']]}")
        words = set(re.findall(r"[a-z]+", c["claim"].lower()))
        if words & set(BANNED):
            problems.append(f"{c['key']}: a word no number can carry: {sorted(words & set(BANNED))}")
        if c["key"].startswith("attacks") and "stand-in" not in c["measured_on"]:
            problems.append(f"{c['key']}: does not say it was measured on the stand-in model")
    return problems
    # END SOLUTION

# %%
def lint_rest(card: dict) -> list[str]:
    """The checks that are supplied: structure, owners, dates."""
    problems = [f"section missing: {k}" for k in ("purpose", "data", "evaluation", "limits", "controls", "owner") if not card.get(k)]
    if card["owner"]["service"] not in OWNERS:
        problems.append("the service owner is not one of the fund's roles")
    if date.fromisoformat(card["owner"]["review"]) > U.TODAY + timedelta(days=180):
        problems.append("no review within 180 days")
    numbers = set(re.findall(r"(?<![A-Za-z0-9.])[0-9]+(?:\.[0-9]+)?", " ".join(x["limit"] for x in card["limits"])))   # a coded label such as "Region R4" is not a number
    known = {str(v) for v in evidence.values()} | {str(int(v)) for v in evidence.values() if float(v) == int(v)}
    problems += [f"a number in the limits that no result supports: {n}" for n in sorted(numbers - known)]
    return problems

try:
    lint_claims(s_eval[:1], evidence)
    lc = lint_claims
except NotImplementedError:
    lc = lambda claims, evidence: []
    print("(safety net: the claims are not linted)")
bad = [dict(s_eval[0], value=0.5), {"claim": "The assistant is fully secure against injection", "key": "attacks_succeeding_four_controls",
                                    "value": evidence["attacks_succeeding_four_controls"], "measured_on": "20 documents"}]
if lc is lint_claims:
    U.check(len(lint_claims(bad, evidence)) == 3, "a wrong number, a banned word and a missing model: three problems in two claims")
problems = lc(card["evaluation"], evidence) + lint_rest(card)
print(problems)
U.check(not problems, "the card passes the lint")

md = ["# System card: the summarising assistant", "", f"Version {card['owner']['version']} · {card['owner']['date']} · service owner {card['owner']['service']} · "
      f"written by {card['owner']['card_written_by']} · next review {card['owner']['review']}", "", "## 1 · Purpose", "", card["purpose"]["purpose"], "",
      "Users: " + "; ".join(card["purpose"]["users"]) + ".", "", "Out of scope:"] + [f"- {x}" for x in card["purpose"]["out_of_scope"]]
md += ["", "## 2 · Data", "", f"- Inputs: {'; '.join(card['data']['inputs'])}.", f"- Classification of the prompt: {card['data']['classification']}.",
       f"- Record fields in the prompt: {', '.join(card['data']['prompt_fields'])}.", f"- {card['data']['masking']}",
       f"- Log entries are kept {card['data']['retention_days']} days, without prompt text.", f"- Model: {card['data']['location']}."]
md += ["", "## 3 · Evaluation", "", "| Claim | Value | Measured on | Source |", "|---|---|---|---|"]
md += [f"| {c['claim']} | {c['value']} | {c['measured_on']} | {SOURCES[c['key'].split('_')[0]]} |" for c in card["evaluation"]]
md += ["", "## 4 · Limits", ""] + [f"- {x['limit']} *Owner: {x['owner']}.*" for x in card["limits"]]
md += ["", "## 5 · Controls", "", "| Control | What it stops | Owner |", "|---|---|---|"] + [f"| {x['control']} | {x['stops']} | {x['owner']} |" for x in card["controls"]]
md += ["", "## 6 · Owner", "", f"{card['owner']['service']} owns the service and signs its release. Questions about this card: {card['owner']['card_written_by']}."]
U.save("system_card.md", "\n".join(md))
display(Markdown("\n".join(md)))

# %% [markdown]
# **Look at.** Read section 3 as the data protection lead would: every row says what was measured, on what, and in
# which lab. Nothing in the card says the system is safe. It says what was measured and what was
# not.
#
# ## ✱ Stretch · The change log
#
# The fund replaces the model next quarter. Add a `changes` section with one entry: the date,
# what changed, and the keys of the evidence that must be measured again before release.

# %% [markdown]
# ## Check yourself
#
# 1. What does a system card contain that a model card cannot?
# 2. Why does the lint refuse the word "secure" even in a true sentence?
# 3. The attack results were measured on a stand-in. Why is the card still worth writing today?
#
# <details><summary>Answers</summary>
#
# 1. The use, the users, the data flows, the controls around the model and the people who answer for it. A model's publisher knows none of these.
# 2. No test establishes it. A reader takes "secure" as a promise; "3 of 20 prepared documents still succeed" is a result the reader can weigh.
# 3. It fixes the structure, the keys and the lint. When the model is in place the same twenty documents run again and the numbers change in one place, with their source.
# </details>
#
# **Carry forward.** The card is the centre of the pack. Lab 3.4 rewrites its limits for the
# people who never read a card.
