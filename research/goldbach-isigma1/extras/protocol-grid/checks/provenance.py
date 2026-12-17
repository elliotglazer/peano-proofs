#!/usr/bin/env python3
"""Compare two inventories with a local Palomar source tree. Optionally
check the older bytes too. No network, repository or file changes.
"""
import argparse, csv, hashlib, json, pathlib, sys

directory = pathlib.Path(__file__).resolve().parent.parent
revision = 'bfc85f92f9b4bb369dd488316342444b3da4a666'
url = 'https://github.com/elliotglazer/ternary-goldbach/blob/'
more = '''TernaryGoldbach/Statement.lean
PrincipalWave.lean
PoissonCount.lean
PoissonZeros.lean
WaveSharpGamma.lean
WaveSharpReal.lean
SharpModel.lean
MiniGoldbachOne.lean
GridBridge.lean
research/README.md
lean-toolchain
OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean
OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean'''.splitlines()

def require(ok, label):
    if not ok:
        raise ValueError(label)

def rows(p):
    with p.open('r', encoding='utf8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def blob(raw):
    return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()

def info(rev, p, raw):
    return (rev, p, blob(raw), hashlib.sha256(raw).hexdigest(), url+rev+'/'+p)

def run():
    ap = argparse.ArgumentParser()
    ap.add_argument('checkout', type=pathlib.Path)
    ap.add_argument('--collection', default=directory.parent.parent, type=pathlib.Path,
                    help='research/goldbach-isigma1')
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--history', type=pathlib.Path,
                   help='root containing each historical path under its full revision')
    g.add_argument('--stdin', action='store_true',
                   help='read historical UTF-8 strings as JSON keyed by revision/path')
    a = ap.parse_args()
    paths = {}
    for table in ('sources/palomar.tsv','cloud/checks/palomar.tsv'):
        data = rows(a.collection / table)
        for row in data:
            p = row['path']
            key = revision+'/'+p
            require(paths.setdefault(p, row['sha256']) == row['sha256'], key)
            require(row.get('url',url+key) == url+key, 'link '+key)
        require(len({e['path'] for e in data}) == len(data), 'duplicates '+table)
        print(table, len(data), file=sys.stderr)
    fields = ('revision','path','git-blob','sha256','url')
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(fields)
    all_paths = sorted(set(paths).union(more))
    for p in all_paths:
        raw = (a.checkout / p).read_bytes()
        result = info(revision,p,raw)
        require(p not in paths or result[3]==paths[p], p)
        out.writerow(result)
    print('current files',len(all_paths),file=sys.stderr)
    if a.history is not None or a.stdin:
        data = rows(directory / 'notes/history.tsv')
        old = json.load(sys.stdin) if a.stdin else None
        for row in data:
            rev,p = row['revision'],row['path']
            key = rev+'/'+p
            raw = old[key].encode() if a.stdin else (a.history / key).read_bytes()
            require(info(rev,p,raw) == tuple(row[x] for x in fields), key)
        require(len({(e['revision'],e['path']) for e in data}) == len(data), 'duplicates')
        print('historical files',len(data),file=sys.stderr)

if __name__ == '__main__':
    run()
