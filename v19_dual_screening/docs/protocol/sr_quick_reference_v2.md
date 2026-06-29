# Second-reviewer quick reference

## Records to screen

Screen the 161 detector/context records. Do not screen the seven META reporting records as detector papers.

## Include codes

- `INC-CORE`: detector method, detector comparator, or method-family evidence.
- `INC-BM`: benchmark, dataset, challenge, or evaluation-infrastructure evidence.
- `INC-CTX`: non-detector contextual record needed for generator, representation, or methodological context.

## Exclude codes

- `EXCL-A`: pre-2020.
- `EXCL-B`: survey, review, overview, or mapping study.
- `EXCL-C`: watermarking, provenance, or attribution-primary contribution.
- `EXCL-D`: wrong modality/scope or no distinct still-image AIGI detection component.
- `EXCL-F`: general ML/XAI background only.
- `EXCL-OTHER`: no defensible role after full-text assessment.

## Five questions

1. Is the record in scope by date and publication type?
2. Is there a distinct still-image AIGI detection component?
3. Is the primary contribution passive detection rather than provenance, watermarking, or attribution?
4. Does the record have a clear role in this review?
5. If included, is its role INC-CORE, INC-BM, or INC-CTX?

## Reminders

- `Ctx` in the method ledger is not the same as PRISMA `INC-CTX`.
- Architecture name does not decide signal level.
- P6 is a calibration overlay and must inherit a feature source.
- Give a short rationale and a confidence label for every record.
