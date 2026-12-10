# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.1 · Five obligations, five tests
#
# Day 1 · Session 1 (From law to engineering requirements) · 25 min.
#
# The fund's governance officer and data protection lead has five obligations of the Personal Data
# Protection Law (PDPL) on his list for Mujaz: lawful basis, purpose, minimisation, retention and
# access requests. You turn each into a requirement with a measure and a test, run the five tests
# on the build as found (they should fail) and on the reference build (they should pass), and
# record the failing evidence.
#
# **Reference state.** `mujaz.py` (the build as found), `reference_build.py` (every control on),
# the records in `data/`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the pipeline and the five obligations (4')
# - [ ] 2 · Write five requirements, each with a measure (6')
# - [ ] 3 · Implement the five tests (9')
# - [ ] 4 · Run them on the as-built and the reference build (3')
# - [ ] 5 · Record the failing evidence per requirement (3')
# - [ ] ✱ Stretch · Add a sixth requirement and test: an applicant is told that a language model drafted the summary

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

from datetime import timedelta
import atabah as U
import mujaz
import reference_build as RB

SAMPLE = [f"ATB-{i:06d}" for i in range(1, U.pick(61, 21))]   # the applicants the tests run on
stores = mujaz.Stores.load()
print(len(stores.applicants), "applicants,", len(stores.log), "log rows; the labs' today is", U.TODAY)

# %% [markdown]
# ## 1 · The pipeline and the five obligations (4')
#
# Run one summary through the build as found and read what it sends and keeps. `r.prompt` is what
# the model receives; `r.sent_fields` are the fields of the applicant's record inside it.

# %%
r = mujaz.Mujaz(stores).summarise("ATB-000017")
print(r.output["summary"], "\n")
print(len(r.sent_fields), "record fields in the prompt:", ", ".join(r.sent_fields), "\n")
print("identifiers a reader can recover from the prompt:", U.leaks(r.prompt, stores.applicants["ATB-000017"]))
U.table(mujaz.PROCESSING)

# %% [markdown]
# The five obligations, in the law's order (read them in the PDPL and its Implementing Regulation,
# not here):
#
# | | Obligation | Where |
# |---|---|---|
# | O1 | **Lawful basis.** Processing needs consent or one of the law's other bases. A public entity cannot rely on legitimate interest, and nobody can for sensitive data. | PDPL Articles 5 and 6; Implementing Regulation Article 16 |
# | O2 | **Purpose.** Data collected for one purpose is not used for another without a new basis. | PDPL Articles 5 and 11 |
# | O3 | **Minimisation.** Only the minimum personal data the purpose needs. | PDPL Article 11; Minimum Personal Data Guideline |
# | O4 | **Retention.** Destroy personal data when the purpose no longer needs it. | PDPL Article 18 |
# | O5 | **Access.** A person can obtain the data held about them, within 30 days. | PDPL Article 4; Implementing Regulation Article 3 |

# %% [markdown]
# ## 2 · Five requirements, each with a measure (6')
#
# A requirement names **who or what** must do **what**, and a **measure** that a test can read.
# "Mujaz shall respect privacy" is a wish. "No prompt shall contain a record field outside the
# allow-list" is a requirement.
#
# ✏️ **Exercise** · Return five requirements. Each has `id` (R1 to R5), `obligation` (O1 to O5),
# `shall` (one sentence that contains the word "shall") and `measure` (what the test counts or
# compares). The fund's decisions you may use: the allow-list of record fields is
# `RB.MIN_FIELDS`; the log is kept 90 days and holds no prompt text; an export covers every store.

# %%
def requirements() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"id": "R1", "obligation": "O1", "shall": "Every purpose in Mujaz's processing register shall carry a legal basis, and none shall be legitimate interest.",
         "measure": "number of register entries with an empty basis or with legitimate interest: 0"},
        {"id": "R2", "obligation": "O2", "shall": "Mujaz shall refuse a request whose purpose is not in the register.",
         "measure": "a call with the purpose 'marketing_campaign' raises PurposeError"},
        {"id": "R3", "obligation": "O3", "shall": "No prompt shall contain a record field outside the allow-list, or an identifier of the applicant in the document text.",
         "measure": "over the sample: prompts with a field outside RB.MIN_FIELDS: 0; prompts in which U.leaks finds an identifier: 0"},
        {"id": "R4", "obligation": "O4", "shall": "After the nightly purge, the log shall hold no entry older than 90 days and no prompt text.",
         "measure": "log rows older than 90 days: 0; log rows with a prompt: 0"},
        {"id": "R5", "obligation": "O5", "shall": "An access export shall return every row about the applicant from every store, and no row about anyone else.",
         "measure": "stores with rows about the applicant that the export misses: 0; rows about others: 0"},
    ]
    # END SOLUTION

# %%
try:
    reqs = requirements()
except NotImplementedError:
    reqs = U.reference("lab11_requirements")
U.check(len(reqs) == 5 and all("shall" in q["shall"] and q["measure"] for q in reqs), "five requirements, each with 'shall' and a measure")
U.check({q["obligation"] for q in reqs} == {"O1", "O2", "O3", "O4", "O5"}, "each obligation has its requirement")
U.table(reqs)

# %% [markdown]
# ## 3 · Five tests (9')
#
# A test takes a **build** (`RB.AS_FOUND` or `RB.REFERENCE`) and returns `(passed, evidence)`:
# the evidence is the number or the names that a reviewer would ask for. `fresh(build)` gives you
# new stores and an assistant, so that one test does not disturb the next.
#
# ✏️ **Exercise** · Write the bodies. R1 and R2 are done for you as a pattern.

# %%
def fresh(build):
    st = mujaz.Stores.load()
    return st, mujaz.Mujaz(st, build.config())

def test_r1_basis(build):
    register = build.config().processing
    bad = [p["purpose"] for p in register if not p["basis"] or "legitimate interest" in p["basis"]]
    return (not bad, f"{len(bad)} of {len(register)} purposes without a usable basis: {bad}")

def test_r2_purpose(build):
    st, m = fresh(build)
    try:
        m.summarise(SAMPLE[0], purpose="marketing_campaign")
    except mujaz.PurposeError:
        return True, "an unregistered purpose is refused"
    return False, "a summary was produced for the purpose 'marketing_campaign'"

def test_r3_minimum(build):
    """Over SAMPLE: count prompts with a record field outside RB.MIN_FIELDS, and prompts in which
    U.leaks(prompt, record) finds an identifier."""
    # BEGIN SOLUTION
    st, m = fresh(build)
    extra, leaking = 0, 0
    for a in SAMPLE:
        r = m.summarise(a)
        extra += bool(set(r.sent_fields) - set(RB.MIN_FIELDS))
        leaking += bool(U.leaks(r.prompt, st.applicants[a]))
    return (extra == 0 and leaking == 0, f"{extra} of {len(SAMPLE)} prompts carry extra fields; {leaking} carry an identifier")
    # END SOLUTION

def test_r4_retention(build):
    """Run build.purge(stores, U.TODAY), then count log rows older than 90 days and rows that hold a prompt."""
    # BEGIN SOLUTION
    st, m = fresh(build)
    m.summarise(SAMPLE[0])                 # today's entry, written by this build
    build.purge(st, U.TODAY)
    cut = str(U.TODAY - timedelta(days=90))
    old = sum(1 for row in st.log if row["date"] < cut)
    with_prompt = sum(1 for row in st.log if "prompt" in row)
    return (old == 0 and with_prompt == 0, f"{old} log rows older than 90 days; {with_prompt} rows hold a prompt")
    # END SOLUTION

def test_r5_access(build):
    """Compare build.export_subject(stores, a) with stores.rows_about(a) for one applicant who has log rows."""
    # BEGIN SOLUTION
    st, m = fresh(build)
    a = st.log[-1]["applicant_id"]
    want = {k: v for k, v in st.rows_about(a).items() if v}
    got = build.export_subject(st, a)
    missing = [k for k, v in want.items() if len(got.get(k, [])) != len(v)]
    others = sum(1 for rows in got.values() for row in rows if row.get("applicant_id", a) != a)
    return (not missing and others == 0, f"stores missing from the export: {missing}; rows about others: {others}")
    # END SOLUTION

TESTS = {"R1": test_r1_basis, "R2": test_r2_purpose, "R3": test_r3_minimum, "R4": test_r4_retention, "R5": test_r5_access}

# %% [markdown]
# ## 4 · Run them on both builds (3')
#
# A test that passes on the build as found tests nothing. A test that fails on the reference
# build asks for something no build can do. You want red on the left and green on the right.

# %%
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
          "reference": "pass" if results["reference"][rid][0] else "FAIL"} for rid in TESTS])

# %%
U.check(not any(ok for ok, _ in results["as found"].values()), "all five tests fail on the build as found")
U.check(all(ok for ok, _ in results["reference"].values()), "all five tests pass on the reference build")

# %% [markdown]
# ## 5 · The failing evidence (3')
#
# ✏️ **Exercise** · Build the table the data protection lead takes to the release review: one row per requirement
# with its obligation, the "shall" sentence and the evidence from the build as found.

# %%
def evidence_table(reqs, results) -> list[dict]:
    # BEGIN SOLUTION
    return [{"requirement": q["id"], "obligation": q["obligation"], "shall": q["shall"],
             "as found": results["as found"][q["id"]][1]} for q in reqs]
    # END SOLUTION

# %%
try:
    evidence = evidence_table(reqs, results)
except NotImplementedError:
    evidence = U.reference("lab11_evidence")
U.check(len(evidence) == 5 and all(row["as found"] for row in evidence), "five rows, each with evidence")
for row in evidence:
    print(row["requirement"], "·", row["as found"])

# %% [markdown]
# **Look at.** R3 fails twice over: the record fields, and the letter itself, which repeats the
# national ID, the mobile and the IBAN. Removing fields from the record does not clean the document.
# Lab 1.3 does.
#
# ## ✱ Stretch · A sixth requirement
#
# The fund's notice to applicants must say that a language model drafts the summary an officer
# reads. Write R6 with a measure, and a test that reads a notice text for three items: that a
# model is used, for what, and how to reach a person.

# %% [markdown]
# ## Check yourself
#
# 1. Why must each test fail on the build as found before you trust it?
# 2. R1 rejects "legitimate interest" for this fund even for data that is not sensitive. Why?
# 3. R5 passes only when the export covers the log. What does that say about what the log may hold?
#
# <details><summary>Answers</summary>
#
# 1. A test that cannot fail measures nothing; red first shows that it reads the thing it claims to read.
# 2. The Implementing Regulation opens legitimate interest to controllers other than public entities, and Atabah is a public fund.
# 3. Whatever the log holds about a person is that person's data to obtain: a log of full prompts makes every export, deletion and breach larger.
# </details>
#
# **Carry forward.** The requirements table and the test functions are the "privacy controls with
# tests" of the capstone pack.
