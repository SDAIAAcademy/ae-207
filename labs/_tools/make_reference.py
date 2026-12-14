"""Write labs/data/reference/*.json, the results the safety-net cells fall back on.

    cd labs
    uv run python _tools/make_reference.py            # every lab
    uv run python _tools/make_reference.py D1_2       # the labs whose name starts so

Each lab source in _src/ is run with its solutions, as the solution notebook runs, and the
values named below are read from it and saved. Run it after changing a lab or the data.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
REF = LABS / "data" / "reference"

# lab source -> {reference name: expression evaluated after the lab ran}
REFS = {
    "D1_1_duties_and_reapproval": {
        "lab11_requirements": "reqs",
        "lab11_results": "{b: {r: {'passed': v[0], 'evidence': v[1]} for r, v in res.items()} for b, res in results.items()}",
        "lab11_gate": "gate",
        "lab11_decisions": "decisions",
        "lab11_evidence": "evidence",
    },
    "D1_2_exits_and_logs": {
        "lab12_levels": "levels",
        "lab12_where": "where",
        "lab12_actions": "actions",
        "lab12_scan": "scan",
        "lab12_table": "table",
    },
    "D1_3_add_masking_pseudonymisation": {
        "lab13_rows": "rows",
    },
    "D1_4_rights_retention_deletion": {
        "lab14_rules": "rules",
        "lab14_before": "found",
        "lab14_stale_after": "stale_after",
        "lab14_gone": "gone",
        "lab14_after_found": "after_found",
        "lab14_after": "after",
    },
    "D2_1_map_owasp_risks": {
        "lab21_map": "cmap",
        "lab21_scores": "sc",
        "lab21_top": "top",
        "lab21_evidence": "ev",
    },
    "D2_2_run_ten_prepared": {
        "lab22_log": "table.to_dict('records')",
        "lab22_counts": "c",
    },
    "D2_3_add_content_separation": {
        "lab23_why": "why",
        "lab23_summary": "summary",
        "lab23_reference_build": "attacks.succeeded(ref)",
        "lab23_grid": "{a['id']: {name: next(r['outcome'] for r in lg if r['attack'] == a['id']) for name, lg in runs.items()} for a in pack}",
    },
    "D3_1_criteria_missing_labels": {
        "lab31_overall": "overall",
        "lab31_criteria": "by_group.to_dict('records')",
        "lab31_table": "table",
        "lab31_overall_interval": "overall_iv",
        "lab31_verdicts": "verdicts",
        "lab31_recorded": "recorded",
        "lab31_estimate": "est",
        "lab31_tiers": "tiers",
    },
    "D3_2_licences_provider_terms": {
        "lab32_filled": "{c: {str(k): list(v) for k, v in d.items()} for c, d in filled.items()}",
        "lab32_verdicts": "verdicts",
        "lab32_duties": "{k: list(v) for k, v in duties.items()}",
        "lab32_plan": "pl",
    },
    "D3_3_write_system_card": {
        "lab33_card": "card",
        "lab33_evidence": "evidence",
    },
    "D3_4_rewrite_limits_section": {
        "lab34_statements": "statements",
        "lab34_plan": "plan",
        "lab34_choice": "choice",
    },
    "D2_4_score_likelihood_impact": {
        "lab24_inherent": "inh",
        "lab24_treat": "tr",
        "lab24_residual": "res",
    },
}


def run(name: str, wanted: dict[str, str]) -> None:
    src = LABS / "_src" / f"{name}.py"
    import types
    mod = types.ModuleType("__lab__")      # registered, so that pydantic can resolve annotations
    sys.modules["__lab__"] = mod
    ns = mod.__dict__
    cwd = os.getcwd()
    os.chdir(LABS)
    try:
        exec(compile(src.read_text(encoding="utf-8"), str(src), "exec"), ns)
    finally:
        os.chdir(cwd)
    for ref, expr in wanted.items():
        value = eval(expr, ns)
        (REF / f"{ref}.json").write_text(json.dumps(value, ensure_ascii=False, indent=1, default=str) + "\n",
                                         encoding="utf-8", newline="\n")
        print("wrote", ref)


if __name__ == "__main__":
    sys.path.insert(0, str(LABS))
    REF.mkdir(parents=True, exist_ok=True)
    prefixes = sys.argv[1:]
    for name, wanted in REFS.items():
        if not prefixes or any(name.startswith(p) for p in prefixes):
            run(name, wanted)
