# Changes

## 2027.8.0 (2026-12-22)

The description and outcome 5 say what the data holds, and one slide is more exact. No slide id, lab, data, checkpoint key or practice-question key changed.

- The description and outcome 5 said that labels exist only for "approved cases". In Lab 3.1 and on the slides the labels exist only for assessed cases, so both texts now say "assessed cases".
- Day 1, the slide on transfers outside the Kingdom: without adequate protection abroad, appropriate safeguards open the way only in the cases that the transfer regulation lists.

## 2027.7.0 (2026-12-20)

The public text promises only what the course has. No lab, data, checkpoint or answer key changed.

- Removed: the supervised scenario check, which had no paper in the course. Its 25% is shared between the other two parts: the capstone pack is now 75% of the result and the briefing with its questions 25%. Passing needs 70% overall and at least 60% on the capstone rubric. The README now says this too.
- Changed: the evidence of outcome 1 is the work that shows it, the tests and re-approval decisions of Lab 1.1 and the table of data flows and exits in the capstone pack (`course.json`, README, notes of `where-the-rules-apply`).
- Changed: the AI policy on the Day 1 rules slide no longer names the check. Assistants hint only in the control labs and may draft in the capstone.
- Changed: the entry quiz in `labs/PREWORK.md` is a self-check without marks.

## 2027.6.0 (2026-12-20)

Corrections after a check of every figure and statement against the labs. No answer key, lab data table or lab computation changed.

- Fixed (slides): `limits-and-controls` now says that the screening model misses eligible self-employed applicants at three times the overall rate; the bare "three times as often" did not say compared with whom (against all other applicants it is about five times). The notes of `hidden-misses` no longer call the recorded rates "almost fair": both look low, and the self-employed gap still shows. The notes of `logs-hold-references` give 1,814 prompt characters, as Lab 1.2 prints (they said 1,830).
- Fixed (labs): Lab 3.1 says what a report built on the recorded labels would show; Lab 3.3 counts fifteen measured results and its reference limit compares with the overall rate; the reference briefing of Lab 3.4 no longer calls the approval gate the only control that holds (validation and least privilege hold too); the fund's rules in Lab 3.2 no longer say that a re-test and a re-approval take up to 60 days (they take 25; 60 is the notice the fund asks for).
- Fixed (practice bank): a misconception of `lo2-access-and-correction` counts three stores with the wrong number, the explanation of `lo6-notice` compares only the drafts within both limits, and the stem of `lo4-gate-and-list` says that the pipeline refuses a tool that is not on the list.
- Fixed: the summary of Day 3 Session 1 in course.json says "assessed cases"; the capstone trainer notes list the questions that get the eligibility promise as found, and those that show it after separation.

## 2027.5.0 (2026-12-20)

- Changed (speaker notes only): six questions asked for an answer that the session slide or an earlier slide had already shown. The notes of `flows-not-tables`, `location-not-stated`, `erase-as-found`, `one-text`, `before-and-after` and `for-applicants` now say what the room has seen and ask for what it has not.
- Fixed (speaker notes only): `four-criteria` and `the-pack` asked about a row or a part before its press showed it; the question now follows the press. `erase-as-found` said that the function reports success; it returns without an error and reports nothing.

## 2027.4.0 (2026-12-16)

- Changed (pacing): every deck now reveals lists, cards, flows and result cells one press at a time, in speaking order, with the answer last; the speaker notes say what each press shows and what to ask before it.
- Added: `course-map` (the engine course map) after the Day 1 agenda, and `course-assumes` after the Day 1 Session 1 slide, a refresher of what the course assumes (prompt, personal data and sensitive data under the PDPL, lawful basis, pseudonyms). Removed the four day cards from `three-days-one-application` (the course map shows the days).
- Changed: each term is defined with `<dfn>` where the room first meets it, and course.json lists the terms the build checks. Impact assessment, masking, transfer outside the Kingdom (now with its two lawful routes on the slide), prompt injection, indirect injection, excessive agency, least privilege, schema, residual risk, the four fairness criteria, reject inference, selection bias, human oversight, derivative, retirement notice, shared responsibility, model card, system card and lint are introduced in the session that uses them. Recap callouts on `classification-recall` (classification levels), `three-moves-in-order` (minimisation), `one-map-of-stores` (rights requests), `why-a-risk-list` (tool calls), `the-scale` (risk register), `one-number-hides` (false negative rate) and `open-is-not-a-licence` (open-weight models).
- Changed: headings over measured results are now questions (`drift-measured`, `exits-measured`, `leaks-by-masker`, `quality-cost`, `first-purge`, `erase-as-found`, `the-test-log`, `separation`, `validation`, `before-and-after`, `one-number-hides`, `hidden-misses`, among others); the result and the claim come on the last presses. Kickers name ideas, not labs ("Recall from" and "Measured in Lab" kickers replaced).
- Changed: the course stands alone. Speaker notes point to FN-106, AE-201 and AE-203 for depth instead of relying on them; the on-slide pointer to AE-308 on `component-or-actor` moved to the notes; notes no longer refer to an outside course listing for the AI policy, the two capstone questions or the follow-up task.
- Labs: text that presumed an earlier course reworded in Labs 1.2, 1.3, 2.4 and 3.1 (source, notebook and solution alike); "system card" and "model card" glossed where Labs 3.1 and 3.2 use them before Session 3; `labs/capstone/README.md` and `labs/PREWORK.md` no longer presume AE-203. No code, data, solution or check changed.
- Fixed: `labs/PREWORK.md` now opens `labs/D1_1_duties_and_reapproval.ipynb` (it named a notebook that does not exist).
- Practice bank: the misconception text of `lo1-stage` no longer uses "transfer" before Session 2 defines it. No key changed.

## 2027.3.0 (2026-12-15)

Aligned with the catalog's course boundaries: the law, the classification levels, the risk matrix and data licences are FN-106's and are recalled, not taught again; memorised personal data and security depth are AE-308's.

- Day 1 rebuilt as "Data duties in code". Session 1 now turns the duties of an approved impact assessment into failing tests and a gate that lists what changed since approval, with the changes that need re-approval (new lab `D1_1_duties_and_reapproval`, data `approved_scope.json`, `deployments.json`). Session 2 replaces the classification lab with every exit of personal data: in-Kingdom hosting, transfers, error trackers, backups and logs that keep references, not prompts (new lab `D1_2_exits_and_logs`, data `exits.json`). Session 4 replaces the record of processing with access and correction requests, retention and deletion that reach every store (new lab `D1_4_rights_retention_deletion`).
- Removed from Day 1: `what-you-bring`, `five-obligations`, `public-entity-basis`, `red-then-green`, `four-levels-recap`, `three-rules`, `what-may-reach-hosted`, `rule-as-code`, `masked-is-still-restricted`, `every-prompt-restricted`, `check-classify`, `record-of-processing`, `what-an-ai-record-must-name`, `memorised-is-a-copy`, `remediate-at-the-source`, `breach-in-one-slide`, and `labs/_tools/memorisation_probe.py`. Added: `assessment-describes-one-build`, `changes-that-reopen`, `drift-measured`, `classification-recall`, `in-kingdom-by-default`, `logs-hold-references`, `log-filter-code`, `exits-measured`, `check-exits`, `one-map-of-stores`, `access-request`, `correction-reaches-copies`.
- Day 2, Session 4 retitled "Scoring the assistant's risks from test evidence": it applies the national scale from FN-106 to the test log instead of teaching it (removed `what-moved`, `rule-in-the-prompt`, `audit-without-personal-data`, `four-phases`, `four-treatments`; added `impact-from-harm`).
- Day 3, Session 1 becomes "Fairness criteria, missing labels, oversight": four criteria from AE-201's subgroup errors, reject inference when labels exist only for assessed cases, and oversight graded by impact and reversibility (new lab `D3_1_criteria_missing_labels`). Session 2 becomes "Model licences and provider terms": derivatives, generated data, no training on submitted content, retirement notices and shared duties (new lab `D3_2_licences_provider_terms`).
- Outcomes LO1, LO2 and LO5 reworded; prerequisite AE-201 added; capstone part 1 is now the data flows and exits with their level and location.
- Practice bank: 16 new questions written to the exam-style standard (two of them "choose two"); `lo2-memorised`, `lo5-bias-category` and `lo5-build-buy` removed with their content.
- Case names replaced with descriptions: the case organisation is "a public housing support fund", with its document-summarising assistant, its eligibility screening model and, in the capstone, its rules assistant; the model provider and the open-weight model are Provider A and Model B; regions and cities carry coded labels (Region R1 to R5, City A to K). Files renamed: `labs/assistant.py`, `labs/fund.py`, `labs/data/assistant_log.jsonl`, `labs/capstone/rules_assistant.py`, `labs/data/terms/provider_a_api.md`, `labs/data/terms/model_b_9b.md`; environment variables now start with `AE207_`. Data regenerated with the same seed; every reference result is unchanged apart from the labels.
- Pace: Day 1 about 2,560 on-slide words, Day 2 2,527, Day 3 2,443 (before: 3,998, 3,710, 3,822).
- Review: 12 older practice questions rewritten to the exam-style standard and two added, `lo2-minimise-fields` (data minimisation) and `lo5-licence-flows-down` (the licence of a tuned model); `lo2-derived`, `lo5-residual` and `lo5-terms` removed as copies of deck checkpoints. The bank has 47 practice questions.
- Review: the notes of `assessment-describes-one-build` (Day 1) cite PDPL Article 22 and Article 25 of its Implementing Regulation for the impact assessment.
- Review: the README's outcomes, capstone and prerequisites now match course.json, and the pre-work names AE-201 among the courses it assumes.

## 2027.2.0 (2026-11-24)

- Added: `memorised-is-a-copy` and `remediate-at-the-source` (Day 1, Session 4), on personal data a tuned model has memorised and how to remove it at the training data, with the probe script `labs/_tools/memorisation_probe.py`.
- Added: `rule-in-the-prompt` and `policy-code-test` (Day 2, Session 3), on a sensitive rule written in policy and enforced in code outside the prompt, with the trace script `labs/_tools/policy_in_code.py`.
- Added: `who-does-what` and `unassigned-stays-with-you` (Day 3, Session 2), on reading the split of duties between a model provider and the customer from a contract.
- Added: three practice questions, `lo2-memorised`, `lo4-rule-in-code` and `lo5-shared-duty`.
- Tightened: `first-purge` and `breach-in-one-slide` (Day 1), `audit-without-personal-data` and `what-remains` (Day 2), `open-is-not-a-licence` and `residency-and-classification` (Day 3).
