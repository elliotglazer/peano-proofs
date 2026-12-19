"""Recover the represented F4 quotient directly from the root-coroot tables.
No use of special-isogeny identities or field interpolation. The graph is compared
with the released certificate, not used to construct any Lie products."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import deque
from hashlib import sha256
import json
from pathlib import Path
from exceptional import add, cartan, check, unit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'lie/half/half-certificate.json'


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def tables():
    rows = list(map(tuple,cartan('F4')))
    roots = dict()
    pending = deque((rows[i],unit(4,i),2 if i<2 else 1) for i in range(4))
    while pending:
        x,h,d = pending.popleft()
        if x in roots:
            check(roots[x]==(h,d),'inconsistent coroot')
            continue
        roots[x]=h,d
        check(len(roots)<=48,'too many roots')
        for i,b in enumerate(rows):
            pending.append((add(x,b,-x[i]),add(h,unit(4,i),-dot(b,h)),d))
    check(len(roots)==48 and sum(d==1 for h,d in roots.values())==24,'root table')
    def reversal(x):
        z=(x[3],x[2],2*x[1],2*x[0])
        d=roots[x][1]
        check(all(i%d==0 for i in z), 'length factor')
        return tuple(i//d for i in z)
    perm={x:reversal(x) for x in roots}
    for x,y in perm.items():
        check(perm[y]==x and roots[x][1]*roots[y][1]==2,'special partner')
    return roots,perm


def matches(base,roots,perm):
    path = base/'TauCeti/LinearAlgebra/RootSystem/SimplyConnectedRootDatum/F4'
    def read(file,name,end):
        s=(path/(file+'.lean')).read_text(encoding='utf8')
        data=s.split('def '+name+' :',1)[1].split('![',1)[1].split(end,1)[0]
        return literal_eval('['+data.replace('!','')+end)
    R=list(map(tuple,read('Basic','f4Root',']]')))
    H=list(map(tuple,read('Basic','f4Coroot',']]')))
    D=read('Length','f4Length',']')
    S=read('SpecialMap','f4SpecialIsogenyIndex',']')
    check(len(R)==len(H)==len(D)==len(S)==48 and len(set(R))==48,'dimensions')
    for j,x in enumerate(R):
        check((H[j],D[j])==roots[x] and R[S[j]]==perm[x],'F4 root source')
    check(R[:4]==list(map(tuple,cartan('F4'))),'F4 simple order')
    print('Matched all 48 roots, coroots, lengths and partners against TauCeti.')


def lie(roots):
    C = []
    for a in roots:
        for b in roots:
            z=add(a,b)
            if z not in roots:
                continue
            p=q=0
            while add(b,a,-p-1) in roots:
                p+=1
            while add(b,a,q+1) in roots:
                q+=1
            ha,da=roots[a]
            hb,db=roots[b]
            hz,dz=roots[z]
            check(dot(b,ha)==p-q and (p+1)*db==q*dz,'string ratio')
            check(tuple(dz*t for t in hz)==tuple(da*i+db*j for i,j in zip(ha,hb)),
                  'opposite bracket')
            C.append((a,b,p+1))
    coeff={(a,b):c%2 for a,b,c in C}
    def bracket(a,b):
        if type(a)==int:
            return set() if type(b)==int or b[a]%2==0 else {b}
        if type(b)==int:
            return bracket(b,a)
        if not any(add(a,b)):
            return {i for i,u in enumerate(roots[a][0]) if u%2}
        return {add(a,b)} if coeff.get((a,b)) else set()
    print('Nonopposite root sums:',len(C),'nonzero coefficients modulo 2:',sum(coeff.values()))
    return bracket


def flattened(M):
    return sum(1 << (26*i+j) for i,j,t in M if t%2)


def matrix(rows):
    return sum(1 << (26*i+j) for i,j in rows)


def indices(M):
    while M:
        x=M & -M
        yield x.bit_length()-1
        M ^= x


def product(A,B):
    v=0
    for k in indices(A):
        i,j=divmod(k,26)
        v ^= ((B >> (26*j)) & ((1<<26)-1)) << (26*i)
    return v


def prove(tau):
    roots,perm=tables()
    data=json.loads(DATA.read_text(encoding='utf8'))['F4']
    if tau:
        matches(tau,roots,perm)
    W=list(map(tuple,data['weights']))
    check(len(W)==26 and [j for j,w in enumerate(W) if not any(w)]==[12,13],'zero labels')
    short=[x if any(x) else j-10 for j,x in enumerate(W)]
    long=[perm[x] if any(x) else 13-j for j,x in enumerate(W)]
    check(set(x for x in W if any(x))=={x for x in roots if roots[x][1]==1},'short labels')
    labels=short+long
    check(len(set(labels))==52 and set(labels)==set(roots)|set(range(4)),'cover')
    br=lie(roots)
    action={}
    for x in labels:
        action[x]=matrix((short.index(y),j) for j,b in enumerate(short) for y in br(x,b))
    for x in labels:
        for y in labels:
            actual=product(action[x],action[y])^product(action[y],action[x])
            expected=0
            for z in br(x,y):
                expected^=action[z]
            check(actual==expected,'bracket homomorphism')
    print('All 2704 represented bracket identities hold on the 26-dimensional ideal.')
    # Invertible row reduction with the mask of original Chevalley coordinates.
    rows={}
    for i,x in enumerate(labels):
        M,v=action[x],1<<i
        while M and M.bit_length() in rows:
            A,c=rows[M.bit_length()]
            M,v=M^A,v^c
        check(M,'dependent images')
        rows[M.bit_length()]=M,v
    def coords(M):
        v=0
        while M:
            check(M.bit_length() in rows,'outside represented subspace')
            A,c=rows[M.bit_length()]
            M,v=M^A,v^c
        return v
    # The paired spaces agree iff the whole second list is independent, lies
    # in the first image, and has the specified second projection on every row.
    seen={}
    comparison=[]
    for A,V in data['basis']:
        m=flattened(A)
        check(all(j==0 and t==1 for i,j,t in V),'output column')
        output=sum(1<<i for i,j,t in V)
        z=coords(m)
        check(z>>26==output,'wrong quotient coordinates')
        comparison.append((z,output))
        while z and z.bit_length() in seen:
            z^=seen[z.bit_length()]
        check(z,'dependent certificate')
        seen[z.bit_length()]=z
    check(len(seen)==52,'insufficient rows')
    for i in (0,12):
        e=((1<<i)|(1<<(i+1)))
        check(any((v&e) not in (0,e) for z,v in comparison),'negative control')
    print('Rank 52. All 52 graph vectors agree. Reversing labels 0/1 or 12/13 fails.')
    print('Coordinate comparison SHA-256',sha256(repr(comparison).encode()).hexdigest())
    print('Input SHA-256',sha256(DATA.read_bytes()).hexdigest())


if __name__=='__main__':
    cli=ArgumentParser()
    cli.add_argument('--tau',type=Path)
    prove(cli.parse_args().tau)
