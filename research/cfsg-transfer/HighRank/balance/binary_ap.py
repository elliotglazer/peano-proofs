"""Binary four-conjugate certificate. Python with NumPy, from any directory."""
from pathlib import Path
import sys
import numpy as np
from rotation import read, INPUTS, decode, check_assignment, require, reject

INPUT = ('HighRank/balance/binary_ap.json',
         '3395c9742c53bc6ab499cdba113e311fab170d6b2ecd1eda8ad58b1b8bd8a424')
ROWS = [(15, 'Co1', 24, 10863535, 98280, 4, 7),
        (16, 'Co2', 22, 2600400, 46575, 4, 7),
        (17, 'Co3', 22, 297813, 37950, 9, 63)]


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x ^= low


def row(v, B):
    y = 0
    for j in bits(v):
        y ^= B[j]
    return y


def mul(A,B):
    return tuple(row(v,B) for v in A)


def columns(A):
    return tuple(sum(((x >> j)&1)<<k for k,x in enumerate(A))
                 for j in range(len(A)))


def basis(rows):
    pivots = {}
    for v in rows:
        while v:
            j = v.bit_length()-1
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return pivots


def null(rows,width):
    d = basis(rows)
    for k in range(width):
        if k in d:
            continue
        u = 1<<k
        for j,v in sorted(d.items()):
            if (u & v).bit_count() % 2:
                u |= 1<<j
        yield u


def flag(Q,I):
    steps = []
    V = I
    for _ in I:
        W = list(basis(v^row(v,q) for v in V for q in Q).values())
        require(len(W)<len(V),'filtration failed')
        steps.append(len(V)-len(W))
        if not W:
            return steps
        V = W
    raise ValueError('flag too long')


def commutant(Q,I,d):
    n = len(I)
    def equations():
        for g in Q:
            c = columns(g)
            for i in range(n):
                for j in range(n):
                    yield (c[j]<<(n*i)) ^ sum(1<<(n*k+j) for k in bits(g[i]))
    vectors = list(null(equations(),n*n))
    require(len(vectors)==d,'endomorphism dimension')
    mats = [tuple([0]*n)]
    for v in vectors:
        a = tuple((v>>(n*i))&((1<<n)-1) for i in range(n))
        require(all(mul(a,g)==mul(g,a) for g in Q),'nullspace check')
        mats += [tuple(x^y for x,y in zip(a,b)) for b in mats]
    require(len(set(mats))==1<<d,'endomorphism enumeration')
    return [a for a in mats if a!=I and mul(a,a)==I]


def lookup(A):
    c = columns(A)
    tabs = []
    for off in (0,8,16):
        tab = [0]
        for y in c[off:off+8]:
            tab += [v^y for v in tab]
        tabs.append(tab)
    return tabs


def orbit(gens,seed,limit):
    seq,seen = [seed],{seed}
    tables = [lookup(g) for g in gens]
    for v in seq:
        for a,b,c in tables:
            w = a[v&255] ^ b[(v>>8)&255] ^ c[v>>16]
            if w not in seen:
                seq.append(w)
                seen.add(w)
                require(len(seq)<=limit,'orbit exceeded')
    require(len(seq)==limit,'orbit too short')
    return seq,seen


def escape(h,seq,seen):
    a,b,c = lookup(h)
    for i,v in enumerate(seq):
        w = a[v&255] ^ b[(v>>8)&255] ^ c[v>>16]
        if w not in seen:
            return i
    return -1


def independent(V,I):
    span = {I}
    for h in V:
        require(mul(h,h)==I and h not in span,'independent involutions')
        require(all(mul(h,z)==mul(z,h) for z in span),'pairwise commutation')
        span |= {mul(h,z) for z in span}
    require(len(span)==16,'four generators')


def conjugate(z,h,a,b,I):
    require(mul(a,b)==I==mul(b,a),'inverse check')
    x = mul(mul(mul(b,z),a),h)
    v = x
    for d in range(1,22):
        if v==I:
            require(d%2==1,'even order')
            return d
        v = mul(v,x)
    raise ValueError('product order too large')


def get(reg,i):
    require(0<=i<len(reg),'register bound')
    return reg[i]


def check(rec,row,data,index,name,n,seed,size,d,num):
    require(rec['p']==2 and rec['n']==n and row['name']==name,'matrix parameter')
    matrices = list(decode(rec))
    check_assignment(row,matrices,2,np.eye(n,dtype=np.uint16))
    G = [tuple(sum(int(b)<<j for j,b in enumerate(v)) for v in a) for a in matrices]
    I = tuple(1<<i for i in range(n))
    reg = G[:]
    require(len(data['prog'])<=310,'program length')
    for i,j in data['prog']:
        reg.append(mul(get(reg,i),get(reg,j)))
    Q = [get(reg,k) for k in data['Q']]
    require(1<=len(Q)<=8,'number of generators')
    z = Q[0]
    steps = flag(Q,I)
    invs = commutant(Q,I,d)
    require(len(invs)==num,'commuting involution count')
    seq,seen = orbit(G,seed,size)
    bad = [escape(h,seq,seen) for h in invs]
    require([h for h,r in zip(invs,bad) if r<0]==[z],'central candidate')
    proof = [get(reg,j) for j in data['proof']]
    require(len(proof)==9,'triple count')
    independent([z]+proof[::3],I)
    orders = [conjugate(z,*proof[i:i+3],I) for i in range(0,9,3)]
    print(index,name,'steps',len(data['prog']),'Q',len(Q),'flag',*steps,
          'End',d,'involutions',len(invs),'orbit',size,'last failure',max(bad),
          'orders',*orders)
    reject(get,reg,len(reg))
    reject(flag,[tuple(I[1:]+I[:1])],I)
    reject(commutant,Q,I,d-1)
    reject(orbit,G,seed,1)
    reject(independent,[z,z]+proof[::3][1:],I)
    reject(conjugate,z,proof[0],proof[1],mul(proof[2],z),I)
    reject(conjugate,z,proof[0],I,I,I)


def main(root):
    a,c,words,data = [read(root,*h) for h in (INPUTS[0],INPUTS[2],INPUTS[4],INPUT)]
    for r in ROWS:
        i,name = r[:2]
        records = a if name in a else c['groups']
        check(records[name],words['rows'][i],data[name],*r)
    print('PASS 3 binary assignments and 21 negative controls')


if __name__=='__main__':
    sys.stdout.reconfigure(newline='\n')
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2])
