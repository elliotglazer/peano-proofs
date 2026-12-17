"""Compare printed GitHub references against the indicated local histories, offline."""
from pathlib import Path
from urllib.parse import urlsplit
import subprocess
import os
import csv
import sys

HERE = Path(__file__).resolve().parent
SELF = HERE.parents[2]
if len(sys.argv) != 5:
    sys.exit("Usage: resolve.py OPENAI-MATH ALPOGE ASTRA-6-3-MATH TERNARY-GOLDBACH")
repos = {'elliotglazer/peano-proofs': SELF}
repos.update(zip(['openai/math','AndrewVSutherland/alpoge-anon-claude',
                  'elliotglazer/astra-6-3-math','elliotglazer/ternary-goldbach'],
                 map(Path,sys.argv[1:])))
def git(where,*args):
    return subprocess.check_output(['git','-C',str(where),*args], text=True,
            env=dict(os.environ, GIT_ALLOW_PROTOCOL='file',GIT_NO_LAZY_FETCH='1')).strip()

def object_id(url):
    u = urlsplit(url)
    if u.netloc != 'github.com':
        return None
    _,owner,repo,mode,rev,*parts = u.path.split('/')
    key = owner+'/'+repo
    path = '/'.join(parts)
    if mode not in ['blob','tree'] or any(x in ('','.','..') for x in parts):
        raise ValueError(url)
    if key == 'aliuyar1234/verified-math-bounds':
        # This source is shipped as individual files. Compare their bytes with
        # the actual upstream file identities in check_dimension.py.
        if rev != '446dcfe64dc98fa6cf2015844a116bbc12b0162e' or path not in (
          '175-chromatic-number-r3/harmonics.json','175-chromatic-number-r3'):
            raise ValueError(url)
        return 'input'
    where = repos[key]
    if where == SELF and rev == 'v1.28.0':
        if mode != 'blob' or not (where/path).is_file():
            raise ValueError(url)
        return 'current'
    commit = git(where,'rev-parse','--verify',rev+'^{commit}')
    if not path:
        if mode != 'tree':
            raise ValueError(url)
        return commit
    entry = git(where,'ls-tree',commit,'--',path).split()
    if len(entry) != 4 or entry[1] != mode or entry[3] != path:
        raise ValueError(url)
    return entry[2]

with (HERE/'urls.tsv').open(encoding='utf8') as f:
    unique = sorted(set(row['url'] for row in csv.DictReader(f,delimiter='\t')))
for url in unique:
    print(object_id(url) or 'non-Git',url,sep='\t')
