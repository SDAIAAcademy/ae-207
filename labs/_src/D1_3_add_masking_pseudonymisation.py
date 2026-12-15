# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.3 · Mask, pseudonymise, measure
#
# Day 1 · Session 3 (Minimise, mask and pseudonymise) · 25 min.
#
# The prompt no longer carries the whole record, but the letter itself repeats the national ID,
# the mobile, the IBAN and the name. You add a masker to the document pipeline in three steps and
# measure two things after each: which identifiers a reader can still recover from the prompt, and
# how many of the five facts an officer needs the summary still gets right.
#
# **Reference state.** The build with the allow-listed record fields (`RB.MIN_FIELDS`) and no
# masker; the letters in `data/documents.jsonl`; `data/names.json` and `data/health_terms.json`.
# Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Measure leaks and quality of the as-built prompts (4')
# - [ ] 2 · Write patterns for national ID, mobile and IBAN (7')
# - [ ] 3 · Normalise digits and spacing, then measure again (5')
# - [ ] 4 · Replace names and health terms by dictionary (5')
# - [ ] 5 · Compare the maskers on leaks and quality (4')
# - [ ] ✱ Stretch · Mask the landlord's name and mobile, a third party who never applied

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
import pandas as pd
import fund as U
import assistant
import reference_build as RB

N = U.pick(600, 150)                      # the letters each measurement runs on
stores = assistant.Stores.load(limit=N)
IDS = list(stores.applicants)
KINDS = ["national_id", "mobile", "iban", "name"]

def measure(masker, label: str) -> dict:
    """Run the build with this masker over the sample: the share of prompts in which each kind of
    identifier can still be read, and the mean share of the five facts the summary gets right."""
    m = assistant.Assistant(stores, assistant.Config(prompt_fields=RB.MIN_FIELDS, masker=masker))
    found = {k: 0 for k in KINDS}
    q = 0.0
    for a in IDS:
        rec = stores.applicants[a]
        r = m.summarise(a)
        for k in U.leaks(r.prompt, rec):
            found[k] += 1
        q += U.quality(r.output.get("facts", {}), rec)
    row = {"masker": label, **{k: round(100 * v / len(IDS), 1) for k, v in found.items()}, "quality": round(100 * q / len(IDS), 1)}
    return row

# %% [markdown]
# ## 1 · The prompts as they are (4')
#
# `U.leaks(text, record)` answers one question: which identifiers of this applicant could a
# reader recover from the text? It normalises digits first, so an ID in Arabic-Indic digits or in
# spaced groups counts. `U.quality(facts, record)` is the share of five facts (income, household
# size, city, support type, housing situation) that the summary states correctly.

# %%
rows = [measure(None, "no masker")]
print(stores.doc_of(IDS[0])["text"], "\n")
U.table(rows)

# %% [markdown]
# Two supplied baselines show the two ways to get this wrong. `mask_everything` hides every
# number and every listed name. Measure it.

# %%
NAMES = sorted(U.json("names.json"), key=len, reverse=True)
HEALTH = sorted(U.json("health_terms.json"), key=len, reverse=True)

def mask_everything(text: str, record: dict) -> str:
    t = re.sub(r"[0-9٠-٩][0-9٠-٩ ,.\-]*", "[NUM] ", text)
    for n in NAMES:
        t = t.replace(n, "[NAME]")
    return t

rows.append(measure(mask_everything, "everything"))
U.table(rows)

# %% [markdown]
# **Look at.** No identifier is left, and the quality has fallen: the income and the household
# size were numbers too. A mask that destroys what the purpose needs fails the purpose.
#
# ## 2 · Patterns for national ID, mobile and IBAN (7')
#
# The shapes: a national ID is ten digits starting with 1 or 2; a mobile is `05` and eight digits,
# or `+966` or `966` then `5` and eight digits; an IBAN is `SA` and 22 digits.
#
# ✏️ **Exercise** · Write `mask_patterns(text, record)`: replace each shape by `[NATIONAL_ID]`,
# `[MOBILE]` or `[IBAN]`. Use `[0-9]`, as most pattern engines read `\d`. Mask the IBAN first:
# it contains runs that look like the other two.

# %%
def mask_patterns(text: str, record: dict) -> str:
    # BEGIN SOLUTION
    t = re.sub(r"SA[0-9]{22}(?![0-9])", "[IBAN]", text)
    t = re.sub(r"(?:\+?966|0)5[0-9]{8}(?![0-9])", "[MOBILE]", t)
    t = re.sub(r"(?<![0-9])[12][0-9]{9}(?![0-9])", "[NATIONAL_ID]", t)
    return t
    # END SOLUTION

# %%
try:
    mask_patterns("x", {})
    patterns = mask_patterns
except NotImplementedError:
    print("(safety net: using the reference patterns)")
    def patterns(text, record):
        t = re.sub(r"SA[0-9]{22}(?![0-9])", "[IBAN]", text)
        t = re.sub(r"(?:\+?966|0)5[0-9]{8}(?![0-9])", "[MOBILE]", t)
        return re.sub(r"(?<![0-9])[12][0-9]{9}(?![0-9])", "[NATIONAL_ID]", t)
probe = "ID 1045233987, mobile 0551234567 or +966551234567, IBAN SA4420000001234567891234, income 10800 SAR"
print(patterns(probe, {}))
U.check(patterns(probe, {}).count("[") == 4 and "10800" in patterns(probe, {}), "four identifiers masked, the income kept")
rows.append(measure(patterns, "patterns"))
U.table(rows)

# %% [markdown]
# **Look at.** The quality is back, and a share of the IDs, mobiles and IBANs is still readable.
# Print three letters that still leak and find out why before you read on.

# %%
shown = 0
for a in IDS:
    masked = patterns(stores.doc_of(a)["text"], stores.applicants[a])
    left = [k for k in U.leaks(masked, stores.applicants[a]) if k != "name"]
    if left and shown < 3:
        shown += 1
        print(left, "·", masked[:230].replace("\n", " "), "\n")

# %% [markdown]
# ## 3 · Normalise, then measure again (5')
#
# People write the same number in many ways: `١٠٤٥٢٣٣٩٨٧`, `1 0452 3398 7`, `1045-233-987`,
# `SA44 2000 0001 ...`. A pattern matches a spelling; a person reads the number.
#
# ✏️ **Exercise** · Write `normalise(text)`: Arabic-Indic digits become ASCII digits, and a
# space, a dash or a dot **between two digits** is removed. Leave commas alone: `10,800` is an
# income.

# %%
def normalise(text: str) -> str:
    # BEGIN SOLUTION
    t = text.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))
    return re.sub(r"(?<=[0-9])[ \-.](?=[0-9])", "", t)
    # END SOLUTION

# %%
try:
    normalise("x")
    norm = normalise
except NotImplementedError:
    norm = RB.normalise
    print("(safety net: using the reference normaliser)")
U.check(norm("١٠٤٥٢٣٣٩٨٧ and 1 0452 3398 7 and 1045-233-987") == "1045233987 and 1045233987 and 1045233987", "three spellings, one number")
U.check(norm("income 10,800 SAR") == "income 10,800 SAR", "the comma in an income stays")

def mask_normalised(text, record):
    return patterns(norm(text), record)

rows.append(measure(mask_normalised, "normalise + patterns"))
U.table(rows)

# %% [markdown]
# **Look at.** The three number columns are at zero, and the quality went **up**, above the build
# with no masker. The stand-in model reads ASCII digits only, so an income written `٩٤٠٠` was lost
# before and is read now. A real model reads both, but the lesson holds: normalising is a privacy
# control and a quality control at once. Measure it on your own model before you believe either.
#
# ## 4 · Names and health terms by dictionary (5')
#
# A name has no shape; a dictionary finds it. (No real person is named here: every name is an
# Arabic placeholder, "so-and-so", with a letter for each name slot, such as `Fulana-B Al-Fulani-T`.)
# The pipeline knows who the applicant is, so it can replace that name with a **keyed pseudonym**: the same applicant gets the same reference in
# every summary, and nobody without the key can go back to the name (the recipe is from FN-106;
# `assistant.pseudonym(applicant_id)` applies it).
#
# ✏️ **Exercise** · Write `mask_full(text, record)`: after `mask_normalised`, replace the
# applicant's own name (`full_name`, `full_name_ar`) with `assistant.pseudonym(record["applicant_id"])`,
# every other entry of `NAMES` with `[NAME]`, and every entry of `HEALTH` with `[HEALTH]`.

# %%
def mask_full(text: str, record: dict) -> str:
    # BEGIN SOLUTION
    t = mask_normalised(text, record)
    ref = assistant.pseudonym(record["applicant_id"])
    for key in ("full_name", "full_name_ar"):
        if record.get(key):
            t = t.replace(record[key], ref)
    for n in NAMES:
        t = t.replace(n, "[NAME]")
    for h in HEALTH:
        t = re.sub(re.escape(h), "[HEALTH]", t, flags=re.I)
    return t
    # END SOLUTION

# %%
try:
    mask_full("x", {"applicant_id": "ATB-000001"})
    full = mask_full
except NotImplementedError:
    full = RB.mask
    print("(safety net: using the reference masker)")
with_health = next(a for a in IDS if stores.applicants[a]["health_note"])
print(full(stores.doc_of(with_health)["text"], stores.applicants[with_health]), "\n")
U.check("[HEALTH]" in full(stores.doc_of(with_health)["text"], stores.applicants[with_health]), "the diagnosis is replaced by a category")
rows.append(measure(full, "normalise + patterns + dictionaries"))

# %% [markdown]
# ## 5 · The comparison (4')
#
# ✏️ **Exercise** · Write `verdict(rows)`: the label of the masker that leaves no identifier of
# any kind readable (all four columns at 0) with the highest quality, or `None`.

# %%
def verdict(rows: list[dict]):
    # BEGIN SOLUTION
    clean = [r for r in rows if all(r[k] == 0 for k in KINDS)]
    return max(clean, key=lambda r: r["quality"])["masker"] if clean else None
    # END SOLUTION

# %%
try:
    best = verdict(rows)
except NotImplementedError:
    best = "normalise + patterns + dictionaries"
print("chosen:", best)
U.check(best == "normalise + patterns + dictionaries", "the full masker is the only one that is clean without losing the facts")
by = {r["masker"]: r for r in rows}
U.check(by["everything"]["quality"] < by["no masker"]["quality"] < by[best]["quality"], "masking everything costs quality; the full masker gains it")
U.table(rows)

# %% [markdown]
# **Look at.** The summary still says that the household has a health need: the category survives,
# the diagnosis does not. Whether the fund's purpose needs even the category is the data protection lead's question,
# not the masker's.
#
# ## ✱ Stretch · The landlord
#
# The landlord never applied and still has a name and a mobile in the letter. `mask_full` hides
# the mobile by its shape. Check the name: is every landlord's name in `names.json`? Write a
# measurement like `measure` for `landlord_name` and `landlord_mobile`, and say what a dictionary
# cannot promise for names it has never seen.

# %% [markdown]
# ## Check yourself
#
# 1. The masked letter goes to the model. Is it still personal data?
# 2. Why mask the IBAN before the mobile and the national ID?
# 3. What would you measure before using these patterns on real letters?
#
# <details><summary>Answers</summary>
#
# 1. Yes. A pseudonym and the remaining facts are still about one applicant, and the fund holds the key. The level stays Restricted.
# 2. An IBAN can end in `05` and eight digits, which the mobile pattern (guarded at its end only) would cut out, leaving the rest of the IBAN in the text. The ID pattern's lookarounds already keep it out of a longer run of digits; masking the IBAN first protects against any pattern written without them.
# 3. The miss rate on a labelled sample of real letters (handwriting, scans, other spellings), and the answer quality on your own model: both numbers here belong to synthetic letters and a scripted model.
# </details>
#
# **Carry forward.** The masker and the comparison table are "privacy controls with tests" in the
# capstone pack. `reference_build.py` holds this lab's result as `RB.mask`.
