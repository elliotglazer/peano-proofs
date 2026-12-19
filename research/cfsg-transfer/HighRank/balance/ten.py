"""Conditional arithmetic on HS, HN and their extension rows. See Ten.md.
Usage python -B -X utf8 ten.py ctbllib-1.3.11.tar.gz
"""
from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path
import sys
from sporadic_balance import HEADER, inputs, parse, require, reject, validate


def entries(text):
    # Separate top level numeric cells, allowing balanced expressions
    # in the other cells without evaluating them.
    require(text.startswith('['), 'list required')
    start, depth = 1, 0
    for pos, ch in enumerate(text[1:], 1):
        if not depth and ch in ',]':
            yield text[start:pos].strip()
            start = pos + 1
            if ch == ']':
                return
        elif ch in '[(':
            depth += 1
        elif ch in '])':
            depth -= 1
            require(depth >= 0, 'cell')
    raise ValueError('unfinished list')


columns = (1, 2, 3, 45)


def four_columns(files, c):
    key = 'MOT("HN.2",'
    src = next(s for s in files if key in s)
    h = HEADER.match(src, src.index(key) + len(key))
    data = []
    for row in entries(src[h.end():].strip()):
        cells = [None, *entries(row)]
        if len(cells) == 3:
            x, y = map(int, entries(cells[2]))
            require(1 <= x <= len(data) and y == 2, 'row dependency')
            if cells[1] == 'TENSOR':
                value = [m*n for m,n in zip(data[x-1],data[y-1])]
            else:
                require(cells[1] == 'GALOIS', 'unknown operation')
                value = data[x-1][:]  # the selected values are integers
        else:
            require(len(cells) == len(c), 'width')
            value = [int(cells[k]) for k in columns]
        data.append(value)
    return data


def coefficients(data, c):
    require(len(data) == len(c)-1 and all(z[0] > 0 for z in data), 'row count or degree')
    for i,j in product(range(4), repeat=2):
        require(sum(z[i]*z[j] for z in data) == (c[columns[i]] if i == j else 0),
                'column products')
    for i in [1,2]:
        k = columns[i]
        a = sum(Fraction(z[i]*z[3]**2, z[0]) for z in data)*Fraction(c[1], c[45]**2)
        b = a*Fraction(c[45], c[k])
        require(a.denominator == b.denominator == 1, 'class coefficients')
        yield k,int(a),int(b)


def assignments(n):
    sizes = [factorial(10)//(2**j*factorial(j)*factorial(10-2*j)) for j in range(1,6)]
    hits = [tuple(j+1 for j,e in enumerate(b) if e) for b in product([0,1],repeat=5)
            if sum(x*y for x,y in zip(b,sizes)) == n]
    require(len(hits) == 1, 'ambiguous cycle test')
    return hits[0]


def charts(files):
    tables = {}
    for name in ('HS','2.HS','HS.2','2.HS.2','HN','HN.2'):
        c,p = tables[name] = parse(files,name)
        involutions = validate(c,p)
        print(name, 'order', c[1], 'involutions', *((j,c[j]) for j in involutions))
    def roots(name, i):
        c,p = tables[name]
        return [(j,c[j]) for j in range(2,len(c)) if p[2][j] == i]
    require(roots('HS',2) == [(5,3840),(6,256),(7,64)] and not roots('HS',3),
            'inner squares')
    require(roots('2.HS',2) == [(5,2880)], 'central square')
    c,p = tables['HN.2']
    data = four_columns(files,c)
    result = list(coefficients(data,c))
    require(result == [(2,79200,1620),(3,8000,7875)], 'unexpected coefficients')
    for k,a,b in result:
        print('HN.2',k,'factorizations',a,'commuting inner',b,'flips',*assignments(b))
    def check(rows):
        return list(coefficients(rows,c))
    reject(check, data[:-1])
    bad = [z[:] for z in data]
    bad[0][3] += 1
    reject(check, bad)
    reject(assignments, 1)
    print('PASS arithmetic conditional on named tables, 3 negative controls')


if __name__ == '__main__':
    sys.stdout.reconfigure(newline='\n')
    require(len(sys.argv) == 2, 'archive path')
    charts(inputs(Path(sys.argv[1]).read_bytes()))
