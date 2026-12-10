# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.2 · Two candidates, one note
#
# Day 3 · Session 2 (Third-party models and licences) · 25 min.
#
# The fund must choose how Mujaz gets its model. Candidate A is a hosted service, the Wamdh
# Inference API. Candidate B is an open-weight model, Nibras-9B-Instruct, served on the fund's
# own servers. Both are fictional and written for this course. You read their terms, fill a
# nine-point checklist with the clause behind each answer, apply the fund's rules, and write a
# build or buy note for the data protection lead and the director of beneficiary services.
#
# **Reference state.** `data/terms/wamdh_api.md`, `data/terms/nibras_9b.md`,
# `data/terms_checklist.json`, `data/fund_rules.json`, `data/people.json`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the two terms sheets (5')
# - [ ] 2 · Fill the nine-point checklist per candidate (8')
# - [ ] 3 · Apply the fund's rules to each candidate (5')
# - [ ] 4 · Write the build or buy note (5')
# - [ ] 5 · Add the third-party risk to the register (2')
# - [ ] ✱ Stretch · Fill the same checklist for a real open-weight model from its model card and licence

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
from datetime import timedelta
import pandas as pd
from IPython.display import Markdown, display
import atabah as U

pd.set_option("display.max_colwidth", 120)
SHEETS = {"A": (U.DATA / "terms" / "wamdh_api.md").read_text(encoding="utf-8"),
          "B": (U.DATA / "terms" / "nibras_9b.md").read_text(encoding="utf-8")}
CLAUSES = {c: set(re.findall(r"\*\*([AB][0-9]+) ·", s)) for c, s in SHEETS.items()}
checklist = U.json("terms_checklist.json")
rules = U.json("fund_rules.json")
OWNERS = [p["name"] for p in U.json("people.json")]

# %% [markdown]
# ## 1 · The two terms sheets (5')
#
# Read both before you fill anything. Each clause has an identifier. Notice also what a sheet
# does **not** say.

# %%
display(Markdown(SHEETS["A"]))

# %%
display(Markdown(SHEETS["B"]))

# %% [markdown]
# ## 2 · Nine points per candidate (8')

# %%
U.table(checklist)

# %% [markdown]
# ✏️ **Exercise** · Return `{"A": {point number: (answer, clause)}, "B": {...}}`. `answer` is
# `"met"`, `"not met"` or `"not stated"`; `clause` is the identifier of the clause you rely on,
# or `""` when the sheet is silent. For candidate B, a point about a provider's handling of data
# is **met** when no provider receives any data: cite the clause that says so.

# %%
ANSWERS = ["met", "not met", "not stated"]

def fill() -> dict[str, dict]:
    # BEGIN SOLUTION
    return {
        "A": {1: ("met", "A1"), 2: ("met", "A2"), 3: ("not met", "A3"), 4: ("not met", "A4"), 5: ("not met", "A5"),
              6: ("not met", "A6"), 7: ("not stated", ""), 8: ("not met", "A8"), 9: ("met", "A9")},
        "B": {1: ("met", "B1"), 2: ("met", "B2"), 3: ("met", "B3"), 4: ("met", "B3"), 5: ("met", "B3"),
              6: ("met", "B3"), 7: ("met", "B3"), 8: ("met", "B5"), 9: ("not met", "B7")},
    }
    # END SOLUTION

# %%
try:
    filled = {c: {int(k): tuple(v) for k, v in d.items()} for c, d in fill().items()}
except NotImplementedError:
    filled = {c: {int(k): tuple(v) for k, v in d.items()} for c, d in U.reference("lab32_filled").items()}
ref = {c: {int(k): tuple(v) for k, v in d.items()} for c, d in U.json("reference/lab32_filled.json").items()} \
    if (U.REF / "lab32_filled.json").exists() else filled
U.check(all(set(filled[c]) == set(range(1, 10)) and all(a in ANSWERS for a, _ in filled[c].values()) for c in "AB"),
        "nine answers per candidate")
U.check(all(cl in CLAUSES[c] or (cl == "" and a == "not stated") for c in "AB" for a, cl in filled[c].values()),
        "every answer cites a clause of the right sheet; only 'not stated' cites none")
same = sum(filled[c][n][0] == ref[c][n][0] for c in "AB" for n in range(1, 10))
U.check(same >= 16, f"{same} of 18 answers agree with the reference (at least 16 needed)")
U.check(filled["A"][7][0] == "not stated", "sheet A has no clause on breach notification: silence is an answer")
pd.DataFrame([{"point": p["point"], "A": " · ".join(filled["A"][p["n"]]), "B": " · ".join(filled["B"][p["n"]])} for p in checklist])

# %% [markdown]
# **Look at.** A3 offers an exclusion from model improvement, on a plan the fund was not quoted.
# A term that exists on another plan is not a term of your contract.
#
# ## 3 · The fund's rules (5')

# %%
print(rules["why"])

# %% [markdown]
# ✏️ **Exercise** · Write `apply_rules(answers)` for one candidate: return
# `{"blockers": [...], "needs_owner": [...]}`, the point numbers in `rules["blocking"]` whose
# answer is not `"met"` (a silent sheet blocks as well), and the points in
# `rules["needs_internal_owner"]` that are not met.

# %%
def apply_rules(answers: dict) -> dict:
    # BEGIN SOLUTION
    return {"blockers": [n for n in rules["blocking"] if answers[n][0] != "met"],
            "needs_owner": [n for n in rules["needs_internal_owner"] if answers[n][0] != "met"]}
    # END SOLUTION

# %%
try:
    verdicts = {c: apply_rules(filled[c]) for c in "AB"}
except NotImplementedError:
    verdicts = U.reference("lab32_verdicts")
print(verdicts)
U.check(len(verdicts["A"]["blockers"]) >= 5 and verdicts["B"]["blockers"] == [], "A is blocked on several points; B on none")
U.check(verdicts["B"]["needs_owner"] == [9], "B has no supplier to call: it needs a named owner inside the fund")

# %% [markdown]
# ## 4 · The build or buy note (5')
#
# A note of this kind has four parts: the **decision**, the **reasons** with the clause behind
# each, what the decision **costs**, and the **conditions that would change it**. The last part
# is what makes it a decision and not a verdict on the provider.
#
# ✏️ **Exercise** · Return the note as a dict with the keys `decision` (`"serve B in-house"`,
# `"buy A"` or `"neither"`), `reasons` (a list of `(text, clause)`), `costs` (a list of
# strings), `owner` (who operates it, from the fund's people) and `revisit_if` (a list of
# conditions).

# %%
def note() -> dict:
    # BEGIN SOLUTION
    return {
        "decision": "serve B in-house",
        "reasons": [("Prompts carry Restricted data and A guarantees no processing location", "A4"),
                    ("A may use prompts to improve its models on the plan quoted", "A3"),
                    ("A keeps prompts 30 days, and backups 60 more; the fund's rule is no prompt text kept", "A5"),
                    ("A may change the model behind an identifier at any time, so a tested build can change untested", "A8"),
                    ("B sends nothing to anyone and a release never changes", "B3"),
                    ("B's acceptable use permits assisting an officer who decides", "B2")],
        "costs": ["14 working days to set up and 2 days a month to operate (B8)",
                  "no warranty and no support (B7): the fund carries every failure itself",
                  "no evaluation on administrative letters or Gulf dialects in the model card (B6): the fund must run its own"],
        "owner": "Information security officer",
        "revisit_if": ["A commits in the contract to processing inside the Kingdom, no training, no retention of prompt text and pinned versions",
                       "Mujaz's prompts are shown to carry no personal data and are reclassified by the data protection lead",
                       "operating B costs more than 4 days a month for two consecutive quarters"],
    }
    # END SOLUTION

# %%
try:
    nt = note()
except NotImplementedError:
    nt = U.reference("lab32_note")
    nt["reasons"] = [tuple(r) for r in nt["reasons"]]
all_clauses = CLAUSES["A"] | CLAUSES["B"]
U.check(nt["decision"] in ("serve B in-house", "buy A", "neither"), "a decision in three words")
U.check(len(nt["reasons"]) >= 3 and all(cl in all_clauses for _, cl in nt["reasons"]), "at least three reasons, each with its clause")
U.check(len(nt["costs"]) >= 2 and nt["owner"] in OWNERS, "what it costs, and who operates it")
U.check(len(nt["revisit_if"]) >= 2, "at least two conditions that would change the decision")
if nt["decision"] == "buy A":
    U.check(not verdicts["A"]["blockers"], "buying A with open blockers contradicts the fund's rules")
lines = ["# Build or buy: the model behind Mujaz", "", f"**Decision.** {nt['decision'].capitalize()}. Operated by {nt['owner']}.", "", "**Reasons.**"]
lines += [f"- {t} ({cl})." for t, cl in nt["reasons"]] + ["", "**Costs.**"] + [f"- {c}." for c in nt["costs"]]
lines += ["", "**Revisit if.**"] + [f"- {c}." for c in nt["revisit_if"]]
U.save("build_or_buy.md", "\n".join(lines))
display(Markdown("\n".join(lines)))

# %% [markdown]
# ## 5 · The register line (2')
#
# Risk K5 of Lab 2.4 said "the provider may train on prompts or process them outside the
# Kingdom". ✏️ **Exercise** · Return the updated row: `evidence` with a number from your
# checklist, `treatment`, `owner`, the residual `likelihood` and `impact` (1 to 4) and `review`.

# %%
def register_line() -> dict:
    # BEGIN SOLUTION
    return {"id": "K5", "evidence": f"candidate A fails {len(verdicts['A']['blockers'])} of {len(rules['blocking'])} blocking points (A3, A4, A5, A6, A8; no clause on breaches)",
            "treatment": "avoid", "owner": "Data protection lead", "likelihood": 1, "impact": 3,
            "review": str(U.TODAY + timedelta(days=180))}
    # END SOLUTION

# %%
try:
    k5 = register_line()
except NotImplementedError:
    k5 = U.reference("lab32_k5")
U.check(k5["treatment"] in ("avoid", "mitigate", "transfer", "accept") and k5["owner"] in OWNERS and any(ch.isdigit() for ch in k5["evidence"]),
        "a treatment of the framework, a named owner, evidence with a number")
U.check(k5["likelihood"] * k5["impact"] <= 6, "after the decision the residual level is at most medium")
print(k5)

# %% [markdown]
# ## ✱ Stretch · A real model
#
# Choose a real open-weight model you could serve yourself, for example one whose card you read
# before today. Fill the nine points from its licence file and its model card. Which points does
# the card not answer?

# %% [markdown]
# ## Check yourself
#
# 1. "Open" in a model's name tells you what about your right to use it for a government service?
# 2. Why does a silent sheet block, under the fund's rules?
# 3. The note chose B. Name one thing the fund lost by not choosing A.
#
# <details><summary>Answers</summary>
#
# 1. Nothing. The licence text does: some open-weight licences restrict commercial use, fields of use or scale. Read the licence and its acceptable-use terms.
# 2. For Restricted data the fund needs a commitment in writing. What a provider does not promise, it may do or stop doing without telling you.
# 3. A service level, support within one business day and a party that carries part of the liability (A9). With B the fund answers its own pager.
# </details>
#
# **Carry forward.** The note and the K5 line go into the pack. The system card of Lab 3.3 names
# the model and where it runs.
