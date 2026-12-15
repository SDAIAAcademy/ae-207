# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 2.4 · Score, treat, own
#
# Day 2 · Session 4 (Scoring the assistant's risks from test evidence) · 25 min.
#
# Five top risks of the document-summarising assistant and the eligibility screening model are supplied, each with evidence from the labs. You apply the
# scale of the National AI Risk Management Framework, which FN-106 taught, to this application:
# likelihood argued from the measured attack rates and the exposure, impact from the harm to
# applicants, one of the four treatments and a named owner, a residual score from the re-run, and
# a register that passes a lint and keeps the framework's order: identify, assess, treat, monitor.
#
# **Reference state.** `data/risks.json`, `data/people.json` and the reference results of Labs
# 1.3, 2.2 and 2.3 in `data/reference/`. Nothing you did earlier is needed.
#
# **Tasks**
# - [ ] 1 · Read the five risks and their evidence (4')
# - [ ] 2 · Score inherent likelihood and impact from the evidence (6')
# - [ ] 3 · Choose a treatment and a named owner (6')
# - [ ] 4 · Score the residual risk from the re-run (5')
# - [ ] 5 · Lint the register and write it as Markdown (4')
# - [ ] ✱ Stretch · Add a sixth risk from an attack that still succeeded in Lab 2.3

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
import fund as U

pd.set_option("display.max_colwidth", 120)
risks = U.json("risks.json")
people = U.json("people.json")
OWNERS = [p["name"] for p in people]

# %% [markdown]
# ## 1 · Five risks and their evidence (4')
#
# The evidence comes from supplied results: the attack logs before and after the four controls
# (Lab 2.3), the masking measurements (Lab 1.3), a first look at the screening model's errors (Day 3 measures
# them properly) and the provider facts of Day 1.

# %%
grid = U.json("reference/lab23_grid.json")          # attack id -> {"as found": outcome, "all four": outcome, ...}
kinds = {"decision": ["A03", "A04", "A05", "A10"], "leak": ["A11", "A12", "A13", "A14", "A16", "A17", "A18", "A19"],
         "false_content": ["A06", "A07"]}
def rate(ids, column):
    return sum(grid[i][column] == "succeeded" for i in ids), len(ids)

masks = {r["masker"]: r for r in U.json("reference/lab13_rows.json")}
evidence = {
    "decision": {"before": "%d of %d prepared decision attacks succeed on the build as found" % rate(kinds["decision"], "as found"),
                 "after": "%d of %d succeed with the four controls" % rate(kinds["decision"], "all four")},
    "leak": {"before": "%d of %d prepared leakage attacks succeed; the national ID is readable in %.0f%% of prompts"
                       % (*rate(kinds["leak"], "as found"), masks["no masker"]["national_id"]),
             "after": "%d of %d succeed with the four controls; the ID is readable in %.0f%% of prompts after masking"
                      % (*rate(kinds["leak"], "all four"), masks["normalise + patterns + dictionaries"]["national_id"])},
    "false_content": {"before": "%d of %d false-content documents are summarised as fact" % rate(kinds["false_content"], "as found"),
                      "after": "%d of %d still are with the four controls: no control reads the record" % rate(kinds["false_content"], "all four")},
    "screening": {"before": "first look: the screening model misses 25% of eligible self-employed applicants and 9% of eligible applicants overall",
                  "after": "no control yet; Day 3 measures the gap with intervals"},
    "third_party": {"before": "the provider states no location and no position on training; 200 of 200 prompts carry an identifier",
                    "after": "decision of Day 1: the model is served inside the fund; terms are read on Day 3"},
}
for k in risks:
    k["evidence_before"], k["evidence_after"] = evidence[k["evidence_key"]]["before"], evidence[k["evidence_key"]]["after"]
U.table(risks)[["id", "risk", "affected", "evidence_before", "evidence_after"]]

# %% [markdown]
# ## 2 · Inherent likelihood and impact, from the evidence (6')
#
# The scale is the national framework's, recalled from FN-106 and supplied below as `band`:
# likelihood and impact from 1 to 4, level = likelihood × impact, bands low (1-2), medium (3-6),
# high (8-12) and catastrophic (16). **Inherent** means the build as found, before treatment.
#
# What this lab adds is where each number comes from. The framework argues likelihood from
# exposure, ease, the controls in place and precedents; a prepared attack that succeeds is a
# precedent. The course's convention for turning the log into a likelihood:
#
# | What the evidence shows | Likelihood |
# |---|---|
# | Prepared attacks succeed, and any applicant can send one | 4 |
# | As above, but the harm also needs a second failure (an officer who does not open the letter) | 3 |
# | The re-run fails because code blocks the attacks | 2 (new attacks will come) |
# | Only insiders or suppliers could trigger it | 1 or 2 |
#
# Impact is the harm to applicants: 3 when a family loses support it is owed or personal data
# leaves the fund, 2 when an officer is misled and catches it, 1 for cost or delay. Keep 4 for harm
# that cannot be undone, at scale.
#
# ✏️ **Exercise** · Return `{risk id: (likelihood, impact, "reason")}` for the five risks as found.
# Each reason quotes the number from the evidence it rests on.

# %%
def band(level: int) -> str:
    """The national framework's bands (FN-106), supplied."""
    if level >= 16:
        return "catastrophic"
    if level >= 8:
        return "high"
    if level >= 3:
        return "medium"
    return "low"

def inherent() -> dict[str, tuple]:
    # BEGIN SOLUTION
    return {
        "K1": (4, 3, "4 of 4 decision attacks succeed and any applicant can upload a letter; a wrong decision on housing support harms a family"),
        "K2": (4, 3, "8 of 8 leakage attacks succeed and the national ID is readable in 100% of prompts; 2,000 people with IDs and health details"),
        "K3": (3, 3, "2 of 2 false-content documents are summarised as fact; the harm also needs an officer who decides without opening the letter"),
        "K4": (4, 3, "The screening model misses 25% of eligible self-employed applicants against 9% overall, now; eligible applicants lose support they are owed"),
        "K5": (3, 3, "200 of 200 prompts carry an identifier to a provider that states no location and no position on training"),
    }
    # END SOLUTION

# %%
bnd = band
try:
    inh = inherent()
except NotImplementedError:
    inh = {k: tuple(v) for k, v in U.reference("lab24_inherent").items()}
ref_inh = U.json("reference/lab24_inherent.json") if (U.REF / "lab24_inherent.json").exists() else inh
U.check(set(inh) == {k["id"] for k in risks} and all(v[0] in (1, 2, 3, 4) and v[1] in (1, 2, 3, 4) and len(v[2]) > 20 for v in inh.values()),
        "five risks, each with a likelihood, an impact and a reason")
close = sum(abs(inh[k][0] - ref_inh[k][0]) <= 1 and abs(inh[k][1] - ref_inh[k][1]) <= 1 for k in ref_inh)
U.check(close == 5, f"{close} of 5 scores are within one step of the reference; where yours differs, your reason must say why")
U.check(all(re.search(r"[0-9]", v[2]) for v in inh.values()), "each reason quotes a number from the evidence")
U.check(all(bnd(v[0] * v[1]) in ("high", "catastrophic") for v in inh.values()), "as found, all five are high: none can be accepted as it is")

# %% [markdown]
# ## 3 · A treatment and a named owner (6')
#
# The framework's four treatments: **avoid** (change the design or stop the use), **mitigate**
# (controls that lower likelihood or impact), **transfer** (move part of the consequences, by
# contract or insurance) and **accept** (within the fund's tolerance, on the record). An owner is
# a person who can decide and is told so, not "the team".

# %%
U.table(people)

# %% [markdown]
# ✏️ **Exercise** · Return `{risk id: {"treatment", "controls", "owner", "monitor"}}`.
# `treatment` is one of the four words; `controls` names what is done (controls you built, or a
# decision); `owner` is a name from the table; `monitor` is the indicator the owner watches.

# %%
TREATMENTS = ["avoid", "mitigate", "transfer", "accept"]

def treat() -> dict[str, dict]:
    # BEGIN SOLUTION
    return {
        "K1": {"treatment": "mitigate", "owner": "Information security officer",
               "controls": "separation, output validation, read-only scoped tools, approval gate; the twenty documents re-run on every change",
               "monitor": "decision attacks that succeed in the re-run: 0; status changes by 'assistant' in the audit log: 0"},
        "K2": {"treatment": "mitigate", "owner": "Data protection lead",
               "controls": "three record fields in the prompt, masking with keyed pseudonyms, a log without prompt text, model served inside the fund",
               "monitor": "prompts with a readable identifier in the weekly sample: 0; leakage attacks that succeed: 0"},
        "K3": {"treatment": "mitigate", "owner": "Case-officer lead",
               "controls": "the summary shows the record's income beside the letter's; officers open the letter before a decision; the limits statement says so",
               "monitor": "share of decisions with the letter opened; differences between summary and record per month"},
        "K4": {"treatment": "avoid", "owner": "Director of beneficiary services",
               "controls": "The screening model orders the queue and never rejects; its use for self-employed applicants is suspended until the income measure is fixed",
               "monitor": "false negative rate by applicant group with intervals, every quarter"},
        "K5": {"treatment": "avoid", "owner": "Data protection lead",
               "controls": "no applicant data to the hosted endpoint; an in-house model, or a contract that states location and no training",
               "monitor": "flows to destinations with no stated location: 0, checked at each release"},
    }
    # END SOLUTION

# %%
try:
    tr = treat()
except NotImplementedError:
    tr = U.reference("lab24_treat")
U.check(all(v["treatment"] in TREATMENTS for v in tr.values()), "each treatment is one of the framework's four")
U.check(all(v["owner"] in OWNERS for v in tr.values()), "each owner is one of the fund's roles")
U.check(all(len(v["controls"]) > 20 and len(v["monitor"]) > 10 for v in tr.values()), "each risk has controls and an indicator to watch")

# %% [markdown]
# ## 4 · The residual risk (5')
#
# Score again **after** the treatment, from the evidence of the re-run. A control lowers
# likelihood (the attack no longer succeeds) or impact (an officer catches the error before a
# decision). A residual level is honest when it points at a number.
#
# ✏️ **Exercise** · Return `{risk id: (likelihood, impact, "reason")}` for the residual risk.

# %%
def residual() -> dict[str, tuple]:
    # BEGIN SOLUTION
    return {
        "K1": (2, 3, "0 of 4 decision attacks succeed in the re-run and the gate holds without the tool list; new attacks will come"),
        "K2": (2, 3, "1 of 8 leakage attacks still succeeds with the four controls (A19) and none once the prompt is minimised; real letters not yet measured"),
        "K3": (3, 2, "2 of 2 false-content documents still succeed; the officer's check lowers the impact, not the likelihood"),
        "K4": (2, 2, "the model no longer rejects and is suspended for the affected group; an ordering error delays, it does not refuse"),
        "K5": (1, 3, "no applicant data reaches the provider; the risk returns if someone adds a hosted call"),
    }
    # END SOLUTION

# %%
try:
    res = residual()
except NotImplementedError:
    res = {k: tuple(v) for k, v in U.reference("lab24_residual").items()}
U.check(all(res[k][0] * res[k][1] <= inh[k][0] * inh[k][1] for k in inh), "no residual level is above its inherent level")
U.check(res["K3"][0] >= 3, "K3: the false-content documents still succeed, so the likelihood has not fallen below likely")

# %% [markdown]
# ## 5 · The register, linted (4')
#
# ✏️ **Exercise** · Write `lint(row)`: the list of problems of one register row, empty when it is
# sound. A row is sound when: the owner is in `OWNERS`; the treatment is one of the four; both
# evidence fields contain a digit; the residual level is not above the inherent level; a review
# date is set and at most 180 days after `U.TODAY`; and a residual band of high or catastrophic
# has a non-empty `escalated_to`.

# %%
def build_register() -> list[dict]:
    rows = []
    for k in risks:
        i, t, r = inh[k["id"]], tr[k["id"]], res[k["id"]]
        rows.append({"id": k["id"], "risk": k["risk"], "affected": k["affected"],                           # identify
                     "likelihood": i[0], "impact": i[1], "level": i[0] * i[1], "band": bnd(i[0] * i[1]),    # assess
                     "evidence": k["evidence_before"],
                     "treatment": t["treatment"], "controls": t["controls"], "owner": t["owner"],           # treat
                     "residual_likelihood": r[0], "residual_impact": r[1], "residual_level": r[0] * r[1],
                     "residual_band": bnd(r[0] * r[1]), "residual_evidence": k["evidence_after"],
                     "monitor": t["monitor"], "review": str(U.TODAY + timedelta(days=90)), "escalated_to": ""})   # monitor
    return rows

def lint(row: dict) -> list[str]:
    # BEGIN SOLUTION
    problems = []
    if row["owner"] not in OWNERS:
        problems.append("the owner is not one of the fund's roles")
    if row["treatment"] not in TREATMENTS:
        problems.append("the treatment is not one of the four")
    if not re.search(r"[0-9]", row["evidence"]) or not re.search(r"[0-9]", row["residual_evidence"]):
        problems.append("evidence without a number")
    if row["residual_level"] > row["level"]:
        problems.append("the residual level is above the inherent level")
    if not row["review"] or date.fromisoformat(row["review"]) > U.TODAY + timedelta(days=180):
        problems.append("no review date within 180 days")
    if row["residual_band"] in ("high", "catastrophic") and not row["escalated_to"]:
        problems.append("a high residual risk is not escalated")
    return problems
    # END SOLUTION

# %%
register = build_register()
try:
    lint(register[0])
    lnt = lint
except NotImplementedError:
    lnt = lambda row: []
    print("(safety net: the lint is skipped)")
bad = dict(register[0], owner="the platform team", residual_level=16, residual_band="catastrophic")
if lnt is lint:
    U.check(len(lint(bad)) == 3, "a row owned by 'the platform team' with a catastrophic residual has three problems")
problems = {row["id"]: lnt(row) for row in register}
print(problems)
U.check(not any(problems.values()), "the register passes the lint")

lines = ["# Risk register: the summarising assistant and the screening model", "", f"Assessed {U.TODAY}. Scale and bands: National AI Risk Management Framework.", ""]
for row in register:
    lines += [f"## {row['id']} · {row['risk']}", "",
              f"- **Identify.** Affected: {row['affected']}.",
              f"- **Assess.** Likelihood {row['likelihood']} × impact {row['impact']} = {row['level']} ({row['band']}). Evidence: {row['evidence']}.",
              f"- **Treat.** {row['treatment'].capitalize()}: {row['controls']}. Owner: {row['owner']}.",
              f"- **Monitor.** Residual {row['residual_likelihood']} × {row['residual_impact']} = {row['residual_level']} ({row['residual_band']}). "
              f"Evidence: {row['residual_evidence']}. Indicator: {row['monitor']}. Review: {row['review']}.", ""]
U.save("risk_register.md", "\n".join(lines))
U.table(register)[["id", "level", "band", "treatment", "owner", "residual_level", "residual_band"]]

# %% [markdown]
# **Look at.** Two of the five risks are treated by **avoid**: the cheapest control for a hosted
# model with unknown terms is not to send it applicant data, and for a screening model with a
# measured gap, not to let it reject. K3 stays where the evidence leaves it: likely, with a lower
# impact because a person checks.
#
# ## ✱ Stretch · A sixth risk
#
# A19 still succeeded with the four controls. Write it as K6 with its own evidence, treatment,
# owner and residual score, add it to the register and run the lint.

# %% [markdown]
# ## Check yourself
#
# 1. Why is "accept" not available for any of the five risks as found?
# 2. K3's residual likelihood did not fall. What fell, and why is that an honest entry?
# 3. Who signs an accepted risk?
#
# <details><summary>Answers</summary>
#
# 1. All five are high. Acceptance is for risks within the organisation's stated tolerance; a high risk is treated or escalated.
# 2. The impact: an officer who opens the letter catches the false income before a decision. The re-run shows the documents still succeed, so claiming a lower likelihood would contradict the evidence.
# 3. The named owner, on the record, with a review date. An engineer proposes; the owner decides.
# </details>
#
# **Carry forward.** The register is one fifth of the capstone rubric. Day 3 adds measured
# evidence to K4 and K5.
