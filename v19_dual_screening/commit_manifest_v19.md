# V19 commit manifest

Suggested commit message:

```text
feat: add structured V19 PRISMA and dual-screening audit package
```

## Package purpose

V19 is the current public audit package for the AIGI review. It preserves the locked PRISMA and dual-screening accounting while making the repository easier to check: PRISMA files are separated from dual-screening files, protocol files are grouped together, and the analysis summaries are placed beside the ledgers they describe.

## Locked accounting

- 168 curated records.
- 7 methodology/reporting records outside detector screening.
- 161 detector/context records screened.
- 68 excluded records.
- 93 included synthesis records.
- Included split: 78 INC-CORE, 10 INC-BM, 5 INC-CTX.

## Dual-screening metrics

- Binary include/exclude Cohen's kappa: 0.82 (n = 161; 95% CI 0.75--0.89).
- Inclusion-role Cohen's kappa: 0.80 (n = 93; 95% CI 0.71--0.89).
- Residual boundary cases: 10, documented in `disagreement_log_v19.csv`.
- Decision or rationale changes: 8, documented in `decision_changes_v19.csv`.

## Repository checks

The two public checks are:

```bash
python scripts/verify_prisma_counts.py
python scripts/audit_public_package.py
```

The expected result is that the PRISMA count chain, dual-screening file set, manifest, and public-facing Markdown files pass without blocking findings.
