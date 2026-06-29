# V19 final lock note

V19 is the public audit state used for the structured repository release.

## Locked PRISMA accounting

```text
168 curated records = 7 META + 161 screened records
161 screened records = 68 excluded + 93 included
93 included = 78 INC-CORE + 10 INC-BM + 5 INC-CTX
```

## Dual-screening results

```text
Binary include/exclude Cohen's kappa: 0.82
Inclusion-role Cohen's kappa: 0.80
Residual boundary cases after re-audit: 10
Decision or rationale changes during re-audit: 8
```

## What this release changes

This release changes the public folder organisation and file navigation. It does not change the corpus, PRISMA counts, inclusion roles, exclusion codes, kappa values, or BibTeX library.

## What this release does not reconstruct

Raw search-session exports, per-database hit-count logs, deduplication logs, and title/abstract screening logs were not preserved. They remain disclosed as non-recoverable rather than recreated after the fact.
