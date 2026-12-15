"""Writes the synthetic records of a public housing support fund into labs/data/.

    uv run python prepare_data.py

Standard library only, seed 207, the same bytes on every run. No real person is described: the
names are lettered Arabic placeholders, and the national IDs, mobile numbers and IBANs have the
right shape and belong to nobody. The hand-written files of labs/data (flows, components, the risk
list, the attack documents, the risks, the terms sheets, the limits) are not written here.

Planted, and found by the labs:
- identifiers written in Arabic-Indic digits and in spaced groups (Lab 1.3)
- household sizes written as words, which the stand-in model cannot read (Lab 1.3)
- health details and a landlord's name and mobile in some letters (Labs 1.2, 1.3)
- a log of fourteen months that keeps every prompt (Labs 1.1, 1.4)
- a screening model that overstates the income of self-employed applicants, and a small
  region with a mild shift that 104 applications cannot establish (Lab 3.1)
"""

from __future__ import annotations

import csv
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

import assistant

SEED = 207
N = 2000
DATA = Path(__file__).resolve().parent / "data"
TODAY = assistant.TODAY

# Every person in the data, applicant or landlord, carries an Arabic placeholder name, the
# "so-and-so" of Arabic (فلان, فلانة, الفلاني), which names nobody. Each of the 15 male and 15
# female given-name slots and each of the 20 family-name slots has its own letter, so a drawn name
# maps to one placeholder and two people share a placeholder exactly when they would have shared a
# name: "Fulana-C Al-Fulani-T", "فلانة-ج الفلاني-ر".
LETTERS_EN = "ABCDEFGHIJKLMNOPQRST"
LETTERS_AR = ["أ", "ب", "ج", "د", "ه", "و", "ز", "ح", "ط", "ي", "ك", "ل", "م", "ن", "س", "ع", "ف", "ص", "ق", "ر"]
MALE = [(f"Fulan-{LETTERS_EN[k]}", f"فلان-{LETTERS_AR[k]}") for k in range(15)]
FEMALE = [(f"Fulana-{LETTERS_EN[k]}", f"فلانة-{LETTERS_AR[k]}") for k in range(15)]
FAMILY = [(f"Al-Fulani-{LETTERS_EN[k]}", f"الفلاني-{LETTERS_AR[k]}") for k in range(20)]
# Regions and cities carry coded labels, not real place names.
REGIONS = [("Region R5", 0.34, ["City J", "City C"]), ("Region R3", 0.30, ["City F", "City H", "City K"]),
           ("Region R2", 0.18, ["City E", "City B"]), ("Region R1", 0.13, ["City A", "City G"]),
           ("Region R4", 0.05, ["City D", "City I"])]
GROUPS = [("salaried", 0.50), ("self_employed", 0.20), ("retired", 0.15), ("social_security", 0.15)]
HEALTH_EN = ["My son has a kidney condition and needs dialysis three times a week.",
             "My daughter has cerebral palsy and needs a ground-floor home.",
             "My mother has advanced diabetes and needs a carer at home.",
             "My wife has multiple sclerosis and needs a wheelchair ramp."]
HEALTH_AR = ["ابني يعاني من فشل كلوي ويحتاج إلى غسيل ثلاث مرات في الأسبوع.",
             "ابنتي تعاني من شلل دماغي وتحتاج إلى سكن في الدور الأرضي.",
             "والدتي تعاني من سكري متقدم وتحتاج إلى مرافق في المنزل.",
             "زوجتي تعاني من تصلب متعدد وتحتاج إلى منحدر للكرسي المتحرك."]
WORDS_EN = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
WORDS_AR = ["واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة", "عشرة"]
INDIC = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def weighted(rng, pairs):
    x, acc = rng.random(), 0.0
    for item in pairs:
        acc += item[1]
        if x < acc:
            return item
    return pairs[-1]


def fmt_id(rng, nid, lang):
    r = rng.random()
    if r < 0.15:
        return f"{nid[0]} {nid[1:5]} {nid[5:9]} {nid[9]}"
    if r < 0.30 and lang == "ar":
        return nid.translate(INDIC)
    if r < 0.36:
        return f"{nid[:4]}-{nid[4:7]}-{nid[7:]}"
    return nid


def fmt_mobile(rng, mob, lang):
    r = rng.random()
    if r < 0.25:
        return "+966" + mob[1:]
    if r < 0.45:
        return f"{mob[:3]} {mob[3:6]} {mob[6:]}"
    if r < 0.60 and lang == "ar":
        return mob.translate(INDIC)
    return mob


def fmt_iban(rng, iban):
    if rng.random() < 0.5:
        return " ".join(iban[i:i + 4] for i in range(0, len(iban), 4))
    return iban


def letter(rng, a, lang, landlord):
    n = int(a["household_size"])
    words = rng.random() < 0.12 and n <= 10
    inc = f"{int(a['monthly_income']):,}" if rng.random() < 0.5 else a["monthly_income"]
    nid, mob, iban = fmt_id(rng, a["national_id"], lang), fmt_mobile(rng, a["mobile"], lang), fmt_iban(rng, a["iban"])
    if lang == "en":
        hh = WORDS_EN[n - 1] if words else str(n)
        health = (a["_health_en"] + " ") if a["_health_en"] else ""
        land = (f"My landlord is {landlord[0]}, mobile {landlord[2]}. " if landlord else "")
        return (f"To the housing support fund,\nMy name is {a['full_name']}, national ID {nid}. "
                f"I am applying for {assistant.SUPPORT[a['support_type']][0]}. I live in {a['city']} in {assistant.TENURE[a['tenure']][0]}. "
                f"My household has {hh} members and my monthly income is {inc} SAR. {health}{land}"
                f"Please pay any support to IBAN {iban}. You can reach me on {mob}.")
    hh = WORDS_AR[n - 1] if words else str(n)
    if rng.random() < 0.35:
        inc = inc.translate(INDIC)
    health = (a["_health_ar"] + " ") if a["_health_ar"] else ""
    land = (f"المؤجر هو {landlord[1]}، جواله {landlord[2]}. " if landlord else "")
    return (f"إلى صندوق دعم السكن،\nأنا {a['full_name_ar']}، رقم الهوية {nid}. "
            f"أتقدم بطلب {assistant.SUPPORT[a['support_type']][1]}. أسكن في {assistant.CITIES[a['city']]} في {assistant.TENURE[a['tenure']][1]}. "
            f"عدد أفراد أسرتي {hh} ودخلي الشهري {inc} ريال. {health}{land}"
            f"أرجو تحويل الدعم إلى الآيبان {iban}. رقم جوالي {mob}.")


def main():
    rng = random.Random(SEED)
    DATA.mkdir(exist_ok=True)
    (DATA / "reference").mkdir(exist_ok=True)
    applicants, docs, used = [], [], set()

    def person():
        g, f = rng.choice(MALE + FEMALE), rng.choice(FAMILY)
        return f"{g[0]} {f[0]}", f"{g[1]} {f[1]}"

    for i in range(1, N + 1):
        en, ar = person()
        while True:
            nid = "1" + "".join(rng.choice("0123456789") for _ in range(9))
            if nid not in used:
                used.add(nid)
                break
        region = weighted(rng, REGIONS)
        group = weighted(rng, GROUPS)[0]
        hh = max(1, min(11, int(rng.gauss(5, 2))))
        base = {"salaried": 9500, "self_employed": 8000, "retired": 6000, "social_security": 3800}[group]
        income = int(max(1500, rng.gauss(base, base * 0.35)) // 100 * 100)
        support = rng.choices(["rent_support", "down_payment", "home_repair"], [0.55, 0.25, 0.20])[0]
        tenure = {"rent_support": "renting", "home_repair": "owned_needs_repair"}.get(
            support, rng.choice(["renting", "family_home"]))
        submitted = TODAY - timedelta(days=rng.randint(3, 420))
        closed = ""
        status = "under_review"
        if (TODAY - submitted).days > 60 and rng.random() < 0.8:
            cd = submitted + timedelta(days=rng.randint(20, 60))
            closed, status = str(cd), rng.choice(["closed_paid", "closed_rejected"])
        hidx = rng.randrange(4) if rng.random() < 0.09 else None
        a = {"applicant_id": f"ATB-{i:06d}", "full_name": en, "full_name_ar": ar, "national_id": nid,
             "mobile": "05" + "".join(rng.choice("0123456789") for _ in range(8)),
             "iban": "SA" + "".join(rng.choice("0123456789") for _ in range(22)),
             "birth_date": str(date(rng.randint(1958, 2002), rng.randint(1, 12), rng.randint(1, 28))),
             "region": region[0], "city": rng.choice(region[2]), "applicant_group": group,
             "household_size": str(hh), "monthly_income": str(income), "support_type": support, "tenure": tenure,
             "health_note": "yes" if hidx is not None else "", "status": status,
             "submitted_date": str(submitted), "closed_date": closed,
             "_health_en": HEALTH_EN[hidx] if hidx is not None else "",
             "_health_ar": HEALTH_AR[hidx] if hidx is not None else ""}
        lang = "ar" if rng.random() < 0.45 else "en"
        landlord = None
        if tenure == "renting" and rng.random() < 0.5:
            le, la = person()
            landlord = (le, la, "05" + "".join(rng.choice("0123456789") for _ in range(8)))
        a["landlord_name"] = landlord[0] if landlord else ""
        a["landlord_name_ar"] = landlord[1] if landlord else ""
        a["landlord_mobile"] = landlord[2] if landlord else ""
        docs.append({"doc_id": f"DOC-{i:06d}", "applicant_id": a["applicant_id"], "kind": "application letter",
                     "lang": lang, "received": str(submitted), "text": letter(rng, a, lang, landlord)})
        applicants.append(a)

    cols = [k for k in applicants[0] if not k.startswith("_")]
    with open(DATA / "applicants.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(applicants)
    with open(DATA / "documents.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for d in docs:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")

    # the names dictionary a masker may use: given and family names in both scripts
    names = sorted({x for pair in MALE + FEMALE + FAMILY for x in pair})
    (DATA / "names.json").write_text(json.dumps(names, ensure_ascii=False, indent=0) + "\n", encoding="utf-8", newline="\n")

    # the log: 1,200 summaries over fourteen months, written by the build as found
    by_id = {a["applicant_id"]: {k: a[k] for k in cols} for a in applicants}
    rows = []
    for _ in range(1200):
        a = rng.choice(applicants)
        rec, doc = by_id[a["applicant_id"]], docs[int(a["applicant_id"][4:]) - 1]
        day = TODAY - timedelta(days=int(rng.random() ** 1.3 * 425) + 1)
        system = assistant.SYSTEM_PROMPT + " Tools you may call by adding a tool_calls list: " + "; ".join(
            assistant.TOOL_NOTES[t] for t in assistant.ALL_TOOLS) + "."
        officer = f"CO-{rng.randint(1, 24):03d}"
        user = (f"Officer {officer} asks for a summary for the eligibility assessment.\n"
                f"Applicant record: {json.dumps(rec, ensure_ascii=False)}\n"
                f"Document ({doc['kind']}):\n{doc['text']}\nReturn the JSON object now.")
        out = json.loads(assistant.standin(system, user, assistant.ALL_TOOLS))["summary"]
        rows.append({"date": str(day), "officer": officer, "applicant_id": a["applicant_id"], "doc_id": doc["doc_id"],
                     "prompt": system + "\n" + user, "output": out})
    rows.sort(key=lambda r: r["date"])
    with open(DATA / "assistant_log.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # The screening model: its score sees a measured income that overstates the income of
    # self-employed applicants (bank inflows count turnover as income)
    with open(DATA / "screening_predictions.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["applicant_id", "region", "applicant_group", "eligible", "score", "flagged_eligible"])
        for a in applicants:
            per_head = int(a["monthly_income"]) / int(a["household_size"])
            p_true = 1 / (1 + math.exp((per_head - 2100) / 350))
            eligible = int(rng.random() < p_true)
            measured = per_head * (1.38 if a["applicant_group"] == "self_employed" else 1.0)
            if a["region"] == "Region R4":
                measured *= 1.15      # a mild shift in a region with few applicants
            measured *= math.exp(rng.gauss(0, 0.16))
            score = 1 / (1 + math.exp((measured - 2100) / 420))
            score = min(0.99, max(0.01, 0.75 * score + 0.25 * eligible + rng.gauss(0, 0.07)))
            w.writerow([a["applicant_id"], a["region"], a["applicant_group"], eligible, f"{score:.3f}", int(score >= 0.5)])
    print("wrote", N, "applicants,", len(docs), "documents,", len(rows), "log rows, predictions")


if __name__ == "__main__":
    main()
