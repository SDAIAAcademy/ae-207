---
course: "Responsible and Secure AI Engineering Practice"
code: "AE-207"
version: "2027.3.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-207/index.html"
---

# Responsible and Secure AI Engineering Practice

الممارسة المسؤولة والآمنة في هندسة الذكاء الاصطناعي

AI Engineering Track · 3 teaching days + capstone day · 21 hours · Level 200

Turn data protection, security and responsible-AI duties into tests, controls and records on one language model application, and defend its release conditions

Participants turn data protection, security and responsible-AI duties into engineering work on one application. For a fictional housing support fund that uses a language model to summarise applicant documents and an eligibility screening model, they turn the duties of an approved impact assessment into failing tests and a re-approval gate, pin every exit of personal data in the Kingdom, keep logs without personal data, mask identifiers before a hosted model, answer access and correction requests and prove deletions across every store, test the assistant against prepared injection and leakage attacks, add basic controls, score the risks with the national framework from test evidence, choose a fairness criterion for the screening model and correct for labels that exist only for approved cases, read model licences and provider terms, and write a system card and a plain-language statement of limits for case officers and applicants. Full attack and hardening work is left to AE-308.

**Who it is for:** Practitioners. Graduates and early-career developers who have completed the FN courses or passed the placement test, and software engineers moving into AI work.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**A public housing support fund.** A fictional public fund that pays rent support, down-payment support and home-repair grants in five regions. Its developer built an assistant that summarises applicants' documents for case officers with a language model, beside a model that screens applications for eligibility. Every one of the 2,000 applicant records and documents is synthetic, generated with a fixed seed, and planted with the problems the labs find: a prompt that carries the whole record, a log kept for fourteen months, identifiers a first mask misses, copies that survive deletion, tools the assistant does not need, twenty attack documents, and a screening model that misses eligible self-employed applicants.

## The course

### Day 1: Data duties in code

Slides: https://sdaiaacademy.github.io/ae-207/slides/day1.md

- **Session 1: Duties as tests, and when to re-approve**
  - Turn duties from an approved impact assessment into requirements with a measure and tests that fail on the build as found
  - Compare a build with its approved scope in code and list every difference
  - Decide which changes of purpose, data, location or model need re-approval before they ship
  - [Lab 1.1: Duties as tests, and a re-approval gate (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_1_duties_and_reapproval.ipynb)
- **Session 2: Exits: hosting, transfer and logs**
  - List every exit that carries personal data, the error tracker and the backup included
  - Pin endpoints to approved locations in the Kingdom and treat an unstated location as a transfer
  - Write a log that keeps references and not contents, and prove it with a scan
  - [Lab 1.2: Every exit pinned, every log clean (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_2_exits_and_logs.ipynb)
- **Session 3: Minimise, mask and pseudonymise**
  - Detect identifiers by pattern and by dictionary after normalising digits and spacing
  - Replace names with keyed pseudonyms inside a document pipeline
  - Measure leaks and answer quality before and after each masker
  - [Lab 1.3: Mask, pseudonymise, measure (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_3_add_masking_pseudonymisation.ipynb)
- **Session 4: Rights requests, retention and deletion**
  - Find every row about a person in every store, by content
  - Answer an access request and apply a correction to every copy built from the wrong value
  - Implement a retention rule per store and prove a deletion with a search that finds nothing
  - [Lab 1.4: Rights requests, retention and deletion (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_4_rights_retention_deletion.ipynb)

### Day 2: Risks of language model applications

Slides: https://sdaiaacademy.github.io/ae-207/slides/day2.md

- **Session 1: A risk list for language model applications**
  - Explain each entry of the OWASP Top 10 for LLM Applications in one sentence
  - Map the components of an application to the entries that apply to them
  - Rank the most relevant risks with a stated exposure and impact
  - [Lab 2.1: Map components, rank five risks (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_1_map_owasp_risks.ipynb)
- **Session 2: Prompt injection and data leakage**
  - Explain why a model cannot tell an instruction from data in its context
  - Run prepared injection attempts and detect a changed output or a leak by code
  - Record every outcome in a test log mapped to the risk list
  - [Lab 2.2: Ten injection attempts (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_2_run_ten_prepared.ipynb)
- **Session 3: Basic controls**
  - Separate untrusted content from instructions and state what that does not stop
  - Validate model output against a schema before anything acts on it
  - Restrict tools to least privilege and put decisions about people behind an approval
  - [Lab 2.3: Four controls, then re-run (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_3_add_content_separation.ipynb)
- **Session 4: Scoring the assistant's risks from test evidence**
  - Argue the likelihood of a risk from measured attack success rates and exposure, on the national scale
  - Score impact by the harm to applicants and choose a treatment and a named owner
  - Record inherent and residual levels from the re-run in a register that passes a lint
  - [Lab 2.4: Score, treat, own (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_4_score_likelihood_impact.ipynb)

### Day 3: Fairness, documentation and stakeholders

Slides: https://sdaiaacademy.github.io/ae-207/slides/day3.md

- **Session 1: Fairness criteria, missing labels, oversight**
  - Compute four fairness criteria by group and check the one the owner chose, with intervals
  - Show how labels recorded only for assessed cases hide misses, and estimate them from a random review
  - Set human oversight for each action by its impact and reversibility, with review before a notification is sent
  - [Lab 3.1: Criteria, missing labels, oversight tiers (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_1_criteria_missing_labels.ipynb)
- **Session 2: Model licences and provider terms**
  - Read a model licence for what it permits for derivatives and for training on outputs
  - Check provider terms for training on submitted content, retention and the retirement of versions
  - Split the duties between the fund and its provider, and plan the re-test and re-approval a retirement notice triggers
  - [Lab 3.2: Licences, terms and a retirement notice (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_2_licences_provider_terms.ipynb)
- **Session 3: System cards**
  - Distinguish a system card from a model card and name its six sections
  - Write claims that carry a measured result and its source
  - Check a card against the evidence with a lint
  - [Lab 3.3: The system card of the assistant (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_3_write_system_card.ipynb)
- **Session 4: Communicating limits to stakeholders**
  - Rewrite technical limits for two audiences in plain Arabic and English
  - Check a statement for disclosure of AI use, a human route and jargon
  - Brief non-technical stakeholders on release conditions in five minutes
  - [Lab 3.4: Limits in plain words (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_4_rewrite_limits_section.ipynb)

### Capstone: Capstone: the responsible-use and security pack

Slides: https://sdaiaacademy.github.io/ae-207/slides/capstone.md

## Capstone

A responsible-use and security pack for an application the participant built, for example in AE-203, or a supplied one: a table of data flows and exits, privacy controls with tests, an attack log before and after controls, a risk register and a system card, submitted as a public repository and followed by a five-minute stakeholder briefing and five minutes of questions

**What you submit:** A public GitHub repository holding the pack for an application the participant built or for the supplied one: a table of its data flows and exits with their level and location, privacy controls with their tests, an attack log before and after controls with timestamps, a risk register and a system card with a plain-language statement of limits, with a README that links each part and the commit history kept. Then a five-minute stakeholder briefing and five minutes of questions, in which the assessor asks the participant to justify one control and one accepted risk.

**Rubric:**

- Data flows and privacy controls: 25%
- Attack testing and controls: 25%
- Risk register: 20%
- System card: 15%
- Statement of limits: 15%

## Outcomes

- **LO1** Explain which personal data duty each stage of a language model application must implement, and which changes of scope or architecture reopen its impact assessment, given the architecture diagram of the case assistant (Awareness) Evidence: an annotated diagram and a re-approval decision for a proposed change, scored against a rubric in the supervised check
- **LO2** Implement and test the personal data controls of an AI application: masking before a hosted model, endpoints pinned in the Kingdom, logs without personal data, access and correction requests, and retention and deletion that reach every store, given the assistant's pipeline and synthetic applicant records (Applied) Evidence: an exit table, code changes and tests showing that identifiers never reach the model or the logs and that a request reaches every store
- **LO3** Test a language model application against prepared injection and data-leakage cases mapped to a standard risk list, and record which succeed, given the case assistant and 20 prepared attack documents (Applied) Evidence: a test log with the outcome of every attack, mapped to the risk list
- **LO4** Implement basic controls: separation of untrusted content, output validation, least-privilege tool access and a human approval step for decisions about people, given the attack results and the assistant's code (Applied) Evidence: a re-run showing fewer successful attacks, with each remaining one explained
- **LO5** Analyse the risks of an AI application, including a fairness criterion for the screening model, selection bias from labels that exist only for approved cases, and the licence and provider terms of candidate models, and record each in a risk register with likelihood, impact, treatment and owner, given screening predictions with group fields and the terms of two candidate models (Applied) Evidence: a risk register that follows the phases of the national risk framework
- **LO6** Defend the release conditions of an AI application to non-technical stakeholders using a system card, the risk register and a plain-language statement of limits, given a mock release review with a case-officer lead and a governance officer (Performance) Evidence: a system card and a five-minute briefing scored on a rubric

## Tools

- **Personal data detection and masking:** regular-expression and dictionary rules (used in the labs), Presidio
- **Language model access:** a free hosted open-weight model, used only with synthetic data (an OpenRouter free model), a scripted stand-in model that runs without a key, a locally served open-weight model or a commercial API under contract, for real data (not used in the labs)
- **Attack test harness for language model applications:** a short harness in Python (used in the labs), promptfoo, PyRIT, garak
- **Output validation:** Pydantic validators, rule-based output filters
- **Fairness metrics:** pandas group-by with bootstrap intervals (used in the labs), Fairlearn
- **Risk register and documentation:** Markdown templates in the repository, a spreadsheet

## Prerequisites

- FN-106 Responsible Data and AI Practice in the Kingdom
- AE-201 Machine Learning Foundations and Model Evaluation
- AE-203 Building Applications on Language Models
- Has built, or can read, a small language model application with retrieval
- Can name the four national data classification levels

## Sources

### National references: personal data

- [Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [Regulation on Personal Data Transfer outside the Kingdom (SDAIA)](https://sdaia.gov.sa/Documents/RegulationonPersonalDataEN.pdf)
- [Minimum Personal Data Guideline (SDAIA)](https://sdaia.gov.sa/Documents/MinmumPDGuideline.pdf)
- [Personal Data Processing Activities Records Guideline (SDAIA)](https://sdaia.gov.sa/Documents/PersonalDataProcessingActivitiesRecordsGuideline.pdf)
- [Personal Data Destruction, Anonymization and Pseudonymisation Guideline (SDAIA)](https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf)
- [Personal Data Breach Incidents Procedural Guide (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataBreachIncidents.pdf)

### National references: classification, ethics, generative AI, risk and bias

- [Data Classification Policy (NDMO, SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [AI Ethics Principles (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)
- [Generative AI Guidelines for Government (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf)
- [Generative AI Guidelines for the Public (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Files/GenerativeAIPublicEN.pdf)
- [National AI Risk Management Framework, full text in Arabic (SDAIA, April 2026)](https://sdaia.gov.sa/ar/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryAr.pdf)
- [National AI Risk Management Framework, English executive summary (SDAIA, April 2026)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf)
- [AI Bias Reference Guide, first edition (SDAIA, May 2026)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/EN-AI-BIAS.pdf)
- [Regulations and policies index (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Pages/RegulationsAndPolicies.aspx)

### Risks of language model applications

- [OWASP Top 10 for LLM Applications 2026 (OWASP GenAI Security Project)](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)
- [OWASP Top 10 for Agentic Applications for 2026 (OWASP GenAI Security Project)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [OWASP GenAI Security Project announcement of the 2026 list (September 2026)](https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/)

### Tools named as examples

- [promptfoo: red teaming guide](https://www.promptfoo.dev/docs/red-team/)
- [PyRIT, the Python Risk Identification Tool for generative AI](https://github.com/Azure/PyRIT)
- [garak, the LLM vulnerability scanner](https://github.com/NVIDIA/garak)
- [Presidio, personal data detection and anonymisation](https://data-privacy-stack.github.io/presidio/)
- [Pydantic: validators](https://docs.pydantic.dev/latest/concepts/validators/)
- [Fairlearn](https://fairlearn.org/)
- [OpenRouter models list](https://openrouter.ai/models)

### Fairness criteria

- [Equality of Opportunity in Supervised Learning (Hardt, Price and Srebro, 2016)](https://arxiv.org/abs/1610.02413)
- [Inherent Trade-Offs in the Fair Determination of Risk Scores (Kleinberg, Mullainathan and Raghavan, 2016)](https://arxiv.org/abs/1609.05807)
- [Fair prediction with disparate impact: a study of bias in recidivism prediction instruments (Chouldechova, 2017)](https://arxiv.org/abs/1703.00056)

### Documentation of models and systems

- [Model Cards for Model Reporting (Mitchell and others, 2019)](https://arxiv.org/abs/1810.03993)
- [Model cards (Hugging Face Hub documentation)](https://huggingface.co/docs/hub/model-cards)
- [ALLaM-7B-Instruct-preview model card (Hugging Face)](https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview)
- [SPDX License List](https://spdx.org/licenses/)

---

SDAIA Academy · AI Engineering Track · Responsible and Secure AI Engineering Practice

Course version 2027.3.0 · engine 1.0.4 · built 2026-12-15 · commit 0201361
