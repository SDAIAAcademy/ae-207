# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.4 · Rights requests, retention and deletion
#
# Day 1 · Session 4 (Rights requests, retention and deletion) · 25 min.
#
# Three requests from applicants and one rule of the fund, all served by one function that finds
# a person in every store. You answer an access request, apply a correction to every copy built
# from the wrong value, purge each store by its retention rule, and prove a deletion with a search
# that finds nothing.
#
# **Reference state.** The stores of the build as found: applicants, documents, summaries, log,
# cache and search index. The fund's retention rules are supplied in `RB.RETENTION`.
#
# **Tasks**
# - [ ] 1 · Find every row about one applicant, by content (5')
# - [ ] 2 · Answer an access request from every store (4')
# - [ ] 3 · Correct a value and every copy built from it (5')
# - [ ] 4 · Purge each store by its retention rule (5')
# - [ ] 5 · Erase, then prove that nothing is left (6')
# - [ ] ✱ Stretch · Add the hosted provider as a store and say what replaces a deletion test there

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
from datetime import date, timedelta
import fund as U
import assistant
import reference_build as RB

stores = assistant.Stores.load()
sizes = {name: len(getattr(stores, name)) for name in stores.names()}
print(sizes)
print("log from", stores.log[0]["date"], "to", stores.log[-1]["date"], "· today is", U.TODAY)
target = dict(stores.applicants[stores.log[-1]["applicant_id"]])     # an applicant with a recent summary
print("the applicant of this lab:", target["applicant_id"])

# %% [markdown]
# ## 1 · One function finds a person everywhere (5')
#
# Access, correction and erasure all start with the same question: where is this person? Search by
# **content**, not by key: a log line may hold the national ID without the applicant id.
#
# ✏️ **Exercise** · Write `mentions(row, record)`: True when the row's JSON text contains the
# applicant id, or when `U.leaks` finds the national ID, the mobile or the IBAN of the record in
# it. Do not count a name alone: two applicants can share one. Then `rows_about` uses it.

# %%
def mentions(row: dict, record: dict) -> bool:
    # BEGIN SOLUTION
    text = json.dumps(row, ensure_ascii=False)
    return record["applicant_id"] in text or bool(set(U.leaks(text, record)) - {"name"})
    # END SOLUTION

def rows_about(stores, record: dict) -> dict[str, list]:
    out = {}
    for name in stores.names():
        store = getattr(stores, name)
        rows = store.values() if isinstance(store, dict) else store
        out[name] = [row for row in rows if mentions(row, record)]
    return out

# %%
try:
    found = {k: len(v) for k, v in rows_about(stores, target).items()}
except NotImplementedError:
    found = U.reference("lab14_before")
print("rows about the applicant, by store:", found)
U.check(sum(found.values()) >= 6 and all(found[s] for s in ("log", "cache", "index")), "the applicant is in six stores, the derived ones included")

# %% [markdown]
# ## 2 · An access request (4')
#
# The applicant asks for the data the fund holds about them. The fund answers within 30 days. The
# export as found reads one table.
#
# ✏️ **Exercise** · Write `export(stores, record)`: every row about the applicant from every
# store that has one, as `{store: rows}`. Then compare it with the export as found.

# %%
def export(stores, record: dict) -> dict:
    # BEGIN SOLUTION
    return {k: v for k, v in rows_about(stores, record).items() if v}
    # END SOLUTION

# %%
as_found = assistant.export_subject(stores, target["applicant_id"])
try:
    mine = export(stores, target)
except NotImplementedError:
    mine = {k: [None] * n for k, n in U.reference("lab14_before").items() if n}
missed = [k for k in mine if k not in as_found]
print("stores in the export as found:", list(as_found), "· stores it misses:", missed)
U.check(len(missed) == 5, "the export as found misses five of the six stores that hold the applicant")

# %% [markdown]
# ## 3 · A correction (5')
#
# The applicant writes that the household is now one person larger: a child was born after the
# application. The fund corrects the record. The summary, the cache and the log were **built**
# from the old value, and an officer still reads them.
#
# ✏️ **Exercise** · Write `correct(stores, applicant_id, new_size)`. It sets the record's
# `household_size`, deletes the applicant's cache entries (they are rebuilt on next use), sets
# `"superseded": True` on each of the applicant's summaries, and appends one row to
# `stores.audit`: `{"what": "correction", "applicant_id": ..., "field": "household_size", "date": ...}`.
# The audit row holds the reference and the field, not the values.

# %%
def stale_copies(stores, applicant_id: str, phrase: str) -> dict[str, int]:
    """Rows of the applicant whose text still states the old value as current."""
    out = {}
    for name in ("summaries", "cache", "log"):
        store = getattr(stores, name)
        rows = store.values() if isinstance(store, dict) else store
        out[name] = sum(1 for r in rows if r["applicant_id"] == applicant_id and not r.get("superseded")
                        and phrase in json.dumps(r, ensure_ascii=False))
    return out

def correct(stores, applicant_id: str, new_size: int) -> None:
    # BEGIN SOLUTION
    stores.applicants[applicant_id]["household_size"] = str(new_size)
    for k in [k for k, r in stores.cache.items() if r["applicant_id"] == applicant_id]:
        del stores.cache[k]
    for r in stores.summaries:
        if r["applicant_id"] == applicant_id:
            r["superseded"] = True
    stores.audit.append({"what": "correction", "applicant_id": applicant_id, "field": "household_size", "date": str(U.TODAY)})
    # END SOLUTION

# %%
st = assistant.Stores.load()
old = int(st.applicants[target["applicant_id"]]["household_size"])
phrase = f"Household of {old}"
stale_before = stale_copies(st, target["applicant_id"], phrase)
try:
    correct(st, target["applicant_id"], old + 1)
    stale_after = stale_copies(st, target["applicant_id"], phrase)
except NotImplementedError:
    stale_after = U.reference("lab14_stale_after")
print(f"copies stating '{phrase}' as current: before {stale_before}; after {stale_after}")
U.check(sum(stale_before.values()) >= 3, "the old value sits in the summary, the cache and the log")
U.check(stale_after["summaries"] == 0 and stale_after["cache"] == 0, "no summary or cached copy still presents the old value")

# %% [markdown]
# **Look at.** The log still states the old value. It is a record of what was shown on that day,
# and Lab 1.2's clean log holds no summary text at all, so the question does not arise there. A
# log that keeps contents turns every correction into a search.
#
# ## 4 · Retention by rule (5')
#
# A rule is a **period** and the **event that starts it**: "90 days" from what? The fund's rules
# are supplied. Dates are ISO strings, so they compare as strings.
#
# ✏️ **Exercise** · Write `purge(stores, today)`: delete what is past its rule and return the
# number of rows that went from each store. For documents, summaries and the index, the rows to
# delete are those of applicants whose `closed_date` is set and older than the period. Leave the
# applicants table alone.

# %%
rules = dict(RB.RETENTION)
U.table([{"store": k, "days": v[0], "starts at": v[1]} for k, v in rules.items()])

# %%
def purge(stores, today: date) -> dict[str, int]:
    # BEGIN SOLUTION
    gone = {}
    cut = str(today - timedelta(days=rules["log"][0]))
    n = len(stores.log)
    stores.log[:] = [r for r in stores.log if r["date"] >= cut]
    gone["log"] = n - len(stores.log)
    cut = str(today - timedelta(days=rules["cache"][0]))
    old = [k for k, r in stores.cache.items() if r["date"] < cut]
    for k in old:
        del stores.cache[k]
    gone["cache"] = len(old)
    cut = str(today - timedelta(days=rules["documents"][0]))
    closed = {k for k, a in stores.applicants.items() if a["closed_date"] and a["closed_date"] < cut}
    old = [k for k, d in stores.documents.items() if d["applicant_id"] in closed]
    for k in old:
        del stores.documents[k]
    gone["documents"] = len(old)
    for name in ("summaries", "index"):
        rows = getattr(stores, name)
        n = len(rows)
        rows[:] = [r for r in rows if r["applicant_id"] not in closed]
        gone[name] = n - len(rows)
    return gone
    # END SOLUTION

# %%
work = assistant.Stores.load()
try:
    gone = purge(work, U.TODAY)
except NotImplementedError:
    gone = U.reference("lab14_gone")
print("rows deleted by the first purge:", gone)
U.check(gone["log"] > 0 and gone["cache"] > 0 and gone["documents"] > 0, "the first purge finds rows past the rule in the log, the cache and the documents")
print(f"{gone['log']} of {sizes['log']} log rows ({gone['log'] / sizes['log']:.0%}) were older than 90 days")

# %% [markdown]
# ## 5 · Erase, and prove it (6')
#
# The applicant asks for their data to be destroyed, and the fund has no reason to keep it. The
# proof of a deletion is not "the function returned". It is a search of every store that finds
# nothing.
#
# ✏️ **Exercise** · Write `erase(stores, applicant_id)` so that `rows_about` is empty in every
# store afterwards. The erase as found runs first, to show what it leaves.

# %%
st = assistant.Stores.load()
assistant.erase_subject(st, target["applicant_id"])                    # the erase as found
try:
    after_found = {k: len(v) for k, v in rows_about(st, target).items()}
except NotImplementedError:
    after_found = U.reference("lab14_after_found")
print("after the erase as found:", after_found)

def erase(stores, applicant_id: str) -> None:
    # BEGIN SOLUTION
    stores.applicants.pop(applicant_id, None)
    for name in ("documents", "cache"):
        d = getattr(stores, name)
        for k in [k for k, row in d.items() if row["applicant_id"] == applicant_id]:
            del d[k]
    for name in ("summaries", "log", "index"):
        rows = getattr(stores, name)
        rows[:] = [r for r in rows if r["applicant_id"] != applicant_id]
    # END SOLUTION

# %%
st = assistant.Stores.load()
try:
    erase(st, target["applicant_id"])
    after = {k: len(v) for k, v in rows_about(st, target).items()}
except NotImplementedError:
    after = U.reference("lab14_after")
print("after your erase:", after)
U.check(sum(after_found.values()) > 0, "the erase as found leaves copies: its deletion test fails, as it should")
U.check(sum(after.values()) == 0, "nothing about the applicant is left in any store")

# %% [markdown]
# ## ✱ Stretch · The store you cannot search
#
# As found, every prompt also went to a hosted model provider. You cannot run `rows_about` on its
# systems. Write the two things that replace a deletion test there: a clause, and evidence that
# the clause is kept.

# %% [markdown]
# ## Check yourself
#
# 1. Why should the export, the correction and the erase use one function to find the person?
# 2. The correction deleted the cached summary instead of editing it. Why?
# 3. A landlord's mobile sits in a letter of an erased applicant. Is it gone?
#
# <details><summary>Answers</summary>
#
# 1. A store that one of them misses, all of them miss the same way; one map of stores is tested once and serves all three requests.
# 2. A cached summary is derived data: rebuilding it from the corrected record is safer than patching text that may state the old value twice.
# 3. Yes, with the letter. It is also the reason to mask it earlier: while the letter lives, a third party's contact sits in every copy.
# </details>
#
# **Carry forward.** `rows_about`, the export, the correction, the purge and the deletion test go
# into the capstone pack. Day 2 attacks the assistant; the fewer copies and fields it holds, the
# less an attack can take.
