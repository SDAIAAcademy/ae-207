---
course: "Responsible and Secure AI Engineering Practice"
code: "AE-207"
version: "2027.2.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-207/index.html"
---

# Responsible and Secure AI Engineering Practice

الممارسة المسؤولة والآمنة في هندسة الذكاء الاصطناعي

AI Engineering Track · 3 teaching days + capstone day · 21 hours · Level 200

Turn data protection, security and responsible-AI duties into tests, controls and records on one language model application, and defend its release conditions

Participants turn data protection, security and responsible-AI duties into engineering work on one application. For a fictional housing support fund that uses a language model to summarise applicant documents and an eligibility screening model, they convert Personal Data Protection Law (PDPL) obligations into testable requirements, classify every data flow, add masking, pseudonymisation and retention controls, test the assistant against prepared injection and leakage attacks, add basic controls, check the screening model for subgroup errors, record risks in a register using the national framework, and write a system card and a plain-language statement of limits for case officers and applicants. Full attack and hardening work is left to AE-308.

**Who it is for:** Practitioners. Graduates and early-career developers who have completed the FN courses or passed the placement test, and software engineers moving into AI work.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**Atabah Housing Support Fund.** Atabah Housing Support Fund is a fictional public fund that pays rent support, down-payment support and home-repair grants in five regions. Its developer built Mujaz, an assistant that summarises applicants' documents for case officers with a language model, beside Mizan, a model that screens applications for eligibility. Every one of the 2,000 applicant records and documents is synthetic, generated with a fixed seed, and planted with the problems the labs find: a prompt that carries the whole record, a log kept for fourteen months, identifiers a first mask misses, copies that survive deletion, tools the assistant does not need, twenty attack documents, and a screening model that misses eligible self-employed applicants.

## The course

### Day 1: Data duties in a build

Slides: https://sdaiaacademy.github.io/ae-207/slides/day1.md

- **Session 1: From law to engineering requirements**
  - Locate where the PDPL, the classification levels and the ethics principles apply in an assistant's architecture
  - Write a requirement with a measure for each of five PDPL obligations
  - Run tests that fail on the build as found and pass on a reference build
  - [Lab 1.1: Five obligations, five tests (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_1_turn_five_pdpl.ipynb)
- **Session 2: Classify before you build**
  - Classify each data flow of an application with the four national levels and a reason
  - Write the rule that decides which flows may reach a hosted model
  - Find the flows in a build that break the rule
  - [Lab 1.2: Classify ten data flows (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_2_classify_each_data.ipynb)
- **Session 3: Minimise, mask and pseudonymise**
  - Detect identifiers by pattern and by dictionary after normalising digits and spacing
  - Replace names with keyed pseudonyms inside a document pipeline
  - Measure leaks and answer quality before and after each masker
  - [Lab 1.3: Mask, pseudonymise, measure (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_3_add_masking_pseudonymisation.ipynb)
- **Session 4: Records, retention and deletion**
  - Write the record of processing for an AI application with its minimum contents
  - Implement a retention rule per store, with the event that starts each period
  - Prove with a test that a deletion reaches logs, caches and indexes
  - [Lab 1.4: Processing record and deletion test (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_4_write_processing_record.ipynb)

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
- **Session 4: Risk assessment with the national framework**
  - Score likelihood and impact on the national four-by-four scale with stated evidence
  - Choose one of the four treatments and a named owner for each risk
  - Record inherent and residual levels in a register that passes a lint
  - [Lab 2.4: Score, treat, own (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_4_score_likelihood_impact.ipynb)

### Day 3: Fairness, documentation and stakeholders

Slides: https://sdaiaacademy.github.io/ae-207/slides/day3.md

- **Session 1: Fairness checks on the screening model**
  - Compute false negative and false positive rates by subgroup
  - Add bootstrap intervals and decide which gaps are established
  - Match each gap to a category of the national bias guide with its evidence
  - [Lab 3.1: Errors by region and group (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_1_measure_error_rates.ipynb)
- **Session 2: Third-party models and licences**
  - Read a licence, acceptable-use terms and data-processing terms for what they permit
  - Check data residency and transfer against the classification of the flows
  - Write a build or buy note with the conditions that would change it
  - [Lab 3.2: Two candidates, one note (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_2_check_licence_data.ipynb)
- **Session 3: System cards**
  - Distinguish a system card from a model card and name its six sections
  - Write claims that carry a measured result and its source
  - Check a card against the evidence with a lint
  - [Lab 3.3: The system card of Mujaz (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_3_write_system_card.ipynb)
- **Session 4: Communicating limits to stakeholders**
  - Rewrite technical limits for two audiences in plain Arabic and English
  - Check a statement for disclosure of AI use, a human route and jargon
  - Brief non-technical stakeholders on release conditions in five minutes
  - [Lab 3.4: Limits in plain words (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_4_rewrite_limits_section.ipynb)

### Capstone: Capstone: the responsible-use and security pack

Slides: https://sdaiaacademy.github.io/ae-207/slides/capstone.md

## Capstone

A responsible-use and security pack for an application the participant built, for example in AE-203, or a supplied one: a classification table, privacy controls with tests, an attack log before and after controls, a risk register and a system card, submitted as a public repository and followed by a five-minute stakeholder briefing and five minutes of questions

**What you submit:** A public GitHub repository holding the pack for an application the participant built or for the supplied one: a classification table of its data flows, privacy controls with their tests, an attack log before and after controls with timestamps, a risk register and a system card with a plain-language statement of limits, with a README that links each part and the commit history kept. Then a five-minute stakeholder briefing and five minutes of questions, in which the assessor asks the participant to justify one control and one accepted risk.

**Rubric:**

- Classification and privacy controls: 25%
- Attack testing and controls: 25%
- Risk register: 20%
- System card: 15%
- Statement of limits: 15%

## Outcomes

- **LO1** Explain how PDPL principles, data classification levels and the AI Ethics Principles apply at each stage of a language model application, given the architecture diagram of the case assistant (Awareness) Evidence: an annotated diagram scored against a rubric in the supervised check
- **LO2** Classify the data flows of an AI application and implement the minimisation, masking and retention controls that follow from the classification, given the assistant's document pipeline and synthetic applicant records (Applied) Evidence: a classification table, code changes and tests showing that personal fields never reach the model or the logs
- **LO3** Test a language model application against prepared injection and data-leakage cases mapped to a standard risk list, and record which succeed, given the case assistant and 20 prepared attack documents (Applied) Evidence: a test log with the outcome of every attack, mapped to the risk list
- **LO4** Implement basic controls: separation of untrusted content, output validation, least-privilege tool access and a human approval step for decisions about people, given the attack results and the assistant's code (Applied) Evidence: a re-run showing fewer successful attacks, with each remaining one explained
- **LO5** Analyse risks including subgroup errors of the screening model and third-party model terms, and record each in a risk register with likelihood, impact, treatment and owner, given screening predictions with region and applicant-group fields and the published terms of two candidate models (Applied) Evidence: a risk register that follows the phases of the national risk framework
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
- AE-203 Building Applications on Language Models
- Has built, or can read, a small language model application with retrieval
- Can name the four national data classification levels
- Computes error rates from a confusion matrix, as taught in FN-105 or AE-201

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

### Documentation of models and systems

- [Model Cards for Model Reporting (Mitchell and others, 2019)](https://arxiv.org/abs/1810.03993)
- [Model cards (Hugging Face Hub documentation)](https://huggingface.co/docs/hub/model-cards)
- [ALLaM-7B-Instruct-preview model card (Hugging Face)](https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview)
- [SPDX License List](https://spdx.org/licenses/)

---

SDAIA Academy · AI Engineering Track · Responsible and Secure AI Engineering Practice

Course version 2027.2.0 · engine 1.0.4 · built 2026-12-14 · commit 37b1a9e
