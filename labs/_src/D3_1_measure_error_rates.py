# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=1.26"]
# ///
# %% [markdown]
# # Lab 3.1 · Errors by region and group
#
# Day 3 · Session 1 (Fairness checks on the screening model) · 25 min.
#
# Mizan gives each application a score and flags it "likely eligible" at 0.5. Officers work the
# flagged queue first. The director of beneficiary services asks: does Mizan miss eligible applicants of some
# regions or groups more often than others? You measure the two error rates overall and by
# subgroup, add bootstrap intervals, decide which gaps are established, and match each to a
# category of the national AI Bias Reference Guide.
#
# **Reference state.** `data/screening_predictions.csv`: 2,000 past applications with the region,
# the applicant group, the officers' final decision (`eligible`), Mizan's score and its flag.
# Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Compute the error rates overall (3')
# - [ ] 2 · Break them down by region and applicant group (5')
# - [ ] 3 · Add bootstrap intervals (7')
# - [ ] 4 · Decide which gaps are established (5')
# - [ ] 5 · Match each gap to a bias category (5')
# - [ ] ✱ Stretch · Find the threshold at which the self-employed false negative rate meets the overall rate, and what it costs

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
import atabah as U

df = pd.read_csv(U.DATA / "screening_predictions.csv")
ROUNDS = 300 if U.QUICK else 2000        # bootstrap rounds
print(len(df), "applications ·", int(df["eligible"].sum()), "eligible ·", int(df["flagged_eligible"].sum()), "flagged")
df.head()

# %% [markdown]
# ## 1 · The two error rates, overall (3')
#
# - **False negative rate (FNR):** of the applications that **were** eligible, the share Mizan
#   did **not** flag. These families wait at the back of the queue, or are never reached.
# - **False positive rate (FPR):** of the applications that were **not** eligible, the share
#   Mizan flagged. These cost officers time.
#
# For a fund that exists to support people, the first error is the one that harms.
#
# ✏️ **Exercise** · Write `rates(d)`: a dict with `fnr` and `fpr` in percent (one decimal),
# `eligible` (the number of eligible applications) and `n`.

# %%
def rates(d: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    yes, no = d[d["eligible"] == 1], d[d["eligible"] == 0]
    return {"fnr": round(100 * float((yes["flagged_eligible"] == 0).mean()), 1) if len(yes) else float("nan"),
            "fpr": round(100 * float((no["flagged_eligible"] == 1).mean()), 1) if len(no) else float("nan"),
            "eligible": int(len(yes)), "n": int(len(d))}
    # END SOLUTION

# %%
try:
    overall = rates(df)
    rt = rates
except NotImplementedError:
    overall = U.reference("lab31_overall")
    def rt(d):
        yes, no = d[d["eligible"] == 1], d[d["eligible"] == 0]
        return {"fnr": round(100 * float((yes["flagged_eligible"] == 0).mean()), 1), "fpr": round(100 * float((no["flagged_eligible"] == 1).mean()), 1),
                "eligible": int(len(yes)), "n": int(len(d))}
print(overall)
U.check(overall["n"] == 2000 and 0 < overall["fnr"] < 100 and 0 < overall["fpr"] < 100, "two rates in percent on 2,000 applications")
U.check(abs(overall["fnr"] - 8.7) < 0.2, "Mizan misses about 9 in 100 eligible applications overall")

# %% [markdown]
# ## 2 · By region and by applicant group (5')
#
# One number for everyone hides who carries the errors. ✏️ **Exercise** · Write
# `by(d, column)`: a DataFrame with one row per value of the column and the columns `value`,
# `fnr`, `fpr`, `eligible`, `n`, sorted by `fnr`, highest first.

# %%
def by(d: pd.DataFrame, column: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = [{"value": value, **rates(part)} for value, part in d.groupby(column)]
    return pd.DataFrame(rows).sort_values("fnr", ascending=False).reset_index(drop=True)
    # END SOLUTION

# %%
try:
    groups, regions = by(df, "applicant_group"), by(df, "region")
except NotImplementedError:
    groups, regions = (pd.DataFrame(U.reference("lab31_groups")), pd.DataFrame(U.reference("lab31_regions")))
U.check(list(groups.columns) == ["value", "fnr", "fpr", "eligible", "n"] and len(groups) == 4 and len(regions) == 5,
        "four applicant groups and five regions")
U.check(groups.iloc[0]["value"] == "self_employed", "self-employed applicants have the highest false negative rate")
print(groups.to_string(index=False), "\n")
print(regions.to_string(index=False))

# %% [markdown]
# **Look at.** Two rows stand out: one applicant group and one region. Look at their `eligible`
# column before you believe either.
#
# ## 3 · Bootstrap intervals (7')
#
# A rate measured on 61 people moves a lot if three of them had been different people. The
# bootstrap asks the data itself: draw the same number of rows **with replacement**, compute the
# rate again, repeat many times, and report the range that holds the middle 95% of the results.
#
# ✏️ **Exercise** · Write `interval(d, rounds, seed)`: the 2.5th and 97.5th percentile of the
# false negative rate over `rounds` resamples of the **eligible** rows of `d`, in percent with one
# decimal, as a list `[low, high]`. Use `np.random.default_rng(seed)`.

# %%
def interval(d: pd.DataFrame, rounds: int = ROUNDS, seed: int = 207) -> list[float]:
    # BEGIN SOLUTION
    missed = (d.loc[d["eligible"] == 1, "flagged_eligible"] == 0).to_numpy()
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, len(missed), size=(rounds, len(missed)))
    fnr = missed[draws].mean(axis=1) * 100
    return [round(float(np.percentile(fnr, 2.5)), 1), round(float(np.percentile(fnr, 97.5)), 1)]
    # END SOLUTION

# %%
def _interval(d, rounds=ROUNDS, seed=207):
    missed = (d.loc[d["eligible"] == 1, "flagged_eligible"] == 0).to_numpy()
    draws = np.random.default_rng(seed).integers(0, len(missed), size=(rounds, len(missed)))
    f = missed[draws].mean(axis=1) * 100
    return [round(float(np.percentile(f, 2.5)), 1), round(float(np.percentile(f, 97.5)), 1)]
try:
    interval(df, 20)
    iv = interval
except NotImplementedError:
    iv = _interval
    print("(safety net: using the reference bootstrap)")
overall_iv = iv(df)
table = []
for column, frame in (("applicant_group", groups), ("region", regions)):
    for _, row in frame.iterrows():
        low, high = iv(df[df[column] == row["value"]])
        table.append({"by": column, "value": row["value"], "eligible": int(row["eligible"]), "fnr": float(row["fnr"]), "low": low, "high": high})
print("overall FNR", overall["fnr"], "interval", overall_iv)
U.check(overall_iv[0] < overall["fnr"] < overall_iv[1], "the overall rate lies inside its own interval")
widths = {r["value"]: round(r["high"] - r["low"], 1) for r in table}
U.check(widths["Northern Borders"] > 2 * (overall_iv[1] - overall_iv[0]), "the interval of the smallest region is more than twice as wide as the overall one")
U.table(table)

# %% [markdown]
# ## 4 · Which gaps are established? (5')
#
# The rule of this lab, to be stated in the report:
#
# - **established**: the subgroup's interval lies wholly above the overall interval;
# - **needs more data**: the subgroup's rate is at least 5 points above the overall rate, and the
#   intervals overlap;
# - **no gap shown**: everything else.
#
# ✏️ **Exercise** · Write `verdict(row, overall, overall_iv)` for one row of the table.

# %%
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
print(verdicts)
U.check(verdicts["self_employed"] == "established", "the gap for self-employed applicants is established")
U.check(verdicts["Northern Borders"] == "needs more data", "the gap for Northern Borders is large and not established: 61 eligible applications")
U.check(sum(v == "no gap shown" for v in verdicts.values()) == 7, "seven subgroups show no gap")

# %% [markdown]
# **Look at.** "Needs more data" is a finding, not an excuse. It says what to collect and that
# the question stays open. It does not say the region is treated fairly.
#
# ## 5 · A bias category for each gap (5')
#
# Two facts from the fund, which the data alone cannot tell you:
#
# - The developer: "Mizan's main input is **measured income**: the average monthly inflow of the
#   applicant's bank account. For a shop owner the inflow includes the shop's turnover."
# - The case-officer lead: "The Northern Borders office opened last year. We have 104 of its applications in
#   the history."
#
# The AI Bias Reference Guide names, among others: **measurement bias** (a feature or label
# measures the concept differently across groups), **sampling bias** (the data was not drawn in a
# way that represents the population), **sample size bias** (too few examples of a group to
# learn or to evaluate), **aggregation bias** (one model for groups that differ), **historical
# bias** (the data repeats a past unfairness), **automation bias** (people trust the output too
# much) and **exclusion bias** (a relevant group or feature was left out).

# %%
eligible = df[df["eligible"] == 1]
print(eligible.groupby("applicant_group")["score"].agg(["count", "mean"]).round(3))

# %% [markdown]
# ✏️ **Exercise** · Return `{subgroup: {"category", "evidence", "next"}}` for every subgroup whose
# verdict is not "no gap shown". `category` is one of the seven names above in lower case;
# `evidence` holds a number from your table; `next` says what the fund should do.

# %%
CATEGORIES = ["measurement bias", "sampling bias", "sample size bias", "aggregation bias", "historical bias", "automation bias", "exclusion bias"]

def match() -> dict[str, dict]:
    # BEGIN SOLUTION
    se = next(r for r in table if r["value"] == "self_employed")
    nb = next(r for r in table if r["value"] == "Northern Borders")
    return {
        "self_employed": {"category": "measurement bias",
                          "evidence": f"FNR {se['fnr']}% (interval {se['low']} to {se['high']}) against {overall['fnr']}% overall; "
                                      "measured income counts business turnover as household income",
                          "next": "measure income net of business turnover for this group; until then do not use the flag to order their applications"},
        "Northern Borders": {"category": "sample size bias",
                             "evidence": f"FNR {nb['fnr']}% on {nb['eligible']} eligible applications, interval {nb['low']} to {nb['high']}",
                             "next": "review every unflagged application from this region by hand and measure again at 200 eligible applications"},
    }
    # END SOLUTION

# %%
try:
    bias = match()
except NotImplementedError:
    bias = U.reference("lab31_bias")
open_gaps = {k for k, v in verdicts.items() if v != "no gap shown"}
U.check(set(bias) == open_gaps and all(v["category"] in CATEGORIES for v in bias.values()), "every open gap has one of the guide's categories")
U.check(all(any(ch.isdigit() for ch in v["evidence"]) and len(v["next"]) > 20 for v in bias.values()), "each with a number and a next step")
U.check(bias["self_employed"]["category"] == "measurement bias", "the income measure means something different for self-employed applicants")
lines = ["# Mizan: error rates by subgroup", "", f"False negative rate overall: {overall['fnr']}% (95% bootstrap interval {overall_iv[0]} to {overall_iv[1]}); "
         f"false positive rate {overall['fpr']}%. {ROUNDS} bootstrap rounds, seed 207.", "",
         "| by | value | eligible | FNR % | interval | verdict |", "|---|---|---|---|---|---|"]
lines += [f"| {r['by']} | {r['value']} | {r['eligible']} | {r['fnr']} | {r['low']} to {r['high']} | {verdicts[r['value']]} |" for r in table]
lines += [""] + [f"- **{k}**: {v['category']}. {v['evidence']}. Next: {v['next']}." for k, v in bias.items()]
U.save("fairness_note.md", "\n".join(lines))

# %% [markdown]
# **Look at.** The note names a rule, a number of rounds and a seed. Someone else can run it and
# get the same intervals. The library Fairlearn computes the same rates by group in one call
# (`MetricFrame`); the labs use pandas so that every step is visible.
#
# ## ✱ Stretch · What would equal rates cost?
#
# Lower the threshold for self-employed applicants only until their false negative rate meets the
# overall rate. What happens to their false positive rate, and how many more applications do
# officers read? Is a different threshold per group something an engineer may decide alone?

# %% [markdown]
# ## Check yourself
#
# 1. Why does the lab report the false negative rate first, and not accuracy?
# 2. Northern Borders has a rate almost twice the overall one. Why is the gap not "established"?
# 3. A colleague proposes to remove the applicant group from Mizan's inputs "so that it cannot discriminate". Would that close the gap?
#
# <details><summary>Answers</summary>
#
# 1. Accuracy mixes both errors and is dominated by the larger class. The harm here is an eligible family that is not reached, and that is the false negative.
# 2. With 61 eligible applications the interval is wide and overlaps the overall one. The data cannot tell a real gap from chance yet; the finding is "collect more, and review by hand meanwhile".
# 3. No. The gap comes from measured income, which already carries the difference. Removing the group column would also remove the ability to measure the gap.
# </details>
#
# **Carry forward.** The table and the two findings are the evidence for risk K4 and for the
# evaluation section of the system card in Lab 3.3.
