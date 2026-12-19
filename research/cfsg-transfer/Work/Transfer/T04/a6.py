"""Check the actual SteinbergBY A6 matrices by binary rank.
Argument: pinned SteinbergBYAlternatingSixDefs.lean, or literal tables on stdin.
"""
from ast import literal_eval
from functools import reduce
from itertools import permutations
from operator import xor
from pathlib import Path
import json
import re
import sys

def tables(path):
    text = path.read_text('utf8')
    result = {}
    for name in ('heartCoordTable','totalsTable','basis8Table','proj8Table'):
        row = text.split('def '+name+' :',1)[1].split(':=',1)[1].split('\n\n',1)[0]
        row = row.replace('#v','').replace('\u03c9\u2082','3').replace('\u03c9','2')
        assert re.fullmatch(r'[\s\[\],0-9]+',row)
        result[name] = literal_eval(row.strip())
    return result

# F4 = F2[w]/(w^2+w+1), coordinates 1, w. Addition is XOR.
m = ((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
def mm(A,B):
    return [[reduce(xor,(m[x][y] for x,y in zip(row,col)))
             for col in zip(*B)] for row in A]

def trace(A):
    return reduce(xor,(row[i] for i,row in enumerate(A)))

def rank(mats):
    pivots = {}
    for A in mats:
        v = 0
        for row in A:
            for x in row:
                v = 4*v+x
        while v:
            k = v.bit_length()
            if k not in pivots:
                pivots[k] = v
                break
            v ^= pivots[k]
    return len(pivots)

def heart(g):
    return [[row[g[j]] ^ row[g[j+1]] for j in range(4)] for row in C]

def total(g):
    gi = [g.index(i) for i in range(6)]
    return tuple(T.index({tuple(g[x[i]] for i in gi) for x in t}) for t in T)

def even(g):
    return sum(x>y for i,x in enumerate(g) for y in g[i+1:])%2 == 0

if __name__ == '__main__':
    params = tables(Path(sys.argv[1])) if len(sys.argv)>1 else json.load(sys.stdin)
    C = params['heartCoordTable']
    T = [{tuple(x) for x in t} for t in params['totalsTable']]
    B = params['basis8Table']
    P = params['proj8Table']
    assert len({frozenset(t) for t in T}) == 6 and all(len(t) == 5 for t in T)
    assert mm(P,B) == [[int(i==j) for j in range(8)] for i in range(8)]
    A1,A2,A3 = {},{},{}
    for g in permutations(range(6)):
        if not even(g):
            continue
        A = A1[g] = heart(g)
        D = A2[g] = heart(total(g))
        K = [[a & d for a in row for d in line] for row in A for line in D]
        KB = mm(K,B)
        M = A3[g] = mm(P,KB)
        assert mm(B,M) == KB
    ranks = [rank(As.values()) for As in (A1,A2,A3)]
    x,y = (1,2,0,3,4,5),(1,2,3,4,0,5)
    traces = (trace(A1[x]),trace(A2[x]),trace(A3[y]))
    print("elements",len(A1),"binary ranks",ranks,"traces",traces)
    assert len(A1) == 360 and ranks == [16,16,128] and traces == (1,0,3)
