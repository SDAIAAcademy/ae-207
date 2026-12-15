"""Write the Day 3 data that prepare_data.py does not: the labels a live screening process records.

    cd labs
    uv run python _tools/make_day3_data.py

Reads data/screening_predictions.csv (the pilot year, in which officers assessed every one of the
2,000 applications) and writes data/screening_live_labels.csv: what the fund would have recorded
had the screening model run live that year. Officers assess every flagged application. An unflagged one is
assessed only when it falls in a random review of 10% of the unflagged applications, or when the
applicant appeals; the rest are never assessed and have no recorded outcome. Eligible applicants
who were not flagged appeal more often than ineligible ones. Standard library only, seed 2077:
the same bytes on every run.
"""

from __future__ import annotations

import csv
import random
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
DATA = LABS / "data"
SEED = 2077
REVIEW_SHARE = 0.10                        # random review of unflagged applications
APPEAL = {1: 0.30, 0: 0.06}                # chance of an appeal by an unflagged applicant, by true outcome


def main() -> None:
    rng = random.Random(SEED)
    with open(DATA / "screening_predictions.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    unflagged = [r["applicant_id"] for r in rows if r["flagged_eligible"] == "0"]
    review = set(rng.sample(sorted(unflagged), round(REVIEW_SHARE * len(unflagged))))
    out = []
    for r in rows:
        if r["flagged_eligible"] == "1":
            why = "flagged"
        elif r["applicant_id"] in review:
            why = "random_review"
        elif rng.random() < APPEAL[int(r["eligible"])]:
            why = "appeal"
        else:
            why = "none"
        out.append({"applicant_id": r["applicant_id"], "region": r["region"], "applicant_group": r["applicant_group"],
                    "score": r["score"], "flagged_eligible": r["flagged_eligible"], "assessed_because": why,
                    "recorded_eligible": "" if why == "none" else r["eligible"]})
    with open(DATA / "screening_live_labels.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    counts = {k: sum(o["assessed_because"] == k for o in out) for k in ("flagged", "random_review", "appeal", "none")}
    print("wrote screening_live_labels.csv:", counts)


if __name__ == "__main__":
    main()
