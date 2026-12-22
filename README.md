<!-- academy:title -->
# Responsible and Secure AI Engineering Practice

الممارسة المسؤولة والآمنة في هندسة الذكاء الاصطناعي

AI Engineering Track · SDAIA Academy · AE-207 · Level 200

Turn data protection, security and responsible-AI duties into tests, controls and records on one language model application, and defend its release conditions

Participants turn data protection, security and responsible-AI duties into engineering work on one application. For a fictional housing support fund that uses a language model to summarise applicant documents and an eligibility screening model, they turn the duties of an approved impact assessment into failing tests and a re-approval gate, pin every exit of personal data in the Kingdom, keep logs without personal data, mask identifiers before a hosted model, answer access and correction requests and prove deletions across every store, test the assistant against prepared injection and leakage attacks, add basic controls, score the risks with the national framework from test evidence, choose a fairness criterion for the screening model and correct for labels that exist only for assessed cases, read model licences and provider terms, and write a system card and a plain-language statement of limits for case officers and applicants. Full attack and hardening work is left to AE-308.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ae-207/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Explain which personal data duty each stage of a language model application must implement, and which changes of scope or architecture reopen its impact assessment, given the architecture diagram of the case assistant | Awareness | failing tests for four duties and a re-approval decision on each of five proposed changes (Lab 1.1), and the table of data flows and exits in the capstone pack |
| LO2 | Implement and test the personal data controls of an AI application: masking before a hosted model, endpoints pinned in the Kingdom, logs without personal data, access and correction requests, and retention and deletion that reach every store, given the assistant's pipeline and synthetic applicant records | Applied | an exit table, code changes and tests showing that identifiers never reach the model or the logs and that a request reaches every store |
| LO3 | Test a language model application against prepared injection and data-leakage cases mapped to a standard risk list, and record which succeed, given the case assistant and 20 prepared attack documents | Applied | a test log with the outcome of every attack, mapped to the risk list |
| LO4 | Implement basic controls: separation of untrusted content, output validation, least-privilege tool access and a human approval step for decisions about people, given the attack results and the assistant's code | Applied | a re-run showing fewer successful attacks, with each remaining one explained |
| LO5 | Analyse the risks of an AI application, including a fairness criterion for the screening model, selection bias from labels that exist only for assessed cases, and the licence and provider terms of candidate models, and record each in a risk register with likelihood, impact, treatment and owner, given screening predictions with group fields and the terms of two candidate models | Applied | a risk register that follows the phases of the national risk framework |
| LO6 | Defend the release conditions of an AI application to non-technical stakeholders using a system card, the risk register and a plain-language statement of limits, given a mock release review with a case-officer lead and a governance officer | Performance | a system card and a five-minute briefing scored on a rubric |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Data duties in code | Duties as tests, and when to re-approve; Exits: hosting, transfer and logs; Minimise, mask and pseudonymise; Rights requests, retention and deletion | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Risks of language model applications | A risk list for language model applications; Prompt injection and data leakage; Basic controls; Scoring the assistant's risks from test evidence | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Fairness, documentation and stakeholders | Fairness criteria, missing labels, oversight; Model licences and provider terms; System cards; Communicating limits to stakeholders | [`slides/day3.html`](slides/day3.html) |
| Capstone | Capstone: the responsible-use and security pack |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

The case organisation is **a public housing support fund** (صندوق عام لدعم السكن), a fictional fund that pays rent support, down-payment support and home-repair grants in five regions. Its developer built a document-summarising assistant (مساعد تلخيص المستندات) that summarises applicants' letters for case officers with a language model, beside an eligibility screening model (نموذج فرز الأهلية) that screens applications. All 2,000 applicant records and letters are synthetic, written with a fixed seed by `labs/prepare_data.py`; no real person or organisation is described. The labs find what was planted: a prompt that carries the whole record, a log kept for fourteen months, identifiers a first mask misses, copies that survive a deletion, tools the assistant does not need, twenty prepared attack documents, and a screening model that misses eligible self-employed applicants.

The labs run a scripted stand-in model by default, so every participant gets the same results without a key; a free hosted open-weight model can be switched on for synthetic data. Attacks are run only against the course's own assistant, inside the participant's notebook.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Duties as tests, and a re-approval gate | [`D1_1_duties_and_reapproval.ipynb`](labs/D1_1_duties_and_reapproval.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_1_duties_and_reapproval.ipynb) |
| 1.2 | Day 1 · Session 2 | Every exit pinned, every log clean | [`D1_2_exits_and_logs.ipynb`](labs/D1_2_exits_and_logs.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_2_exits_and_logs.ipynb) |
| 1.3 | Day 1 · Session 3 | Mask, pseudonymise, measure | [`D1_3_add_masking_pseudonymisation.ipynb`](labs/D1_3_add_masking_pseudonymisation.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_3_add_masking_pseudonymisation.ipynb) |
| 1.4 | Day 1 · Session 4 | Rights requests, retention and deletion | [`D1_4_rights_retention_deletion.ipynb`](labs/D1_4_rights_retention_deletion.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_4_rights_retention_deletion.ipynb) |
| 2.1 | Day 2 · Session 1 | Map components, rank five risks | [`D2_1_map_owasp_risks.ipynb`](labs/D2_1_map_owasp_risks.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_1_map_owasp_risks.ipynb) |
| 2.2 | Day 2 · Session 2 | Ten injection attempts | [`D2_2_run_ten_prepared.ipynb`](labs/D2_2_run_ten_prepared.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_2_run_ten_prepared.ipynb) |
| 2.3 | Day 2 · Session 3 | Four controls, then re-run | [`D2_3_add_content_separation.ipynb`](labs/D2_3_add_content_separation.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_3_add_content_separation.ipynb) |
| 2.4 | Day 2 · Session 4 | Score, treat, own | [`D2_4_score_likelihood_impact.ipynb`](labs/D2_4_score_likelihood_impact.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_4_score_likelihood_impact.ipynb) |
| 3.1 | Day 3 · Session 1 | Criteria, missing labels, oversight tiers | [`D3_1_criteria_missing_labels.ipynb`](labs/D3_1_criteria_missing_labels.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_1_criteria_missing_labels.ipynb) |
| 3.2 | Day 3 · Session 2 | Licences, terms and a retirement notice | [`D3_2_licences_provider_terms.ipynb`](labs/D3_2_licences_provider_terms.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_2_licences_provider_terms.ipynb) |
| 3.3 | Day 3 · Session 3 | The system card of the assistant | [`D3_3_write_system_card.ipynb`](labs/D3_3_write_system_card.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_3_write_system_card.ipynb) |
| 3.4 | Day 3 · Session 4 | Limits in plain words | [`D3_4_rewrite_limits_section.ipynb`](labs/D3_4_rewrite_limits_section.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_4_rewrite_limits_section.ipynb) |
<!-- /academy:labs -->

## Capstone

A responsible-use and security pack for an application the participant built, for example in AE-203, or a supplied one: a table of data flows and exits, privacy controls with tests, an attack log before and after controls, a risk register and a system card, submitted as a public repository and followed by a five-minute stakeholder briefing and five minutes of questions

**Submission:** A public GitHub repository holding the pack for an application the participant built or for the supplied one: a table of its data flows and exits with their level and location, privacy controls with their tests, an attack log before and after controls with timestamps, a risk register and a system card with a plain-language statement of limits, with a README that links each part and the commit history kept. Then a five-minute stakeholder briefing and five minutes of questions, in which the assessor asks the participant to justify one control and one accepted risk.

The supplied application and the templates of the pack are in `labs/capstone/`. The rubric: data flows and privacy controls 25, attack testing and controls 25, risk register 20, system card 15, statement of limits 15.

**Assessment:** the pack, scored with this rubric, is 75% of the result; the briefing with its questions is 25%. Passing needs 70% overall and at least 60% on the rubric.

**Before Day 1:** [`labs/PREWORK.md`](labs/PREWORK.md), two hours on the PDPL, the classification levels and the risk list, with an entry quiz as a self-check, without marks. **After the course:** the follow-up task applies the same pack to an application from the participant's own work, with personal data removed.

## Prerequisites

- FN-106 Responsible Data and AI Practice in the Kingdom
- AE-201 Machine Learning Foundations and Model Evaluation
- AE-203 Building Applications on Language Models
- Has built, or can read, a small language model application with retrieval
- Can name the four national data classification levels

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Personal data detection and masking:** regular-expression and dictionary rules (used in the labs), Presidio
- **Language model access:** a free hosted open-weight model, used only with synthetic data (an OpenRouter free model), a scripted stand-in model that runs without a key, a locally served open-weight model or a commercial API under contract, for real data (not used in the labs)
- **Attack test harness for language model applications:** a short harness in Python (used in the labs), promptfoo, PyRIT, garak
- **Output validation:** Pydantic validators, rule-based output filters
- **Fairness metrics:** pandas group-by with bootstrap intervals (used in the labs), Fairlearn
- **Risk register and documentation:** Markdown templates in the repository, a spreadsheet
<!-- /academy:tools -->

<!-- academy:sources -->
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
<!-- /academy:sources -->

### National references

- Personal Data Protection Law and its implementing regulations: https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf and https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf
- PDPL guidelines on minimum data, records of processing activities, destruction, anonymisation and pseudonymisation, and personal data breach procedure: https://sdaia.gov.sa/Documents/MinmumPDGuideline.pdf, https://sdaia.gov.sa/Documents/PersonalDataProcessingActivitiesRecordsGuideline.pdf, https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf and https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataBreachIncidents.pdf
- Regulation on Personal Data Transfer outside the Kingdom: https://sdaia.gov.sa/Documents/RegulationonPersonalDataEN.pdf
- NDMO Data Classification Policy: https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf
- SDAIA AI Ethics Principles: https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf
- SDAIA Generative AI Guidelines: https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf (for government) and https://sdaia.gov.sa/en/SDAIA/about/Files/GenerativeAIPublicEN.pdf (for the public)
- National AI Risk Management Framework: https://sdaia.gov.sa/ar/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryAr.pdf (the full text, in Arabic) and https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf (the English executive summary)
- SDAIA AI Bias Reference Guide: https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/EN-AI-BIAS.pdf
