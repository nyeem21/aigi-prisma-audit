#!/usr/bin/env python3
"""Verify downstream PRISMA count chain for the public audit package."""
import csv, re
from collections import Counter
from pathlib import Path
root = Path(__file__).resolve().parents[1]

def read_csv(name):
    with open(root / 'data' / name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

bib = (root / 'data' / 'aigi_review_PRISMA_audited.bib').read_text(encoding='utf-8')
keys = re.findall(r'^@\w+\s*\{\s*([^,]+),', bib, flags=re.M)
dups = [k for k, c in Counter(keys).items() if c > 1]
elig = read_csv('prisma_fulltext_eligibility.csv')
meta = read_csv('prisma_meta_refs.csv')
exc = read_csv('prisma_fulltext_excluded.csv')
inc = read_csv('prisma_included_ledger.csv')
qa = read_csv('prisma_quality_appraisal.csv')
assert len(keys) == 168, f'BibTeX entry count mismatch: {len(keys)}'
assert not dups, f'Duplicate BibTeX keys: {dups}'
assert len(elig) == 168, f'Eligibility count mismatch: {len(elig)}'
assert len(meta) == 7, f'META count mismatch: {len(meta)}'
assert len(exc) == 68, f'Excluded count mismatch: {len(exc)}'
assert len(inc) == 93, f'Included count mismatch: {len(inc)}'
assert len(qa) == 93, f'QA count mismatch: {len(qa)}'
inc_counts = Counter(row['Category'] for row in inc)
exc_counts = Counter(row['Exclusion_Code'] for row in exc)
assert inc_counts == Counter({'INC_CORE':78, 'INC_BM':10, 'INC_CTX':5}), inc_counts
assert exc_counts == Counter({'EXCL_B':22, 'EXCL_A':19, 'EXCL_D':13, 'EXCL_C':8, 'EXCL_F':6}), exc_counts
print('PASS: 168 = 7 META + 68 excluded + 93 included; included split 78+10+5; exclusion split 19+22+8+13+6.')
