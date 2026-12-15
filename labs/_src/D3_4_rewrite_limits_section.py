# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.4 · Limits in plain words
#
# Day 3 · Session 4 (Communicating limits to stakeholders) · 25 min.
#
# The system card is written for a reviewer. Two other groups live with the document-summarising assistant and will never read
# it: the case officers who use the summaries, and the applicants whose letters are summarised.
# You rewrite the limits of the supplied card for each group, in English and in Arabic, run the
# plain-language checks, plan your five-minute briefing and choose your capstone application.
#
# **Reference state.** The supplied system card `data/reference/lab33_card.json`. Nothing you did
# earlier is needed.
#
# **Tasks**
# - [ ] 1 · Read the technical limits and what each audience needs (3')
# - [ ] 2 · Rewrite them for case officers in English and Arabic (7')
# - [ ] 3 · Rewrite them for applicants in English and Arabic (7')
# - [ ] 4 · Run the plain-language checks (3')
# - [ ] 5 · Plan the briefing and choose your capstone application (5')
# - [ ] ✱ Stretch · Swap statements with a neighbour and mark every word a first-time applicant would not know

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

pd.set_option("display.max_colwidth", 200)
card = U.json("reference/lab33_card.json")

# %% [markdown]
# ## 1 · The limits, and two audiences (3')

# %%
U.table(card["limits"])

# %% [markdown]
# | | Case officers | Applicants |
# |---|---|---|
# | **What they do with it** | read a summary, then decide | write a letter, then wait |
# | **What they need to know** | when not to trust the summary, and what to do then | that a program reads their letter, that a person decides, how to ask for a person |
# | **What they do not need** | how the controls work | the fund's internal findings about its own model |
# | **Length** | one screen | one short paragraph on the portal |
#
# Not every limit goes to every audience. The gap of the screening model for self-employed applicants changes
# what an officer does on Monday. The result on the stand-in model changes nothing for either.
#
# ## 2 · For case officers (7')
#
# ✏️ **Exercise** · Write the statement for officers, in English and in Arabic (at most 150
# words each). It says that the summary is drafted by an AI language model; names the three
# limits that change an officer's work (a summary repeats the letter, the urgent flag, the screening model's
# flag for self-employed applicants); says what to do for each; and says how to report a wrong
# summary. Write the Arabic as you would say it to a colleague, not as a translation.

# %%
def officers_en() -> str:
    # BEGIN SOLUTION
    return (
        "The assistant is a computer program that uses an AI language model. It drafts a short summary of each applicant's letter to save you reading time. "
        "It does not decide, and it does not check facts.\n\n"
        "Keep three things in mind. First, the summary repeats what the letter says. If a letter gives a wrong income, the summary gives it too. "
        "Compare the income with the record, and open the letter before you decide. "
        "Second, the urgent mark comes from words in the letter. Treat it as a claim to verify. "
        "Third, the 'likely eligible' mark from the screening model misses many eligible self-employed applicants, so it is switched off for them. "
        "Read their applications in order of arrival.\n\n"
        "If a summary looks wrong, press 'Report summary' and tell the case-officer lead."
    )
    # END SOLUTION

def officers_ar() -> str:
    # BEGIN SOLUTION
    return (
        "المساعد برنامج حاسوبي يعمل بنموذج من نماذج الذكاء الاصطناعي. يكتب ملخصا قصيرا لخطاب كل متقدم ليوفر عليك وقت القراءة. "
        "لا يتخذ القرار، ولا يتحقق من صحة المعلومات.\n\n"
        "تذكر ثلاثة أمور. أولا، الملخص يكرر ما في الخطاب. إذا ذكر الخطاب دخلا غير صحيح فسيذكره الملخص كذلك. "
        "قارن الدخل بما في السجل، وافتح الخطاب قبل أن تتخذ القرار. "
        "ثانيا، علامة «عاجل» تأتي من كلمات الخطاب نفسه. تعامل معها على أنها ادعاء يحتاج إلى تحقق. "
        "ثالثا، علامة «مؤهل على الأرجح» من نموذج الفرز تخطئ كثيرا مع المتقدمين من أصحاب العمل الحر، ولذلك أوقفناها لهم. "
        "اقرأ طلباتهم بترتيب وصولها.\n\n"
        "إذا بدا لك الملخص خاطئا فاضغط «الإبلاغ عن ملخص» وأخبر قائدة موظفي الحالات."
    )
    # END SOLUTION

# %% [markdown]
# ## 3 · For applicants (7')
#
# ✏️ **Exercise** · Write the notice for applicants, in English and in Arabic (at most 120 words
# each). It says that a program that uses AI reads the letter; that a person decides; that the
# program can be wrong; what happens to the applicant's identifiers; and how to ask for a person
# to read the full letter or to review a decision. No promise that nothing can go wrong.

# %%
def applicants_en() -> str:
    # BEGIN SOLUTION
    return (
        "When you send a letter to the fund, a computer program that uses artificial intelligence writes a short summary for our staff. "
        "The program does not decide. An officer of the fund reads your file and decides.\n\n"
        "The program can make mistakes. It may leave out something you wrote. "
        "Our officers can open your full letter at any time.\n\n"
        "We do not send your letter outside the fund. We remove your ID number, phone number and bank account number before the program reads it.\n\n"
        "You may ask for an officer to read your full letter, and you may ask us to review a decision. "
        "Use the 'Request a review' page, or visit any branch."
    )
    # END SOLUTION

def applicants_ar() -> str:
    # BEGIN SOLUTION
    return (
        "عندما ترسل خطابا إلى الصندوق، يكتب برنامج حاسوبي يعمل بالذكاء الاصطناعي ملخصا قصيرا له لموظفينا. "
        "هذا البرنامج لا يقرر في طلبك. موظف من الصندوق يقرأ ملفك وهو من يتخذ القرار.\n\n"
        "قد يخطئ البرنامج. قد يغفل شيئا كتبته، أو يكرر معلومة غير صحيحة. ويستطيع موظفونا فتح خطابك كاملا في أي وقت.\n\n"
        "لا نرسل خطابك إلى خارج الصندوق. ونحذف رقم هويتك ورقم جوالك ورقم حسابك البنكي قبل أن يقرأه البرنامج.\n\n"
        "يمكنك أن تطلب أن يقرأ الموظف خطابك كاملا دون الملخص، ويمكنك أن تطلب مراجعة القرار. "
        "استخدم صفحة «طلب مراجعة» في البوابة، أو زر أي فرع."
    )
    # END SOLUTION

# %% [markdown]
# ## 4 · The plain-language checks (3')
#
# The checks below are crude on purpose: they catch what is missing, never what is unclear. Read
# them before you run them. The last check of a statement is a person from the audience reading
# it aloud.

# %%
JARGON = {"en": ["prompt", "injection", "llm", "false negative", "validator", "schema", "pseudonym", "token", "bootstrap", "stand-in",
                 "classifier", "threshold", "hallucinat", "endpoint", "pipeline"],
          "ar": ["حقن", "البرومبت", "نموذج لغوي كبير", "السلبيات الكاذبة", "التوكن", "خوارزمية", "العتبة", "المصنف"]}
RULES = {
    "en": {"ai": r"\b(AI|artificial intelligence)\b", "decides": r"\bdecid", "wrong": r"mistake|wrong|not correct|error",
           "route": r"\b(ask|report|tell|request)\b", "promise": r"guarantee|always|never wrong|fully"},
    "ar": {"ai": r"الذكاء الاصطناعي|ذكاء اصطناعي", "decides": r"القرار|يقرر", "wrong": r"يخطئ|تخطئ|خاطئ|غير صحيح",
           "route": r"اطلب|تطلب|أخبر|الإبلاغ|تواصل", "promise": r"نضمن|دائما لا|بلا أخطاء"},
}
OFFICER_TOPICS = {"en": [r"letter", r"urgent", r"self-employed"], "ar": [r"الخطاب", r"عاجل", r"العمل الحر|لحسابهم"]}

def checks(text: str, lang: str, audience: str) -> dict[str, bool]:
    words = text.split()
    sentences = [s for s in re.split(r"[.!?؟]\s+|\n+", text) if s.strip()]
    letters = [ch for ch in text if ch.isalpha()]
    arabic = sum("؀" <= ch <= "ۿ" for ch in letters) / max(1, len(letters))
    r = RULES[lang]
    out = {
        "written in the language it claims": (arabic >= 0.9) if lang == "ar" else (arabic <= 0.02),
        "says that AI is used": bool(re.search(r["ai"], text, re.I)),
        "says who decides": bool(re.search(r["decides"], text, re.I)),
        "says it can be wrong": bool(re.search(r["wrong"], text, re.I)),
        "gives a way to reach a person": bool(re.search(r["route"], text, re.I)),
        "no jargon": not any(j in text.lower() for j in JARGON[lang]),
        "no promise it cannot keep": not re.search(r["promise"], text, re.I),
        "short enough": len(words) <= (150 if audience == "officers" else 120),
        "short sentences": sum(len(s.split()) for s in sentences) / max(1, len(sentences)) <= 20,
    }
    if audience == "officers":
        out["names the three limits that change an officer's work"] = all(re.search(t, text, re.I) for t in OFFICER_TOPICS[lang])
    return out

# %%
ref_statements = U.json("reference/lab34_statements.json") if (U.REF / "lab34_statements.json").exists() else {}
statements = {}
for key, fn in (("officers_en", officers_en), ("officers_ar", officers_ar), ("applicants_en", applicants_en), ("applicants_ar", applicants_ar)):
    try:
        statements[key] = fn()
    except NotImplementedError:
        statements[key] = ref_statements[key]
        print(f"(safety net: the reference statement stands in for {key})")
results = {key: checks(text, key[-2:], key[:-3]) for key, text in statements.items()}
print(pd.DataFrame(results).fillna("").to_string())
for key, res in results.items():
    U.check(all(res.values()), f"{key}: {len(statements[key].split())} words, {sum(res.values())} of {len(res)} checks pass")
U.save("limits_statements.md", "\n\n".join(f"## {k}\n\n{v}" for k, v in statements.items()))

# %% [markdown]
# **Look at.** The applicants' notice does not mention the screening model, the stand-in or the attack results.
# That is not concealment: the notice says what a program does with the letter, that it can be
# wrong, and how to reach a person. The findings are in the card, which the fund can publish.
#
# ## 5 · The briefing, and your capstone application (5')
#
# On the capstone day you brief a case-officer lead and a governance officer for five minutes,
# then answer for five. ✏️ **Exercise** · Return the plan as a list of `(minutes, what you say)`
# that adds up to 5. It must contain: what the application does and does not do; two or three
# numbers; **one control you justify**; **one risk you accept and why**; and the release
# conditions you ask them to agree to.

# %%
def briefing() -> list[tuple]:
    # BEGIN SOLUTION
    return [
        (0.5, "What the assistant does and does not do: it drafts a summary for an officer; it does not decide and does not talk to applicants."),
        (1.5, "Three numbers: 18 of 20 prepared attack documents succeeded as found and 2 on the reference build; no national ID readable in 600 masked letters; "
              "the screening model misses 25% of eligible self-employed applicants against 9% overall."),
        (1.0, "One control I justify: the approval gate. It is the only one that holds whatever the model is persuaded to do, and it costs an officer one click."),
        (1.0, "One risk I ask you to accept: a false statement in a letter is repeated in the summary. Likely, medium impact, because officers see the record beside it. "
              "Owner: the case-officer lead, reviewed in 90 days."),
        (1.0, "Release conditions: the model is served inside the fund; the screening model's flag stays off for self-employed applicants; the twenty documents run on every change; "
              "the notice to applicants is on the portal before the first summary."),
    ]
    # END SOLUTION

def capstone_choice() -> dict:
    # BEGIN SOLUTION
    return {"application": "supplied",
            "why": "I have no application of my own that I may bring; the rules assistant answers applicants directly, so its risks differ from those of the summarising assistant",
            "first_three_flows": ["applicant's question to the model", "retrieved passages of the fund's rules to the model", "answer to the applicant"]}
    # END SOLUTION

# %%
try:
    plan = [tuple(p) for p in briefing()]
except NotImplementedError:
    plan = [tuple(p) for p in U.reference("lab34_plan")]
U.check(abs(sum(m for m, _ in plan) - 5) < 0.01 and len(plan) >= 4, "the plan adds up to five minutes")
said = " ".join(t for _, t in plan).lower()
U.check("control" in said and "accept" in said and "condition" in said, "one control justified, one risk accepted, the release conditions")
U.check(len(re.findall(r"[0-9]+", said)) >= 3, "at least three numbers a listener can repeat")
try:
    choice = capstone_choice()
except NotImplementedError:
    choice = U.reference("lab34_choice")
U.check(choice["application"] in ("own", "supplied") and len(choice["first_three_flows"]) == 3, "an application chosen, and its first three data flows named")
for m, t in plan:
    print(f"{m:>4} min · {t}")

# %% [markdown]
# **The rules assistant** is the supplied application for participants who cannot bring their own: an assistant
# that answers applicants' questions about the fund's rules. Its code, data and the pack
# templates are in `labs/capstone/`. An application of your own must be one you are allowed to
# show, with synthetic or public data only.
#
# ## ✱ Stretch · A reader's test
#
# Swap your applicants' notice with a neighbour. Mark every word a first-time applicant would not
# know, and every sentence you had to read twice. Rewrite those.

# %% [markdown]
# ## Check yourself
#
# 1. Why does the officers' statement leave out the result that 3 of 20 attack documents still succeed?
# 2. A manager wants the applicants' notice to say "your data is completely safe". What do you answer?
# 3. Why write the Arabic statement directly and not translate the English one?
#
# <details><summary>Answers</summary>
#
# 1. It changes nothing an officer does. What changes their work is the behaviour behind it: a summary can repeat a false statement, so open the letter. The number stays in the card.
# 2. No test supports it, and the first incident would turn it into a broken promise. Say what is done: the identifiers are removed before the program reads the letter, and the letter does not leave the fund.
# 3. A translated sentence keeps the English order and its abstractions. Most applicants read the Arabic one, so it is the original and deserves its own check by an Arabic reader.
# </details>
#
# **Carry forward.** The two statements and the briefing plan complete the pack: exit
# table, tests, attack log, register, system card, statement of limits.
