"""Short numerical and literal matrix checks for 45-orders.md. Python 3 + NumPy."""
from pathlib import Path
from math import gcd, isqrt
import os
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
sys.path.insert(0,str(BASE / 'HighRank' / 'balance'))
from rotation import INPUTS, read, decode, th_images, check_assignment, require, reject
import small_images as si
import four_conjugates as fc
from binary_ap import ROWS

CANDIDATES = (
    7920, 95040, 443520, 10200960,
    244823040, 175560, 604800, 50232960,
    86775571046077562880, 44352000, 898128000, 4030387200,
    145926144000, 448345497600, 460815505920, 4157776806543360000,
    42305421312000, 495766656000, 64561751654400, 4089470473293004800,
    1255205709190661721292800, 273030912000000, 51765179004000000, 90745943887872000,
    4154781481226426191177580544000000, 808017424794512875886459904961710757005754368000000000,
)


def prime(p):
    return p>=2 and all(p%j for j in range(2,isqrt(p)+1))


def pp(q):
    if q<2:
        return False
    p = next(j for j in range(2,q+1) if q%j==0)
    while q%p==0:
        q //= p
    return q==1


def bound(r):
    return r*r*(r**4-1)//2


def arithmetic():
    # Audit every printed factorization, with no assertion that a
    # hypothetical order input is supplied by having parsed the table.
    chapter = (HERE/'45-orders.md').read_text(encoding='utf-8')
    short = {}
    rows = [line for line in chapter.split('## 3.')[0].splitlines()
            if line.startswith('|') and line.split('|')[1].isdigit()]
    require(len(rows)==26,'arithmetic table')
    for i,row in enumerate(rows):
        _,j,_,cell,top,cut,_ = row.split('|')
        require(int(j)==i,'index')
        witnesses = []
        n = 1
        for t in cell.strip('$').replace('{','').replace('}','').split('\\,'):
            p,_,e = t.partition('^')
            p,e = int(p),int(e or '1')
            require(prime(p) and 1<=e<=46,'invalid prime power')
            n *= p**e
            if p!=2:
                witnesses.extend(p**k for k in range(1,e+1))
        require(n==CANDIDATES[i],'factorization')
        solutions = [r for r in witnesses if r>=5 and r%8 in (1,7)
                     and 2*n%(r*(r*r-1))==0]
        require(int(top)==max(solutions),'largest possible r')
        if cut.isdigit():
            require(bound(int(top))==int(cut)<n,'strict lower bound')
        else:
            short[i] = sorted(r for r in solutions if bound(r)>=n)
    require(short=={0:[9],1:[9],3:[23],11:[49]}, 'direct tests')
    require(501397585920*173067389==CANDIDATES[8], 'J4 multiple')
    require(122760*58653*64==CANDIDATES[14],'ONan comparison')
    require(122760*58653%8==0 and (122760*58653//8)%2==1,'ONan 2-part')
    for k in range(1,129):
        n = 122760*58653*k
        if n%256==0:
            require(6*CANDIDATES[14]%n==0 and n>bound(31),'ONan order')
    require(not pp(15) and not pp(0) and pp(343),'prime-power test')
    print('45.2',short,flush=True)


def twelve(first,words):
    si.one,si.mul,g = si.operations('M12',first,None)
    si.check_tuple(g,words[1])
    reject(si.check_tuple,g,dict(words[1],words=[[0]]))
    seed = si.power(g[1],si.order(g[1])//2)
    total,res = si.cover_involutions(seed,g)
    _,(x,y,z,d,pool,_) = si.outer_test(total,res,si.CHOICES[1][3:])
    w = bytes([4,11,8,5,0,3,10,9,2,7,6,1])
    require(x==bytes([11,3,2,1,4,8,10,7,5,9,6,0]) and
            y==bytes([0,7,6,5,4,3,2,1,8,9,11,10]) and
            z==bytes([7,11,10,8,6,9,4,0,3,5,2,1]),'M12 triple')
    require(len(pool)==4 and d==2 and w in pool,'four comparisons')
    one,m = si.one,si.mul
    elts,seen = [one],{one}
    for u in elts:
        for h in g:
            v = m(u,h)
            if v not in seen:
                require(len(elts)<95040,'M12 bound')
                seen.add(v)
                elts.append(v)
    require(len(elts)==95040,'M12 enumeration')
    inner = {si.conjugate(h,z,si.inv(h)) for h in elts
             if m(h,x)==m(x,h) and m(h,y)==m(y,h)}
    require(inner=={z,bytes([10,9,8,7,11,6,5,3,2,1,0,4])} and
            w not in inner,'inner comparison')
    remaining = {u for u in elts if m(u,u)!=one and si.power(u,4)==one}
    require(len(remaining)==5940,'elements of order four')
    for u,fix in ((z,0),(w,4)):
        v = si.power(m(x,u),2)
        cl = {si.conjugate(h,v,si.inv(h)) for h in elts}
        require(sum(i==k for i,k in enumerate(v))==fix and
                sum(i==k for i,k in enumerate(m(v,v)))==4,'cycle type')
        require(len(cl)==2970 and cl<=remaining, 'order-four class')
        remaining.difference_update(cl)
    require(not remaining,'M12 exhaustion')
    print('45.3',len(elts),'two classes of 2970',flush=True)


def held(words):
    old = Path.cwd()
    try:
        os.chdir(BASE)
        _,g,one,m,inv = fc.he()
    finally:
        os.chdir(old)
    letters = [g[0],inv(g[0]),g[1],inv(g[1])]
    require(m(*g)!=m(*g[::-1]),'He noncommuting')
    for j in range(4):
        require(m(letters[j],letters[j^1])==one,'He inverse')
    def product(seq):
        v = one
        for t in seq:
            v = m(v,t)
        return v
    for w in words[11]['words']:
        require(product(letters[j] for j in w)==one,'He word')
    a = product(g[j] for j in (0,1,0,1,1))
    require(product([a]*15)==one and product([a]*5)!=one,'He power')
    u = product([a]*3)
    fixed = np.flatnonzero(np.frombuffer(u,np.uint16)==np.arange(8330))
    require(fixed.tolist()==[1237,4292,4857,4985,7298] and
            np.frombuffer(a,np.uint16)[fixed].tolist()==[4292,4857,1237,4985,7298],
            'He labels')
    print('45.4',fixed.tolist(),flush=True)


def binary(gens,row):
    n = len(gens[0])
    identity = np.eye(n,dtype=np.uint16)
    check_assignment(row,gens,2,identity)
    reject(check_assignment,dict(row,words=[[0]]),gens,2,identity)
    return [tuple(int.from_bytes(bytes(np.packbits(v,bitorder='little')),'little')
                  for v in a) for a in gens]


def unit(n):
    return tuple(1<<j for j in range(n))


def tables(a):
    tabs = []
    for j in range(0,len(a),8):
        r = [0]
        for v in a[j:j+8]:
            r += [u^v for u in r]
        tabs.append(r)
    return tabs


def row_mul(v,tabs):
    s = 0
    for a,j in zip(tabs,v.to_bytes(len(tabs),'little')):
        s ^= a[j]
    return s


def mul(a,b):
    tb = tables(b)
    return tuple(row_mul(v,tb) for v in a)


def inverse(a):
    n = len(a)
    rows = [v^(1<<(n+j)) for j,v in enumerate(a)]
    for j in range(n):
        k = next((i for i in range(j,n) if (rows[i]>>j)&1),None)
        require(k is not None,'singular matrix')
        rows[k],rows[j] = rows[j],rows[k]
        for i in range(n):
            if i!=j and (rows[i]>>j)&1:
                rows[i] ^= rows[j]
    b = tuple(v>>n for v in rows)
    require(mul(a,b)==unit(n)==mul(b,a),'binary inverse')
    return b


def transpose(a):
    return tuple(sum(((v>>j)&1)<<i for i,v in enumerate(a))
                 for j in range(len(a)))


def short_orbit(gens,seed,count,retained):
    # Column action. Representatives are irrelevant once the short
    # stabilizer list is complete. Retain visited point keys throughout.
    identity = unit(len(gens[0]))
    seq = [seed]
    paths = {seed:identity}
    tabs = [tables(transpose(h)) for h in gens]
    active = []
    last = None
    for i,v in enumerate(seq):
        for j,g in enumerate(gens):
            y = row_mul(v,tabs[j])
            if y not in paths:
                seq.append(y)
                paths[y] = mul(g,paths[v]) if len(active)<retained else None
            elif len(active)<retained:
                z = mul(inverse(paths[y]),mul(g,paths[v]))
                if z!=identity and z not in active:
                    require(row_mul(seed,tables(transpose(z)))==seed,'point moved')
                    active.append(z)
                    last = i,j
            if len(seq)>=count and len(active)==retained:
                return active,last
            require(len(seq)<=count,'discovery overrun')
    raise ValueError('short orbit')


def conway(first,second,words):
    checks = [((191,7),(95,18)),((994,1),(41,20)),((517,2),(7,13))]
    for i,name,n,seed,num,_,_ in ROWS:
        data = first if name in first else second['groups']
        g = binary(list(decode(data[name])),words[i])
        require(len(g[0])==n and n<=24,'dimension')
        h,a = short_orbit(g,seed,num,24)
        k,b = short_orbit(h,1,5000,8)
        short_orbit(k,2,64,0)
        require((a,b)==checks[i-15] and num*5000*64>bound(49),'binary bound')
        print('45.6',i,a,b,num*5000*64,flush=True)


def row_orbit(gens,cap):
    tabs = [tables(g) for g in gens]
    seen,seq = {1},[1]
    for v in seq:
        for t in tabs:
            y = row_mul(v,t)
            if y not in seen:
                require(len(seq)<cap,'binary orbit overrun')
                seen.add(y)
                seq.append(y)
    require(len(seq)==cap,'short binary orbit')


def thompson(words):
    record = read(BASE,'B7/data/sporadic.json',
        '72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75')['Th']
    gens = binary(list(th_images(read(BASE,*INPUTS[3]))),words[23])
    identity = unit(248)
    def word(g,seq):
        v = identity
        for j in seq:
            v = mul(v,g[j])
        return v
    def check_order(g,n):
        v = identity
        for j in range(1,n+1):
            v = mul(v,g)
            require((v==identity)==(j==n),'Th order')
    signed = {j:g for j,g in enumerate(gens,1)}
    signed.update({-j:inverse(g) for j,g in enumerate(gens,1)})
    a,b = [word(signed,w) for w in record['std']]
    c,d = [word({'a':a,'b':b},w) for w in record['w']]
    p = [word({'c':c,'d':d},w) for w in record['p']]
    require(len(p)==10,'Th word count')
    x,y = mul(a,b),mul(a,mul(b,b))
    v = [gens[5],mul(x,y),word([x,y],map(int,'000010001')),x,
         word(gens,map(int,'532171364764043'))]
    for g,k in zip(v,[7,10,13,19,31]):
        check_order(g,k)
    z = gens[0]
    q = [z]
    for w,e in [('460152557137300413',3),('101274460615527236',3),
                ('030610515231612164',2)]:
        g = word(gens,map(int,w))
        t = mul(z,mul(inverse(g),mul(z,g)))
        check_order(t,2*e)
        q.append(word([t],[0]*e))
    row_orbit(q,1024)
    row_orbit(p,59049)
    reject(row_orbit,q,1)
    reject(check_order,x,18)
    lower = 1024*59049*5*7*13*19*31
    tested = []
    for r in range(7,498,2):
        if r%8 not in (1,7) or not pp(r):
            continue
        d = r*(r*r-1)//2
        den = lower//gcd(lower,d)
        require(den>2*r*(r*r+1),'Th sieve')
        tested.append((r,r*(r*r+1),den))
    require(len(tested)==54 and
            all(b*d<=a*c for s,a,d in tested if s==433 for _,b,c in tested),
            'Th extrema')
    print('45.7',lower,'two orbits 1024 59049','trials',len(tested),flush=True)


if __name__=='__main__':
    arithmetic()
    first = read(BASE,*INPUTS[0])
    second = read(BASE,*INPUTS[2])
    words = read(BASE,*INPUTS[4])['rows']
    reject(inverse,(0,0))
    twelve(first,words)
    held(words)
    conway(first,second,words)
    thompson(words)
    print('PASS')

