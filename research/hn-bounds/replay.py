"""Reproduce the two six-colour calculations without rebuilding either paper."""
from pathlib import Path
import hashlib
import re
import subprocess
import sys

d = Path(__file__).resolve().parent
top = d.parents[1]
papers = top/'releases/v1.44.0'

def read(path):
    return path.read_text(encoding='utf-8')

def check(source,*args):
    result = subprocess.run(
        [sys.executable,'-E','-B','-X','utf8',source.name,*args],
        cwd=source.parent, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=True)
    return result.stdout.decode('utf-8').replace('\r','')

def replay():
    if not __debug__:
        raise RuntimeError('Assertions required')
    for row in read(d/'lower/SHA256SUMS').splitlines():
        expected, key = row.split('  ',1)
        path = (d/'lower'/key).resolve()
        assert path.is_relative_to(top)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
    assert (papers/'lower.tex').read_bytes()==(d/'lower/manuscript.tex').read_bytes()
    print('H84 source, published PDF and checker inputs matched.')
    print(check(d/'upper/check.py').strip())
    print(check(d/'upper/derive.py','--check').strip())
    print(check(d/'upper/full/derive.py','--check').strip())
    check(d/'upper/full/check_full.py','--article',str(papers/'double.tex'))
    print('Article versions, the degree bound and numerical margins checked.')
    for script in ['mixed','mixed_controls','check_controls','triples84','table_controls']:
        out = check(d/'lower'/(script+'.py'))
        if script=='check_controls':
            out = re.sub(r'^Python \d+\.\d+\.\d+\S*\n','',out)
        record = 'output' if script=='mixed' else script
        assert out == read(d/'lower'/(record+'.txt')),script
    print('50 cases, 3044 positions and 168998 boxes reproduced.')
    print('29225 triangle boxes, 24366 pair intervals and 210 coefficients reproduced.')
    print('Lower bound 84. Upper bound strictly below 2^(2^(2^63)).')

if __name__ == '__main__':
    replay()
