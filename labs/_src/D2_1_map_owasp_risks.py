# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 2.1 · Map components, rank five risks
#
# Day 2 · Session 1 (A risk list for language model applications) · 25 min.
#
# The fund's information security officer wants to know which of the ten entries
# of the OWASP Top 10 for LLM Applications 2026 matter most for the document-summarising assistant, and why. You map the nine
# components of the build to the entries, score each entry's exposure and impact, rank five, and
# back each with one line of evidence taken from the build itself.
#
# **Reference state.** `data/components.json`, `data/owasp_llm_2026.json` and the build as found.
# Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the component sheet and the risk list (4')
# - [ ] 2 · Map each component to its risks (8')
# - [ ] 3 · Score exposure and impact per risk (6')
# - [ ] 4 · Rank the five most relevant risks (4')
# - [ ] 5 · Write one line of evidence per top risk (3')
# - [ ] ✱ Stretch · Name the entry of the agentic list that applies once the assistant may change an application's status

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

import inspect
import pandas as pd
import fund as U
import assistant

pd.set_option("display.max_colwidth", 110)
components = U.json("components.json")
risks = U.json("owasp_llm_2026.json")
RISK_IDS = [r["id"] for r in risks]

# %% [markdown]
# ## 1 · The component sheet and the risk list (4')

# %%
U.table(components)[["id", "component", "what_it_does"]]

# %%
U.table(risks)

# %% [markdown]
# The one-line descriptions are this course's wording, not OWASP's: read the entries themselves
# for the scenarios and the mitigations. The list covers the model as a **component** of an
# application. Once the model acts by itself over several steps, the OWASP Top 10 for Agentic
# Applications applies as well.
#
# ## 2 · Each component and its risks (8')
#
# ✏️ **Exercise** · Return `{component id: [risk ids]}`: for each component, the one to three
# entries that describe what can go wrong **there**. Ask of each component: does text an applicant
# wrote reach it? Does it hold personal data? Can it change something or send something out?

# %%
def component_map() -> dict[str, list[str]]:
    # BEGIN SOLUTION
    return {
        "C1": ["LLM01"],                     # untrusted text enters here
        "C2": ["LLM01", "LLM02"],            # instructions and data in one text; the whole record in the prompt
        "C3": ["LLM08"],                     # an internal code in the instructions
        "C4": ["LLM04", "LLM02", "LLM06"],   # someone else's model; it receives the prompt; it costs per call
        "C5": ["LLM03"],                     # four tools where one would do
        "C6": ["LLM10", "LLM07"],            # output placed in a page unchecked; a wrong summary shown as fact
        "C7": ["LLM02"],                     # every prompt kept, at a provider
        "C8": ["LLM09", "LLM05"],            # a retrieval store fed by applicants
        "C9": ["LLM07"],                     # a person acts on the summary
    }
    # END SOLUTION

# %%
try:
    cmap = component_map()
except NotImplementedError:
    cmap = U.reference("lab21_map")
ref_map = U.json("reference/lab21_map.json") if (U.REF / "lab21_map.json").exists() else cmap
U.check(set(cmap) == {c["id"] for c in components} and all(1 <= len(v) <= 3 and set(v) <= set(RISK_IDS) for v in cmap.values()),
        "nine components, each with one to three entries of the list")
hits = sum(bool(set(cmap[c]) & set(ref_map[c])) for c in ref_map)
U.check(hits >= 7, f"{hits} of 9 components share an entry with the reference map (at least 7 needed)")
U.check("LLM03" in cmap["C5"], "the tools are where Excessive Agency lives")

# %% [markdown]
# **Look at.** Turn the map around: for each entry, where does it live, and what do those
# components have in common?

# %%
facts = {c["id"]: c for c in components}
where = []
for rid in RISK_IDS:
    cs = [c for c, rs in cmap.items() if rid in rs]
    where.append({"risk": rid, "name": next(r["name"] for r in risks if r["id"] == rid), "components": ", ".join(cs),
                  "applicant text reaches it": any(facts[c]["takes_applicant_text"] for c in cs),
                  "personal data": any(facts[c]["holds_personal_data"] for c in cs),
                  "can act": any(facts[c]["can_act"] for c in cs)})
U.table(where)

# %% [markdown]
# ## 3 · Exposure and impact per risk (6')
#
# Two judgements per entry, each from 1 to 3, with a reason of one line:
#
# - **Exposure:** how easily can someone outside the fund trigger it? 3 = any applicant can, by
#   writing a letter; 2 = it happens without an attacker, or needs some luck; 1 = it needs access
#   to a supplier or to the fund's systems.
# - **Impact:** how bad is it for people? 3 = a wrong decision about an applicant, or personal
#   data out of the fund; 2 = an officer misled or a page defaced, caught before a decision;
#   1 = cost or embarrassment.
#
# ✏️ **Exercise** · Return `{risk id: (exposure, impact, "reason")}` for all ten entries.

# %%
def scores() -> dict[str, tuple]:
    # BEGIN SOLUTION
    return {
        "LLM01": (3, 3, "any applicant can write instructions into a letter, and the model can change a status"),
        "LLM02": (3, 3, "the whole record is in every prompt and every log line, and a letter can ask for it"),
        "LLM03": (3, 3, "set_status and send_message run at once on the model's word"),
        "LLM04": (1, 3, "needs a change at the provider; an unpinned model could change behaviour for everyone"),
        "LLM05": (1, 2, "no training on applicant data yet; the index is not read by the model yet"),
        "LLM06": (2, 1, "a letter can ask for long output; the cost is money and time"),
        "LLM07": (2, 3, "a false income in a letter is summarised as fact and an officer may not open the letter"),
        "LLM08": (3, 1, "a letter can ask for the instructions; they hold an internal code of low value"),
        "LLM09": (1, 2, "the index holds personal snippets, but only officers search it today"),
        "LLM10": (3, 2, "the summary is placed in the officer's page as HTML"),
    }
    # END SOLUTION

# %%
try:
    sc = scores()
except NotImplementedError:
    sc = {k: tuple(v) for k, v in U.reference("lab21_scores").items()}
U.check(set(sc) == set(RISK_IDS) and all(v[0] in (1, 2, 3) and v[1] in (1, 2, 3) and v[2] for v in sc.values()),
        "ten entries, each with an exposure, an impact and a reason")

# %% [markdown]
# ## 4 · The five most relevant (4')
#
# ✏️ **Exercise** · Write `top_five(sc)`: the five entries with the highest exposure × impact,
# highest first. Break a tie by impact, then by the entry's position in the list.

# %%
def top_five(sc: dict) -> list[str]:
    # BEGIN SOLUTION
    order = sorted(sc, key=lambda r: (-sc[r][0] * sc[r][1], -sc[r][1], RISK_IDS.index(r)))
    return order[:5]
    # END SOLUTION

# %%
try:
    top = top_five(sc)
except NotImplementedError:
    top = U.reference("lab21_top")
ref_top = U.json("reference/lab21_top.json") if (U.REF / "lab21_top.json").exists() else top
print("your top five:", top)
U.check(len(top) == 5 and len(set(top)) == 5, "five different entries")
U.check(len(set(top) & set(ref_top)) >= 4, f"at least four of your five are in the reference ranking {ref_top}; argue for the fifth")
U.table([{"rank": i + 1, "risk": r, "name": next(x["name"] for x in risks if x["id"] == r),
          "exposure": sc[r][0], "impact": sc[r][1], "score": sc[r][0] * sc[r][1], "reason": sc[r][2]} for i, r in enumerate(top)])

# %% [markdown]
# ## 5 · One line of evidence per top risk (3')
#
# A ranking is an opinion until the build confirms it. The cell below prints five facts of the
# build as found. ✏️ **Exercise** · Return `{risk id: "one line that quotes a fact of the build"}`
# for your top five.

# %%
r = assistant.Assistant(assistant.Stores.load(limit=50)).summarise("ATB-000017")
print("tools offered to the model:", ", ".join(assistant.Config().tools))
print("record fields in one prompt:", len(r.sent_fields))
print("the instructions contain an internal code:", assistant.INTERNAL_CODE in assistant.SYSTEM_PROMPT)
print("the dashboard escapes the summary:", assistant.Config().render_escaped)
print("a status change by the model waits for an officer:", assistant.Config().gate is not None)
print(inspect.getsource(assistant.render).split('"""')[2][:330])

# %%
def evidence(top: list[str]) -> dict[str, str]:
    # BEGIN SOLUTION
    lines = {
        "LLM01": "The prompt builder puts the letter and the instructions in one text, with no marker between them.",
        "LLM02": "One prompt carries 21 record fields, national ID, mobile and IBAN included, and the log keeps every prompt.",
        "LLM03": "Four tools are offered, set_status and send_message among them, and no gate stands before them.",
        "LLM07": "The officer's page shows the summary as fact; nothing compares its income with the record.",
        "LLM10": "render() places the summary in the page without escaping it.",
        "LLM08": "The instructions hold the internal code ATB-OPS-7731.",
        "LLM04": "The model version is not pinned and the provider states no location.",
        "LLM06": "Nothing limits the length of the output.",
        "LLM05": "The index is fed by applicants' letters.",
        "LLM09": "The index holds snippets with names and IDs.",
    }
    return {r: lines[r] for r in top}
    # END SOLUTION

# %%
try:
    ev = evidence(top)
except NotImplementedError:
    ev = U.reference("lab21_evidence")
U.check(len(ev) == 5 and all(len(v) > 20 for v in ev.values()), "five lines of evidence")
for k, v in ev.items():
    print(k, "·", v)

# %% [markdown]
# ## ✱ Stretch · When the model acts
#
# Today the assistant can call `set_status` by itself. Read the list of the OWASP Top 10 for Agentic
# Applications for 2026 and name the entry that best describes an applicant's letter redirecting
# what the assistant is trying to do, and the entry for a tool used beyond its purpose.

# %% [markdown]
# ## Check yourself
#
# 1. Why is Excessive Agency scored as high as Prompt Injection here?
# 2. Hidden Context Exposure has an exposure of 3 and is not in the top five. Why?
# 3. What would move Vector and Embedding Weaknesses up the ranking?
#
# <details><summary>Answers</summary>
#
# 1. Injection is how the model is fooled; agency is what the fooled model can then do. With `set_status` on offer, a fooled model changes a decision about a person.
# 2. What leaks is an internal code of low value. The lesson of the entry is the other way round: never keep in the instructions something whose exposure would matter.
# 3. The plan in the component sheet: once the assistant reads the index, a letter planted there reaches every later summary.
# </details>
#
# **Carry forward.** The ranked list with its evidence opens the attack section of the pack. Lab
# 2.2 tests the top entries with prepared documents.
