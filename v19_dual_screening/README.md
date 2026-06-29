# V19 dual-screening release

This folder is the public V19 audit package for the AIGI review.

The folder is organised so that a reader can check the review in three steps:

1. Start with `data/prisma/` to confirm the PRISMA count chain.
2. Use `data/dual_screening/` to inspect the downstream eligibility and reconciliation records.
3. Read `analysis/` and `docs/` to understand the agreement statistics, screening rules, and boundary decisions.

## Locked accounting

```text
168 curated records = 7 META + 161 screened
161 screened records = 68 excluded + 93 included
93 included records = 78 INC-CORE + 10 INC-BM + 5 INC-CTX
```

## Folder map

```text
docs/protocol/          screening protocol, preregistration note, calibration note, reviewer quick reference
docs/boundary/          coding boundary memos
docs/glossary/          terminology used in the ledgers and manuscript
data/prisma/            PRISMA workbooks, ledgers, quality appraisal, and BibTeX library
data/dual_screening/    dual-screening workbook, eligibility ledger, disagreement log, and method ledger
analysis/               kappa and screening summaries
manuscript/             public BibTeX files aligned with the submission package
figures/                figure-note folder for repository compilation support
checksums/              SHA-256 checksums for the public files
```

## Files most likely needed by reviewers

- `data/prisma/prisma_master_ledger_v19.csv`
- `data/prisma/included_ledger_v19.csv`
- `data/prisma/excluded_ledger_v19.csv`
- `data/dual_screening/eligibility_ledger_v19.csv`
- `data/dual_screening/disagreement_log_v19.csv`
- `data/dual_screening/decision_changes_v19.csv`
- `data/dual_screening/method_ledger_full_v19.csv`
- `analysis/kappa_results_v19.md`
- `docs/protocol/dual_screening_protocol_v2.md`
