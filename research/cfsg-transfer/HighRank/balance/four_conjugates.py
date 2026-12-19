"""Positive tests on the odd-index models of FourConjugates.md.
Run from outputs with Python and NumPy. No ambient order or class table as input.
"""
from pathlib import Path
import hashlib
import json
import numpy as np
import sys


def require(ok, text):
    if not ok:
        raise ValueError(text)


def reject(f,*args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError('bad data accepted')


def load(path,digest):
    raw = Path(path).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == digest, 'input checksum')
    return json.loads(raw)


def j4():
    d = load('HighRank/quasithin/j4/certificate.json',
        '4731b5b51d39da3f175d8e654e715e132d725e5f2741f51e8508b8719b03074d')
    G = [[int(w,16) >> (12*i) & 4095 for i in range(11)] for w in d['g']]
    vs = []
    for word in ('','1','11','110'):
        v = 1232
        for digit in word:
            x = G[int(digit)]
            v = sum(((a&v).bit_count() % 2) << i for i,a in enumerate(x))
        vs.append(v)
    require(vs == [1232,1008,1676,1420], 'column action')
    independent(0, lambda x,y: x^y, vs)
    reject(independent,0,lambda x,y: x^y,vs[:3]+[vs[2]])
    print('8 columns', *vs)


def he():
    d = load('B6/held-data.json',
        'a5afb77e755c7930eae5974ee497c9c700694f646340cfa904f5b6625b8a83a8')
    g = [np.fromiter(s,np.int32).reshape(50,50) for s in d['seeds']]
    vs = [np.fromiter(d['root'],np.int32)]
    require(all(np.all((0<=x)&(x<7)) for x in g+vs), 'field range')
    seen = {vs[0].tobytes():0}
    G = [[] for _ in g]
    for v in vs:
        for k,M in enumerate(g):
            y = (M@v)%7
            w = y.tobytes()
            if w not in seen:
                seen[w] = len(vs)
                vs.append(y)
                require(len(vs)<=8330, 'orbit bound')
            G[k].append(seen[w])
    require(len(vs)==8330 and all(sorted(g)==list(range(8330)) for g in G),'orbit')
    G = [np.array(g,dtype=np.uint16).tobytes() for g in G]
    def view(x):
        return np.frombuffer(x,np.uint16)
    def mul(x,y):
        return view(x)[view(y)].tobytes()
    def inv(x):
        return np.argsort(view(x)).astype(np.uint16).tobytes()
    return d,G,np.arange(8330,dtype=np.uint16).tobytes(),mul,inv


def ru():
    d = load('B6/binary-data.json',
        '44948eff893b5b3675ed26cd65765f963c4ee8d8e90a0e731563495519930a7d')['groups']['Ru']
    def view(x):
        return np.frombuffer(x,np.uint8).reshape(28,28)
    def mul(x,y):
        return ((view(x)@view(y))&1).tobytes()
    one = np.eye(28,dtype=np.uint8).tobytes()
    def inv(x):
        m = np.concatenate([view(x),view(one)],axis=1)
        for j in range(28):
            k = next(k for k in range(j,28) if m[k,j])
            m[[j,k]] = m[[k,j]]
            u = m[:,j].copy()
            u[j] = 0
            m ^= np.outer(u,m[j])
        v = m[:,28:].tobytes()
        require(mul(v,x)==mul(x,v)==one,'inverse')
        return v
    G = [np.array([[(v>>i)&1 for i in range(28)] for v in g],np.uint8).tobytes()
         for g in d['generators']]
    def word(w):
        x = one
        for c in w:
            t = 'aAbBcC'.index(c)
            h = G[t>>1]
            x = mul(x,inv(h) if t%2 else h)
        return x
    return d,list(map(word,d['recovery'])),one,mul,inv


def independent(one,mul,gens):
    require(len(gens)==4,'list length')
    vals = {one}
    for h in gens:
        require(mul(h,h)==one and h not in vals,'independence')
        require(all(mul(h,g)==mul(g,h) for g in vals),'commutativity')
        vals |= {mul(v,h) for v in vals}
    require(len(vals)==16,'rank')


def check(make, size, loc, triples):
    d,G,one,mul,inv = make()
    reg = G[:]
    for i,j in d['prog']:
        reg.append(mul(reg[i],reg[j]))
    qgens = [reg[j] for j in d['q']]
    S,known = [one],{one}
    for x in S:
        for g in qgens:
            y = mul(x,g)
            if y not in known:
                known.add(y)
                S.append(y)
                require(len(S)<=size,'closure bound')
    require(len(S)==size,'order of given 2-group')
    Z = [i for i,x in enumerate(S) if x!=one and all(mul(x,g)==mul(g,x) for g in qgens)]
    require(Z==[loc],'centre')
    z = S[loc]
    chosen = [z]+[S[k] for k,_,_ in triples]
    independent(one,mul,chosen)
    reject(independent,one,mul,chosen[:3]+[one])
    def compare(k,w,o):
        require(1<=o<=21 and o%2==1,'odd power')
        h = S[k]
        g = one
        for i in w:
            g = mul(g,G[int(i)])
        ig = inv(g)
        require(mul(g,ig)==mul(ig,g)==one,'inverse')
        v = mul(mul(mul(g,z),ig),h)
        a = one
        for j in range(1,o+1):
            a = mul(a,v)
            require((a==one)==(j==o),'product order')
    for triple in triples:
        compare(*triple)
    k,w,o = triples[0]
    reject(compare,k,w,2)
    reject(compare,k,w,1)
    print(make.__name__,size,'centre',loc,'others',*(k for k,w,o in triples),
          'orders',*(o for k,w,o in triples))


if __name__=='__main__':
    sys.stdout.reconfigure(newline='\n')
    j4()
    check(he,1024,5,[(2,'0',21),(23,'1',17),(57,'1',21)])
    check(ru,16384,338,[(1,'01',13),(19,'111',5),(876,'1',7)])
    print('PASS 3 odd-index inputs and 7 negative controls')
