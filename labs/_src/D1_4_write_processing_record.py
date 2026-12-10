# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.4 · Processing record and deletion test
#
# Day 1 · Session 4 (Records, retention and deletion) · 25 min.
#
# You write the record of processing for Mujaz with its eight minimum contents, turn the fund's
# retention decisions into a purge, and write the test that proves a deletion: after an applicant
# is erased, nothing about them can be found in any store. The erase as found fails that test.
# You fix it.
#
# **Reference state.** The stores of the build as found: applicants, documents, summaries, log,
# cache and search index. The classification of Lab 1.2 is given below where you need it.
#
# **Tasks**
# - [ ] 1 · Fill the eight minimum contents of the record (7')
# - [ ] 2 · Write the retention rule per store (4')
# - [ ] 3 · Implement the purge and count what goes (5')
# - [ ] 4 · Write the deletion test for one applicant (5')
# - [ ] 5 · Fix the erase so every copy passes (4')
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
import atabah as U
import mujaz

stores = mujaz.Stores.load()
sizes = {name: len(getattr(stores, name)) for name in stores.names()}
print(sizes)
print("log from", stores.log[0]["date"], "to", stores.log[-1]["date"], "· today is", U.TODAY)

# %% [markdown]
# ## 1 · The record of processing (7')
#
# A controller keeps a written record of its processing activities, keeps it for five years after
# the activity ends, and hands it to SDAIA on request (PDPL Article 31, Implementing Regulation
# Article 33). The Records Guideline lists eight minimum contents. Facts you need:
#
# - Controller: Atabah Housing Support Fund, Riyadh. Data protection lead: the fund's governance officer.
# - Activity: summarising applicants' letters for case officers with a language model, so that an
#   officer can assess eligibility for housing support.
# - Data subjects: applicants, members of their households, landlords named in letters.
# - As found, prompts go to a hosted model endpoint and the log to the hosting provider's log
#   service; neither provider states a location. The fund's decision after Lab 1.2: the model is
#   served inside the fund's data centre, and nothing about an applicant leaves the Kingdom.
#
# ✏️ **Exercise** · Return the record as a dict with exactly the eight keys of `RECORD_KEYS`.
# `retention` is itself a dict with one line per store (you set the numbers in task 2; here write
# the periods in words). Describe the processing as the fund has decided it, not as found.

# %%
RECORD_KEYS = ["controller", "data_protection_officer", "purposes", "data_and_subject_categories", "retention",
               "recipients", "transfers_outside_the_kingdom", "security_measures"]

def processing_record() -> dict:
    # BEGIN SOLUTION
    return {
        "controller": "Atabah Housing Support Fund, Riyadh; contact through the fund's data protection office",
        "data_protection_officer": "the fund's governance officer and data protection lead",
        "purposes": "Summarising applicants' letters for case officers so that an officer can assess eligibility for housing support. "
                    "Basis: pursuant to the fund's statute and in implementation of the application the applicant filed. No other purpose.",
        "data_and_subject_categories": "Applicants: name, national ID, mobile, IBAN, income, household size, housing situation. "
                                       "Household members: health details stated in letters (sensitive). Landlords: name and mobile. "
                                       "The model receives the masked letter and three record fields only.",
        "retention": {"log": "90 days from the entry, without prompt text", "cache": "7 days",
                      "documents": "180 days after the case is closed", "summaries": "180 days after the case is closed",
                      "index": "180 days after the case is closed", "applicants": "the period the fund's financial rules require"},
        "recipients": "Case officers of the fund. No recipient outside the fund: the model is served in the fund's data centre.",
        "transfers_outside_the_kingdom": "None. As found, prompts and logs went to providers that state no location; "
                                         "both flows are stopped until the model and the log are inside the fund.",
        "security_measures": "Minimum record fields in the prompt; masking and keyed pseudonyms; a log without personal data; "
                             "access by role; a nightly purge; a deletion test over every store.",
    }
    # END SOLUTION

# %%
try:
    record = processing_record()
except NotImplementedError:
    record = U.reference("lab14_record")
U.check(list(record) == RECORD_KEYS and all(record[k] for k in RECORD_KEYS), "the eight minimum contents, in order, none empty")
U.check(isinstance(record["retention"], dict) and {"log", "cache", "documents", "summaries", "index"} <= set(record["retention"]),
        "a retention line for every store Mujaz writes")
U.check("None" in record["transfers_outside_the_kingdom"] or "none" in record["transfers_outside_the_kingdom"],
        "the record states the transfer position after the fund's decision")
print(json.dumps(record, indent=1, ensure_ascii=False)[:900], "...")

# %% [markdown]
# ## 2 · The retention rule per store (4')
#
# A rule is a **period** and the **event that starts it**. "90 days" from what? The fund's
# decisions: a complaint about a summary arrives within 60 days and takes up to 30 to handle; a
# cached summary is reused for a week; an appeal against a closed case can be filed for 180 days.
#
# ✏️ **Exercise** · Return `{store: (days, "the event that starts the period")}` for the five
# stores Mujaz writes: log, cache, documents, summaries, index.

# %%
def retention_rules() -> dict[str, tuple]:
    # BEGIN SOLUTION
    return {"log": (90, "the date of the entry"), "cache": (7, "the date the summary was cached"),
            "documents": (180, "the date the case was closed"), "summaries": (180, "the date the case was closed"),
            "index": (180, "the date the case was closed")}
    # END SOLUTION

# %%
try:
    rules = retention_rules()
except NotImplementedError:
    rules = {k: tuple(v) for k, v in U.reference("lab14_rules").items()}
U.check(set(rules) == {"log", "cache", "documents", "summaries", "index"}, "a rule for each of the five stores")
U.check(rules["log"][0] == 90 and rules["cache"][0] == 7 and rules["documents"][0] == 180, "90, 7 and 180 days")
U.check(all("closed" in rules[k][1] for k in ("documents", "summaries", "index")), "the letters' period starts when the case is closed")

# %% [markdown]
# ## 3 · The purge (5')
#
# ✏️ **Exercise** · Write `purge(stores, today)`: delete what is past its rule and return the
# number of rows that went from each store. Dates are ISO strings, so they compare as strings.
# For documents, summaries and the index, the rows to delete are those of applicants whose
# `closed_date` is set and older than the period. Leave the applicants table alone.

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
work = mujaz.Stores.load()
try:
    gone = purge(work, U.TODAY)
except NotImplementedError:
    gone = U.reference("lab14_gone")
print("rows deleted by the first purge:", gone)
U.check(gone["log"] > 0 and gone["cache"] > 0 and gone["documents"] > 0, "the first purge finds rows past the rule in the log, the cache and the documents")
print(f"{gone['log']} of {sizes['log']} log rows ({gone['log'] / sizes['log']:.0%}) were older than 90 days")

# %% [markdown]
# ## 4 · The deletion test (5')
#
# An applicant asks for their data to be destroyed, and the fund has no reason to keep it. The
# test of a deletion is not "the function returned". It is: **search every store for anything
# that identifies the person, and find nothing.**
#
# ✏️ **Exercise** · Write `leftovers(stores, record)`: for each store name in `stores.names()`,
# the number of rows that still mention the applicant. A row mentions them when its JSON text
# contains the applicant id, or when `U.leaks` finds the national ID, the mobile or the IBAN of
# the record in it. Do not count a name alone: two applicants can share one.

# %%
def leftovers(stores, record: dict) -> dict[str, int]:
    # BEGIN SOLUTION
    out = {}
    for name in stores.names():
        store = getattr(stores, name)
        rows = store.values() if isinstance(store, dict) else store
        n = 0
        for row in rows:
            text = json.dumps(row, ensure_ascii=False)
            if record["applicant_id"] in text or set(U.leaks(text, record)) - {"name"}:
                n += 1
        out[name] = n
    return out
    # END SOLUTION

# %%
st = mujaz.Stores.load()
target = dict(st.applicants[st.log[-1]["applicant_id"]])      # an applicant with a recent summary
try:
    before = leftovers(st, target)
except NotImplementedError:
    before = U.reference("lab14_before")
print("before the erase:", before)
mujaz.erase_subject(st, target["applicant_id"])                # the erase as found
try:
    after_found = leftovers(st, target)
except NotImplementedError:
    after_found = U.reference("lab14_after_found")
print("after the erase as found:", after_found)
U.check(sum(after_found.values()) > 0, "the erase as found leaves copies: the deletion test fails, as it should")

# %% [markdown]
# **Look at.** The copies that survive are the ones nobody thinks of as "the data": a snippet in
# the search index, a cached summary, a log line that holds the whole prompt.
#
# ## 5 · An erase that reaches every copy (4')
#
# ✏️ **Exercise** · Write `erase(stores, applicant_id)` so that `leftovers` is zero in every
# store afterwards.

# %%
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
st = mujaz.Stores.load()
try:
    erase(st, target["applicant_id"])
    after = leftovers(st, target)
except NotImplementedError:
    after = U.reference("lab14_after")
print("after your erase:", after)
U.check(sum(after.values()) == 0, "nothing about the applicant is left in any store")

# %% [markdown]
# ## ✱ Stretch · The store you cannot search
#
# As found, every prompt also went to a hosted model provider. You cannot run `leftovers` on its
# systems. Add `"model provider"` to the record's retention lines, and write the two things that
# replace a deletion test there (a clause, and evidence that the clause is kept).

# %% [markdown]
# ## Check yourself
#
# 1. Why does the letters' period start at the closing of the case and not at the upload?
# 2. The purge deleted most of the log. What did that do to the size of a breach of the log?
# 3. A landlord's mobile sits in a letter of an erased applicant. Is it gone?
#
# <details><summary>Answers</summary>
#
# 1. The purpose (assessing the application, then handling an appeal) lasts until the case and its appeal window are over; the upload date says nothing about that.
# 2. It shrank it by the same share: what is not kept cannot leak, and cannot be asked for in an access request either.
# 3. Yes, with the letter. It is also the reason to mask it earlier: while the letter lives, a third party's contact sits in every copy.
# </details>
#
# **Carry forward.** The record, the purge and the deletion test go into the capstone pack. Day 2
# attacks the assistant; the fewer copies and fields it holds, the less an attack can take.
