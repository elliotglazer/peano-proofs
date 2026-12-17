"""Compare all stored mathematical outputs with the fixed public replay plan."""
from hashlib import sha256
import json

import math_replay as replay
from release_text import ROOT, reject, require

SAVED = ROOT/'verification/public/calculations.json'


def expected():
    direct, parts = replay.plan()
    groups = {k: [(k, h)] for k, (h, cmd) in direct.items()}
    for k, jobs in parts.items():
        groups[k] = [(f'{k} {folder} {cmd}', h) for h, mode, folder, cmd in jobs]
    groups['R32-INVENTORY'].append(('ordered packing', replay.PILOT_OUTPUT))
    groups['R32-GOLDBACH'].extend([
        ('expanded hit trace', replay.COMPACT),
        ('printed rows', replay.ROW_DIGESTS[0][-1]),
        ('earlier ranges and endpoints', replay.ROW_DIGESTS[1][-1])])
    groups['DENSITY-TESTS'].extend([
        ('rank arithmetic', replay.digest(replay.COUNTS)),
        ('integrated examples', replay.digest(replay.DENSITY))])
    return groups


def check(data):
    groups = expected()
    require(list(data) == list(groups) and len(groups) == 175, 'group order')
    n = 0
    for name, cases in groups.items():
        require(len(cases) == len(data[name]), 'group size')
        for (label, h), row in zip(cases, data[name]):
            require(row['comparison'] == label, 'calculation name')
            require(sha256(row['output'].encode('utf8')).hexdigest() == row['sha256'] == h, 'calculation digest')
            n += 1
    require(n == 432, 'calculation count')


def main():
    data = json.loads(SAVED.read_bytes())
    check(data)
    group = next(iter(data))
    reject('group size', check, dict(data, **{group: []}))
    data[group][0]['output'] += '0'
    reject('calculation digest', check, data)
    print('All 432 stored mathematical outputs matched the fixed plan. Rejected a missing row and altered data.')


if __name__ == '__main__':
    main()
