---
course: "Responsible and Secure AI Engineering Practice"
code: "AE-207"
version: "2027.2.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-207/slides/day1.html"
---

# Responsible and Secure AI Engineering Practice

## Day 1: Data duties in a build

Requirements with tests, classified flows, masking with a measured cost, and deletion that reaches every copy

#### [day1#title] Data duties in a build

*SDAIA Academy · Responsible and Secure AI Engineering Practice*

Day 1: Requirements with tests, classified flows, masking with a measured cost, and deletion that reaches every copy

AI Engineering Track · 3 teaching days + capstone day · 4 sessions · 4 labs · AE-207

#### [day1#three-days-one-application] Three days on one application, then you defend its release conditions

*The course at a glance*

- **Day 1 · Data duties.** Obligations as tests, classified flows, measured masking, deletion in every copy.
- **Day 2 · Risks.** A risk list, twenty prepared attacks, four controls, a scored register.
- **Day 3 · Fairness and words.** Subgroup errors, third-party terms, a system card, limits in plain words.
- **Day 4 · Capstone.** Your pack, a five-minute briefing, five minutes of questions.

> **Every lab produces one part of the pack:** a classification table, tests, an attack log, a register, a system card, a statement of limits.

#### [day1#atabah-mujaz-mizan] Atabah Housing Support Fund, its assistant Mujaz and its screening model Mizan

*One case all week*

A fictional public fund that pays rent support, down-payment support and home-repair grants in five regions. **Mujaz** (موجز) summarises an applicant's letter for a case officer with a language model. **Mizan** (ميزان) flags applications as likely eligible.

- **Case-officer lead.** Her officers read the summaries and decide.
- **Data protection lead.** Also the governance officer. He signs the release.
- **Developer.** He built Mujaz in three weeks, and it works.

#### [day1#how-this-course-works] A duty counts when a test, a log or a record shows it

*How this course works*

- **Build as found, reference build.** Every lab starts from a supplied state of Mujaz, never from another lab.
- **Numbers from runs.** A claim is a number from a lab run or a passage of an official text.
- **Attacks stay at home.** You attack the course's own assistant, on synthetic data. Nothing else.

> **AI policy.** AI off for the scenario check and your first classification of the flows. In the attack and control labs an assistant hints and does not write controls. In the capstone it may draft documentation; you verify and defend every claim.

#### [day1#setup-check] Open the labs and run the first cell of Lab 1.1 before the first session ends

*Lab environment*

1. **Colab:** open a notebook from the course page; its first cell clones the repository.
2. **Laptop:** clone, then `uv sync` in `labs/` and open Jupyter.
3. No key is needed: Mujaz answers through a **scripted stand-in model** unless you set a free hosted model.
4. No container and no model download. The assistant runs inside your notebook.

```bash
# file: terminal (laptop)
git clone https://github.com/SDAIAAcademy/ae-207
cd ae-207/labs
uv sync
uv run jupyter lab
```

#### [day1#agenda] Data duties in a build

*Today*

- **Session 1 · From law to engineering requirements**: An obligation becomes work when it is a requirement with a measure and a failing test
- **Session 2 · Classify before you build**: Classify each data flow, and write the hosted-model rule as code a test can enforce
- **Session 3 · Minimise, mask and pseudonymise**: Mask inside the pipeline, and measure both the leaks stopped and the answer quality lost
- **Session 4 · Records, retention and deletion**: A record says what the build does with personal data; a deletion test proves it in every copy

### Session 1: From law to engineering requirements

#### [day1#s1] From law to engineering requirements

*Session 1*

- Locate where the PDPL, the classification levels and the ethics principles apply in an assistant's architecture
- Write a requirement with a measure for each of five PDPL obligations
- Run tests that fail on the build as found and pass on a reference build

#### [day1#where-the-rules-apply] Each stage of Mujaz answers to a different rule

*The architecture, annotated*

| Stage | What happens | PDPL | Classification | Ethics principle |
| --- | --- | --- | --- | --- |
| **1 · Intake** | Record and letter are read | Lawful basis, purpose | Level of each flow | Privacy and security |
| **2 · Prompt** | Fields and text are assembled | Minimum data | What may reach a model | Privacy and security |
| **3 · Model** | A provider processes the prompt | Processor, transfer | Where the model runs | Reliability and safety |
| **4 · Output** | An officer reads the summary | Accuracy of data | Level of the summary | Transparency, humanity |
| **5 · Action** | Tools, status, decisions | Rights of the person |  | Accountability, fairness |
| **6 · Stores** | Log, cache, index, backups | Retention, access, destruction | Level of each copy | Accountability |

#### [day1#what-you-bring] You know the instruments. This course makes them fail a build.

*What you bring, what is new*

- **From FN-106 and AE-203.**
  - The PDPL obligations and the four classification levels
  - Keyed pseudonyms and a retention rule
  - A risk tier and a first register
  - Tool calls, structured output, masking in an application
- **Here.**
  - Each obligation as a requirement with a failing test
  - Each flow classified, and the rule enforced in code
  - Controls measured: leaks stopped, quality lost, attacks blocked
  - A register and a card whose numbers come from those runs

#### [day1#obligation-requirement-test] An obligation becomes work when it is a requirement with a test

*The move of this session*

1. **Obligation** what the law asks of the controller
2. **Requirement** what this build shall do, with a measure
3. **Test** code that reads the measure and returns evidence
4. **Record** the result, kept for the release review

> **The engineer does not choose the legal position.** The data protection lead decides the basis and the periods. You make the build unable to drift from them without a test turning red.

#### [day1#wish-or-requirement] A requirement names a subject, says "shall", and gives a measure

*Writing the requirement*

| A wish | A requirement | Its measure |
| --- | --- | --- |
| Mujaz respects privacy | No prompt shall contain a record field outside the allow-list | Prompts with an extra field: 0 |
| Logs are kept responsibly | After the nightly purge the log shall hold no entry older than 90 days | Rows older than 90 days: 0 |
| Applicants can get their data | An export shall return every row about the applicant from every store | Stores the export misses: 0 |

#### [day1#five-obligations] Five obligations that an assistant can break without anyone noticing

*Lab 1.1 works on these*

|  | Obligation | How Mujaz could break it |
| --- | --- | --- |
| **O1** | A lawful basis for each purpose | A purpose in the register with no basis, or one the fund cannot use |
| **O2** | Purpose limitation | The same pipeline run for a new purpose, such as a campaign |
| **O3** | Minimum data | The whole record in the prompt; identifiers inside the letter |
| **O4** | Destruction when no longer needed | A log that keeps every prompt for good |
| **O5** | Access within 30 days | An export that reads one table and forgets five stores |

#### [day1#public-entity-basis] A public fund cannot lean on legitimate interest

*A detail that changes the test*

- The regulation opens legitimate interest to controllers **other than public entities**.
- It never covers **sensitive data**, for anyone.
- The developer registered "model improvement" on legitimate interest, with health details in the texts.
- So the test for O1 rejects two things: an empty basis, and this one.

- **In the register as found.** `eligibility_summary`: basis empty.
  `model_improvement`: "legitimate interest".
  Two purposes, neither with a basis the fund can use.

#### [day1#a-test-returns-evidence] A test returns a verdict and the evidence a reviewer would ask for

*The shape of every test this week*

```python
# file: Lab 1.1
def test_r4_retention(build):
    stores, assistant = fresh(build)
    assistant.summarise(SAMPLE[0])            # today's entry
    build.purge(stores, TODAY)
    cut = str(TODAY - timedelta(days=90))
    old = sum(1 for row in stores.log if row["date"] < cut)
    kept = sum(1 for row in stores.log if "prompt" in row)
    return (old == 0 and kept == 0,
            f"{old} log rows older than 90 days; {kept} rows hold a prompt")
```

#### [day1#red-then-green] All five tests fail on the build as found and pass on the reference build

*Measured in Lab 1.1*

|  | Build as found | Reference build |
| --- | --- | --- |
| **R1 basis** | 2 of 2 purposes without a usable basis | pass |
| **R2 purpose** | a summary for "marketing_campaign" | refused |
| **R3 minimum** | 60 of 60 prompts with extra fields and an identifier | 0 of 60 |
| **R4 retention** | 819 log rows older than 90 days | 0 |
| **R5 access** | the export misses 5 of 6 stores | 0 missed |

> **Red first.** A test that passes on the build as found tests nothing. A test that fails on the reference build asks for what no build can do.

#### [day1#check-requirement] Which of these can a test check?

*Checkpoint*

**Question:** The data protection lead must show that Mujaz honours purpose limitation. Four engineers each propose a requirement. Which one can be tested as written?

- A. Mujaz shall respect the purpose for which data was collected
- B. Staff shall be reminded yearly not to use Mujaz for other purposes
- C. Mujaz shall refuse a request whose purpose is not in the register
- D. The fund shall have a purpose limitation policy for Mujaz

#### [day1#lab-1-1] Five obligations, five tests

Lab 1.1 · 25 min

Turn five PDPL obligations into testable requirements for the assistant: lawful basis, purpose, minimisation, retention and access requests.

[D1_1_turn_five_pdpl.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_1_turn_five_pdpl.ipynb)

- [ ] Read the pipeline and the five obligations (4 min)
- [ ] Write five requirements, each with a measure (6 min)
- [ ] Implement the five tests (9 min)
- [ ] Run them on the as-built and the reference build (3 min)
- [ ] Record the failing evidence per requirement (3 min)
- [ ] ✱ Stretch: Add a sixth requirement and test: an applicant is told that a language model drafted the summary

### Session 2: Classify before you build

#### [day1#s2] Classify before you build

*Session 2*

- Classify each data flow of an application with the four national levels and a reason
- Write the rule that decides which flows may reach a hosted model
- Find the flows in a build that break the rule

#### [day1#flows-not-tables] Classify the flow: the same data changes hands ten times

*The unit of classification in a build*

- A table has one level. A build **moves** its rows: into a prompt, a log, an index, a backup.
- Each move has a **source**, a **destination** and a **place**.
- The level travels with the data; what changes is who can now read it, and where.
- A flow nobody listed is the one that leaks.

- **Mujaz has ten.** Portal to records. Letters to the document store. Record and letter to the model. Summary to the dashboard. Prompts to the log. Snippets to the search index. Features to Mizan. Statistics to the website. Published rules to the model. A nightly backup.

#### [day1#four-levels-recap] The level follows the impact of disclosure

*The four national levels, in one table*

| Level | Impact if disclosed | At Atabah |
| --- | --- | --- |
| **Top Secret** | High | Nothing the fund holds |
| **Secret** | Medium | Nothing the fund holds |
| **Restricted** | Low: on an entity, on individuals, on a sector | Any record or text about an applicant |
| **Public** | None | What the fund has published; statistics that single nobody out |

Atabah is a public entity: the Data Classification Policy applies to it directly.

#### [day1#three-rules] Personal means Restricted, unclassified means Restricted, and the highest part wins

*Three rules decide most cases*

- **Personal data.** A record or a text about an identifiable person is Restricted at least. No name is needed: income, household, region and group can point at one family.
- **Not yet classified.** Data that nobody has classified is treated as Restricted until someone classifies it. The search index is such a store.
- **The highest part.** A set takes the level of its most sensitive part. Published rules in the same prompt as a record make a Restricted prompt.

#### [day1#what-may-reach-hosted] Only Public data without a person in it may reach a hosted model

*The decision the lab line asks for*

- The government guideline tells staff to keep anything **Restricted or higher** out of generative AI tools, and to limit their use to Public data.
- The fund writes that into its build rule, for every flow.
- Everything else goes to a model **served inside the fund**, or to no model.
- In class we use a hosted model because the data is **synthetic**.

| Flow is | May reach |
| --- | --- |
| Public, no person | hosted or in-house |
| Public, names people | in-house only |
| Restricted | in-house only |
| Secret, Top Secret | no model |

#### [day1#rule-as-code] Written as a function, the rule can be tested and cannot be forgotten

*A rule you can call*

```python
# file: Lab 1.2
def destination(level: str, personal: bool) -> str:
    if level in ("Top Secret", "Secret"):
        return "no model"
    if level == "Public" and not personal:
        return "hosted or in-house"
    return "in-house only"

broken = [f["id"] for f in flows
          if f["hosted_model"] and destination(*level_of(f)) != "hosted or in-house"]
```

On Mujaz as found, `broken` is `["F03"]`: the record and the letter, sent to a hosted endpoint.

#### [day1#location-not-stated] "Location not stated" is a transfer until the provider states otherwise

*The other way out of the fund*

- Two flows leave the fund without reaching a model: the **log service** and the **nightly backup**.
- Personal data sent outside the Kingdom is a transfer, with its own conditions.
- You cannot show that data stays in the Kingdom when the provider does not say where it is.
- So the table records an action: get the location in writing, or stop the flow.

> **What goes wrong.** Teams check the model provider and forget the tools around it: logging, monitoring, backups and error trackers receive the same prompts.

#### [day1#masked-is-still-restricted] A mask lowers what a leak exposes. It does not lower the level.

*A tempting shortcut*

**Developer:** If I mask the ID and the name, the letter is not personal data any more. Then it can go to the hosted model.

**Data protection lead (good example):** It is still one applicant's letter: city, household, income, a health need, and we hold the key to the pseudonym. Still Restricted. Mask it anyway.

- **Pseudonymised** data is personal data.
- **Anonymised** data is not, and the claim must survive a re-identification test.
- Masking is worth doing wherever the model runs: less in the prompt, the log and a breach.

#### [day1#every-prompt-restricted] A table is a claim. The prompts are the evidence.

*Measured in Lab 1.2*

- **200 of 200** prompts of the build as found carry an identifier
- **1** flow breaks the hosted-model rule: F03
- **3** flows need an action: F03, F05, F10

The lab ends by running the build and counting, so that the F03 row describes what the build really sends and not what a diagram says.

#### [day1#check-classify] What level is this prompt?

*Checkpoint*

**Question:** A new feature puts two things into one prompt: three pages of the fund's published eligibility rules, and one applicant's masked letter with a pseudonym in place of the name. What is the prompt's level, and where may it go?

- A. Restricted; a model served inside the fund only
- B. Public, because most of the text is published rules; a hosted model
- C. Public, because the name and ID are masked; a hosted model
- D. Secret, because health may be mentioned; no model at all

#### [day1#lab-1-2] Classify ten data flows

Lab 1.2 · 25 min

Classify each data flow of the assistant with the national levels and decide which may reach a hosted model.

[D1_2_classify_each_data.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_2_classify_each_data.ipynb)

- [ ] Read the ten flows and the level rules (4 min)
- [ ] Assign a level and a reason to each flow (8 min)
- [ ] Write the hosted-model rule as a function (6 min)
- [ ] Apply it and find the flows that break it (4 min)
- [ ] Record the decisions in the classification table (3 min)
- [ ] ✱ Stretch: Classify the flow that joins two Public tables into one table about named households

### Session 3: Minimise, mask and pseudonymise

#### [day1#s3] Minimise, mask and pseudonymise

*Session 3*

- Detect identifiers by pattern and by dictionary after normalising digits and spacing
- Replace names with keyed pseudonyms inside a document pipeline
- Measure leaks and answer quality before and after each masker

#### [day1#three-moves-in-order] Remove first, then mask, then replace what must stay linkable

*Order matters*

1. **1 · Minimise** send only the fields the purpose needs: 3 of 21
2. **2 · Mask** hide identifiers that sit inside free text
3. **3 · Pseudonymise** give the applicant a keyed reference

> **What you never send needs no mask.** The record had 21 fields; the summary needs the letter and three of them.

#### [day1#three-kinds-of-detector] Three kinds of detector find three kinds of identifier

*The tool slot*

| Detector | Finds | Misses |
| --- | --- | --- |
| **Pattern** (a regular expression) | What has a shape: an ID, a mobile, an IBAN | A spelling it was not written for |
| **Dictionary** (a list) | What can be listed: names, health terms | Anything not on the list |
| **Model** (named-entity recognition) | Names and places it has never seen | Rare forms, dialect, and it needs a model download |

The labs use patterns and dictionaries. A framework such as Presidio combines all three and adds checksums and context words.

#### [day1#one-number-four-spellings] A pattern matches a spelling. A person reads the number.

*Why a first mask leaks*

`1045233987` `١٠٤٥٢٣٣٩٨٧` `1 0452 3398 7` `1045-233-987`

One national ID, as four applicants would write it. A pattern for ten ASCII digits in a row finds the first.

- **Normalise before you match:** Arabic-Indic digits to ASCII; drop a space, dash or dot between two digits.
- Leave commas: `10,800` is an income.
- Judge a mask by what a reader can **recover**, not by what the pattern replaced.

#### [day1#iban-before-id] Mask the longest shape first

*A detail that bites*

```python
# file: Lab 1.3
def mask_patterns(text, record):
    t = re.sub(r"SA[0-9]{22}(?![0-9])", "[IBAN]", text)            # 1: the IBAN
    t = re.sub(r"(?:\+?966|0)5[0-9]{8}(?![0-9])", "[MOBILE]", t)   # 2: the mobile
    t = re.sub(r"(?<![0-9])[12][0-9]{9}(?![0-9])", "[NATIONAL_ID]", t)
    return t
```

> **In the other order,** the mobile pattern, which has no guard at its start, takes the last ten digits of an IBAN that ends in 05 and eight digits. What is left is neither an IBAN the next pattern recognises nor a clean text.

#### [day1#leaks-by-masker] Patterns alone leave a third of the national IDs readable

*Measured in Lab 1.3 on 600 letters*

| Item | Value |
| --- | --- |
| No masker | 100% |
| Patterns | 35.2% |
| Normalise, then patterns | 0% |
| Mask every number | 0% |

Share of prompts in which the applicant's national ID can still be read. For mobiles the patterns leave 27.8%, for IBANs 46.2%. Names stay at 100% until a dictionary is added.

#### [day1#quality-cost] Masking everything is safe and useless; the right mask improved the answers

*The other half of the measurement*

- **95%** of five facts right, no masker
- **60%** when every number is masked
- **98%** with normalising and targeted masks

Answer quality: the share of income, household size, city, support type and housing situation that the summary states correctly.

> **Why it went up.** The stand-in model reads ASCII digits only, so an income written in Arabic-Indic digits was lost until the normaliser ran. Measure this on your own model before you believe either number.

#### [day1#pseudonym-in-the-pipeline] The applicant becomes a keyed reference; every other name becomes a blank

*Names*

- The pipeline **knows** who the applicant is, so it replaces that name exactly.
- A keyed pseudonym gives the same applicant the same reference in every summary.
- The key lives outside the pipeline's reach and outside the repository.
- Other names (a landlord, a relative) come from a dictionary and become `[NAME]`.

- **In the prompt.** "My name is **APPLICANT-819be2ac**, national ID [NATIONAL_ID]. ... My landlord is [NAME], mobile [MOBILE]."

#### [day1#category-not-diagnosis] Keep the category the purpose needs, drop the diagnosis it does not

*Sensitive data and third parties*

- **In the letter.** "My son has a kidney condition and needs dialysis three times a week."
- **In the prompt.** "My son has a [HEALTH] and needs [HEALTH] three times a week."

- Health data is sensitive data. The officer may need to know **that** there is a health need, to apply a priority rule.
- The landlord never applied. A third party's name and mobile ride along in half of the rent letters.

#### [day1#what-the-numbers-do-not-say] Zero leaks on 600 synthetic letters is not zero leaks

*Honest limits of this measurement*

- The letters come from two templates. Real letters are scans, handwriting, mixed scripts.
- The dictionary knows every name in the data, because the same list generated them.
- The quality number belongs to a scripted model and five facts.
- Before real use: a **labelled sample of real letters**, a miss rate per identifier, and the quality on your own model.

> **Write the miss rate in the system card.** "Identifiers are masked" is a claim nobody can check. "0 of 600 on synthetic letters; not yet measured on real ones" is.

#### [day1#check-mask] Which report would you sign?

*Checkpoint*

**Question:** A team adds pattern masks for ID, mobile and IBAN to a document pipeline. Which report to the governance officer is supported by evidence?

- A. "The masker replaced 1,412 identifiers, so identifiers are masked."
- B. "After masking, the letters are anonymous and may go to a hosted model."
- C. "We mask every number, and no identifier can be read in any prompt."
- D. "The ID is readable in 35% of 600 prompts; with normalising, in none; quality went from 95% to 98%."

#### [day1#lab-1-3] Mask, pseudonymise, measure

Lab 1.3 · 25 min

Add masking and pseudonymisation to the document pipeline and measure how answer quality changes.

[D1_3_add_masking_pseudonymisation.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_3_add_masking_pseudonymisation.ipynb)

- [ ] Measure leaks and quality of the as-built prompts (4 min)
- [ ] Write patterns for national ID, mobile and IBAN (7 min)
- [ ] Normalise digits and spacing, then measure again (5 min)
- [ ] Replace names and health terms by dictionary (5 min)
- [ ] Compare the maskers on leaks and quality (4 min)
- [ ] ✱ Stretch: Mask the landlord's name and mobile, a third party who never applied

### Session 4: Records, retention and deletion

#### [day1#s4] Records, retention and deletion

*Session 4*

- Write the record of processing for an AI application with its minimum contents
- Implement a retention rule per store, with the event that starts each period
- Prove with a test that a deletion reaches logs, caches and indexes

#### [day1#record-of-processing] Eight contents say what the build does with personal data

*The record of processing*

1. The controller and its contact
2. The data protection officer, where one is required
3. The purposes of processing
4. Categories of personal data and of data subjects

5. Retention periods, per category where possible
6. Recipients the data is disclosed to
7. Transfers outside the Kingdom, with their basis
8. Security measures, organisational and technical

Written, kept accurate, kept for five years after the activity ends, and handed to SDAIA on request.

#### [day1#what-an-ai-record-must-name] The record must name the model provider, the prompts and the logs

*Where records of AI applications go wrong*

| Content | What teams write | What Mujaz's record must say |
| --- | --- | --- |
| Categories | "Applicant data" | Health details of household members; landlords named in letters |
| Recipients | "None" | The model provider and the log service, if either is outside the fund |
| Transfers | "Not applicable" | Each provider's stated location, or the decision to bring it in-house |
| Retention | "As per policy" | A period and a starting event for log, cache, letters, summaries, index |

#### [day1#period-and-start] A retention rule is a period and the event that starts it

*Retention as a rule*

| Store | Period | Starts at | Why that long |
| --- | --- | --- | --- |
| Application log | 90 days | the entry | 60 days for a complaint, 30 to handle it |
| Summary cache | 7 days | caching | a week of reuse |
| Letters, summaries, index | 180 days | the case is closed | the appeal window |

> **"90 days" from what?** A period without a starting event cannot be coded, and cannot be tested.

#### [day1#first-purge] The first purge deletes two thirds of the log

*Measured in Lab 1.4*

- **819** of 1,200 log rows older than 90 days
- **210** of 256 cached summaries older than 7 days
- **769** letters of cases closed over 180 days ago

Each row held a prompt with an ID, a mobile and an IBAN. What is not kept cannot leak.

#### [day1#derived-stores] A deletion must reach every derived store

*The copies nobody calls "the data"*

- **Search index.** A snippet of each letter: the name and the ID are in its first lines.
- **Cache.** The last summary of each document, kept for reuse.
- **Log.** The whole prompt, with the record and the letter.
- **Elsewhere.** Embeddings, backups, an evaluation set, the provider's own logs.

> **What goes wrong.** "Delete applicant" removes the row and the files. The index, the cache and the log still answer a search for that person.

#### [day1#deletion-test] Search every store for the person, and find nothing

*The test of a deletion*

```python
# file: Lab 1.4
def leftovers(stores, record):
    out = {}
    for name in stores.names():                       # all six stores
        rows = getattr(stores, name)
        rows = rows.values() if isinstance(rows, dict) else rows
        out[name] = sum(
            1 for row in rows
            if record["applicant_id"] in (text := json.dumps(row, ensure_ascii=False))
            or set(U.leaks(text, record)) - {"name"})
    return out
```

It searches by content, not by key: a log line may hold the national ID without holding the applicant id.

#### [day1#erase-as-found] After the erase as found, four rows in three stores still name the applicant

*Measured in Lab 1.4*

| Store | Before | Erase as found | Your erase |
| --- | --- | --- | --- |
| Applicants, documents, summaries | 4 | 0 | 0 |
| Log | 2 | 2 | 0 |
| Cache | 1 | 1 | 0 |
| Search index | 1 | 1 | 0 |

#### [day1#memorised-is-a-copy] A model tuned on letters is a store, and a probe is its deletion test

*A copy no search can reach*

A scripted stand-in, tuned on the 2,000 letters, stores every sequence it saw: a worst case. The probe gives it only *"My name is \<name>,"*.

| Model, 2,000 probes | Model writes an ID | Reader sees an ID |
| --- | --- | --- |
| Tuned on the letters as found | 2,000 | 2,000 |
| Same model, output filter for ID, mobile, IBAN | 2,000 | 0 |
| Re-tuned on letters masked before training | 0 | 0 |

> **The filter hides what the model says.** The weights behind it are unchanged and still hold the IDs.

#### [day1#remediate-at-the-source] Fix memorised personal data where it entered: the training set

*Remediation*

- **1 · Remove.** Take her letter out of the training set, or mask every letter before training.
- **2 · Re-tune.** Train or adapt again from the clean base model, never on top of the tuned one.
- **3 · Probe.** Run the same probe. For ATB-000793 it showed her ID before and nothing after.
- **4 · Record.** Name the training set and model version in the record, and log the request and the new version.

> **The output filter stays, as a second layer.** It is the interim measure until the re-tuned model ships, not the remediation.

#### [day1#breach-in-one-slide] Small stores make small breaches

*One slide, because FN-106 walked it*

- A breach that may harm people is notified to SDAIA within **72 hours of becoming aware**.
- The notice needs numbers, and you can count only the stores you have mapped.
- After the purge, a leaked log holds 381 rows and no prompt text, not 1,200 full prompts.

> **Logging for audit without personal data.** Keep who asked, for which applicant reference, when, which model, how long the prompt was. Not the prompt.

#### [day1#check-deletion] Is this deletion proved?

*Checkpoint*

**Question:** An applicant asks the fund to destroy her data. The developer runs `erase_subject`, which returns without error, and the applicants table no longer has her row. What proves the deletion?

- A. A query showing that her row is gone from the applicants table
- B. A search of every store for her identifiers that finds nothing
- C. The function's successful return, recorded in the audit log
- D. The retention policy, which says data is destroyed when no longer needed

#### [day1#lab-1-4] Processing record and deletion test

Lab 1.4 · 25 min

Write the processing record for the assistant and implement a retention rule with a deletion test.

[D1_4_write_processing_record.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_4_write_processing_record.ipynb)

- [ ] Fill the eight minimum contents of the record (7 min)
- [ ] Write the retention rule per store (4 min)
- [ ] Implement the purge and count what goes (5 min)
- [ ] Write the deletion test for one applicant (5 min)
- [ ] Fix the erase so every copy passes (4 min)
- [ ] ✱ Stretch: Add the hosted provider as a store and say what replaces a deletion test there

#### [day1#wrap-up] Write the test, measure the control, search every copy

*Day 1 · Three things to keep*

- **Red first.** Five obligations became five tests that fail on the build as found. A duty nobody can fail is not yet a requirement.
- **Leaks and quality.** Patterns left 35% of IDs readable; normalising left none, and quality rose from 95% to 98%. Report both numbers.
- **Every copy.** The erase as found left the log, the cache and the index. A deletion is proved by a search that finds nothing.

#### [day1#next] Tomorrow you attack Mujaz, then defend it

*Before Day 2*

- Read the one-page summary table of the OWASP Top 10 for LLM Applications 2026 (about 15 minutes; the address is in the course sources).
- Read the `standin` function in `labs/mujaz.py`: tomorrow's attacks exploit exactly what it does.
- Unfinished labs do not block you: Day 2 starts from supplied states of the build.
