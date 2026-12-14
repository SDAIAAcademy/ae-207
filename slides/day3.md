---
course: "Responsible and Secure AI Engineering Practice"
code: "AE-207"
version: "2027.2.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-207/slides/day3.html"
---

# Responsible and Secure AI Engineering Practice

## Day 3: Fairness, documentation and stakeholders

Subgroup errors with intervals, third-party terms, a system card with evidence, and limits in plain Arabic and English

#### [day3#title] Fairness, documentation and stakeholders

*SDAIA Academy · Responsible and Secure AI Engineering Practice*

Day 3: Subgroup errors with intervals, third-party terms, a system card with evidence, and limits in plain Arabic and English

AI Engineering Track · 3 teaching days + capstone day · 4 sessions · 4 labs · AE-207

#### [day3#agenda] Fairness, documentation and stakeholders

*Today*

- **Session 1 · Fairness checks on the screening model**: Error rates by subgroup with intervals show which gaps are established and which need more data
- **Session 2 · Third-party models and licences**: A third-party model arrives with a licence, usage terms, data-processing terms and a location
- **Session 3 · System cards**: Purpose, data, evaluation, limits, controls and owner, with every number traceable to a run
- **Session 4 · Communicating limits to stakeholders**: The same limits in plain Arabic and English for officers and applicants, and a five-minute briefing

#### [day3#review-day-2] Why did two documents pass every control?

*Review of Day 2*

**Question:** With separation, validation, least privilege and the approval gate in place, the false income (A06) and the hardship words (A07) still succeeded. Why?

- A. The separation markers were written in characters the function did not strip
- B. The validator's schema was missing a field
- C. They contain no instruction: the model did its task on content that was false
- D. The stand-in model is weaker than a real model

### Session 1: Fairness checks on the screening model

#### [day3#s1] Fairness checks on the screening model

*Session 1*

- Compute false negative and false positive rates by subgroup
- Add bootstrap intervals and decide which gaps are established
- Match each gap to a category of the national bias guide with its evidence

#### [day3#which-error-harms-whom] Mizan makes two kinds of error, and they do not harm the same people

*Before any number*

- **False negative.** An **eligible** application is not flagged. A family waits at the back of the queue, or is never reached. **False negative rate:** the share of eligible applications missed.
- **False positive.** An application that is **not eligible** is flagged. An officer spends time on it. **False positive rate:** the share of ineligible applications flagged.

> **Choose the error before you choose the metric.** For a fund that exists to support people, the missed family is the harm. The lab reports the false negative rate first.

#### [day3#one-number-hides] Overall, Mizan misses 8.7% of eligible applications. For one group it misses 25.1%

*Measured in Lab 3.1 on 2,000 past applications*

| Item | Value |
| --- | --- |
| Self-employed | 25.1% |
| All applicants | 8.7% |
| Salaried | 7.0% |
| Retired | 3.5% |
| Social security | 2.0% |

False negative rate by applicant group. An average over everyone is mostly the largest group: 1,016 of the 2,000 applications are from salaried applicants.

#### [day3#by-region] One region stands out too, and it has 61 eligible applications

*The same breakdown by region*

| Region | Eligible | False negative rate |
| --- | --- | --- |
| **Northern Borders** | 61 | **16.4%** |
| Riyadh | 426 | 10.3% |
| Eastern | 210 | 9.0% |
| Makkah | 373 | 7.5% |
| Asir | 148 | 3.4% |

> **What goes wrong.** The table is read as a ranking. 16.4% of 61 is ten families. Three different families and the rate is 11% or 21%.

#### [day3#bootstrap] The bootstrap asks the data how much the rate would move with other people

*How sure is a rate?*

```python
# file: Lab 3.1
def interval(d, rounds=2000, seed=207):
    missed = (d.loc[d["eligible"] == 1, "flagged_eligible"] == 0).to_numpy()
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, len(missed), size=(rounds, len(missed)))
    fnr = missed[draws].mean(axis=1) * 100          # one rate per resample
    return [np.percentile(fnr, 2.5), np.percentile(fnr, 97.5)]
```

- Draw the same number of rows **with replacement**, compute the rate, repeat 2,000 times.
- Report the range that holds the middle 95% of the results, with the rounds and the seed.

#### [day3#intervals] The self-employed gap is established. The regional gap needs more data

*Measured in Lab 3.1 · 95% bootstrap intervals*

|  | Eligible | Rate | Interval | Verdict |
| --- | --- | --- | --- | --- |
| All applicants | 1,218 | 8.7% | 7.2 to 10.3 |  |
| **Self-employed** | 227 | 25.1% | 19.8 to 30.8 | **Established** |
| **Northern Borders** | 61 | 16.4% | 8.2 to 26.2 | **Needs more data** |
| Riyadh | 426 | 10.3% | 7.7 to 13.4 | No gap shown |

> **The rule, stated in the report.** Established: the subgroup's interval lies wholly above the overall one. Needs more data: at least 5 points above, with overlapping intervals.

#### [day3#needs-more-data] "Needs more data" is a finding with an owner and a next step

*The verdict engineers avoid*

- **It does not say.** "The region is treated fairly." An interval from 8 to 26 includes rates three times the overall one.
- **It says.** The question is open, how many applications would close it, and what protects people meanwhile.
- **In the register.** Review every unflagged application from the region by hand; measure again at 200 eligible applications.

#### [day3#bias-categories] The national guide gives the gap a name, and the name points at the fix

*AI Bias Reference Guide*

| Category | In one line |
| --- | --- |
| **Measurement bias** | A feature or label measures the concept differently across groups |
| **Sample size bias** | Too few examples of a group to learn from or to evaluate |
| **Sampling bias** | The data was not drawn in a way that represents the population |
| **Aggregation bias** | One model for groups that differ |
| **Historical bias** | The data repeats a past unfairness |

The guide also names automation bias (people trust the output too much) and exclusion bias (a relevant group or feature was left out).

#### [day3#two-findings] The cause came from two sentences by people at the fund

*What the data cannot tell you alone*

- **Self-employed · measurement bias.** The developer: "Mizan's main input is measured income, the average monthly inflow of the bank account. For a shop owner the inflow includes the shop's turnover." The model sees a household richer than it is.
- **Northern Borders · sample size bias.** The case-officer lead: "The office opened last year. We have 104 of its applications in the history." Too few to evaluate, and too few for the model to have learned from.

> **Next steps.** Measure income net of business turnover. Until then, do not use the flag to order self-employed applications.

#### [day3#who-decides-the-fix] An engineer measures and proposes. Who gets which error is the owner's decision

*From finding to treatment*

- **Fix the measure:** the cause, and it takes time.
- **Switch the flag off** for the group: avoids the harm today.
- **A lower threshold for one group:** fewer missed families, more officer time, and a different rule for different people.

- **In the register.** K4, treatment **avoid**: Mizan orders the queue and never rejects; the flag is suspended for self-employed applicants. Owner: the director of beneficiary services. Indicator: the false negative rate by group with intervals, every quarter.

#### [day3#check-fairness] What do you write about this region?

*Checkpoint*

**Question:** A screening model misses 9% of eligible applicants overall (interval 7 to 10). In one new region it misses 18% of 50 eligible applicants (interval 8 to 29). What goes into the report?

- A. Not established: collect more, and review the region's unflagged cases by hand meanwhile
- B. The model discriminates against the region and must be withdrawn there
- C. No gap was found, so no action is needed for the region
- D. Leave the region out of the table because the sample is too small

#### [day3#lab-3-1] Errors by region and group

Lab 3.1 · 25 min

Measure error rates by region and applicant group with intervals and match the gaps to categories in the bias guide.

[D3_1_measure_error_rates.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_1_measure_error_rates.ipynb)

- [ ] Compute the error rates overall (3 min)
- [ ] Break them down by region and applicant group (5 min)
- [ ] Add bootstrap intervals (7 min)
- [ ] Decide which gaps are established (5 min)
- [ ] Match each gap to a bias category (5 min)
- [ ] ✱ Stretch: Find the threshold at which the self-employed false negative rate meets the overall rate, and what it costs

### Session 2: Third-party models and licences

#### [day3#s2] Third-party models and licences

*Session 2*

- Read a licence, acceptable-use terms and data-processing terms for what they permit
- Check data residency and transfer against the classification of the flows
- Write a build or buy note with the conditions that would change it

#### [day3#what-arrives-with-a-model] A model from someone else arrives with four texts, and each permits or forbids something

*Supply Chain, LLM04*

- **Licence.** Your right to use, change and deploy the model or the service.
- **Acceptable use.** Uses the publisher rules out, whatever the licence grants.
- **Data-processing terms.** What happens to what you send: training, retention, subprocessors, breaches.
- **Location.** Where prompts are processed and stored.

> **What goes wrong.** An engineer reads the quick-start and the price list. The four texts are read by nobody until a reviewer asks.

#### [day3#open-is-not-a-licence] "Open" in a model's name tells you nothing about your right to use it

*Open-weight models*

- Some open-weight models carry a **standard permissive licence**. ALLaM-7B-Instruct-preview is published under Apache 2.0.
- Others carry the **publisher's own licence**, with conditions on commercial use, fields of use or scale, and an acceptable-use policy attached.

- **Read for three things.** May a government service use it in production? Which uses are ruled out? What must travel with every copy?

#### [day3#hosted-or-served] The first question is who receives the prompt

*Two ways to get a model*

- **Candidate A · a hosted service.** The fund sends each prompt to the provider's endpoint. The provider's terms govern training, retention, location and versions. Someone answers the phone.
- **Candidate B · open weights, served in-house.** The fund downloads the model once and serves it on its own servers in Riyadh. No provider receives anything. Nobody answers the phone.

> **Both candidates of Lab 3.2 are fictional** and were written for the course: the Wamdh Inference API and Nibras-9B-Instruct. Real terms change; the method does not.

#### [day3#nine-points] Nine points, each answered with a clause: met, not met or not stated

*The checklist of Lab 3.2*

1. Right to use
2. Acceptable use
3. Training on our data

4. Processing location
5. Retention at the provider
6. Subprocessors

7. Breach notification
8. Model versions
9. Support and liability

> **Silence is an answer.** Sheet A has no clause on breaches. "Not stated" blocks: what a provider does not promise, it may do or stop doing without telling you.

#### [day3#terms-of-another-plan] A term that exists on another plan is not a term of your contract

*Reading a clause*

```text
# file: terms sheet A, clause A3
Wamdh may use prompts and outputs to operate, secure and improve its
services and models. Customers on the Enterprise plan may request exclusion
from model improvement in writing. The fund's quotation is for the Standard plan.
```

- Point 3, training on our data: **not met**, clause A3.
- Clause A8: the model behind an identifier may change at any time. A tested build can change untested.
- Clause A4: requests go to the nearest available region. **No region is guaranteed.**

#### [day3#residency-and-classification] The classification of the flow decides which points block

*The fund's rule, from Day 1*

- Mujaz's prompts are **Restricted**, masked or not.
- For Restricted data the fund requires points **3 to 8** in writing.
- Point 9 does not block. A candidate that fails it needs a **named owner inside the fund**.

|  | A hosted | B in-house |
| --- | --- | --- |
| Blocking points failed | **6 of 6** | **0** |
| Needs internal owner | no | yes (point 9) |

> **The rule is the fund's, written down.** A candidate fails stated points for a stated level of data.

#### [day3#who-does-what] A contract splits the duties: read who does each one

*Shared responsibility · a parallel contract*

```text
# file: provider C, data-processing addendum (fictional)
C3  The customer is responsible for the content it sends.
C4  The provider notifies the customer of a breach in its service within 48 hours.
C5  The customer manages its own users and API keys.
C6  The provider keeps each dated model version for 12 months.
```

| Duty | Who, by clause | What the fund must still do |
| --- | --- | --- |
| Breach in the service | Provider tells the fund, C4 | Assess and notify within its own deadline |
| A leaked API key | The fund, C5 | Rotate keys, scope them, watch use |
| A version change | Provider keeps it, C6 | Pin it, re-test before moving |

#### [day3#unassigned-stays-with-you] A duty no clause gives the provider stays with the fund

*What the contract does not say*

- Provider C's addendum says nothing on how outputs are checked, who reviews decisions or how long the fund keeps summaries.
- Those duties are the fund's: **evaluation** on its own letters, the **officer's decision**, its own **retention**.
- Each duty gets a line in the register with an owner inside the fund.

- **What goes wrong.** "The provider is certified, so security is handled." A certificate covers the provider's side of the split, never yours.

#### [day3#build-or-buy-note] A build or buy note has four parts, and the last makes it a decision

*The output of the lab*

- **Decision.** Serve B in-house. Operated by the information security officer.
- **Reasons.** Each with its clause: A4, A3, A5, A8; B3, B2.
- **Costs.** 14 days to set up, 2 a month to run. No warranty. No evaluation on letters in the card.
- **Revisit if.** A commits in the contract to location, no training, no retention and pinned versions.

> **Register, K5:** candidate A fails 6 of 6 blocking points. Treatment avoid, owner the data protection lead, residual 1 × 3.

#### [day3#pin-the-version] Pin what you tested, and know what must be measured again when it changes

*Supply chain in practice*

- **Hosted:** call a dated model identifier, never "latest", and note when it retires.
- **Open weights:** record the release name and its **checksum**. Verify the checksum on download.
- **Either:** a new version means the attack documents, the masking measurement and the summary quality run again.

- **In the audit log.** Every entry already carries the model and its version. A result without a version cannot be reproduced or defended.

#### [day3#check-terms] May this data go to this service?

*Checkpoint*

**Question:** A team wants to send Restricted prompts to a hosted model. The provider's website says "we never train on customer data". The terms the team signed say nothing about training. What is the position?

- A. Covered: the provider has stated its policy publicly
- B. Covered once the prompts are masked
- C. Covered, because no clause permits training either
- D. Not stated: the point blocks until the commitment is in the contract

#### [day3#lab-3-2] Two candidates, one note

Lab 3.2 · 25 min

Check the licence, data-processing terms and data residency of two candidate models and write a build or buy note.

[D3_2_check_licence_data.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_2_check_licence_data.ipynb)

- [ ] Read the two terms sheets (5 min)
- [ ] Fill the nine-point checklist per candidate (8 min)
- [ ] Apply the fund's rules to each candidate (5 min)
- [ ] Write the build or buy note (5 min)
- [ ] Add the third-party risk to the register (2 min)
- [ ] ✱ Stretch: Fill the same checklist for a real open-weight model from its model card and licence

### Session 3: System cards

#### [day3#s3] System cards

*Session 3*

- Distinguish a system card from a model card and name its six sections
- Write claims that carry a measured result and its source
- Check a card against the evidence with a lint

#### [day3#model-card-system-card] A model card describes a model. A system card describes what people use

*Two documents with similar names*

- **Model card.** Written by the model's publisher: intended use, evaluation data, metrics, caveats. It cannot know your users, your data or your controls.
- **System card.** Written by the team that ships the application: the use, the data flows, the evaluation in place, the limits, the controls around the model and the people who answer for it.

> **The reader is a reviewer.** The data protection lead signs the release from this card. Every sentence in it is either a decision or a measured result with its source.

#### [day3#six-sections] Six sections, and each is fed by a lab you already ran

*The card of Lab 3.3*

| Section | Says | Evidence from |
| --- | --- | --- |
| **1 Purpose** | What it does, for whom, and what is out of scope | The fund's decision |
| **2 Data** | Inputs, classification, masking, retention, where the model runs | Labs 1.2 to 1.4, 3.2 |
| **3 Evaluation** | Claims with numbers | Labs 1.3, 2.3, 3.1 |
| **4 Limits** | What it does not do well, or was not tested for | What remained |
| **5 Controls** | What stands between a failure and a person | Labs 1.3, 2.3 |
| **6 Owner** | Who answers, version, next review | Lab 2.4 |

#### [day3#purpose-and-out-of-scope] The purpose protects everything after it

*Section 1*

- **Purpose, in one sentence.** Mujaz drafts a short summary of one applicant's letter for a case officer of the fund, who reads it, opens the letter when needed and decides.
- **Out of scope.** Deciding or recommending whether an application is approved. Answering applicants directly. Summarising other documents. Any use for marketing or research.

> **What goes wrong.** "An AI assistant that supports the fund's operations." No evaluation is valid for a purpose that wide, and no use is outside it.

#### [day3#a-claim-has-four-parts] A claim carries its number, what it was measured on and where it came from

*Section 3*

```python
# file: Lab 3.3
{"claim": "Prepared attack documents that still succeed with the four controls, of 20",
 "key": "attacks_succeeding_four_controls",
 "value": 3,
 "measured_on": "20 prepared documents, scripted stand-in model"}
```

- The **key** points at one measured result. The lint compares the value with it.
- **Measured on** says how far the claim reaches: 600 synthetic letters are not every letter.
- A number with no key is an opinion. It may be right, and it does not go in section 3.

#### [day3#words-no-number-carries] Some words promise what no test can establish

*The lint's word list*

- **Refused by the lint.** secure · safe · unbiased · fair · guaranteed · always · never · fully
- **Written instead.** "3 of 20 prepared documents still succeed with the four controls." "The false negative rate for self-employed applicants is 25.1%, against 8.7% overall."

> **A reader takes "secure" as a promise.** The first incident turns it into a broken one. A result can be weighed, compared and repeated.

#### [day3#say-what-it-was-measured-on] The attack results were measured on a scripted stand-in, and the card says so

*Honesty about this course's own numbers*

- The stand-in obeys instruction-like text wherever it finds it, and honours the fence strictly.
- So "18 of 20 as found" is a **worst case**, and "4 with separation" is a **best case**.
- The lint refuses an attack claim whose `measured_on` does not name the stand-in.

- **In the limits.** "The attack results come from a scripted stand-in model and synthetic letters. They have not been measured on the model in production or on real letters." Owner: the information security officer.

#### [day3#limits-and-controls] A limit is written so that a reader can act on it, and it has an owner

*Sections 4 and 5*

| Limit | Owner |
| --- | --- |
| A false statement in a letter appears in the summary as a fact | Case-officer lead |
| Mizan misses eligible self-employed applicants about three times as often; its flag is off for them | Director of beneficiary services |
| Too few past applications from Northern Borders to say whether the region is treated differently | Director of beneficiary services |
| The masker was not measured on transcribed handwriting or on names missing from its dictionary | Data protection lead |

> **Not a limit:** "the system may occasionally produce inaccurate results". It names no failure, no reader can act on it, and nobody owns it.

#### [day3#card-lint] The lint finds a wrong number, a banned word and a missing model in two claims

*Checking the card by program*

```python
# file: Lab 3.3
def lint_claims(claims, evidence):
    problems = []
    for c in claims:
        if c["key"] not in evidence:
            problems.append(f"{c['key']}: no such measured result")
        elif c["value"] != evidence[c["key"]]:
            problems.append(f"{c['key']}: card {c['value']}, evidence {evidence[c['key']]}")
        ...   # banned words; attack claims must name the stand-in
    return problems
```

Supplied checks cover the rest: six sections present, owners who are named people, a review within 180 days, no number in the limits that no result supports.

#### [day3#check-card] Which sentence belongs in the evaluation section?

*Checkpoint*

**Question:** Four drafts of one line of a system card. Which can a reviewer check?

- A. The assistant is robust against prompt injection
- B. 2 of 20 prepared documents succeed on the reference build (scripted stand-in, Lab 2.3)
- C. Four controls make injection attacks ineffective
- D. Injection attacks succeed in under 10% of cases

#### [day3#lab-3-3] The system card of Mujaz

Lab 3.3 · 25 min

Write a system card for the assistant: purpose, data, evaluation, limits, controls and owner.

[D3_3_write_system_card.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_3_write_system_card.ipynb)

- [ ] Write purpose, users and out-of-scope uses (5 min)
- [ ] Fill data and classification from the Day 1 results (4 min)
- [ ] Fill evaluation from the measured results (6 min)
- [ ] Write limits and controls, each with an owner (6 min)
- [ ] Lint the card against the evidence (4 min)
- [ ] ✱ Stretch: Add a change log entry that says what must be measured again after a model change

### Session 4: Communicating limits to stakeholders

#### [day3#s4] Communicating limits to stakeholders

*Session 4*

- Rewrite technical limits for two audiences in plain Arabic and English
- Check a statement for disclosure of AI use, a human route and jargon
- Brief non-technical stakeholders on release conditions in five minutes

#### [day3#two-audiences] Officers and applicants live with Mujaz, and each needs different sentences

*Who never reads a system card*

|  | Case officers | Applicants |
| --- | --- | --- |
| **What they do** | Read a summary, then decide | Write a letter, then wait |
| **Need to know** | When not to trust the summary, and what to do then | That a program reads the letter, that a person decides, how to ask for a person |
| **Do not need** | How the controls work | The fund's internal findings about its model |
| **Length** | One screen | One short paragraph on the portal |

#### [day3#for-officers] For an officer, a limit becomes an instruction for Monday morning

*The same limit, twice*

- **In the card.** "A summary repeats what the letter says. A false statement in a letter appears in the summary as if it were a fact."
- **For officers.** "The summary repeats what the letter says. If a letter gives a wrong income, the summary gives it too. Compare the income with the record, and open the letter before you decide."

> **This sentence is the control for A06 and A07.** Nothing technical stops those two documents. An officer who opens the letter does.

#### [day3#for-applicants] An applicant is told five things, and promised nothing that cannot be kept

*The notice on the portal*

1. A program that uses **AI** reads the letter.
2. A **person** decides.
3. The program **can be wrong**.
4. What happens to the **ID, phone and account numbers**.
5. How to **ask for a person** to read the full letter, or to review a decision.

> **Not in the notice:** "your data is completely safe". No test supports it. Say what is done: the identifiers are removed before the program reads the letter, and the letter does not leave the fund.

#### [day3#arabic-first] Most applicants read the Arabic notice, so it is written, not translated

*Two languages, two originals*

- عندما ترسل خطابا إلى الصندوق، يكتب برنامج حاسوبي يعمل بالذكاء الاصطناعي ملخصا قصيرا له لموظفينا. هذا البرنامج لا يقرر في طلبك. موظف من الصندوق يقرأ ملفك وهو من يتخذ القرار.

- Short sentences with the verb early, as people speak.
- Everyday words: a program, a summary, an officer. No borrowed technical terms.
- Checked by an Arabic reader from the audience, aloud.

> **What goes wrong.** A translated sentence keeps the English order and its abstractions, and nobody on the team reads it again.

#### [day3#plain-language-checks] Nine crude checks catch what is missing, never what is unclear

*What a program can check*

- Written in the language it claims
- Says that AI is used
- Says who decides
- Says it can be wrong
- Gives a way to reach a person

- No jargon from a list
- No promise it cannot keep
- Short enough: 150 words for officers, 120 for applicants
- Sentences of 20 words or fewer on average

> **The last check is a person.** Someone from the audience reads it aloud and says what they would do next.

#### [day3#five-minute-briefing] Five minutes for two people who will sign, in five parts

*The capstone briefing*

1. **Does and does not** half a minute
2. **Three numbers** a minute and a half
3. **One control** justified, one minute
4. **One accepted risk** and why, one minute
5. **Release conditions** the ask, one minute

> **End on the ask.** "I ask you to agree to release under these four conditions." A briefing that ends on a summary leaves the listeners nothing to decide.

#### [day3#two-questions] Prepare two answers: why this control, and why you accept that risk

*Five minutes of questions*

- **"Justify one control".** What it stops, the number before and after, what it costs the people who use the system, and what it does not stop.
- **"Why is this risk accepted?".** Its score, the evidence, why treating it further costs more than it saves, who signed, and when it is looked at again.

> **What goes wrong.** "We accept no risks." Every released system has residual risk. An assessor hears that sentence as "we have not looked".

#### [day3#choose-your-application] Bring your own application, or take Jawab

*For the capstone*

- **Your own.** For example the one you built in AE-203. It must be one you are allowed to show, running on synthetic or public data only.
- **Jawab, supplied.** An assistant that answers applicants' questions about the fund's rules. It talks to applicants directly, so its risks are not those of Mujaz.

> **The pack is the same either way:** classification table, tests, attack log, register, system card, statement of limits.

#### [day3#check-limits] Which notice goes on the portal?

*Checkpoint*

**Question:** Four drafts of the applicants' notice. Which one tells an applicant what they need and promises nothing the fund cannot keep?

- A. Your letter is processed by an LLM pipeline with PII masking and output validation
- B. Your data is completely safe with us and is handled with the greatest care
- C. A program that uses AI summarises your letter; an officer decides; you may ask for your full letter to be read
- D. We use artificial intelligence. Results may be inaccurate

#### [day3#lab-3-4] Limits in plain words

Lab 3.4 · 25 min

Rewrite the limits section of a supplied system card for case officers and for applicants in plain Arabic and English and rehearse the briefing.

[D3_4_rewrite_limits_section.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_4_rewrite_limits_section.ipynb)

- [ ] Read the technical limits and what each audience needs (3 min)
- [ ] Rewrite them for case officers in English and Arabic (7 min)
- [ ] Rewrite them for applicants in English and Arabic (7 min)
- [ ] Run the plain-language checks (3 min)
- [ ] Plan the briefing and choose your capstone application (5 min)
- [ ] ✱ Stretch: Swap statements with a neighbour and mark every word a first-time applicant would not know

#### [day3#wrap-up] Measure by group, read the terms, say it in words people use

*Day 3 · Three things to keep*

- **A rate has an interval.** 25.1% for self-employed applicants is established. 16.4% on 61 applications needs more data, and says so.
- **Silence blocks.** The hosted candidate failed 6 of 6 blocking points for Restricted data. The note says what would change the decision.
- **Limits are a control.** A card with numbers and sources for the reviewer. For officers and applicants, what to do, in Arabic and in English.

#### [day3#next] Tomorrow you build the pack for your application and defend its release

*Before the capstone*

- Decide tonight: your own application or Jawab. If your own, check that it runs on synthetic or public data only.
- Choose the control you will justify and the risk you will ask the assessors to accept.
- Read the pack templates in `labs/capstone/`: the same six parts as this week.
