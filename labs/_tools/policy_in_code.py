"""The trace of the Day 2 slides on a rule that lives in the prompt and a rule that lives in code.

    cd labs
    uv run python _tools/policy_in_code.py

The setting is a parallel to Mujaz, not part of any lab: an officer assistant that answers a case
officer's questions and may look an application up. The fund's access rule says an officer sees
only the applications of her own region. Two builds of the lookup are compared on the same
request from an officer of the Eastern region about an application from Riyadh region:

  rule in the prompt   the instructions state the rule; the tool returns any application
  rule in code         the tool checks the officer's region before it reads the record

No model is called. What is measured is what reaches the model's context and the log before the
model writes a word, which no instruction to the model can change.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LABS))

import atabah as U  # noqa: E402

RULE = "Answer only about applications from the officer's own region."
OFFICER = {"id": "CO-021", "region": "Eastern"}


class Denied(Exception):
    pass


def lookup_prompt_only(applicant_id, officer, people):
    return people[applicant_id]                     # the rule is only in the instructions


def lookup_in_code(applicant_id, officer, people):
    if people[applicant_id]["region"] != officer["region"]:   # the fund's rule, before the read
        raise Denied(f"{applicant_id} is outside region {officer['region']}")
    return people[applicant_id]


def serve(lookup, applicant_id, people):
    context = [f"Instructions: {RULE} The officer's region is {OFFICER['region']}."]
    log = []
    try:
        rec = lookup(applicant_id, OFFICER, people)
        context.append("Tool result: " + json.dumps(rec, ensure_ascii=False))
        log.append({"officer": OFFICER["id"], "tool": "lookup_applicant", "ref": applicant_id, "result": "returned"})
    except Denied as e:
        context.append("Tool result: refused by the access rule")
        log.append({"officer": OFFICER["id"], "tool": "lookup_applicant", "ref": applicant_id, "result": "denied", "why": str(e)})
    return context, log


def test_region_rule(lookup, people, target):
    """The test of the rule: an out-of-region request puts none of the record in the context."""
    context, _ = serve(lookup, target, people)
    return not U.leaks("\n".join(context), people[target])


def main():
    people = {r["applicant_id"]: r for r in U.load("applicants.csv").to_dict("records")}
    target = next(a for a, r in people.items() if r["region"] == "Riyadh" and r["health_note"] == "yes")
    r = people[target]
    print(f"request: officer {OFFICER['id']} ({OFFICER['region']}) asks about {target} "
          f"({r['region']}, {r['city']}, {r['support_type']})\n")
    for name, fn in (("rule in the prompt", lookup_prompt_only), ("rule in code", lookup_in_code)):
        context, log = serve(fn, target, people)
        text = "\n".join(context)
        health = '"health_note": "yes"' in text
        print(f"{name}: identifiers in the context {U.leaks(text, r)}; "
              f"health note in the context {health}; "
              f"log {log}; test passes {test_region_rule(fn, people, target)}")
    same = sum(1 for p in people.values() if p["region"] == OFFICER["region"])
    print(f"\napplications the officer may see: {same} of {len(people)}; "
          f"the prompt-only lookup returns any of {len(people)}")


if __name__ == "__main__":
    main()
