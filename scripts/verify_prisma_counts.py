#!/usr/bin/env python3
"""Verify the locked V19 PRISMA count chain."""
from pathlib import Path
import csv
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "v19_dual_screening"

def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def main():
    master = read_csv(BASE / "data/prisma/prisma_master_ledger_v19.csv")
    included = read_csv(BASE / "data/prisma/included_ledger_v19.csv")
    excluded = read_csv(BASE / "data/prisma/excluded_ledger_v19.csv")
    eligibility = read_csv(BASE / "data/dual_screening/eligibility_ledger_v19.csv")

    categories = Counter(r["Category"] for r in master)
    inc_roles = Counter(r["Final_Role"] for r in included)
    excl_codes = Counter(r["Exclusion_Code"] for r in excluded)
    eligibility_decisions = Counter(r["Final_Decision"] for r in eligibility)

    expected_categories = {
        "META": 7,
        "EXCL-A": 19,
        "EXCL-B": 22,
        "EXCL-C": 8,
        "EXCL-D": 13,
        "EXCL-F": 6,
        "INC-CORE": 78,
        "INC-BM": 10,
        "INC-CTX": 5,
    }
    expected_inc = {"INC-CORE": 78, "INC-BM": 10, "INC-CTX": 5}
    expected_excl = {"EXCL-A": 19, "EXCL-B": 22, "EXCL-C": 8, "EXCL-D": 13, "EXCL-F": 6}

    checks = [
        (len(master) == 168, "master ledger has 168 rows"),
        (len(included) == 93, "included ledger has 93 rows"),
        (len(excluded) == 68, "excluded ledger has 68 rows"),
        (len(eligibility) == 161, "eligibility ledger has 161 rows"),
        (dict(categories) == expected_categories, "master category counts"),
        (dict(inc_roles) == expected_inc, "included role counts"),
        (dict(excl_codes) == expected_excl, "excluded code counts"),
        (eligibility_decisions.get("INCLUDE") == 93, "eligibility includes 93"),
        (eligibility_decisions.get("EXCLUDE") == 68, "eligibility excludes 68"),
    ]

    failures = [label for ok, label in checks if not ok]
    if failures:
        raise SystemExit("FAIL: " + "; ".join(failures))

    print("PASS: 168 = 7 META + 68 excluded + 93 included; included split 78+10+5; exclusion split 19+22+8+13+6.")

if __name__ == "__main__":
    main()
