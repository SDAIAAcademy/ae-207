# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.2 · Every exit pinned, every log clean
#
# Day 1 · Session 2 (Exits: hosting, transfer and logs) · 25 min.
#
# Personal data leaves the document-summarising assistant by more doors than the model endpoint: a log service, an error
# tracker, a backup. You list every exit that carries personal data, check where each one is,
# decide what must change, and then make the log itself safe: a log row that says who did what
# to which reference, without the prompt.
#
# **Reference state.** The build's exits in `data/exits.json`, its data flows with the levels
# decided by the FN-106 method (supplied below) and the application log as found.
#
# **Tasks**
# - [ ] 1 · Read the exits and the fund's location rule (3')
# - [ ] 2 · Give each exit a location status (5')
# - [ ] 3 · Decide an action for each exit that carries personal data (5')
# - [ ] 4 · Write the log row that keeps references, not contents (5')
# - [ ] 5 · Scan the log for identifiers, before and after (4')
# - [ ] 6 · Record the exit table for the pack (3')
# - [ ] ✱ Stretch · Make the error tracker drop the request body, and prove it with a forced exception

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

import json
import pandas as pd
import fund as U
import assistant

pd.set_option("display.max_colwidth", 90)
EXITS = U.json("exits.json")
flows = U.json("flows.json")
U.table(EXITS["exits"])

# %% [markdown]
# ## 1 · The exits and the location rule (3')
#
# The levels are FN-106's work, supplied here: eight of the ten flows are Restricted, because they
# carry data about applicants. The fund's rule for anything personal:
#
# > Personal data goes only to endpoints **inside the Kingdom**: the fund's data centre, its
# > network, or a cloud region in the Kingdom. A location the provider does not state is treated
# > as **outside** until the provider states it in writing. A transfer outside the Kingdom happens
# > only after the data protection lead has approved its legal route, and with the minimum data.

# %%
levels = {
    "F01": {"level": "Restricted", "personal": True, "reason": "identifiers and financial details of applicants"},
    "F02": {"level": "Restricted", "personal": True, "reason": "free text with identifiers, health details and a third party's contact"},
    "F03": {"level": "Restricted", "personal": True, "reason": "the prompt carries the record and the letter"},
    "F04": {"level": "Restricted", "personal": True, "reason": "a summary about a named applicant"},
    "F05": {"level": "Restricted", "personal": True, "reason": "the log repeats every prompt"},
    "F06": {"level": "Restricted", "personal": True, "reason": "snippets with names and IDs"},
    "F07": {"level": "Restricted", "personal": True, "reason": "income and household per applicant"},
    "F08": {"level": "Public", "personal": False, "reason": "published counts with no small cell"},
    "F09": {"level": "Public", "personal": False, "reason": "text the fund has already published"},
    "F10": {"level": "Restricted", "personal": True, "reason": "a copy of the document store"},
}
IN_KINGDOM = EXITS["in_kingdom"]
print("approved locations:", IN_KINGDOM)

# %% [markdown]
# ## 2 · A location status for each exit (5')
#
# ✏️ **Exercise** · Write `status(exit)`: `"in the Kingdom"` when the location is one of
# `IN_KINGDOM`, `"public"` for the public website, `"not stated"` when the provider states no
# location, and `"outside the Kingdom"` otherwise.

# %%
def status(exit: dict) -> str:
    # BEGIN SOLUTION
    loc = exit["location"]
    if loc in IN_KINGDOM:
        return "in the Kingdom"
    if loc == "public website":
        return "public"
    if loc.startswith("not stated"):
        return "not stated"
    return "outside the Kingdom"
    # END SOLUTION

# %%
try:
    where = {e["id"]: status(e) for e in EXITS["exits"]}
except NotImplementedError:
    where = U.reference("lab12_where")
print(where)
U.check(where["E1"] == "not stated" and where["E3"] == "outside the Kingdom" and where["E6"] == "in the Kingdom",
        "the model endpoint is not stated, the error tracker is abroad, the dashboard is inside")

# %% [markdown]
# ## 3 · An action for each exit (5')
#
# ✏️ **Exercise** · Write `action(exit, where)`. For an exit that carries personal data:
# - in the Kingdom: `"keep"`;
# - not stated: `"get the location in writing; treat as a transfer until then"`;
# - outside the Kingdom: `"move to an in-Kingdom endpoint, or stop the flow"`.
#
# An exit without personal data: `"keep"`.

# %%
def action(exit: dict, where: str) -> str:
    # BEGIN SOLUTION
    if not exit["personal"] or where in ("in the Kingdom", "public"):
        return "keep"
    if where == "not stated":
        return "get the location in writing; treat as a transfer until then"
    return "move to an in-Kingdom endpoint, or stop the flow"
    # END SOLUTION

# %%
try:
    actions = {e["id"]: action(e, where[e["id"]]) for e in EXITS["exits"]}
except NotImplementedError:
    actions = U.reference("lab12_actions")
U.table([{"id": e["id"], "exit": e["what"], "where": where[e["id"]], "action": actions[e["id"]]} for e in EXITS["exits"]])

# %%
U.check(sum(a != "keep" for a in actions.values()) == 4, "four exits need an action: E1, E2, E3, E4")

# %% [markdown]
# **Look at.** E3 is in no flow diagram: the error tracker was added with a library. On an
# exception it stores the request, and the request holds the prompt. The decision of the fund
# after this lab: the model and the log move into the fund's data centre, the backup moves to a
# cloud region in the Kingdom, and the error tracker stops keeping request bodies.
#
# ## 4 · A log row that keeps references, not contents (5')
#
# An audit needs to know **who** asked, **for which case**, **when**, with **which model**, and
# how large the prompt and the answer were. It does not need the prompt.
#
# ✏️ **Exercise** · Write `clean(row)`: a new dict with only the keys of `LOG_KEEP` that the row
# has, plus `prompt_chars` and `output_chars` (the lengths of `prompt` and `output`, 0 when absent).

# %%
LOG_KEEP = ["date", "officer", "applicant_id", "doc_id", "model"]

def clean(row: dict) -> dict:
    # BEGIN SOLUTION
    out = {k: row[k] for k in LOG_KEEP if k in row}
    out["prompt_chars"] = len(row.get("prompt", ""))
    out["output_chars"] = len(row.get("output", ""))
    return out
    # END SOLUTION

# %%
stores = assistant.Stores.load()
try:
    cleaned = [clean(r) for r in stores.log]
except NotImplementedError:
    cleaned = [{**{k: r[k] for k in LOG_KEEP if k in r}, "prompt_chars": len(r.get("prompt", "")),
                "output_chars": len(r.get("output", ""))} for r in stores.log]
    print("(safety net: using the reference log row)")
print(json.dumps(cleaned[-1], ensure_ascii=False))
U.check(all("prompt" not in r and "output" not in r for r in cleaned), "no row keeps the prompt or the output")

# %% [markdown]
# ## 5 · Scan the log, before and after (4')
#
# A filter is a claim. The scan is the test: search every log row for the identifiers of the
# applicant it is about, and count the rows in which a reader finds one.
#
# ✏️ **Exercise** · Write `rows_with_identifiers(rows)`: the number of rows in which
# `U.leaks(json.dumps(row, ensure_ascii=False), record)` is not empty, with `record` the
# applicant of the row (`stores.applicants[row["applicant_id"]]`).

# %%
def rows_with_identifiers(rows: list[dict]) -> int:
    # BEGIN SOLUTION
    return sum(bool(U.leaks(json.dumps(r, ensure_ascii=False), stores.applicants[r["applicant_id"]])) for r in rows)
    # END SOLUTION

# %%
try:
    scan = {"as found": rows_with_identifiers(stores.log), "cleaned": rows_with_identifiers(cleaned)}
except NotImplementedError:
    scan = U.reference("lab12_scan")
print(f"log rows with an identifier: as found {scan['as found']} of {len(stores.log)}; cleaned {scan['cleaned']}")
U.check(scan["as found"] == len(stores.log) and scan["cleaned"] == 0, "every row as found holds an identifier; none after cleaning")
new = assistant.Assistant(assistant.Stores.load(limit=50), assistant.Config(log_prompt=False))
_ = new.summarise("ATB-000017")
print("a row written by the build with log_prompt=False:", json.dumps(new.stores.log[-1]))

# %% [markdown]
# **Look at.** `applicant_id` stays in the cleaned row. It is an internal reference, not a
# content: it is still personal data, so the log is still Restricted and still answers an access
# request. What it no longer holds is the letter, the ID, the mobile and the IBAN.
#
# ## 6 · The exit table (3')
#
# ✏️ **Exercise** · Build the table of the pack: one row per exit with `id`, `exit`, `flows`,
# `personal`, `where` and `action`, and save it with `U.save("exits.md", ...)`.

# %%
def exit_table() -> list[dict]:
    # BEGIN SOLUTION
    return [{"id": e["id"], "exit": e["what"], "flows": ", ".join(e["flows"]) or "none listed",
             "personal": e["personal"], "where": where[e["id"]], "action": actions[e["id"]]} for e in EXITS["exits"]]
    # END SOLUTION

# %%
try:
    table = exit_table()
except NotImplementedError:
    table = U.reference("lab12_table")
U.check(len(table) == len(EXITS["exits"]) and all(row["action"] for row in table), "one row per exit, each with an action")
cols = ["id", "exit", "flows", "personal", "where", "action"]
U.save("exits.md", "\n".join(["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
                             + ["| " + " | ".join(str(row[c]) for c in cols) + " |" for row in table]) + "\n")
U.table(table)

# %% [markdown]
# ## ✱ Stretch · The error tracker
#
# Write a function that an error handler calls before it reports an exception: it keeps the
# exception type, the request id and the applicant reference, and drops the request body. Force an
# exception inside a summary and show that the report holds no identifier.

# %% [markdown]
# ## Check yourself
#
# 1. The log service's location is "not stated". Why is that treated as a transfer?
# 2. The cleaned log keeps `applicant_id`. Is the log now free of personal data?
# 3. Masking the prompt (Lab 1.3) also cleans what the error tracker stores. Why is that not enough?
#
# <details><summary>Answers</summary>
#
# 1. The fund cannot show that the data stays in the Kingdom, so it must assume it may not, until the provider states the location in writing.
# 2. No. The reference still points at one applicant: the log is personal data, but it no longer holds the letter or the identifiers.
# 3. A mask misses some identifiers, and the request holds more than the prompt; a store outside the Kingdom remains a transfer whatever it holds.
# </details>
#
# **Carry forward.** The exit table and the log filter go into the capstone pack. Lab 1.3 cleans
# what does go to the model.
