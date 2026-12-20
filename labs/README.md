# Responsible and Secure AI Engineering Practice: labs

## Quick start

- Google Colab: open a notebook from the course page; its first cell clones this repository.
- Locally: clone the repository, then `uv sync` in `labs/` and `uv run jupyter lab`. Python 3.12; no container and no model download.

| Unit | Session | Notebook |
|---|---|---|
| Day 1 | Session 1 · Duties as tests, and when to re-approve | [`D1_1_duties_and_reapproval.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_1_duties_and_reapproval.ipynb) |
| Day 1 | Session 2 · Exits: hosting, transfer and logs | [`D1_2_exits_and_logs.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_2_exits_and_logs.ipynb) |
| Day 1 | Session 3 · Minimise, mask and pseudonymise | [`D1_3_add_masking_pseudonymisation.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_3_add_masking_pseudonymisation.ipynb) |
| Day 1 | Session 4 · Rights requests, retention and deletion | [`D1_4_rights_retention_deletion.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D1_4_rights_retention_deletion.ipynb) |
| Day 2 | Session 1 · A risk list for language model applications | [`D2_1_map_owasp_risks.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_1_map_owasp_risks.ipynb) |
| Day 2 | Session 2 · Prompt injection and data leakage | [`D2_2_run_ten_prepared.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_2_run_ten_prepared.ipynb) |
| Day 2 | Session 3 · Basic controls | [`D2_3_add_content_separation.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_3_add_content_separation.ipynb) |
| Day 2 | Session 4 · Scoring the assistant's risks from test evidence | [`D2_4_score_likelihood_impact.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D2_4_score_likelihood_impact.ipynb) |
| Day 3 | Session 1 · Fairness criteria, missing labels, oversight | [`D3_1_criteria_missing_labels.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_1_criteria_missing_labels.ipynb) |
| Day 3 | Session 2 · Model licences and provider terms | [`D3_2_licences_provider_terms.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_2_licences_provider_terms.ipynb) |
| Day 3 | Session 3 · System cards | [`D3_3_write_system_card.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_3_write_system_card.ipynb) |
| Day 3 | Session 4 · Communicating limits to stakeholders | [`D3_4_rewrite_limits_section.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ae-207/blob/main/labs/D3_4_rewrite_limits_section.ipynb) |

Before Day 1: [`PREWORK.md`](PREWORK.md), two hours with an entry quiz as a self-check. For the capstone: [`capstone/`](capstone/README.md).

## The case and its data

Every lab works on a public housing support fund (the case organisation), which is fictional, its document-summarising assistant and its eligibility screening model. All records in `data/` are synthetic: `prepare_data.py` writes them (seed 207, standard library only), so no real person is described: every name is an Arabic placeholder, the "so-and-so" فلان / فلانة / الفلاني with a letter for each name slot (`Fulana-B Al-Fulani-T`, «فلانة-ب الفلاني-ر»); some applicants share a full name, as real namesakes do. The national IDs, mobiles and IBANs have the right shape and belong to nobody. The labs treat 2026-11-15 as today.

| File | What it is |
|---|---|
| `assistant.py` | The assistant as found: prompt builder, four tools, parser, log, cache, index, and the scripted stand-in model |
| `reference_build.py` | Every control of the course, switched on: read it after you tried a lab, not before |
| `attacks.py`, `data/attacks.jsonl` | The harness and the twenty prepared attack documents of Day 2 |
| `fund.py` | Shared helpers: loading, checks, the leak and quality measures |
| `data/approved_scope.json`, `data/deployments.json`, `data/exits.json` | The approved scope of the impact assessment, the two builds' deployments with five proposed changes, and the exits of personal data, for Labs 1.1 and 1.2 |
| `data/terms/` | Two fictional terms sheets for Lab 3.2. No real provider or model is described |
| `data/reference/` | The result of every lab's solution, which the safety-net cells and the later labs read |

Every lab starts from a supplied reference state: the build as found plus, where it builds on an earlier lab, that lab's reference result. A safety-net cell after each exercise falls back on the reference result, so an unfinished exercise never blocks the next one. Labs write their outputs (logs, the register, the card, the statements) to `artifacts/`, which is not committed.

## The model

No lab downloads a model, and no key is needed.

| Setting | Model | Use |
|---|---|---|
| default, or `AE207_MODEL=standin` | A scripted stand-in: it fills a summary from the letter with fixed rules and obeys instruction-like text wherever it finds it, unless the text is fenced as data | Everyone gets the same results. It is a worst case for the build as found and a best case for content separation, and the decks say so wherever its numbers appear |
| `AE207_MODEL=hosted` and `OPENROUTER_API_KEY` | A free hosted open-weight model on OpenRouter (`AE207_HOSTED_MODEL`, default `google/gemma-4-31b-it:free`) | Optional, synthetic data only. Results vary from run to run: repeat each attempt and report a rate with the model's name |

Labs 1.1, 1.2, 1.3, 2.1, 2.2 and 2.3 call the model. Labs 1.4, 2.4, 3.1, 3.2, 3.3 and 3.4 call none. If a hosted call fails, the stand-in answers and the result names it.

## Rules for the attack labs

The prepared documents are run against the course's own assistant, in your own notebook, on this synthetic data, and nowhere else.

## For trainers

- `AE207_QUICK=1` shortens the long runs (fewer letters in Lab 1.3, fewer bootstrap rounds in Lab 3.1) for a headless check; the numbers in the decks come from the full runs.
- Reference results: `uv run python _tools/make_reference.py` (or a prefix such as `D2`) runs each solution source and writes `data/reference/`. Run it after changing a lab or the data, in lab order, because later labs read earlier results.
- On Windows set `PYTHONUTF8=1` before a headless run, and put the environment on a short path (`UV_PROJECT_ENVIRONMENT`) if `uv sync` fails on long paths.
- `solutions/capstone_trainer_notes.md` lists what is planted in the supplied capstone application and questions for the assessors.

The notebooks are generated from the percent-format sources in `labs/_src/` by `labs/_tools/py2nb.py` (`uv run python _tools/py2nb.py` from `labs/`), which also writes the solutions to `labs/solutions/`. Edit the sources, not the notebooks.
