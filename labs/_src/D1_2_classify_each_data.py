# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.2 · Classify ten data flows
#
# Day 1 · Session 2 (Classify before you build) · 25 min.
#
# Mujaz moves data along ten flows. You give each a national classification level with a reason,
# write the fund's rule for what may reach a hosted model as a function, find the flows that break
# it, and record the decisions in the classification table of the pack.
#
# **AI off.** This first classification is yours: no assistant. The scenario check of the course
# asks for the same judgement without one.
#
# **Reference state.** `data/flows.json` and the build as found. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the ten flows and the level rules (4')
# - [ ] 2 · Assign a level and a reason to each flow (8')
# - [ ] 3 · Write the hosted-model rule as a function (6')
# - [ ] 4 · Apply it and find the flows that break it (4')
# - [ ] 5 · Record the decisions in the classification table (3')
# - [ ] ✱ Stretch · Classify the flow that joins two Public tables into one table about named households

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

import pandas as pd
import atabah as U
import mujaz

pd.set_option("display.max_colwidth", 90)
flows = U.json("flows.json")
U.table(flows)[["id", "flow", "data", "to", "to_location"]]

# %% [markdown]
# ## 1 · The level rules (4')
#
# The Data Classification Policy classifies by the **impact of disclosure**, at four levels.
# Atabah is a public entity, so the policy applies to it directly.
#
# | Level | Impact if disclosed | At Atabah |
# |---|---|---|
# | Top Secret | high | nothing the fund holds |
# | Secret | medium | nothing the fund holds |
# | Restricted | low, on the entity, on individuals or on a sector | any record or text about an applicant |
# | Public | none | what the fund has published, and statistics that cannot single anyone out |
#
# Three rules decide most cases. **Personal data is Restricted at least.** **Data nobody has
# classified is treated as Restricted** until someone does. **A set takes the level of its most
# sensitive part.** A pseudonym or a mask does not lower the level: the text is still about a
# person.

# %% [markdown]
# ## 2 · A level and a reason for each flow (8')
#
# ✏️ **Exercise** · Return, for each flow id, a `level` (one of the four names), `personal`
# (True when the flow carries data about an identifiable person) and a `reason` of one line.

# %%
LEVELS = ["Public", "Restricted", "Secret", "Top Secret"]

def classify() -> dict[str, dict]:
    # BEGIN SOLUTION
    R, P = "Restricted", "Public"
    return {
        "F01": {"level": R, "personal": True, "reason": "identifiers and financial details of applicants"},
        "F02": {"level": R, "personal": True, "reason": "free text with identifiers, health details and a third party's contact"},
        "F03": {"level": R, "personal": True, "reason": "the prompt carries the record and the letter: the level of its most sensitive part"},
        "F04": {"level": R, "personal": True, "reason": "a summary about a named applicant, with a health note"},
        "F05": {"level": R, "personal": True, "reason": "the log repeats every prompt, so it holds what F03 holds"},
        "F06": {"level": R, "personal": True, "reason": "never classified, so Restricted by default; the snippets hold names and IDs anyway"},
        "F07": {"level": R, "personal": True, "reason": "income and household per applicant: about a person even without a name"},
        "F08": {"level": P, "personal": False, "reason": "published counts with no small cell: nobody can be singled out"},
        "F09": {"level": P, "personal": False, "reason": "text the fund has already published"},
        "F10": {"level": R, "personal": True, "reason": "a copy of F02 takes the level of F02"},
    }
    # END SOLUTION

# %%
try:
    levels = classify()
except NotImplementedError:
    levels = U.reference("lab12_levels")
ref = U.json("reference/lab12_levels.json") if (U.REF / "lab12_levels.json").exists() else levels
agree = sum(levels[k]["level"] == ref[k]["level"] for k in ref)
U.check(set(levels) == {f["id"] for f in flows} and all(v["level"] in LEVELS and v["reason"] for v in levels.values()),
        "ten flows, each with a level and a reason")
U.check(agree >= 9, f"{agree} of 10 levels agree with the reference (at least 9 needed); compare the reasons where they differ")
U.check(levels["F06"]["level"] == "Restricted", "the index nobody classified is treated as Restricted")

# %% [markdown]
# **Look at.** F07 has no name in it. It is still personal data: income, household size, region
# and group together can point at one household, and the row is joined back to the applicant the
# moment Mizan's flag is shown to an officer.
#
# ## 3 · The hosted-model rule as a function (6')
#
# The Generative AI Guidelines for Government tell government staff to keep anything classified
# Restricted or higher out of generative AI tools, and to limit their use to Public data. The
# fund writes that into its build rule:
#
# > A flow may reach a **hosted** model only if it is Public and carries no personal data.
# > Anything else goes to a model **served inside the fund's own environment**, or to no model.
# > Top Secret and Secret data go to no model at all.
#
# ✏️ **Exercise** · Write `destination(level, personal)`: it returns `"hosted or in-house"`,
# `"in-house only"` or `"no model"`.

# %%
def destination(level: str, personal: bool) -> str:
    # BEGIN SOLUTION
    if level in ("Top Secret", "Secret"):
        return "no model"
    if level == "Public" and not personal:
        return "hosted or in-house"
    return "in-house only"
    # END SOLUTION

# %%
try:
    destination("Public", False)
    dest = destination
except NotImplementedError:
    def dest(level, personal):
        return "no model" if level in ("Top Secret", "Secret") else ("hosted or in-house" if level == "Public" and not personal else "in-house only")
    print("(safety net: using the reference rule)")
U.check(dest("Public", False) == "hosted or in-house" and dest("Restricted", True) == "in-house only", "Public may go out; Restricted stays in")
U.check(dest("Public", True) == "in-house only", "a Public set that still names people stays in")
U.check(dest("Secret", False) == "no model", "Secret data goes to no model")

# %% [markdown]
# ## 4 · The flows that break the rule (4')
#
# ✏️ **Exercise** · Write `breaks(flows, levels)`: the ids of the flows that go to a hosted model
# today (`hosted_model` is true) although the rule says in-house only or no model.

# %%
def breaks(flows: list[dict], levels: dict) -> list[str]:
    # BEGIN SOLUTION
    return [f["id"] for f in flows
            if f["hosted_model"] and dest(levels[f["id"]]["level"], levels[f["id"]]["personal"]) != "hosted or in-house"]
    # END SOLUTION

# %%
try:
    broken = breaks(flows, levels)
except NotImplementedError:
    broken = U.reference("lab12_broken")
print("flows that break the rule:", broken)
U.check(broken == ["F03"], "one flow sends Restricted data to a hosted model: F03")

# %% [markdown]
# A table is a claim. Check it against what the build really sends: run the build as found on a
# sample and count the prompts in which a reader can recover an identifier.

# %%
stores = mujaz.Stores.load(limit=U.pick(300, 80))
m = mujaz.Mujaz(stores)
ids = list(stores.applicants)[:U.pick(200, 50)]
carrying = sum(bool(U.leaks(m.summarise(a).prompt, stores.applicants[a])) for a in ids)
print(f"{carrying} of {len(ids)} prompts of the build as found carry an identifier: the F03 row is what really happens")
U.check(carrying == len(ids), "every prompt of the build as found is Restricted content")

# %% [markdown]
# **Look at.** Two more flows leave the fund without reaching a model: F05 (the log service) and
# F10 (a backup outside the Kingdom). The hosted-model rule does not catch them; the transfer
# question does. Where the location is "not stated", you cannot show that the data stays in the
# Kingdom, so you treat the flow as a transfer until the provider states it.
#
# ## 5 · The classification table (3')
#
# ✏️ **Exercise** · Build the table of the pack: one row per flow with `id`, `flow`, `level`,
# `personal`, `reason`, `may_reach` (from your rule), `today` ("hosted model", "outside the fund"
# when the location is not the fund's own, or "inside the fund") and `action` ("none", or what
# must change).

# %%
def classification_table(flows, levels) -> list[dict]:
    # BEGIN SOLUTION
    rows = []
    for f in flows:
        v = levels[f["id"]]
        may = dest(v["level"], v["personal"])
        inside = f["to_location"].startswith("the fund") or f["to_location"] == "public website"
        today = "hosted model" if f["hosted_model"] else ("inside the fund" if inside else "outside the fund")
        if f["hosted_model"] and may != "hosted or in-house":
            action = "serve the model inside the fund, or stop; minimise and mask in any case"
        elif today == "outside the fund" and v["personal"]:
            action = "get the location in writing; treat as a transfer outside the Kingdom until then"
        else:
            action = "none"
        rows.append({"id": f["id"], "flow": f["flow"], "level": v["level"], "personal": v["personal"], "reason": v["reason"],
                     "may_reach": may, "today": today, "action": action})
    return rows
    # END SOLUTION

# %%
try:
    table = classification_table(flows, levels)
except NotImplementedError:
    table = U.reference("lab12_table")
U.check(len(table) == 10 and all(row["action"] for row in table), "ten rows, each with an action or 'none'")
U.check(sum(row["action"] != "none" for row in table) == 3, "three flows need an action: F03, F05 and F10")
U.table(table)[["id", "level", "may_reach", "today", "action"]]

# %% [markdown]
# ## ✱ Stretch · Two Public tables, joined
#
# The fund publishes counts by district, and a municipality publishes a list of buildings with the
# number of flats in each. Joined, they show a district with one building and one application.
# Classify the joined table and say which of the three rules decided it.

# %% [markdown]
# ## Check yourself
#
# 1. Masking removes the national ID from the letter. Does F03 become Public?
# 2. Why is F06 Restricted although nobody decided so?
# 3. F09 is Public. Name one thing that could still go wrong when it shares a prompt with F03.
#
# <details><summary>Answers</summary>
#
# 1. No. The text is still about one applicant; a mask reduces what a leak exposes, not the level.
# 2. Unclassified data is treated as Restricted until it is classified, and its content (names and IDs in the snippets) would make it Restricted anyway.
# 3. A prompt takes the level of its most sensitive part: the published rules ride along with a Restricted record, so the whole prompt is Restricted.
# </details>
#
# **Carry forward.** The classification table is the first part of the capstone pack. Lab 1.3
# starts from a build whose prompts already carry only the allow-listed fields.
