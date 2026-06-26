# AIGI PRISMA Audit Package

This repository contains the public PRISMA audit package for the manuscript:

**What Makes AI-Generated Images Detectable? A PRISMA-Informed Systematic Review of Signal Hierarchy, Low-Resource Generalisation, and Detector Lifespan in Open-World Forensics**

Author: Hussain Nyeem

## Contents

The repository provides the machine-readable record chain used for downstream PRISMA accountability:

- canonical audited BibTeX library;
- full-text eligibility ledger;
- included-study ledger;
- full-text exclusion ledger;
- methodology/reference ledger;
- quality-appraisal ledger;
- count-reconciliation summary;
- PRISMA flow diagram source;
- verification script.

## Count summary

- Unique BibTeX records: **168**
- Methodology/reporting references outside detector screening: **7**
- Detector-screened records: **161**
- Excluded at full-text eligibility: **68**
- Included in synthesis: **93**

Balance: **7 + 68 + 93 = 168**.

Included-study split: **78 core detection methods + 10 benchmark/dataset papers + 5 contextual generative-model references = 93**.

## Transparency note

This package supports exact downstream accounting from the preserved BibTeX library and eligibility ledgers. Raw search-session exports, per-database hit counts, deduplication logs, and title/abstract screening logs were not preserved during manuscript curation and are not reconstructed here.

## Verify counts

Run:

```bash
python scripts/verify_prisma_counts.py
```

Expected output:

```text
PASS: 168 = 7 META + 68 excluded + 93 included; included split 78+10+5; exclusion split 19+22+8+13+6.
```

## Suggested citation

Use the Zenodo DOI after archiving this repository as a release. Until then, cite the manuscript and this GitHub repository URL.

## License

The ledger data and documentation are released under CC BY 4.0 unless your institution or publisher requires a different license.
