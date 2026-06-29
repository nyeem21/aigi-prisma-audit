# Dual-screening protocol

## Scope

The dual-screening pass covers the 161 detector/context records in the locked review corpus. The seven methodology/reporting records are kept outside detector screening.

## Corpus

```text
168 curated records
7 META records outside detector screening
161 detector/context records screened
68 excluded records
93 included synthesis records
78 INC-CORE + 10 INC-BM + 5 INC-CTX
```

## Roles

| Role | Responsibility |
|---|---|
| PR | Prepared the materials, screened independently, reconciled decisions, and finalised the public ledgers. |
| SR | Screened the 161 records independently using the same protocol. |
| AR | Available for unresolved boundary cases after reconciliation. |

## Decision codes

| Code | Meaning |
|---|---|
| INC-CORE | Core detection paper or detector comparator used in method synthesis. |
| INC-BM | Benchmark, dataset, challenge, or evaluation-infrastructure record. |
| INC-CTX | Contextual generator, representation, or methodological record retained for synthesis context. |
| EXCL-A | Pre-2020 background. |
| EXCL-B | Survey, review, overview, or mapping study. |
| EXCL-C | Watermarking, provenance, or attribution-primary contribution. |
| EXCL-D | Wrong modality/scope or no distinct still-image AIGI detection component. |
| EXCL-F | General ML/XAI background only. |
| EXCL-OTHER | No defensible review role after full-text assessment. |

## Five-gate decision chain

1. Check publication type and time window.
2. Check modality and forensic scope.
3. Check whether the primary contribution is a detection method, benchmark, or relevant context.
4. Check whether the record has a defensible role in the low-resource AIGI review.
5. Assign exactly one final inclusion or exclusion code.

## Confidence labels

| Label | Use |
|---|---|
| HIGH | Criteria are direct and unambiguous. |
| MEDIUM | One boundary issue exists, but the final decision is clear enough after review. |
| LOW | More than one code remains plausible; reconciliation is required. |

## Post-inclusion coding

Included records are also assigned evidence role and, where appropriate, D/P/L coding:

- D-regime: D0, D1, D2, or Ctx for a contextual comparator.
- P-principle: P1--P6 or mixed.
- L-level: L1, L2, L3, L3*, mixed, or unassigned for non-detector context.

P6 is not a forensic signal source by itself. It inherits its evidential basis from the feature source being calibrated.
