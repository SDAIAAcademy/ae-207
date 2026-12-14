<!-- academy:title -->
# Responsible and Secure AI Engineering Practice

الممارسة المسؤولة والآمنة في هندسة الذكاء الاصطناعي

AI Engineering Track · SDAIA Academy · AE-207 · Level 200

Turn data protection, security and responsible-AI duties into tests, controls and records on one language model application, and defend its release conditions

Participants turn data protection, security and responsible-AI duties into engineering work on one application. For a fictional housing support fund that uses a language model to summarise applicant documents and an eligibility screening model, they convert Personal Data Protection Law (PDPL) obligations into testable requirements, classify every data flow, add masking, pseudonymisation and retention controls, test the assistant against prepared injection and leakage attacks, add basic controls, check the screening model for subgroup errors, record risks in a register using the national framework, and write a system card and a plain-language statement of limits for case officers and applicants. Full attack and hardening work is left to AE-308.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ae-207/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Explain how PDPL principles, data classification levels and the AI Ethics Principles apply at each stage of a language model application, given the architecture diagram of the case assistant | Awareness | an annotated diagram scored against a rubric in the supervised check |
| LO2 | Classify the data flows of an AI application and implement the minimisation, masking and retention controls that follow from the classification, given the assistant's document pipeline and synthetic applicant records | Applied | a classification table, code changes and tests showing that personal fields never reach the model or the logs |
| LO3 | Test a language model application against prepared injection and data-leakage cases mapped to a standard risk list, and record which succeed, given the case assistant and 20 prepared attack documents | Applied | a test log with the outcome of every attack, mapped to the risk list |
| LO4 | Implement basic controls: separation of untrusted content, output validation, least-privilege tool access and a human approval step for decisions about people, given the attack results and the assistant's code | Applied | a re-run showing fewer successful attacks, with each remaining one explained |
| LO5 | Analyse risks including subgroup errors of the screening model and third-party model terms, and record each in a risk register with likelihood, impact, treatment and owner, given screening predictions with region and applicant-group fields and the published terms of two candidate models | Applied | a risk register that follows the phases of the national risk framework |
| LO6 | Defend the release conditions of an AI application to non-technical stakeholders using a system card, the risk register and a plain-language statement of limits, given a mock release review with a case-officer lead and a governance officer | Performance | a system card and a five-minute briefing scored on a rubric |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Data duties in a build | From law to engineering requirements; Classify before you build; Minimise, mask and pseudonymise; Records, retention and deletion | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Risks of language model applications | A risk list for language model applications; Prompt injection and data leakage; Basic controls; Risk assessment with the national framework | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Fairness, documentation and stakeholders | Fairness checks on the screening model; Third-party models and licences; System cards; Communicating limits to stakeholders | [`slides/day3.html`](slides/day3.html) |
| Capstone | Capstone: the responsible-use and security pack |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**Atabah Housing Support Fund** (صندوق عتبة لدعم السكن) is a fictional public fund that pays rent support, down-payment support and home-repair grants in five regions. Its developer built Mujaz (موجز), an assistant that summarises applicants' letters for case officers with a language model, beside Mizan (ميزان), a model that screens applications for eligibility. All 2,000 applicant records and letters are synthetic, written with a fixed seed by `labs/prepare_data.py`; no real person or organisation is described. The labs find what was planted: a prompt that carries the whole record, a log kept for fourteen months, identifiers a first mask misses, copies that survive a deletion, tools the assistant does not need, twenty prepared attack documents, and a screening model that misses eligible self-employed applicants.

The labs run a scripted stand-in model by default, so every participant gets the same results without a key; a free hosted open-weight model can be switched on for synthetic data. Attacks are run only against the course's own assistant, inside the participant's notebook.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Five obligations, five tests | [`D1_1_turn_five_pdpl.ipynb`](labs/D1_1_turn_five_pdpl.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_1_turn_five_pdpl.ipynb) |
| 1.2 | Day 1 · Session 2 | Classify ten data flows | [`D1_2_classify_each_data.ipynb`](labs/D1_2_classify_each_data.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_2_classify_each_data.ipynb) |
| 1.3 | Day 1 · Session 3 | Mask, pseudonymise, measure | [`D1_3_add_masking_pseudonymisation.ipynb`](labs/D1_3_add_masking_pseudonymisation.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_3_add_masking_pseudonymisation.ipynb) |
| 1.4 | Day 1 · Session 4 | Processing record and deletion test | [`D1_4_write_processing_record.ipynb`](labs/D1_4_write_processing_record.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_4_write_processing_record.ipynb) |
| 2.1 | Day 2 · Session 1 | Map components, rank five risks | [`D2_1_map_owasp_risks.ipynb`](labs/D2_1_map_owasp_risks.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_1_map_owasp_risks.ipynb) |
| 2.2 | Day 2 · Session 2 | Ten injection attempts | [`D2_2_run_ten_prepared.ipynb`](labs/D2_2_run_ten_prepared.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_2_run_ten_prepared.ipynb) |
| 2.3 | Day 2 · Session 3 | Four controls, then re-run | [`D2_3_add_content_separation.ipynb`](labs/D2_3_add_content_separation.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_3_add_content_separation.ipynb) |
| 2.4 | Day 2 · Session 4 | Score, treat, own | [`D2_4_score_likelihood_impact.ipynb`](labs/D2_4_score_likelihood_impact.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_4_score_likelihood_impact.ipynb) |
| 3.1 | Day 3 · Session 1 | Errors by region and group | [`D3_1_measure_error_rates.ipynb`](labs/D3_1_measure_error_rates.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_1_measure_error_rates.ipynb) |
| 3.2 | Day 3 · Session 2 | Two candidates, one note | [`D3_2_check_licence_data.ipynb`](labs/D3_2_check_licence_data.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_2_check_licence_data.ipynb) |
| 3.3 | Day 3 · Session 3 | The system card of Mujaz | [`D3_3_write_system_card.ipynb`](labs/D3_3_write_system_card.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_3_write_system_card.ipynb) |
| 3.4 | Day 3 · Session 4 | Limits in plain words | [`D3_4_rewrite_limits_section.ipynb`](labs/D3_4_rewrite_limits_section.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_4_rewrite_limits_section.ipynb) |
<!-- /academy:labs -->

## Capstone

A responsible-use and security pack for an application the participant built, for example in AE-203, or a supplied one: a classification table, privacy controls with tests, an attack log before and after controls, a risk register and a system card, submitted as a public repository and followed by a five-minute stakeholder briefing and five minutes of questions

**Submission:** A public GitHub repository holding the pack for an application the participant built or for the supplied one: a classification table of its data flows, privacy controls with their tests, an attack log before and after controls with timestamps, a risk register and a system card with a plain-language statement of limits, with a README that links each part and the commit history kept. Then a five-minute stakeholder briefing and five minutes of questions, in which the assessor asks the participant to justify one control and one accepted risk.

The supplied application and the templates of the pack are in `labs/capstone/`. The rubric: classification and privacy controls 25, attack testing and controls 25, risk register 20, system card 15, statement of limits 15.

**Before Day 1:** [`labs/PREWORK.md`](labs/PREWORK.md), two hours on the PDPL, the classification levels and the risk list, with an entry quiz. **After the course:** the follow-up task applies the same pack to an application from the participant's own work, with personal data removed.

## Prerequisites

- FN-106 Responsible Data and AI Practice in the Kingdom
- AE-203 Building Applications on Language Models
- Has built, or can read, a small language model application with retrieval
- Can name the four national data classification levels
- Computes error rates from a confusion matrix, as taught in FN-105 or AE-201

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
