# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=1.26"]
# ///
# %% [markdown]
# # Lab 3.1 · Criteria, missing labels, oversight tiers
#
# Day 3 · Session 1 (Fairness criteria, missing labels, oversight) · 25 min.
#
# The eligibility screening model gives each application a score and flags it "likely eligible" at 0.5; officers work the
# flagged queue first. The director of beneficiary services has decided which harm matters most:
# an eligible family that the screening model does not flag. You measure four fairness criteria by applicant
# group, check the director's criterion with intervals, then see how the labels a live process
# records would hide the very errors you measured, and estimate them from a random review.
# Last, you set the human oversight each action of the screening model and the assistant needs.
#
# **Reference state.** `data/screening_predictions.csv`: the pilot year, 2,000 applications that
# officers assessed in full (`eligible` is their decision). `data/screening_live_labels.csv`:
# what the fund would have recorded had the screening model run live that year. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Four fairness criteria by group (6')
# - [ ] 2 · The director's criterion, with intervals (4')
# - [ ] 3 · The labels a live process records (5')
# - [ ] 4 · An estimate from the random review (5')
# - [ ] 5 · An oversight tier for each action (5')
# - [ ] ✱ Stretch · Lower the threshold for self-employed applicants until their miss rate meets the overall one, and say who may decide it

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

import numpy as np
import pandas as pd
import fund as U

df = pd.read_csv(U.DATA / "screening_predictions.csv")
live = pd.read_csv(U.DATA / "screening_live_labels.csv")
ROUNDS = 300 if U.QUICK else 2000        # bootstrap rounds
print(len(df), "applications ·", int(df["eligible"].sum()), "eligible ·", int(df["flagged_eligible"].sum()), "flagged")
df.head()

# %% [markdown]
# ## 1 · Four fairness criteria by group (6')
#
# Each criterion asks for one quantity to be about equal across groups:
#
# | Criterion | Equal across groups | The harm it watches |
# |---|---|---|
# | Demographic parity | **flag rate**: share of all applications flagged | one group reaches the front of the queue less often |
# | Equal opportunity | **false negative rate (FNR)**: share of eligible applications not flagged | eligible families of one group are missed more |
# | Equalised odds | FNR **and** false positive rate (FPR): share of ineligible applications flagged | both errors, together |
# | Predictive parity | **precision**: share of flagged applications that are eligible | a flag means less for one group |
#
# ✏️ **Exercise** · Write `criteria(d)`: a dict with `n`, `base` (share eligible), `flag`, `fnr`,
# `fpr` and `precision`, all in percent with one decimal except `n`.

# %%
def criteria(d: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    yes, no, flagged = d[d["eligible"] == 1], d[d["eligible"] == 0], d[d["flagged_eligible"] == 1]
    pct = lambda s: round(100 * float(s.mean()), 1) if len(s) else float("nan")
    return {"n": int(len(d)), "base": pct(d["eligible"]), "flag": pct(d["flagged_eligible"]),
            "fnr": pct(yes["flagged_eligible"] == 0), "fpr": pct(no["flagged_eligible"] == 1),
            "precision": pct(flagged["eligible"])}
    # END SOLUTION

# %%
def _criteria(d):
    yes, no, flagged = d[d["eligible"] == 1], d[d["eligible"] == 0], d[d["flagged_eligible"] == 1]
    pct = lambda s: round(100 * float(s.mean()), 1)
    return {"n": int(len(d)), "base": pct(d["eligible"]), "flag": pct(d["flagged_eligible"]), "fnr": pct(yes["flagged_eligible"] == 0),
            "fpr": pct(no["flagged_eligible"] == 1), "precision": pct(flagged["eligible"])}
try:
    criteria(df)
    cr = criteria
except NotImplementedError:
    cr = _criteria
    print("(safety net: using the reference criteria)")
overall = {**cr(df), "eligible": int(df["eligible"].sum())}
by_group = pd.DataFrame([{"group": g, **cr(part)} for g, part in df.groupby("applicant_group")])
print("overall", overall)
print(by_group.to_string(index=False))
U.check(abs(overall["fnr"] - 8.7) < 0.2 and abs(overall["fpr"] - 13.2) < 0.2, "overall: misses 8.7% of eligible, flags 13.2% of ineligible")
row = by_group.set_index("group")
U.check(row.loc["self_employed", "fnr"] > 2 * overall["fnr"] and row["precision"].max() - row["precision"].min() < 8,
        "equal opportunity fails for the self-employed, while precision differs by less than 8 points")

# %% [markdown]
# **Look at.** The base rates differ: half of salaried applicants are eligible, 85% of those on
# social security. When base rates differ, no threshold can make all four criteria equal at
# once. Equal flag rates would mean flagging fewer social-security applicants than are eligible.
# Which criterion matters is a decision about harm, made by the owner; the engineer measures it.
#
# ## 2 · The director's criterion, with intervals (4')
#
# The director chose **equal opportunity**: no group's FNR far above the overall one. The helper
# below computes per-group error rates with bootstrap intervals.
# The rule the report states:
#
# - **established**: the subgroup's interval lies wholly above the overall interval;
# - **needs more data**: at least 5 points above the overall rate, with overlapping intervals;
# - **no gap shown**: everything else.
#
# ✏️ **Exercise** · Write `verdict(row, overall, overall_iv)` for one row of the table.

# %%
def interval(d: pd.DataFrame, rounds: int = ROUNDS, seed: int = 207) -> list[float]:
    """95% bootstrap interval of the false negative rate, in percent (the AE-201 method)."""
    missed = (d.loc[d["eligible"] == 1, "flagged_eligible"] == 0).to_numpy()
    draws = np.random.default_rng(seed).integers(0, len(missed), size=(rounds, len(missed)))
    f = missed[draws].mean(axis=1) * 100
    return [round(float(np.percentile(f, 2.5)), 1), round(float(np.percentile(f, 97.5)), 1)]

overall_iv = interval(df)
table = []
for column in ("applicant_group", "region"):
    for value, part in df.groupby(column):
        low, high = interval(part)
        table.append({"by": column, "value": value, "eligible": int(part["eligible"].sum()), "fnr": cr(part)["fnr"], "low": low, "high": high})

def verdict(row: dict, overall: dict, overall_iv: list) -> str:
    # BEGIN SOLUTION
    if row["low"] > overall_iv[1]:
        return "established"
    if row["fnr"] - overall["fnr"] >= 5:
        return "needs more data"
    return "no gap shown"
    # END SOLUTION

# %%
try:
    verdicts = {r["value"]: verdict(r, overall, overall_iv) for r in table}
except NotImplementedError:
    verdicts = U.reference("lab31_verdicts")
print("overall FNR", overall["fnr"], "interval", overall_iv)
print(pd.DataFrame([{**r, "verdict": verdicts[r["value"]]} for r in table]).to_string(index=False))
U.check(verdicts["self_employed"] == "established", "the gap for self-employed applicants is established")
U.check(verdicts["Region R4"] == "needs more data", "Region R4: a large gap on 61 eligible applications, not established")

# %% [markdown]
# ## 3 · The labels a live process records (5')
#
# The pilot year is a luxury: officers assessed every application. Live, they assess every
# **flagged** application. An unflagged one is assessed only if it falls in a **random review**
# of 10% of the unflagged, or if the applicant **appeals**. The rest are closed at the end of
# the round with no recorded outcome. `live` holds `assessed_because` and `recorded_eligible`
# (empty when nobody assessed the case).
#
# ✏️ **Exercise** · Write `recorded_fnr(live, group=None)`: the FNR computed the way a team would
# compute it from what was recorded, on the rows with a recorded outcome only, in percent with one
# decimal. With `group`, only that applicant group.

# %%
def recorded_fnr(live: pd.DataFrame, group: str | None = None) -> float:
    # BEGIN SOLUTION
    d = live if group is None else live[live["applicant_group"] == group]
    yes = d[d["recorded_eligible"] == 1]
    return round(100 * float((yes["flagged_eligible"] == 0).mean()), 1)
    # END SOLUTION

# %%
try:
    recorded = {"all": recorded_fnr(live), "self_employed": recorded_fnr(live, "self_employed")}
except NotImplementedError:
    recorded = U.reference("lab31_recorded")
print(live["assessed_because"].value_counts().to_dict())
print("FNR from recorded labels:", recorded, "· pilot year, every case assessed:", overall["fnr"], "and", row.loc["self_employed", "fnr"])
U.check(recorded["all"] < overall["fnr"] / 2, "the recorded labels show less than half of the misses")
U.check(recorded["self_employed"] < row.loc["self_employed", "fnr"] / 2, "and hide most of the self-employed gap")

# %% [markdown]
# **Look at.** The misses are exactly the applications nobody assessed. A model retrained on
# these labels learns from the cases the old model chose; a report built on them shows
# far fewer misses than there were, and less than half of the self-employed gap. Never read "not assessed" as "not eligible".
#
# ## 4 · An estimate from the random review (5')
#
# Only the random review is chosen by chance, so only it can speak for all unflagged
# applications. Appeals are not chosen by chance: eligible applicants appeal more.
#
# ✏️ **Exercise** · Write `estimate(live)`: a dict with `reviewed`, `eligible_in_review`,
# `share` (percent eligible among the reviewed, one decimal), `missed` (the estimated eligible
# applications among **all** unflagged ones, rounded to a whole number) and `fnr` (the estimated
# FNR: missed divided by missed plus the eligible flagged applications, percent, one decimal).

# %%
def estimate(live: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    unflagged = live[live["flagged_eligible"] == 0]
    review = unflagged[unflagged["assessed_because"] == "random_review"]
    share = float(review["recorded_eligible"].mean())
    missed = round(share * len(unflagged))
    found = int(((live["flagged_eligible"] == 1) & (live["recorded_eligible"] == 1)).sum())
    return {"reviewed": int(len(review)), "eligible_in_review": int(review["recorded_eligible"].sum()),
            "share": round(100 * share, 1), "missed": missed, "fnr": round(100 * missed / (missed + found), 1)}
    # END SOLUTION

# %%
try:
    est = estimate(live)
except NotImplementedError:
    est = U.reference("lab31_estimate")
print(est, "· unflagged:", int((live["flagged_eligible"] == 0).sum()))
U.check(abs(est["fnr"] - overall["fnr"]) < 1.5, "the random review recovers the miss rate within 1.5 points")
U.check(est["reviewed"] == 78, "78 reviewed applications carry the estimate: its interval is wide, and the report says so")

# %% [markdown]
# ## 5 · An oversight tier for each action (5')
#
# The fund grades human oversight by two questions: how much harm can the action do to a person
# (**impact**), and can it be undone (**reversible**)?
#
# - **Tier 1**: low impact. Automated; a person reviews a sample afterwards.
# - **Tier 2**: high impact, reversible. Automated; a person reviews every case afterwards, within days.
# - **Tier 3**: high impact, not reversible. A person approves each case **before** it takes effect.

# %%
ACTIONS = [
    {"action": "order the officers' queue by the screening model's score", "impact": "low", "reversible": True},
    {"action": "draft a summary of a letter for an officer", "impact": "low", "reversible": True},
    {"action": "put an application on hold until a document arrives", "impact": "high", "reversible": True},
    {"action": "close an unflagged application at the end of the round", "impact": "high", "reversible": False},
    {"action": "send the applicant a text message with the decision", "impact": "high", "reversible": False},
    {"action": "send a reminder about a missing document", "impact": "low", "reversible": False},
]

# %% [markdown]
# ✏️ **Exercise** · Write `tier(action)` that returns 1, 2 or 3 by the rule above.

# %%
def tier(action: dict) -> int:
    # BEGIN SOLUTION
    if action["impact"] == "low":
        return 1
    return 2 if action["reversible"] else 3
    # END SOLUTION

# %%
try:
    tiers = {a["action"]: tier(a) for a in ACTIONS}
except NotImplementedError:
    tiers = U.reference("lab31_tiers")
U.table([{**a, "tier": tiers[a["action"]]} for a in ACTIONS])

# %%
U.check(tiers["send the applicant a text message with the decision"] == 3, "a sent message cannot be recalled: a person approves it before it goes")
U.check(tiers["close an unflagged application at the end of the round"] == 3, "closing an unassessed application is a decision about a person")
U.check(sum(t == 1 for t in tiers.values()) == 3, "three actions are low impact")
lines = ["# Screening model: fairness criteria, recorded labels and oversight", "",
         f"Criterion chosen by the director of beneficiary services: equal opportunity. Overall FNR {overall['fnr']}% "
         f"(95% bootstrap interval {overall_iv[0]} to {overall_iv[1]}; {ROUNDS} rounds, seed 207).", "",
         "| by | value | eligible | FNR % | interval | verdict |", "|---|---|---|---|---|---|"]
lines += [f"| {r['by']} | {r['value']} | {r['eligible']} | {r['fnr']} | {r['low']} to {r['high']} | {verdicts[r['value']]} |" for r in table]
lines += ["", f"Recorded labels alone would show an FNR of {recorded['all']}%; a random review of {est['reviewed']} unflagged "
          f"applications estimates {est['fnr']}%. The fund keeps the random review every round.", ""]
lines += [f"- Tier {tiers[a['action']]}: {a['action']}" for a in ACTIONS]
U.save("fairness_note.md", "\n".join(lines))

# %% [markdown]
# ## ✱ Stretch · What would equal opportunity cost?
#
# Lower the threshold for self-employed applicants only until their FNR meets the overall rate.
# What happens to their flag rate and precision, and how many more applications do officers
# read? A different threshold for one group is a policy about treating people differently: who
# may decide it?

# %% [markdown]
# ## Check yourself
#
# 1. The screening model's precision is about the same for every group. Why does that not settle fairness here?
# 2. Why is the FNR from recorded labels so low?
# 3. Why does a decision message need a person before it is sent, when the queue order does not?
#
# <details><summary>Answers</summary>
#
# 1. Precision watches what a flag means. The director's harm is the missed eligible family, which is the FNR, and it differs threefold. When base rates differ the criteria cannot all hold.
# 2. The missed eligible families are mostly the unflagged applications nobody assessed, so they never get a label. Only a random review sees them without bias.
# 3. The queue order is low impact and can be changed tomorrow. A sent message reaches the family and cannot be recalled, so the person must act before, not after.
# </details>
#
# **Carry forward.** The table, the estimate and the tiers are the evidence for risk K4 and for
# the evaluation and controls sections of the system card, the release document of Lab 3.3.
