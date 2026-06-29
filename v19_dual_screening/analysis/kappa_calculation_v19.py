#!/usr/bin/env python3
"""Check the public V19 kappa summary against the released CSV files.

The record-level reviewer-by-reviewer sheet used to derive the reported kappa
values is summarised in the V19 workbook and public kappa file. This script
checks the public release package for the same locked counts and reported values.
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "v19_dual_screening"

EXPECTED = {
    "screened": 161,
    "included": 93,
    "excluded": 68,
    "inc_core": 78,
    "inc_bm": 10,
    "inc_ctx": 5,
    "boundary_cases": 10,
    "decision_changes_min": 4,
    "binary_kappa": "0.82",
    "role_kappa": "0.80",
}

def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def main():
    eligibility = read_csv(BASE / "data/dual_screening/eligibility_ledger_v19.csv")
    method = read_csv(BASE / "data/dual_screening/method_ledger_full_v19.csv")
    disagreements = read_csv(BASE / "data/dual_screening/disagreement_log_v19.csv")
    changes = read_csv(BASE / "data/dual_screening/decision_changes_v19.csv")
    kappa_text = (BASE / "analysis/kappa_results_v19.md").read_text(encoding="utf-8")

    included = [r for r in eligibility if r.get("Final_Decision") == "INCLUDE"]
    excluded = [r for r in eligibility if r.get("Final_Decision") == "EXCLUDE"]
    role_counts = {}
    for r in included:
        role_counts[r.get("Final_Role_or_Exclusion", "")] = role_counts.get(r.get("Final_Role_or_Exclusion", ""), 0) + 1

    checks = [
        (len(eligibility) == EXPECTED["screened"], "screened records"),
        (len(included) == EXPECTED["included"], "included records"),
        (len(excluded) == EXPECTED["excluded"], "excluded records"),
        (role_counts.get("INC-CORE") == EXPECTED["inc_core"], "INC-CORE records"),
        (role_counts.get("INC-BM") == EXPECTED["inc_bm"], "INC-BM records"),
        (role_counts.get("INC-CTX") == EXPECTED["inc_ctx"], "INC-CTX records"),
        (len(method) == EXPECTED["included"], "method ledger rows"),
        (len(disagreements) == EXPECTED["boundary_cases"], "boundary cases"),
        (len(changes) >= EXPECTED["decision_changes_min"], "decision-change rows"),
        (EXPECTED["binary_kappa"] in kappa_text, "binary kappa text"),
        (EXPECTED["role_kappa"] in kappa_text, "role kappa text"),
    ]

    failures = [label for ok, label in checks if not ok]
    if failures:
        raise SystemExit("FAIL: " + ", ".join(failures))
    print("PASS: V19 kappa summary and released ledgers match the locked public counts.")

if __name__ == "__main__":
    main()
