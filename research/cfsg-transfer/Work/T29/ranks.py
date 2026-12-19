"""Additional odd-rank checks, using the numerical certificates of B5."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import json
import base64

ROOT = Path(__file__).resolve().parents[2]


def data(name, digest):
    raw = (ROOT/name).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return json.loads(raw)


def reject(f,*args):
    try:
        f(*args)
    except AssertionError:
        return
    raise ValueError('accepted bad input')


def mathieu(row, generators, x, y):
    def mul(a,b):
        return bytes(a[j] for j in b)
    def word(w):
        v = unit
        for i in w:
            assert type(i)==int and 0<=i<4
            v = mul(v,signed[i])
        return v
    def positive(s):
        return word([2*'ab'.index(c) for c in s])
    unit = bytes(range(len(generators[0])))
    signed = []
    assert len(generators)==row['generators']==2
    for g in generators:
        assert bytes(sorted(g))==unit
        inv = bytes(g.index(j) for j in unit)
        assert mul(g,inv)==mul(inv,g)==unit
        signed += [bytes(g),inv]
    assert all(word(w)==unit for w in row['words'])
    a,b = positive(x),positive(y)
    assert mul(a,b)==mul(b,a)
    assert all(mul(t,mul(t,t))==unit for t in (a,b))
    assert len({mul(u,v) for u in (unit,a,mul(a,a)) for v in (unit,b,mul(b,b))})==9


def rank_witness(d):
    assert d['p']==7 and d['n']==50
    raw = base64.b64decode(d['out'][1],validate=True)
    assert len(raw)==938
    z = int.from_bytes(raw,'little')
    entries = [(z>>(3*j))&7 for j in range(2500)]
    assert z>>(3*2500)==0 and max(entries)<7
    def c(i,j):
        return (entries[50*i+j]-int(i==j))%7
    for i in range(1,50):
        for j in range(1,50):
            v = (c(0,0)*c(i,j)-c(i,0)*c(0,j))%7
            if v:
                return i,j,v
    raise AssertionError('no minor')


def weights(m):
    assert len(m)==7 and m[0]==1 and sum(m)==173067389
    divisors = [v for e in product((0,1),repeat=6)
                if sum(m) % (v:=1+sum(a*b for a,b in zip(e,m[1:])))==0]
    assert divisors == [1,sum(m)]
    return divisors


def degree(q,n,d):
    assert all(pow(q,j,n)!=1 for j in range(1,d)) and pow(q,d,n)==1


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('use assertions')
    rows = data('Shared/catalogue_data/words.json',
                '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198')['rows']
    images = data('B5/eights.json',
                  '5d3a69d9b29b60a8b900ad3c90763c12c2dfe394e6e8b826e1a1178e5a1ce75a')
    images['M11'] = {'perms':[[int(x,16) for x in s] for s in ('3498705a162','758634921a0')]}
    pairs = [('bbaab','abbba'),('aaabaaab','bbbabb'),('bbbabbbbbbb','abbbbaabbba'),
             ('babbbababbabbbabab','abbbababbabbbababb'),
             ('ababbabbabbabababbababababba','bbabbababbabababbababbabab')]
    for row,(a,b) in zip(rows,pairs):
        name = row['name']
        G = images[name]['perms']
        mathieu(row,G,a,b)
        reject(mathieu,row,G,a,a)
        reject(mathieu,dict(row,words=[[0]]),G,a,b)
        print(name,'C3^2',a,b)
    print('He nonzero minor of b-I on rows (0,i) columns (0,j), i j det',*rank_witness(images['He']))
    m = [1,15180,3400320,32643072,28336,54405120,82575360]
    print('J4 divisors among 64 weighted sums',*weights(m))
    reject(weights,[1,0,m[2]+m[1],*m[3:]])
    order = 501397585920*sum(m)
    assert order==86775571046077562880 and order%1331==0
    print('J4 order',order)
    for q,n,d in [(5,27,18),(2,125,100),(2,1331,1210)]:
        degree(q,n,d)
        reject(degree,q,n,d-1)
        print('field residue, modulus, order',q,n,d)
    print('rejected 5 dependent pairs, 5 false relators, 1 weight list, 3 wrong orders')
