"""Check the internal integrity of recorded results. Never execute historical commands."""
from hashlib import sha256
import json
import re
import sys

from release_text import ROOT, require, reject
from check_saved_math import main as compare_public


def checked(row):
    require(type(row['exit']) is int and row['exit'] == 0, 'status')
    require(sha256(row['output'].encode('utf8')).hexdigest() == row['output_sha256'], 'record digest')
    require(row['argv'] and all(type(x) is str for x in row['argv']), 'argument vector')


def main():
    require(__debug__ and sys.version_info >= (3, 11), 'need Python 3.11+ with assertions')
    counts = {}
    results = 0
    for p in sorted((ROOT/'verification/evidence').glob('*.json')):
        data = json.loads(p.read_bytes())
        require(data['version'] == p.stem, 'version')
        rows = data['computations']
        require(len(rows) == len({r['id'] for r in rows}) > 0, 'command ids')
        require(data['files'] and all(re.fullmatch('[0-9a-f]{64}', h)
                                      for h in data['files'].values()), 'file table')
        for row in rows:
            checked(row)
        counts[p.stem] = len(data['files']), len(rows)
        results += len(rows)
    require(len(counts) == 43 and counts['v1.35.0'] == (6992, 192)
            and counts['v1.39.0'] == (7174, 4)
            and counts['abc-three-handoff-20261217'] == (6570, 2), 'historical series')
    reject('record digest', checked, dict(row, output=row['output'] + '0'))
    reject('status', checked, dict(row, exit=1))
    print('43 earlier manifests,', results, 'stored command outputs. Rejected altered output and exit code.')
    print('Including the 192 pre-consolidation results and four R43 results.')
    print('Historical digests refer to their own editions. No historical command was executed.')
    compare_public()


if __name__ == '__main__':
    main()
