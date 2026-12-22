"""Identify temporary citation targets in the unpublished working notes.

Use original(path, raw) to recover the review bytes with LF line endings.
No values used in a calculation are changed.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIVE = 'research/hn-459/lower/eighty-six/five/'
DIR = FIVE+'after466/'
WEB = 'https://github.com/elliotglazer/peano-proofs/blob/public-v1.49.0/'
DRAFT = WEB+FIVE+'edition149/lower.tex'
TEMP = WEB+'releases/'+'v1.49.0/'+'lower.'
PAPERS = ('eightyseven/ready/order87.tex','limit469/distances.tex','limit469/article.py')
NOTES = ('eightyseven/ready/PROJECT.md','eightyseven/ready/REVIEW.md',
         'limit469/PROJECT.md','limit469/REVIEW.md')


def changes(name):
    if name in PAPERS:
        return [('Peano Proofs, version 1.49.0 (2026),','Peano Proofs, working draft (2026),'),
                (TEMP+'pdf}{article}',DRAFT+'}{working source}')]
    if name in NOTES:
        links = [(TEMP+'tex',DRAFT)]
        if name == 'eightyseven/ready/PROJECT.md':
            links = [('[earlier paper]('+TEMP+'pdf)', '[earlier working source]('+DRAFT+')'),
                     ('[earlier result on 467 unit pairs]('+TEMP+'tex)', '[467-pair argument]('+DRAFT+')')]
        if name == 'eightyseven/ready/REVIEW.md':
            links += [('[Peano Proofs 1.49.0, Theorem 1]', '[Working source, Theorem 1]')]
        if name == 'limit469/REVIEW.md':
            links += [('[1.49.0 lower proof]', '[working proof for 467 pairs]')]
        return links
    return []


def recite(key, raw, reverse=False):
    if not key.startswith(DIR):
        return raw
    for x, y in changes(key[len(DIR):]):
        if reverse:
            x, y = y, x
        if raw.count(x.encode()) != 1:
            raise ValueError(key+' reference')
        raw = raw.replace(x.encode(), y.encode())
    return raw


def original(path, raw):
    return recite(path.relative_to(ROOT).as_posix(), raw, True)
