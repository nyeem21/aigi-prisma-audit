# Public Release Audit

This folder was prepared for public repository deposit. The public package intentionally includes final PRISMA ledgers, the canonical BibTeX file, a count-verification script, and documentation only.

## Excluded from public data release

The following internal/support files are not included because they are not necessary for downstream PRISMA reproducibility or could confuse reviewers with superseded versions:

- old V5/V6/V7 draft PRISMA documents;
- manuscript TeX/PDF drafts and compile logs;
- rendered page images;
- internal patch diffs;
- LLM/editorial audit reports and scratch notes;
- similarity reports or external screening PDFs.

These can be retained privately in the author's submission archive, but the public data repository should remain a clean audit package.

## Public-footprint checks

- No Gmail address or private email was added to the public repository metadata.
- Version-specific manuscript filenames were removed from public ledger descriptions where possible.
- The public package uses neutral labels such as `canonical audited BibTeX file`.
- The repository documents non-recoverable upstream search records rather than reconstructing missing counts.
- The package contains no raw copyrighted full-text PDFs from reviewed papers.
