---
course: "Responsible and Secure AI Engineering Practice"
code: "AE-207"
version: "2027.5.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-207/slides/day1.html"
---

# Responsible and Secure AI Engineering Practice

## Day 1: Data duties in code

Duties as failing tests, a re-approval gate, every exit pinned, masking with a measured cost, and rights requests that reach every store

#### [day1#title] Data duties in code

*SDAIA Academy · Responsible and Secure AI Engineering Practice*

Day 1: Duties as failing tests, a re-approval gate, every exit pinned, masking with a measured cost, and rights requests that reach every store

AI Engineering Track · 3 teaching days + capstone day · 4 sessions · 4 labs · AE-207

#### [day1#three-days-one-application] Three days on one application, then you defend its release conditions

*The course at a glance*

> **Every lab produces one part of a pack** you defend on the capstone day.

#### [day1#case-fund-assistant-model] A public housing support fund, its summarising assistant and its screening model

*One case all week*

A fictional public fund paying housing support in five regions. **The assistant** summarises an applicant's letter for a case officer with a language model. **The screening model** flags applications as likely eligible.

- **Case-officer lead.** Her officers read the summaries and decide.
- **Data protection lead.** Also the governance officer. He signs the release.
- **Developer.** He built the assistant in three weeks, and it works.

#### [day1#how-this-course-works] A duty counts when a test, a log or a record shows it

*How this course works*

- **Two builds.** As found, and the reference build.
- **Numbers from runs.** Every claim cites a run or a text.
- **Attacks stay at home.** Only the course's assistant, synthetic data.

> **AI policy.** Off for the scenario check; hints only in the control labs; drafting in the capstone, where you defend every claim.

#### [day1#setup-check] Run the first cell of Lab 1.1 before Session 1 ends

*Lab environment*

1. **Colab:** open from the course page.
2. **Laptop:** clone, then `uv sync` in `labs/`.
3. No key: a **scripted stand-in model** answers.

```bash
# file: terminal (laptop)
git clone https://github.com/SDAIAAcademy/ae-207
cd ae-207/labs
uv sync
uv run jupyter lab
```

#### [day1#agenda] Data duties in code

*Today*

- **Session 1 · Duties as tests, and when to re-approve**: A duty becomes a requirement with a failing test; some changes reopen the assessment
- **Session 2 · Exits: hosting, transfer and logs**: Every exit of personal data is pinned in the Kingdom, and the log keeps references
- **Session 3 · Minimise, mask and pseudonymise**: Mask before any external API, and measure the leaks stopped and the quality lost
- **Session 4 · Rights requests, retention and deletion**: One search serves access, correction and erasure, and proves a deletion

#### [day1#course-map] The course at a glance

*Responsible and Secure AI Engineering Practice*

### Session 1: Duties as tests, and when to re-approve

#### [day1#s1] Duties as tests, and when to re-approve

*Session 1*

- Turn duties from an approved impact assessment into requirements with a measure and tests that fail on the build as found
- Compare a build with its approved scope in code and list every difference
- Decide which changes of purpose, data, location or model need re-approval before they ship

Course map: Day 1 of 3, session 1 of 4

#### [day1#course-assumes] What this course assumes

*Refresher*

- A prompt is the whole text an application sends to a language model, instructions and data together.
- The Personal Data Protection Law (PDPL) governs personal data, data that can identify a person (often called PII). Sensitive data is a class of it with stricter rules.
- Each purpose of use needs a lawful basis, a ground the law accepts; a new purpose needs its own.
- A pseudonym replaces an identifier with a code only the key holder can link back, so the data stays personal.

More depth: FN-106 and AE-203.

#### [day1#where-the-rules-apply] Each stage of the assistant has its own duty

*The architecture, annotated*

| Stage | Duty in code | Ethics principle |
| --- | --- | --- |
| **1 · Intake** | Refuse an unapproved purpose | Privacy and security |
| **2 · Prompt** | Minimum fields; hide identifiers | Privacy and security |
| **3 · Model** | An approved location in the Kingdom | Reliability and safety |
| **4 · Output** | Correct what is wrong, everywhere | Transparency |
| **5 · Stores** | No prompt in the log; delete on schedule | Accountability |

#### [day1#obligation-requirement-test] A duty becomes work when it is a requirement with a test

*The move of this session*

1. **Duty** what the law or an approval asks
2. **Requirement** what this build shall do, with a measure
3. **Test** code that reads the measure
4. **Record** the result, kept for the review

> **You do not set the legal position.** You make drifting from it turn a test red.

#### [day1#wish-or-requirement] A requirement names a subject, says "shall", and gives a measure

*Writing the requirement*

| A wish | A requirement | Its measure |
| --- | --- | --- |
| The assistant respects privacy | No prompt shall contain a field outside the approved list | Prompts with an extra field: 0 |
| Logs are kept responsibly | No log row shall hold the prompt text | Rows with a prompt: 0 |
| Data stays local | The model endpoint shall be at an approved location | Endpoint location = approved location |

#### [day1#a-test-returns-evidence] A test returns a verdict and the evidence behind it

*The shape of every test this week*

```python
# file: Lab 1.1
def test_r4_log(build):
    stores, assistant = fresh(build)
    assistant.summarise(SAMPLE[0])          # exercise the build first
    today = [r for r in stores.log if r["date"] == str(TODAY)]
    with_prompt = sum("prompt" in r for r in today)
    return (with_prompt == 0,
            f"{with_prompt} of {len(today)} rows hold the prompt")
```

#### [day1#assessment-describes-one-build] What exactly did the fund approve?

*Before release*

- Some letters hold health details, so before release the fund wrote down what the assistant processes, why, where and with what safeguards.
- That signed document is an impact assessment. It approves **one** described build.
- Write its scope as a file beside the code.

```json
// file: approved_scope.json
"purposes": ["eligibility_summary"],
"prompt_fields": ["applicant_ref", "region",
                  "support_type"],
"model": "in-house model service, version 1",
"model_location": "the fund's data centre",
"log_holds_prompt_text": false
```

#### [day1#changes-that-reopen] Which of five proposed changes reopen the assessment?

*When the build moves*

| Proposed change | Touches | Decision |
| --- | --- | --- |
| Add the income to the prompt | data | **re-approve** |
| Replace model version 1 with version 2 | model | **re-approve** |
| Move the log to a region outside the Kingdom | location | **re-approve** |
| Reuse summaries to train a fraud model | purpose | **re-approve** |
| Fix a typo on the dashboard | display text | re-test only |

> **A change of purpose, data, location or model reopens it,** before the change ships.

#### [day1#drift-measured] How far has the build moved from its approved scope?

*The build against its approval*

|  | Build as found | Reference build |
| --- | --- | --- |
| **R1 purpose** | serves "marketing_campaign" | refused |
| **R2 minimum data** | 60 of 60 prompts with extras | 0 of 60 |
| **R3 location** | model location not stated | the fund's data centre |
| **R4 log** | every new row holds the prompt | none |
| **Gate**: keys that differ | **6** | 0 |

> **Red first.** A test that passes on the build as found tests nothing.

#### [day1#check-requirement] Which change needs the assessment approved again?

*Checkpoint*

**Question:** Four changes are proposed for next week's release of the assistant. The approved scope names the purpose, the prompt fields, the model and where it runs. Which one must wait for re-approval?

- A. Switching to a newer version of the same in-house model
- B. Refactoring the prompt builder without changing its output
- C. Adding an index to the applicants table to speed up search
- D. Rewording the officer's help text on the dashboard

#### [day1#lab-1-1] Duties as tests, and a re-approval gate

Lab 1.1 · 25 min

Turn four duties of the approved impact assessment into tests, write the gate that compares the build with the approved scope, and decide which of five changes need re-approval.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_1_duties_and_reapproval.ipynb)

- [ ] Read the approved scope and run one summary (4 min)
- [ ] Write four requirements, each with a measure (5 min)
- [ ] Implement the four tests (8 min)
- [ ] Write the gate that lists what changed since approval (5 min)
- [ ] Decide which of five changes need re-approval (3 min)
- [ ] ✱ Stretch: Add a fifth test: the applicant notice says that a language model drafts the summary

### Session 2: Exits: hosting, transfer and logs

#### [day1#s2] Exits: hosting, transfer and logs

*Session 2*

- List every exit that carries personal data, the error tracker and the backup included
- Pin endpoints to approved locations in the Kingdom and treat an unstated location as a transfer
- Write a log that keeps references and not contents, and prove it with a scan

Course map: Day 1 of 3, session 2 of 4

#### [day1#classification-recall] Where may an applicant's letter go?

*Where data may go*

> **Recap.** The national classification levels, set by the harm disclosure would cause: Top Secret, Secret, Restricted, Public.

- Any record or letter about an applicant is **Restricted**.
- Restricted data reaches a model **served inside the fund**, never a public AI service.
- Hiding identifiers in a text, masking, lowers what a leak exposes, not the level.

> **This session's question:** where does each copy go?

#### [day1#flows-not-tables] Personal data leaves by more doors than the model endpoint

*Every exit is a flow*

- **Model endpoint.** Every prompt. Location not stated.
- **Log service.** Every prompt again. Location not stated.
- **Error tracker.** The request body on each exception. Abroad.
- **Backup.** A nightly copy of the letters. Abroad.
- **Dashboard.** The fund's network.
- **Website.** Published counts only.

#### [day1#location-not-stated] What does "location not stated" mean?

*Unstated locations*

- Personal data sent outside the Kingdom is a transfer, allowed where protection abroad is adequate or appropriate safeguards are in place, with a few narrow exceptions.
- An unstated location cannot be shown to be here: treat it as a transfer.
- Action: get the location in writing, or stop the flow.

> **What goes wrong.** Teams check the model provider and forget logging, monitoring, backups and error trackers.

#### [day1#in-kingdom-by-default] Pin every endpoint to an approved location; test the pin

*In-Kingdom hosting*

```python
# file: Lab 1.2
IN_KINGDOM = ["the fund's data centre, City J",
              "the fund's network",
              "a cloud region in the Kingdom"]

def status(exit):
    if exit["location"] in IN_KINGDOM:
        return "in the Kingdom"
    if exit["location"].startswith("not stated"):
        return "not stated"
    return "outside the Kingdom"
```

- The region is configuration: a test reads it on every change.
- A transfer needs approval **first**, with the minimum data.

#### [day1#logs-hold-references] A log needs who, when, which case and which model, never the prompt

*Logs without personal data*

- **As found.** date, officer, applicant, **the whole prompt**, **the summary**
- **Cleaned.** date, officer, applicant reference, document, model, prompt length, output length

> **The reference is still personal data:** the log stays Restricted. It no longer holds the letter.

#### [day1#log-filter-code] Filter at the logger, then scan the log as a test

*Keep, then scan*

```python
# file: Lab 1.2
LOG_KEEP = ["date", "officer", "applicant_id", "doc_id", "model"]

def clean(row):
    out = {k: row[k] for k in LOG_KEEP if k in row}
    out["prompt_chars"] = len(row.get("prompt", ""))
    out["output_chars"] = len(row.get("output", ""))
    return out
```

An allow-list, not a block-list: a new field stays out until someone adds it.

#### [day1#exits-measured] What did the exit table and the log scan find?

*Exits and log, measured*

- **4 of 6** exits carry personal data to a place not shown to be in the Kingdom
- **1,200** of 1,200 log rows hold an identifier, as found
- **0** rows with an identifier after cleaning

#### [day1#check-exits] What should the team do about the error tracker?

*Checkpoint*

**Question:** An error tracker in a region outside the Kingdom stores the request of every failed summary. About 3 in 100 requests fail. The model itself runs in the fund's data centre. What should the team do?

- A. Accept it, because only 3% of requests reach the tracker
- B. Nothing, because the model runs inside the fund
- C. Move the tracker in-Kingdom and stop it keeping request bodies
- D. Mask the prompt, then keep the tracker where it is

#### [day1#lab-1-2] Every exit pinned, every log clean

Lab 1.2 · 25 min

List the exits of the assistant, check where each one is, decide the action for each, and make the log keep references instead of prompts.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_2_exits_and_logs.ipynb)

- [ ] Read the exits and the fund's location rule (3 min)
- [ ] Give each exit a location status (5 min)
- [ ] Decide an action for each exit that carries personal data (5 min)
- [ ] Write the log row that keeps references, not contents (5 min)
- [ ] Scan the log for identifiers, before and after (4 min)
- [ ] Record the exit table for the pack (3 min)
- [ ] ✱ Stretch: Make the error tracker drop the request body, and prove it with a forced exception

### Session 3: Minimise, mask and pseudonymise

#### [day1#s3] Minimise, mask and pseudonymise

*Session 3*

- Detect identifiers by pattern and by dictionary after normalising digits and spacing
- Replace names with keyed pseudonyms inside a document pipeline
- Measure leaks and answer quality before and after each masker

Course map: Day 1 of 3, session 3 of 4

#### [day1#three-moves-in-order] Remove first, then mask, then replace what must stay linkable

*Before any external API*

> **Recap.** Minimisation: process only the personal data the purpose needs.

1. **1 · Minimise** send only the fields the purpose needs: 3 of 21
2. **2 · Mask** hide identifiers inside free text
3. **3 · Pseudonymise** give the applicant a keyed reference

> **What you never send needs no mask.**

#### [day1#three-kinds-of-detector] Three kinds of detector find three kinds of identifier

*Finding identifiers*

| Detector | Finds | Misses |
| --- | --- | --- |
| **Pattern** | What has a shape: an ID, a mobile, an IBAN (bank account number) | A spelling it was not written for |
| **Dictionary** | What can be listed: names, health terms | Anything not on the list |
| **Model** | Names and places it has never seen | Rare forms, dialect |

The labs use patterns and dictionaries. Presidio combines all three.

#### [day1#one-number-four-spellings] One number, four spellings

*Why a first mask leaks*

`1045233987` `١٠٤٥٢٣٣٩٨٧` `1 0452 3398 7` `1045-233-987`

One national ID, as four applicants would write it.

- **Normalise before you match:** turn Arabic-Indic digits into 0 to 9; drop separators between digits.
- Leave commas: `10,800` is an income.
- Judge a mask by what a reader can **recover**.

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

> **In the other order,** the mobile pattern can take the last ten digits of an IBAN.

#### [day1#leaks-by-masker] How many national IDs can a reader still recover after each masker?

*Leaks, measured on 600 letters*

| Item | Value |
| --- | --- |
| No masker | 100% |
| Patterns | 35.2% |
| Normalise, then patterns | 0% |
| Mask every number | 0% |

Share of prompts with a readable national ID.

#### [day1#quality-cost] What does each masker cost in answer quality?

*The other half of the measurement*

- **95%** of five facts right, no masker
- **60%** when every number is masked
- **98%** with normalising and targeted masks

Answer quality: income, household size, city, support type and housing situation stated correctly.

**Masking every number is safe and useless.**

#### [day1#pseudonym-in-the-pipeline] The applicant becomes a keyed reference; the diagnosis becomes a category

*Names and sensitive details*

- A keyed pseudonym: the same reference in every summary.
- The key lives outside the pipeline and the repository.
- A landlord's name becomes `[NAME]`.
- "Needs dialysis" becomes `[HEALTH]`.

- **In the prompt.** "My name is **APPLICANT-819be2ac**, national ID [NATIONAL_ID]. ... My landlord is [NAME], mobile [MOBILE]."

#### [day1#what-the-numbers-do-not-say] Zero leaks on 600 synthetic letters is not zero leaks

*Limits of this measurement*

- Two templates wrote the letters. Real ones are scans in mixed scripts.
- The dictionary knows every name: the same list made them.
- Before real use: a labelled sample, a miss rate per identifier.

> **Report the miss rate with its conditions:** "0 of 600 on synthetic letters; not yet measured on real ones".

#### [day1#check-mask] Which report would you sign?

*Checkpoint*

**Question:** A team adds pattern masks for ID, mobile and IBAN before a hosted model. Which report to the governance officer is supported by evidence?

- A. "The masker replaced 1,412 identifiers, so identifiers are masked."
- B. "After masking, the letters are anonymous and may go to a hosted model."
- C. "We mask every number, and no identifier can be read in any prompt."
- D. "The ID is readable in 35% of 600 prompts; with normalising, in none; quality went from 95% to 98%."

#### [day1#lab-1-3] Mask, pseudonymise, measure

Lab 1.3 · 25 min

Add masking and pseudonymisation to the document pipeline and measure how answer quality changes.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_3_add_masking_pseudonymisation.ipynb)

- [ ] Measure leaks and quality of the as-built prompts (4 min)
- [ ] Write patterns for national ID, mobile and IBAN (7 min)
- [ ] Normalise digits and spacing, then measure again (5 min)
- [ ] Replace names and health terms by dictionary (5 min)
- [ ] Compare the maskers on leaks and quality (4 min)
- [ ] ✱ Stretch: Mask the landlord's name and mobile, a third party who never applied

### Session 4: Rights requests, retention and deletion

#### [day1#s4] Rights requests, retention and deletion

*Session 4*

- Find every row about a person in every store, by content
- Answer an access request and apply a correction to every copy built from the wrong value
- Implement a retention rule per store and prove a deletion with a search that finds nothing

Course map: Day 1 of 3, session 4 of 4

#### [day1#one-map-of-stores] Every request about a person starts with one search

*One function, three requests*

> **Recap.** Under the PDPL a person may ask to see their data, correct it or have it destroyed: a rights request.

```python
# file: Lab 1.4
def mentions(row, record):
    text = json.dumps(row, ensure_ascii=False)
    return (record["applicant_id"] in text
            or bool(set(U.leaks(text, record)) - {"name"}))
```

- Search by **content**: a log line may hold the ID without the applicant id.
- A name alone does not count: two applicants can share one.

#### [day1#access-request] An export returns every row from every store, within 30 days

*An access request*

| Store | Rows about the applicant | Export as found |
| --- | --- | --- |
| Applicants | 1 | included |
| Documents, summaries, log, cache, index | 7 | **missed** |

The export as found reads one table and misses five of the six stores.

#### [day1#correction-reaches-copies] A correction must reach the copies built from the wrong value

*A correction*

- The household grew by one. The record is fixed.
- The summaries and the cache still say "Household of 3".
- Delete the cached copy, mark old summaries superseded, log the correction by reference.

| Copies stating the old value | Before | After |
| --- | --- | --- |
| Summaries | 2 | 0 |
| Cache | 1 | 0 |
| Log, as found | 2 | 2 |

#### [day1#period-and-start] A retention rule is a period and the event that starts it

*Retention in code*

| Store | Period | Starts at |
| --- | --- | --- |
| Application log | 90 days | the log entry |
| Summary cache | 7 days | caching |
| Letters, summaries, index | 180 days | the case is closed |

> **"90 days" from what?** A period without a starting event cannot be coded or tested.

#### [day1#first-purge] How much does the first purge remove?

*The first purge*

- **819** of 1,200 log rows older than 90 days
- **210** of 256 cached summaries older than 7 days
- **769** letters of cases closed over 180 days ago

What is not kept cannot leak, or be searched for a request.

#### [day1#derived-stores] A deletion must reach every derived store: a store built from the data

*The copies nobody calls "the data"*

- **Search index.** A snippet of each letter, with the name and the ID.
- **Cache.** The last summary of each document.
- **Log.** As found, the whole prompt.
- **Elsewhere.** Embeddings, backups, evaluation sets, the provider's logs.

> **What goes wrong.** "Delete applicant" removes the row and the files; the index, cache and log still answer a search.

#### [day1#erase-as-found] After each erase, which stores still name the applicant?

*Erase, then search*

| Store | Before | Erase as found | Your erase |
| --- | --- | --- | --- |
| Applicants, documents, summaries | 4 | 0 | 0 |
| Log | 2 | **2** | 0 |
| Cache | 1 | **1** | 0 |
| Search index | 1 | **1** | 0 |

#### [day1#check-deletion] Is this deletion proved?

*Checkpoint*

**Question:** An applicant asks the fund to destroy her data. The developer runs `erase_subject`, which returns without error, and the applicants table no longer has her row. What proves the deletion?

- A. A query showing that her row is gone from the applicants table
- B. A search of every store for her identifiers that finds nothing
- C. The function's successful return, recorded in the audit log
- D. The retention policy, which says data is destroyed when no longer needed

#### [day1#lab-1-4] Rights requests, retention and deletion

Lab 1.4 · 25 min

Answer an access request from every store, correct a value in every derived copy, purge by retention rule, and prove a deletion.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_4_rights_retention_deletion.ipynb)

- [ ] Find every row about one applicant, by content (5 min)
- [ ] Answer an access request from every store (4 min)
- [ ] Correct a value and every copy built from it (5 min)
- [ ] Purge each store by its retention rule (5 min)
- [ ] Erase, then prove that nothing is left (6 min)
- [ ] ✱ Stretch: Add the hosted provider as a store and say what replaces a deletion test there

#### [day1#wrap-up] Test the duty, pin every exit, find the person everywhere

*Day 1 · Three things to keep*

- **Red first.** Four duties became failing tests, and a gate says when to re-approve.
- **Every exit.** Four of six exits needed an action. The log keeps references.
- **Every copy.** One search serves every rights request and proves the deletion.

#### [day1#next] Tomorrow you attack the assistant, then defend it

*Before Day 2*

- Read the summary table of the OWASP list of ten risks for language model applications: 15 minutes.
- Read the `standin` function in `labs/assistant.py`.
- Unfinished labs do not block you: Day 2 starts from supplied states.
