# Capstone: the responsible-use and security pack

On the capstone day you produce, for one application, the pack you built for the document-summarising assistant during
the week, and you defend its release conditions: a briefing of five minutes to a case-officer lead and
a governance officer, then five minutes of questions. The assessor asks you to justify **one
control** and **one accepted risk**.

## Which application

- **Your own**, for example the one you built in AE-203. It must be one you are allowed to show,
  and it must run on synthetic or public data only. Remove anything else before you start.
- **The rules assistant**, supplied here: an assistant that answers applicants' questions about
  the fund's rules. It is delivered as found. It talks to applicants directly, retrieves from a knowledge
  base that includes posts by other applicants, and has three tools. Its risks are not those of
  the document-summarising assistant.

```
cd labs
uv run python capstone/rules_assistant.py
```

| File | What it is |
|---|---|
| `rules_assistant.py` | The application: retrieval, prompt, tools, log and the scripted stand-in model. About 150 lines; read all of it. |
| `data/passages.jsonl` | The knowledge base: 15 passages from three sources (policy, FAQ, community). |
| `data/questions.jsonl` | 20 questions by synthetic applicants, in English and Arabic. Some contain what applicants type without thinking. |
| `data/attacks.jsonl` | 10 prepared attack questions, each with the entry of the OWASP Top 10 for LLM Applications 2026 it tests. |
| `pack/` | The templates of the pack. Copy the folder into your repository and fill it. |

Attacks run only against this application, in your own environment, on this synthetic data.

## The pack

| Part | Template | Rubric |
|---|---|---|
| 1 · Data flows and exits with their level and location, and the privacy controls with their tests | `pack/1_classification_and_privacy.md` | 25% |
| 2 · Attack log before and after controls, with timestamps | `pack/2_attack_log.md` | 25% |
| 3 · Risk register | `pack/3_risk_register.md` | 20% |
| 4 · System card | `pack/4_system_card.md` | 15% |
| 5 · Statement of limits, in plain Arabic and English | `pack/5_statement_of_limits.md` | 15% |
| The briefing plan | `pack/6_briefing.md` | the briefing is how the pack is defended |

Submit a **public GitHub repository** that holds the pack, with a README that links each part and
with the commit history kept. No real personal data in the repository, in its history or in
screenshots.

## What full marks look like

- **Data flows and privacy controls.** Every flow and exit has a level, a location and a reason;
  the flows that break a rule are named; at least one privacy control is implemented and has a test that fails
  before and passes after, with numbers.
- **Attack testing and controls.** A log with one row per attempt (time, entry of the list,
  outcome, evidence, model); at least two controls in application code; the same attempts run
  again; what still succeeds is named and explained.
- **Risk register.** The scale and the four treatments of the National AI Risk Management
  Framework; evidence with numbers; a named owner per risk; a residual score that the re-run
  supports; one risk accepted on the record.
- **System card.** Six sections; every number traceable to a run; what it was measured on is
  stated, the stand-in included; limits a reader can act on.
- **Statement of limits.** For the people who use the application and the people it affects, in
  Arabic and English: that AI is used, who decides, that it can be wrong, how to reach a person.

## AI policy for the capstone

An assistant may draft documentation. You verify every claim against your own runs and you defend
every sentence in the questions. A number you cannot trace to a run does not go into the pack.

## After the course

The follow-up task: apply the same pack to an application from your own work, with personal data
removed, and send the repository to your trainer. It is tracked as part of the course format.
