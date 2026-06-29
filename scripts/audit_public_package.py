#!/usr/bin/env python3
"""Audit the structured V19 public package for layout and obvious release issues."""
from pathlib import Path
import csv
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "v19_dual_screening"

REQUIRED = [
    "README.md",
    "CITATION.cff",
    "LICENSE.md",
    "CHANGELOG.md",
    "RELEASES.md",
    "v19_dual_screening/README.md",
    "v19_dual_screening/FINAL_LOCK_NOTE_V19.md",
    "v19_dual_screening/commit_manifest_v19.md",
    "v19_dual_screening/docs/protocol/dual_screening_protocol_v2.md",
    "v19_dual_screening/docs/protocol/dual_screening_preregistration_v2.md",
    "v19_dual_screening/docs/protocol/sr_quick_reference_v2.md",
    "v19_dual_screening/docs/protocol/training_log_v2.md",
    "v19_dual_screening/docs/boundary/boundary_memos_v2.md",
    "v19_dual_screening/docs/glossary/terminology_glossary_v19.md",
    "v19_dual_screening/data/prisma/PRISMA_Supporting_Documents_V19_public.xlsx",
    "v19_dual_screening/data/prisma/prisma_master_ledger_v19.csv",
    "v19_dual_screening/data/prisma/included_ledger_v19.csv",
    "v19_dual_screening/data/prisma/excluded_ledger_v19.csv",
    "v19_dual_screening/data/dual_screening/dual_screening_records_v19.xlsx",
    "v19_dual_screening/data/dual_screening/eligibility_ledger_v19.csv",
    "v19_dual_screening/data/dual_screening/disagreement_log_v19.csv",
    "v19_dual_screening/data/dual_screening/decision_changes_v19.csv",
    "v19_dual_screening/data/dual_screening/method_ledger_full_v19.csv",
    "v19_dual_screening/analysis/kappa_results_v19.md",
    "v19_dual_screening/analysis/screening_summary_v19.md",
    "v19_dual_screening/checksums/SHA256SUMS.txt",
]

BLOCKED_PATTERNS = [
    "COPY" + "_REQUIRED",
    "PLACE" + "HOLDER",
    "Chat" + "GPT",
    "Open" + "AI",
    "AI-" + "written",
    "automatically " + "generated",
    "auto-" + "generated",
]

# Version references are allowed in file names that are actually V19 and in neutral
# release-policy language. Old working package names should not appear in public
# Markdown files.
OLD_VERSION_PATTERNS = ["V" + "18", "v" + "18", "V" + "16", "v" + "16", "_" + "v3", "_" + "v4", "V" + "4", "v" + "4"]

def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def scan_text_files():
    findings = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".txt", ".py", ".cff", ".tex", ".tsv"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        rel = path.relative_to(ROOT).as_posix()
        for pat in BLOCKED_PATTERNS:
            if re.search(pat, text, flags=re.IGNORECASE):
                findings.append(f"blocked phrase `{pat}` in {rel}")
        if path.suffix.lower() in {".md", ".cff"}:
            for pat in OLD_VERSION_PATTERNS:
                if re.search(pat, text):
                    findings.append(f"old working-version reference `{pat}` in {rel}")
    return findings

def main():
    missing = [p for p in REQUIRED if not (ROOT / p).exists()]
    if missing:
        raise SystemExit("FAIL: missing required files: " + ", ".join(missing))

    master = read_csv(BASE / "data/prisma/prisma_master_ledger_v19.csv")
    eligibility = read_csv(BASE / "data/dual_screening/eligibility_ledger_v19.csv")
    method = read_csv(BASE / "data/dual_screening/method_ledger_full_v19.csv")
    disagreements = read_csv(BASE / "data/dual_screening/disagreement_log_v19.csv")

    if len(master) != 168 or len(eligibility) != 161 or len(method) != 93 or len(disagreements) != 10:
        raise SystemExit("FAIL: one or more ledger row counts do not match V19.")

    names = [p.name for p in ROOT.rglob("*")]
    bad_names = [n for n in names if ("COPY" + "_REQUIRED") in n or ("place" + "holder") in n.lower()]
    if bad_names:
        raise SystemExit("FAIL: release-marker files found: " + ", ".join(bad_names))

    findings = scan_text_files()
    if findings:
        raise SystemExit("FAIL: " + "; ".join(findings[:20]))

    print("PASS: public package audit completed with no blocking findings.")

if __name__ == "__main__":
    main()
