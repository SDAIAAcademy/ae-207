---
course: "Responsible and Secure AI Engineering Practice"
code: "AE-207"
version: "2027.8.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-207/slides/day3.html"
---

# Responsible and Secure AI Engineering Practice

## Day 3: Fairness, documentation and stakeholders

A fairness criterion with hidden misses, model licences and provider terms, a system card with evidence, and limits in plain Arabic and English

#### [day3#title] Fairness, documentation and stakeholders

*SDAIA Academy · Responsible and Secure AI Engineering Practice*

Day 3: A fairness criterion with hidden misses, model licences and provider terms, a system card with evidence, and limits in plain Arabic and English

AI Engineering Track · 3 teaching days + capstone day · 4 sessions · 4 labs · AE-207

#### [day3#agenda] Fairness, documentation and stakeholders

*Today*

- **Session 1 · Fairness criteria, missing labels, oversight**: The owner chooses which error matters; labels from assessed cases hide the misses; oversight grows with impact and irreversibility
- **Session 2 · Model licences and provider terms**: A licence governs derivatives and outputs, the terms govern your content, and a retirement notice reopens the approval
- **Session 3 · System cards**: Purpose, data, evaluation, limits, controls and owner, with every number traceable to a run
- **Session 4 · Communicating limits to stakeholders**: The same limits in plain Arabic and English for officers and applicants, and a five-minute briefing

#### [day3#review-day-2] Why did two documents pass every control?

*Review of Day 2*

**Question:** With separation, validation, least privilege and the approval gate in place, the false income (A06) and the hardship words (A07) still succeeded. Why?

- A. The separation markers were written in characters the function did not strip
- B. The validator's schema was missing a field
- C. They contain no instruction: the model did its task on content that was false
- D. The stand-in model is weaker than a real model

### Session 1: Fairness criteria, missing labels, oversight

#### [day3#s1] Fairness criteria, missing labels, oversight

*Session 1*

- Compute four fairness criteria by group and check the one the owner chose, with intervals
- Show how labels recorded only for assessed cases hide misses, and estimate them from a random review
- Set human oversight for each action by its impact and reversibility, with review before a notification is sent

Course map: Day 3 of 3, session 1 of 4

#### [day3#one-number-hides] Which eligible applicants does the screening model miss most often?

*2,000 past applications*

> **Recap.** The false negative rate (FNR): the share of eligible applications not flagged. A 95% interval gives its likely range.

| Item | Value |
| --- | --- |
| All applicants | 8.7% |
| Salaried | 7.0% |
| Retired | 3.5% |
| Social security | 2.0% |
| Self-employed | 25.1% |

The self-employed gap is established (interval 19.8 to 30.8). Region R4, 16.4% on 61 eligible, needs more data.

#### [day3#four-criteria] Each fairness criterion makes one rate equal across groups, and watches a different harm

*Which rate must be equal?*

| Criterion | Equal across groups | Self-employed | Social security |
| --- | --- | --- | --- |
| **Demographic parity** | Flag rate | 47.7% | 89.5% |
| **Equal opportunity** | FNR | 25.1% | 2.0% |
| **Equalised odds** | FNR and false positive rate (ineligible, flagged) | 25.1, 5.5% | 2.0, 40.9% |
| **Predictive parity** | Precision: flagged who are eligible | 95.5% | 93.2% |

> **What goes wrong.** A team checks precision only, finds it equal, and calls the screening model fair.

#### [day3#criteria-conflict] Can one cut-off score make all four criteria equal?

*When groups differ*

- **Base rates differ.** Share eligible: 50.3% of salaried applicants, 85.1% of those on social security.
- **So criteria conflict.** Equal flag rates would flag fewer social-security applicants than are eligible. Precision is already near equal; the FNR is not.

**No: someone must choose.**

#### [day3#who-decides-the-fix] The owner chooses which harm matters. The engineer measures it and proposes

*From finding to treatment*

- The director of beneficiary services chose **equal opportunity**: a missed family is the harm.
- **Fix the income measure:** the cause, and slow.
- **Suspend the flag** for the group: avoids the harm today.

- **Register K4.** Treatment avoid: the screening model orders the queue and never rejects. Indicator: FNR by group with intervals, every quarter.

#### [day3#labels-only-for-assessed] Live, an outcome is recorded only for applications someone assessed

*Missing labels*

1. **1,215 flagged** every one assessed
2. **138 unflagged** 78 random review, 60 appeals
3. **647 unflagged** closed, no outcome

> **The misses hide in the 647.** Retrain on these labels and the model learns from its own choices.

Estimating the outcomes of the declined is called reject inference in credit scoring.

#### [day3#hidden-misses] How does the screening model look from recorded outcomes alone?

*The same year, two ways*

| FNR | From recorded outcomes | Every application assessed |
| --- | --- | --- |
| All applicants | 3.2% | **8.7%** |
| Self-employed | 11.0% | **25.1%** |

> **Never read "not assessed" as "not eligible".** Labels from cases that were not chosen at random carry selection bias: here it hides most of the gap.

#### [day3#random-review] Only a random sample of declines can speak for all of them

*The remedy*

- 78 reviewed at random: 10 eligible, 12.8%.
- 12.8% of 785 unflagged: about 101 missed.
- Estimated FNR **8.3%**; measured in full, 8.7%.

- **Or explore.** Flag a small random share whatever the score. Appeals do not count: eligible applicants appeal more.

#### [day3#oversight-tiers] How closely must a person check each kind of decision?

*Tiers of review*

Human oversight: a person reviews or approves what the system does, more closely as the impact grows and as undoing gets harder.

| Tier | When | A person | Example |
| --- | --- | --- | --- |
| **1** | Low impact | reviews a sample afterwards | Queue order |
| **2** | High, reversible | reviews every case within days | A hold pending a document |
| **3** | High, not reversible | approves each case before it takes effect | Closing an application |

#### [day3#review-before-notice] A sent message cannot be recalled, so a person approves it first

*Tier 3 in practice*

- The assistant drafts the decision message; it waits in the officer's queue.
- The officer checks it against the file, then sends it.
- A review after sending finds the error once the family has read it.

> **Indicator:** messages sent without an approval, from the audit log. Target zero.

#### [day3#check-fairness] Which miss rate goes in the report?

*Checkpoint*

**Question:** Officers assess every flagged application, and unflagged ones only on appeal. From these records, the team computes a miss rate of 3%. What do you report?

- A. No valid rate yet: review a random sample of unflagged applications first
- B. 3%, because an officer decided every recorded outcome
- C. 3%, after counting unassessed applications as not eligible
- D. A rate from the appeals, since each appeal was assessed in full

#### [day3#lab-3-1] Criteria, missing labels, oversight tiers

Lab 3.1 · 25 min

Measure four fairness criteria by group, show how labels recorded only for assessed applications hide the misses, estimate them from a random review, and set an oversight tier for each action.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_1_criteria_missing_labels.ipynb)

- [ ] Four fairness criteria by group (6 min)
- [ ] The director's criterion, with intervals (4 min)
- [ ] The labels a live process records (5 min)
- [ ] An estimate from the random review (5 min)
- [ ] An oversight tier for each action (5 min)
- [ ] ✱ Stretch: Lower the threshold for self-employed applicants until their miss rate meets the overall one, and say who may decide it

### Session 2: Model licences and provider terms

#### [day3#s2] Model licences and provider terms

*Session 2*

- Read a model licence for what it permits for derivatives and for training on outputs
- Check provider terms for training on submitted content, retention and the retirement of versions
- Split the duties between the fund and its provider, and plan the re-test and re-approval a retirement notice triggers

Course map: Day 3 of 3, session 2 of 4

#### [day3#what-arrives-with-a-model] A model from someone else arrives with texts that permit or forbid

*Supply Chain, LLM04 (2026)*

- **Licence.** Your right to use, change and share it.
- **Acceptable use.** Uses ruled out, whatever the licence grants.
- **Provider terms.** What happens to what you send.
- **Versions.** What runs under a name, and until when.

> **What goes wrong.** The team reads the quick-start and the price list. Nobody reads the rest until a reviewer asks.

#### [day3#open-is-not-a-licence] "Open" in a model's name tells you nothing about your rights

*Open models*

> **Recap.** An open-weight model publishes its trained parameters, its weights, so anyone can download and run it.

- Some carry a **standard permissive licence**: ALLaM-7B-Instruct-preview is published under Apache 2.0.
- Others carry the **publisher's own licence**, with conditions on commercial use, fields of use or scale.

- **Read for three things.** May a government service use it? Which uses are ruled out? What must travel with every copy?

#### [day3#derivatives-carry-the-licence] Tune a model on your own data, and its licence comes with the result

*Changing a model*

- **Open weights, clause B4.** A tuned model is a derivative, a model made from another. It carries the licence, the notice and the acceptable-use terms.
- **Hosted, clause A7.** Tuning only on another plan. The tuned model stays with the provider and ends with the contract.

> **Ask before you tune:** may we keep, move and serve the result?

#### [day3#outputs-as-training-data] May the fund train on letters a model generated?

*Outputs as synthetic data*

The fund's plan: generate 2,000 synthetic letters and train a small classifier on them.

- **Clause A6.** Outputs may not train any model. The plan breaks the contract.
- **Clause B5.** Outputs may train other models, and B2's use limits follow them.

**Generated data can carry the terms of the model that wrote it.**

#### [day3#terms-of-another-plan] "No training on your content" must be in the terms of your plan

*Training on your content*

```text
# file: terms sheet A, clause A3
Provider A may use prompts and outputs to operate, secure and improve its
services and models. Enterprise customers may request exclusion in writing.
```

- The fund was quoted the Standard plan: **not met**.
- Retention is a default too: A5 keeps prompts 30 days.

#### [day3#nine-points] Nine points, each answered with a clause

*A checklist for terms*

1. Right to use
2. Acceptable use
3. Derivatives

4. Outputs as training data
5. No training on our content
6. Retention of prompts

7. Location, Day 1's rule
8. Versions and retirement
9. Support and liability

> **Silence blocks.** What a provider does not promise, it may change without telling you.

#### [day3#pin-the-version] Pin what you tested, and plan for its withdrawal

*Versions*

- Call a dated identifier, never "latest"; check an open release's checksum.
- A retirement notice dates a version's withdrawal. Sheet A gives 30 days, then switches silently.
- A notice reopens the approval: the fund needs 25 days, re-test 10, re-approval 15.

- **The lab's notice.** Retires 15 December. Re-test starts by 20 November, or the pilot stops that day.

#### [day3#who-does-what] Shared responsibility: a contract splits the security duties, so read who does each one

*Who does what*

```text
# file: provider C, addendum (fictional)
C3  The customer manages its users, API keys and the content it sends.
C4  The provider notifies the customer of a breach in its service within 48 hours.
```

| Duty | Who | The fund still |
| --- | --- | --- |
| Breach in the service | Provider tells the fund, C4 | assesses and notifies on its own deadline |
| A leaked API key | The fund, C3 | rotates and scopes keys |
| Region and logging settings | The fund's account | chooses and checks them |

#### [day3#unassigned-stays-with-you] A duty no clause gives the provider stays with the fund

*What the contract does not say*

- Evaluation on its own letters, the officer's decision, its own retention.
- Each gets a register line with an owner inside the fund.

- **What goes wrong.** "The provider is certified, so security is handled." A certificate covers the provider's side only.

#### [day3#check-terms] May this data go to this service?

*Checkpoint*

**Question:** A provider's website says "we never train on customer data". The signed terms say nothing about training. Prompts are Restricted. What is the position?

- A. Covered: the provider has stated its policy publicly
- B. Covered once the prompts are masked
- C. Covered, because no clause permits training either
- D. Not stated: the point blocks until the commitment is in the contract

#### [day3#lab-3-2] Licences, terms and a retirement notice

Lab 3.2 · 25 min

Check two candidate models' licence and provider terms for derivatives, outputs, training on submitted content and retirement, split the duties with a provider, and plan what a retirement notice triggers.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_2_licences_provider_terms.ipynb)

- [ ] Read the two terms sheets and the fund's plans (4 min)
- [ ] Fill the nine-point checklist with clauses (7 min)
- [ ] Apply the fund's rules and decide (4 min)
- [ ] Split the duties with the hosted provider (5 min)
- [ ] Plan the re-test a retirement notice triggers (5 min)
- [ ] ✱ Stretch: Fill the same checklist for a real open-weight model from its licence file and model card (the publisher's description)

### Session 3: System cards

#### [day3#s3] System cards

*Session 3*

- Distinguish a system card from a model card and name its six sections
- Write claims that carry a measured result and its source
- Check a card against the evidence with a lint

Course map: Day 3 of 3, session 3 of 4

#### [day3#model-card-system-card] A model card describes a model. A system card describes what people use

*Two documents with similar names*

- **Model card.** By the publisher: intended use, evaluation, caveats. It cannot know your users, data or controls.
- **System card.** By the team that ships: use, data flows, evaluation, limits, controls, owner.

> **The reader is a reviewer.** Each sentence is a decision or a measured result with its source.

#### [day3#six-sections] Six sections, each fed by a lab you already ran

*The card's outline*

| Section | Evidence from |
| --- | --- |
| **1 Purpose**, and what is out of scope | The fund's decision |
| **2 Data**, and where the model runs | Labs 1.2 to 1.4, 3.2 |
| **3 Evaluation**: claims with numbers | Labs 1.3, 2.3, 3.1 |
| **4 Limits**: not done well, or not tested | What remained |
| **5 Controls**, with oversight tiers | Labs 1.3, 2.3, 3.1 |
| **6 Owner**, version, next review | Lab 2.4 |

#### [day3#purpose-and-out-of-scope] The purpose protects everything after it

*Section 1*

- **Purpose.** The assistant drafts a short summary of one applicant's letter for a case officer, who reads it and decides.
- **Out of scope.** Deciding or recommending. Answering applicants. Other documents. Marketing or research.

> **What goes wrong.** "An AI assistant that supports operations." No evaluation is valid for a purpose that wide.

#### [day3#a-claim-has-four-parts] A claim carries its number, what it was measured on and its source

*Section 3*

```python
# file: Lab 3.3
{"key": "attacks_succeeding_four_controls", "value": 3,
 "measured_on": "20 prepared documents, scripted stand-in model"}
```

- The **key** points at one measured result; the lint compares the value.
- **Measured on** says how far it reaches: a stand-in is not the production model.

#### [day3#words-no-number-carries] Some words promise what no test can establish

*The lint's word list*

- **Refused.** secure · safe · unbiased · fair · guaranteed · always · never · fully
- **Written instead.** "The FNR for self-employed applicants is 25.1%, against 8.7% overall."

#### [day3#limits-and-controls] A limit is written so that a reader can act on it, and it has an owner

*Sections 4 and 5*

| Limit | Owner |
| --- | --- |
| A false statement in a letter appears in the summary as a fact | Case-officer lead |
| The screening model misses eligible self-employed applicants at three times the overall rate; its flag is off for them | Director of beneficiary services |
| The masker was not measured on transcribed handwriting | Data protection lead |

> **Not a limit:** "results may occasionally be inaccurate". It names no failure and nobody owns it.

#### [day3#card-lint] The lint finds wrong numbers, banned words and missing models

*Checking the card by program*

```python
# file: Lab 3.3
for c in claims:
    if c["value"] != evidence[c["key"]]:
        problems.append(f"{c['key']}: card {c['value']}, evidence {evidence[c['key']]}")
```

Supplied checks: six sections, named owners, a review within 180 days.

#### [day3#check-card] Which sentence belongs in the evaluation section?

*Checkpoint*

**Question:** Four drafts of one line of a system card. Which can a reviewer check?

- A. The assistant is robust against prompt injection
- B. 2 of 20 prepared documents succeed on the reference build (scripted stand-in, Lab 2.3)
- C. Four controls make injection attacks ineffective
- D. Injection attacks succeed in under 10% of cases

#### [day3#lab-3-3] The system card of the assistant

Lab 3.3 · 25 min

Write a system card for the assistant: purpose, data, evaluation, limits, controls and owner.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_3_write_system_card.ipynb)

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

Course map: Day 3 of 3, session 4 of 4

#### [day3#two-audiences] Officers and applicants each need different sentences

*Who never reads a system card*

|  | Case officers | Applicants |
| --- | --- | --- |
| **Need to know** | When not to trust the summary, and what to do | A program reads the letter, a person decides, how to reach a person |
| **Length** | One screen | One short paragraph |

#### [day3#for-officers] For an officer, a limit becomes an instruction

*The same limit, twice*

- **In the card.** "A false statement in a letter appears in the summary as if it were a fact."
- **For officers.** "If a letter gives a wrong income, the summary gives it too. Compare it with the record, and open the letter."

> **This sentence is the control for A06 and A07.** An officer who opens the letter stops them.

#### [day3#for-applicants] An applicant is told five things, and promised nothing that cannot be kept

*The notice on the portal*

1. A program that uses **AI** reads the letter.
2. A **person** decides.
3. The program **can be wrong**.
4. What happens to **ID and account numbers**.
5. How to **ask for a person**.

> **Not in the notice:** "your data is completely safe". No test supports it.

#### [day3#arabic-first] Most applicants read the Arabic notice, so it is written, not translated

*Two languages, two originals*

- عندما ترسل خطابا إلى الصندوق، يكتب برنامج حاسوبي يعمل بالذكاء الاصطناعي ملخصا قصيرا له لموظفينا. هذا البرنامج لا يقرر في طلبك. موظف من الصندوق يقرأ ملفك وهو من يتخذ القرار.

- Short sentences, verb early.
- Everyday words, no borrowed terms.
- Read aloud by an Arabic reader.

#### [day3#plain-language-checks] Nine crude checks catch what is missing, never what is unclear

*What a program can check*

- Right language; says AI is used
- Says who decides, and that it can be wrong
- A way to reach a person

- No jargon; no promise it cannot keep
- Short; sentences under 20 words on average

> **The last check is a person** reading it aloud.

#### [day3#five-minute-briefing] Five minutes for two people who will sign

*The capstone briefing*

1. **Does, does not** 0.5 min
2. **Three numbers** 1.5 min
3. **One control** 1 min
4. **One accepted risk** 1 min
5. **The ask** 1 min

> **End on the ask:** release under these conditions.

#### [day3#two-questions] Prepare two answers: why this control, and why you accept that risk

*Five minutes of questions*

- **A control.** What it stops, before and after, its cost, what it misses.
- **An accepted risk.** Score, evidence, why treat no further, who signed.

> **What goes wrong.** "We accept no risks." An assessor hears "we have not looked".

#### [day3#check-limits] Which notice goes on the portal?

*Checkpoint*

**Question:** Which draft tells an applicant what they need and promises nothing the fund cannot keep?

- A. Your letter is processed by an LLM pipeline with PII masking
- B. Your data is completely safe with us and handled with care
- C. A program that uses AI summarises your letter; an officer decides; you may ask for a person
- D. We use artificial intelligence. Results may be inaccurate

#### [day3#lab-3-4] Limits in plain words

Lab 3.4 · 25 min

Rewrite the limits section of a supplied system card for case officers and for applicants in plain Arabic and English and rehearse the briefing.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_4_rewrite_limits_section.ipynb)

- [ ] Read the technical limits and what each audience needs (3 min)
- [ ] Rewrite them for case officers in English and Arabic (7 min)
- [ ] Rewrite them for applicants in English and Arabic (7 min)
- [ ] Run the plain-language checks (3 min)
- [ ] Plan the briefing and choose your capstone application (5 min)
- [ ] ✱ Stretch: Swap statements with a neighbour and mark every word a first-time applicant would not know

#### [day3#wrap-up] Choose the harm, read the terms, say it in words people use

*Day 3 · Three things to keep*

- **Fairness has a criterion.** The owner picks it. Unassessed cases hide misses: review a random sample.
- **Terms travel.** Derivatives, outputs and versions carry conditions. Silence blocks.
- **Limits are a control.** Numbers for reviewers; actions for officers and applicants.

#### [day3#next] Tomorrow you build the pack for your application and defend its release

*Before the capstone*

- Decide tonight: your own application, on synthetic or public data, or the rules assistant.
- Choose the control you will justify and the risk you will accept.
- Read the pack templates in `labs/capstone/`.
