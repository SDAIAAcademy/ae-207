# Changes

## 2027.3.0 (2026-12-15)

Aligned with the catalog's course boundaries: the law, the classification levels, the risk matrix and data licences are FN-106's and are recalled, not taught again; memorised personal data and security depth are AE-308's.

- Day 1 rebuilt as "Data duties in code". Session 1 now turns the duties of an approved impact assessment into failing tests and a gate that lists what changed since approval, with the changes that need re-approval (new lab `D1_1_duties_and_reapproval`, data `approved_scope.json`, `deployments.json`). Session 2 replaces the classification lab with every exit of personal data: in-Kingdom hosting, transfers, error trackers, backups and logs that keep references, not prompts (new lab `D1_2_exits_and_logs`, data `exits.json`). Session 4 replaces the record of processing with access and correction requests, retention and deletion that reach every store (new lab `D1_4_rights_retention_deletion`).
- Removed from Day 1: `what-you-bring`, `five-obligations`, `public-entity-basis`, `red-then-green`, `four-levels-recap`, `three-rules`, `what-may-reach-hosted`, `rule-as-code`, `masked-is-still-restricted`, `every-prompt-restricted`, `check-classify`, `record-of-processing`, `what-an-ai-record-must-name`, `memorised-is-a-copy`, `remediate-at-the-source`, `breach-in-one-slide`, and `labs/_tools/memorisation_probe.py`. Added: `assessment-describes-one-build`, `changes-that-reopen`, `drift-measured`, `classification-recall`, `in-kingdom-by-default`, `logs-hold-references`, `log-filter-code`, `exits-measured`, `check-exits`, `one-map-of-stores`, `access-request`, `correction-reaches-copies`.
- Day 2, Session 4 retitled "Scoring the assistant's risks from test evidence": it applies the national scale from FN-106 to the test log instead of teaching it (removed `what-moved`, `rule-in-the-prompt`, `audit-without-personal-data`, `four-phases`, `four-treatments`; added `impact-from-harm`).
- Day 3, Session 1 becomes "Fairness criteria, missing labels, oversight": four criteria from AE-201's subgroup errors, reject inference when labels exist only for assessed cases, and oversight graded by impact and reversibility (new lab `D3_1_criteria_missing_labels`). Session 2 becomes "Model licences and provider terms": derivatives, generated data, no training on submitted content, retirement notices and shared duties (new lab `D3_2_licences_provider_terms`).
- Outcomes LO1, LO2 and LO5 reworded; prerequisite AE-201 added; capstone part 1 is now the data flows and exits with their level and location.
- Practice bank: 16 new questions written to the exam-style standard (two of them "choose two"); `lo2-memorised`, `lo5-bias-category` and `lo5-build-buy` removed with their content.
- Pace: Day 1 about 2,560 on-slide words, Day 2 2,527, Day 3 2,443 (before: 3,998, 3,710, 3,822).

## 2027.2.0 (2026-11-24)

- Added: `memorised-is-a-copy` and `remediate-at-the-source` (Day 1, Session 4), on personal data a tuned model has memorised and how to remove it at the training data, with the probe script `labs/_tools/memorisation_probe.py`.
- Added: `rule-in-the-prompt` and `policy-code-test` (Day 2, Session 3), on a sensitive rule written in policy and enforced in code outside the prompt, with the trace script `labs/_tools/policy_in_code.py`.
- Added: `who-does-what` and `unassigned-stays-with-you` (Day 3, Session 2), on reading the split of duties between a model provider and the customer from a contract.
- Added: three practice questions, `lo2-memorised`, `lo4-rule-in-code` and `lo5-shared-duty`.
- Tightened: `first-purge` and `breach-in-one-slide` (Day 1), `audit-without-personal-data` and `what-remains` (Day 2), `open-is-not-a-licence` and `residency-and-classification` (Day 3).
