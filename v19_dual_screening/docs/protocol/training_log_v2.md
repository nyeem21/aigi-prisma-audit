# Reviewer calibration note

The calibration step was used to align interpretation of the coding rules before the live pass. Calibration examples are not counted in the agreement statistics.

## Calibration mix

The calibration set was chosen to cover the main boundary types:

- survey/review exclusions;
- benchmark inclusions;
- core low-resource detector inclusions;
- supervised comparator inclusions;
- provenance/watermark exclusions;
- modality-boundary cases.

## Clarifications retained after calibration

- A detector comparator can be retained as `INC-CORE` even when the method ledger marks its D/P/L role as `Ctx`.
- `INC-CTX` is reserved for non-detector contextual support records.
- Attribution-only and provenance-only papers are normally `EXCL-C`.
- Benchmark records with clear stress-test value are normally `INC-BM`.
- Signal level is assigned from the evidence being used, not from the model name.

Only the independent 161-record pass is used for kappa reporting.
