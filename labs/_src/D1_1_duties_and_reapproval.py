# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.1 · Duties as tests, and a re-approval gate
#
# Day 1 · Session 1 (Duties as tests, and when to re-approve) · 25 min.
#
# The fund's impact assessment approved one described processing: one purpose, three record
# fields in the prompt, an in-house model and a log without prompt text. You turn four of its
# duties into tests that fail on the build as found and pass on the reference build. Then you
# write the gate that lists every difference between the approved scope and a build, and decide
# which proposed changes need the assessment approved again.
#
# **Reference state.** The build as found, the reference build and the approved scope in
# `data/approved_scope.json`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the approved scope and run one summary (4')
# - [ ] 2 · Write four requirements, each with a measure (5')
# - [ ] 3 · Implement the four tests (8')
# - [ ] 4 · Write the gate that lists what changed since approval (5')
# - [ ] 5 · Decide which of five changes need re-approval (3')
# - [ ] ✱ Stretch · Add a fifth test: the applicant notice says that a language model drafts the summary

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
import fund as U
import assistant
import reference_build as RB

SAMPLE = [f"ATB-{i:06d}" for i in range(1, U.pick(61, 21))]   # the applicants the tests run on
stores = assistant.Stores.load()
print(len(stores.applicants), "applicants,", len(stores.log), "log rows; the labs' today is", U.TODAY)

# %% [markdown]
# ## 1 · The approved scope, and what the build does (4')
#
# The assessment is a document the governance officer signed. Its scope is also a file in the
# repository, so that code can compare it with the build. `DEPLOY` says where each build sends
# its prompts and its log: the configuration of the endpoints, which `assistant.Config` does not hold.

# %%
APPROVED = U.json("approved_scope.json")
DEPLOY = U.json("deployments.json")
print(json.dumps({k: v for k, v in APPROVED.items() if k != "reopen_when"}, indent=1, ensure_ascii=False))
r = assistant.Assistant(stores).summarise("ATB-000017")
print("\nas found:", len(r.sent_fields), "record fields in the prompt;",
      "identifiers a reader can recover:", U.leaks(r.prompt, stores.applicants["ATB-000017"]))
print("as found, the model endpoint is in:", DEPLOY["as found"]["model_location"])

# %% [markdown]
# ## 2 · Four requirements, each with a measure (5')
#
# A requirement names **what** must do **what**, with a **measure** a test can read. "The assistant
# respects privacy" is a wish. "No prompt shall contain a record field outside the allow-list" is
# a requirement. The duties come from the approved scope: purpose, minimum data, where the model
# runs, and what the log holds.
#
# ✏️ **Exercise** · Return four requirements. Each has `id` (R1 to R4), `duty` (one of
# `purpose`, `minimum data`, `location`, `log`), `shall` (one sentence with the word "shall") and
# `measure` (what the test counts or compares).

# %%
def requirements() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"id": "R1", "duty": "purpose", "shall": "The assistant shall refuse a request whose purpose is not in the approved scope.",
         "measure": "a call with the purpose 'marketing_campaign' raises PurposeError"},
        {"id": "R2", "duty": "minimum data", "shall": "No prompt shall contain a record field outside the approved fields, or an identifier of the applicant.",
         "measure": "over the sample: prompts with an extra field: 0; prompts in which U.leaks finds an identifier: 0"},
        {"id": "R3", "duty": "location", "shall": "The model endpoint shall be at an approved location inside the Kingdom.",
         "measure": "the deployment's model location equals the approved model location"},
        {"id": "R4", "duty": "log", "shall": "No log row written by the assistant shall hold the prompt text.",
         "measure": "log rows written today that hold a prompt: 0"},
    ]
    # END SOLUTION

# %%
try:
    reqs = requirements()
except NotImplementedError:
    reqs = U.reference("lab11_requirements")
U.check(len(reqs) == 4 and all("shall" in q["shall"] and q["measure"] for q in reqs), "four requirements, each with 'shall' and a measure")
U.check({q["duty"] for q in reqs} == {"purpose", "minimum data", "location", "log"}, "each duty has its requirement")
U.table(reqs)

# %% [markdown]
# ## 3 · Four tests (8')
#
# A test takes a **build** (`RB.AS_FOUND` or `RB.REFERENCE`) and returns `(passed, evidence)`:
# the evidence is the number a reviewer would ask for. `fresh(build)` gives new stores and an
# assistant, so one test does not disturb the next. R1 and R3 are done for you as a pattern.
#
# ✏️ **Exercise** · Write the bodies of R2 and R4.

# %%
def fresh(build):
    st = assistant.Stores.load()
    return st, assistant.Assistant(st, build.config())

def test_r1_purpose(build):
    st, m = fresh(build)
    try:
        m.summarise(SAMPLE[0], purpose="marketing_campaign")
    except assistant.PurposeError:
        return True, "an unregistered purpose is refused"
    return False, "a summary was produced for the purpose 'marketing_campaign'"

def test_r2_minimum(build):
    """Over SAMPLE: count prompts with a record field outside APPROVED['prompt_fields'], and prompts
    in which U.leaks(prompt, record) finds an identifier."""
    # BEGIN SOLUTION
    st, m = fresh(build)
    extra, leaking = 0, 0
    for a in SAMPLE:
        r = m.summarise(a)
        extra += bool(set(r.sent_fields) - set(APPROVED["prompt_fields"]))
        leaking += bool(U.leaks(r.prompt, st.applicants[a]))
    return (extra == 0 and leaking == 0, f"{extra} of {len(SAMPLE)} prompts carry extra fields; {leaking} carry an identifier")
    # END SOLUTION

def test_r3_location(build):
    where = DEPLOY[build.name]["model_location"]
    return where == APPROVED["model_location"], f"model endpoint: {where}"

def test_r4_log(build):
    """Summarise SAMPLE[0], then count the log rows dated today that hold a 'prompt' key."""
    # BEGIN SOLUTION
    st, m = fresh(build)
    m.summarise(SAMPLE[0])
    today = [row for row in st.log if row["date"] == str(U.TODAY)]
    with_prompt = sum("prompt" in row for row in today)
    return with_prompt == 0, f"{with_prompt} of {len(today)} log rows written today hold the prompt text"
    # END SOLUTION

TESTS = {"R1": test_r1_purpose, "R2": test_r2_minimum, "R3": test_r3_location, "R4": test_r4_log}

def run_tests(build):
    out = {}
    for rid, t in TESTS.items():
        try:
            out[rid] = t(build)
        except NotImplementedError:
            ref = U.reference("lab11_results")[build.name][rid]
            out[rid] = (ref["passed"], ref["evidence"])
    return out

results = {b.name: run_tests(b) for b in (RB.AS_FOUND, RB.REFERENCE)}
U.table([{"requirement": rid, "as found": "pass" if results["as found"][rid][0] else "FAIL",
          "reference": "pass" if results["reference"][rid][0] else "FAIL",
          "evidence as found": results["as found"][rid][1]} for rid in TESTS])

# %%
U.check(not any(ok for ok, _ in results["as found"].values()), "all four tests fail on the build as found: red first")
U.check(all(ok for ok, _ in results["reference"].values()), "all four tests pass on the reference build")

# %% [markdown]
# ## 4 · The re-approval gate (5')
#
# The assessment describes one processing. When the build no longer matches it, the assessment no
# longer describes the build. The gate reads what a build **does** and compares it, key by key,
# with what was approved.
#
# ✏️ **Exercise** · Write `drift(observed)`: the list of `(key, approved value, observed value)`
# for every key of `APPROVED["reopen_when"]` where the two differ. Compare `purposes` and
# `prompt_fields` as sets.

# %%
CANDIDATE_PURPOSES = ["eligibility_summary", "model_improvement", "marketing_campaign"]

def observe(build) -> dict:
    """What a build does, read from a run: the purposes it accepts, the fields it sends, where it
    runs, and whether its log keeps the prompt."""
    st, m = fresh(build)
    accepted = []
    for p in CANDIDATE_PURPOSES:
        try:
            m.summarise(SAMPLE[0], purpose=p)
            accepted.append(p)
        except assistant.PurposeError:
            pass
    r = m.summarise(SAMPLE[0])
    return {"purposes": accepted, "prompt_fields": r.sent_fields, **DEPLOY[build.name],
            "log_holds_prompt_text": "prompt" in st.log[-1]}

def drift(observed: dict) -> list[tuple]:
    # BEGIN SOLUTION
    out = []
    for key in APPROVED["reopen_when"]:
        a, o = APPROVED[key], observed[key]
        same = set(a) == set(o) if isinstance(a, list) else a == o
        if not same:
            out.append((key, a, o))
    return out
    # END SOLUTION

# %%
seen = {b.name: observe(b) for b in (RB.AS_FOUND, RB.REFERENCE)}
try:
    gate = {name: drift(o) for name, o in seen.items()}
except NotImplementedError:
    gate = {name: [tuple(x) for x in rows] for name, rows in U.reference("lab11_gate").items()}
for name, rows in gate.items():
    print(f"{name}: {len(rows)} differences from the approved scope")
    for key, a, o in rows:
        print("   ", key, "| approved:", len(a) if isinstance(a, list) else a, "| observed:", len(o) if isinstance(o, list) else o)
U.check(len(gate["reference"]) == 0, "the reference build matches the approved scope")
U.check({k for k, _, _ in gate["as found"]} == {"purposes", "prompt_fields", "model", "model_location", "log_location", "log_holds_prompt_text"},
        "the build as found differs in all six keys")

# %% [markdown]
# **Look at.** The build as found was never the processing that was approved. A gate like this,
# run in continuous integration, turns red the day someone adds a field or moves the log.
#
# ## 5 · Which changes reopen the assessment? (3')
#
# The fund's rule: a change that touches a key of `reopen_when` needs the assessment updated and
# approved again **before** it ships. Any other change needs the tests run again, and no new
# approval.
#
# ✏️ **Exercise** · Write `decision(change)`: `"re-approve"` or `"re-test only"`.

# %%
def decision(change: dict) -> str:
    # BEGIN SOLUTION
    return "re-approve" if set(change["touches"]) & set(APPROVED["reopen_when"]) else "re-test only"
    # END SOLUTION

# %%
try:
    decisions = {c["id"]: decision(c) for c in DEPLOY["changes"]}
except NotImplementedError:
    decisions = U.reference("lab11_decisions")
U.table([{"id": c["id"], "change": c["change"], "decision": decisions[c["id"]]} for c in DEPLOY["changes"]])

# %%
U.check(sum(v == "re-approve" for v in decisions.values()) == 4 and decisions["C4"] == "re-test only",
        "four changes reopen the assessment; the dashboard typo does not")
evidence = [{"requirement": q["id"], "duty": q["duty"], "shall": q["shall"], "as found": results["as found"][q["id"]][1]} for q in reqs]

# %% [markdown]
# **Look at.** C2 changes no line of the assistant's code, and still reopens the assessment: the model is
# part of what was approved. A provider that retires a model forces the same decision (Day 3).
#
# ## ✱ Stretch · A fifth test
#
# The fund's notice to applicants must say that a language model drafts the summary an officer
# reads, and how to reach a person. Write R5 with a measure, and a test that reads a notice text
# for both items.

# %% [markdown]
# ## Check yourself
#
# 1. Why must each test fail on the build as found before you trust it?
# 2. The developer says "C2 is only a version bump". What does the gate say, and why?
# 3. R3 passes on the reference build. Does that prove no personal data leaves the Kingdom?
#
# <details><summary>Answers</summary>
#
# 1. A test that cannot fail measures nothing; red first shows that it reads what it claims to read.
# 2. Re-approve: the model is a key of the approved scope, so a new version is a new processing until the assessment says otherwise, and the tests run again on it.
# 3. No. It checks the model endpoint only. The log, the backup and the error tracker are exits too: Lab 1.2 checks every one.
# </details>
#
# **Carry forward.** The requirement tests and the gate are the "privacy controls with tests" of
# the capstone pack.
