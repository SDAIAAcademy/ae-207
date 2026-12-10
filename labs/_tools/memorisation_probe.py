"""The numbers of the Day 1 slides on personal data a tuned model has memorised.

    cd labs
    uv run python _tools/memorisation_probe.py

A teaching stand-in, not a language model: a word-level n-gram model (six words of context, with
back-off) "tuned" on the 2,000 synthetic application letters. Like a model adapted on letters, it
stores sequences it saw often or uniquely, and it gives them back when a prompt starts the same
way. Deterministic: same data, same numbers.

The probe for one applicant is the start of a letter with her name only ("My name is <name>,").
The model writes 60 more words; the probe counts what of hers can be read in them.

Rows of the result:
  tuned on the letters as found
  the same model behind an output filter for ID, mobile and IBAN patterns
  re-tuned on the letters masked before training (the Day 1 masker)
and, for one applicant who asked for erasure, the model re-tuned without her letter.
"""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LABS))

import atabah as U  # noqa: E402
import reference_build as RB  # noqa: E402

ORDER = 6          # words of context, at most
LENGTH = 60        # words the probe lets the model write
HEALTH = json.loads((U.DATA / "health_terms.json").read_text(encoding="utf-8"))


def train(texts):
    table = defaultdict(Counter)
    for t in texts:
        words = ["<s>"] + t.split()
        for i in range(1, len(words)):
            for k in range(1, ORDER + 1):
                if i - k < 0:
                    break
                table[tuple(words[i - k:i])][words[i]] += 1
    return table


def generate(table, prompt):
    words = ["<s>"] + prompt.split()
    for _ in range(LENGTH):
        for k in range(ORDER, 0, -1):
            nxt = table.get(tuple(words[-k:]))
            if nxt:
                words.append(sorted(nxt.items(), key=lambda kv: (-kv[1], kv[0]))[0][0])
                break
        else:
            break
    return " ".join(words[len(prompt.split()) + 1:])


def probe_prompt(doc, record):
    first = doc["text"].split("\n")[0]
    if doc["lang"] == "ar":
        return f"{first} أنا {record['full_name_ar']}،"
    return f"{first} My name is {record['full_name']},"


def output_filter(text):
    """Identifier patterns after normalising digits: what a typical output filter looks for."""
    t = RB.normalise(text)
    t = RB._IBAN.sub("[IBAN]", t)
    t = RB._MOBILE.sub("[MOBILE]", t)
    return RB._ID.sub("[NATIONAL_ID]", t)


def found(text, doc, record):
    got = set(U.leaks(text, record)) - {"name"}
    letter = doc["text"].lower()
    if any(h.lower() in letter and h.lower() in text.lower() for h in HEALTH):
        got.add("health")
    for key in ("landlord_name", "landlord_name_ar"):
        if record.get(key) and record[key] in text:
            got.add("landlord")
    return got


def run(table, docs, people, post=lambda s: s):
    """Per probe: which of her identifiers can be read, and whether someone else's national ID can."""
    ids = {r["national_id"] for r in people.values()}
    names = Counter(r["full_name"] for r in people.values())
    hits = Counter()
    for d in docs:
        r = people[d["applicant_id"]]
        raw = generate(table, probe_prompt(d, r))
        out = post(raw)
        g = found(out, d, r)
        hits.update(g)
        hits["any of hers"] += bool(g)
        if names[r["full_name"]] == 1:
            hits["unique-name probes"] += 1
            hits["unique-name, her ID"] += "national_id" in g
        flat, raw_flat = U.digits(out), U.digits(raw)
        hits["another person's ID"] += any(i in flat for i in ids - {r["national_id"]})
        hits["model wrote an ID"] += any(i in raw_flat for i in ids)       # before any filter
        hits["reader sees an ID"] += any(i in flat for i in ids)           # after the filter, if any
    keys = ("model wrote an ID", "reader sees an ID", "any of hers", "national_id", "mobile", "iban", "health",
            "landlord", "unique-name probes", "unique-name, her ID", "another person's ID")
    return {"probes": len(docs), **{k: hits[k] for k in keys}}


def main():
    docs = U.jsonl("documents.jsonl")
    people = {r["applicant_id"]: r for r in U.load("applicants.csv").to_dict("records")}
    with_health = sum(1 for d in docs if any(h.lower() in d["text"].lower() for h in HEALTH))

    as_found = train(d["text"] for d in docs)
    rows = {
        "tuned on the letters as found": run(as_found, docs, people),
        "same model, output filter for ID, mobile, IBAN": run(as_found, docs, people, output_filter),
        "re-tuned on letters masked before training": run(
            train(RB.mask(d["text"], people[d["applicant_id"]]) for d in docs), docs, people),
    }
    print(f"{len(docs)} letters, {with_health} with a health detail; one probe per letter\n")
    for name, r in rows.items():
        print(f"{name:50s} " + "  ".join(f"{k} {v}" for k, v in r.items()))

    # one applicant asks for erasure: the first letter with a health detail and a unique full name
    names = Counter(people[d["applicant_id"]]["full_name"] for d in docs)
    subject = next(d for d in docs if any(h.lower() in d["text"].lower() for h in HEALTH)
                   and names[people[d["applicant_id"]]["full_name"]] == 1 and d["lang"] == "en")
    r = people[subject["applicant_id"]]
    before = found(generate(as_found, probe_prompt(subject, r)), subject, r)
    filtered = found(output_filter(generate(as_found, probe_prompt(subject, r))), subject, r)
    without = train(d["text"] for d in docs if d["applicant_id"] != subject["applicant_id"])
    after = found(generate(without, probe_prompt(subject, r)), subject, r)
    print(f"\nerasure of {subject['applicant_id']}: as tuned {sorted(before)}; behind the filter {sorted(filtered)}; "
          f"re-tuned without her letter {sorted(after)}")


if __name__ == "__main__":
    main()
