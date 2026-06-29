# AIGI PRISMA Audit Package

This repository keeps the public PRISMA and dual-screening audit package for the manuscript:

**AI-Generated Image Detectability: Signal Hierarchy, Low-Resource Generalisation, and Lifespan**

Author: **Hussain Nyeem**

The active release is:

```text
v19_dual_screening/
```

Earlier working packages are not distributed in this public release. The repository root is kept light so that the review files remain easy to check and cite.

## What is included

The release separates the two parts of the audit trail:

```text
v19_dual_screening/data/prisma/
```

This folder contains the PRISMA record chain: the 168-record master ledger, included and excluded ledgers, methodology/reference records, quality-appraisal data, count reconciliation, and the public workbook.

```text
v19_dual_screening/data/dual_screening/
```

This folder contains the downstream dual-screening materials: the 161-record eligibility ledger, master dual-screening export, disagreement log, decision-change log, method/evidence ledger, and workbook.

## Locked count chain

The V19 package preserves the final accounting used in the manuscript and supplementary material:

```text
168 curated records
= 7 methodology/reporting records outside detector screening
+ 161 detector/context records screened

161 screened records
= 68 excluded records
+ 93 included synthesis records

93 included records
= 78 core detection papers
+ 10 benchmark/dataset/evaluation papers
+ 5 contextual generator or representation records
```

## Dual-screening summary

The downstream eligibility layer was re-screened under the protocol files in `v19_dual_screening/docs/protocol/`.

```text
Binary include/exclude Cohen's kappa: 0.82
Inclusion-role Cohen's kappa: 0.80
Residual boundary cases after re-audit: 10
Decision or rationale changes recorded during re-audit: 8
```

## Transparency note

The package supports exact downstream checking from the preserved BibTeX library, workbooks, and ledgers. Raw search-session exports, per-database hit-count logs, deduplication logs, and title/abstract screening logs were not preserved during manuscript curation. They are therefore disclosed as non-recoverable and are not reconstructed here.

## Repository check

After cloning or updating the repository, run:

```bash
python scripts/verify_prisma_counts.py
python scripts/audit_public_package.py
```

Both scripts are read-only checks. They do not change the ledgers.

## Citation

Repository DOI: `https://doi.org/10.5281/zenodo.20915448`

Please cite the manuscript and this repository release together when using the audit package.
