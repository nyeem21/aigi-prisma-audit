# Data Dictionary

## data/aigi_review_PRISMA_audited.bib
Canonical BibTeX library used for downstream PRISMA accounting and citation traceability.

## data/prisma_fulltext_eligibility.csv
One-record-one-code eligibility ledger for all 168 BibTeX records. Key columns: `BibTeX_Key`, `Category`, `PRISMA_Decision`, `Final_Decision`, `Audit_Date`.

## data/prisma_meta_refs.csv
Seven methodology/reporting references handled outside detector screening.

## data/prisma_fulltext_excluded.csv
Full-text exclusion ledger for 68 records. Key exclusion families: EXCL_A pre-2020 background; EXCL_B survey/review; EXCL_C watermarking/attribution/provenance; EXCL_D video/face/audio/multimodal; EXCL_F general ML/XAI/causality background.

## data/prisma_included_ledger.csv
Included-study ledger for 93 records. Categories: INC_CORE detection methods; INC_BM benchmark/dataset; INC_CTX contextual generative-model references.

## data/prisma_quality_appraisal.csv
Quality-appraisal ledger for the 93 included records using the 0--2 eight-criterion rubric described in the manuscript.

## data/prisma_count_reconciliation.csv
Machine-readable summary of count checks and balances.

## data/bibtex_field_presence_audit.csv
Field-presence audit for BibTeX entries. This is not a substitute for external DOI/retraction validation.

## data/PRISMA_Supporting_Documents_public.xlsx
Spreadsheet version of the public ledger package for reviewer convenience. CSV files are the canonical machine-readable form.
