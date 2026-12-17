"""Separate check of the 49-pair heptagon problem. Run without -O."""
from itertools import combinations, product
from collections import Counter
from hashlib import sha256, sha1
from pathlib import Path
import argparse
parser=argparse.ArgumentParser(description="Recheck direction characters by direct enumeration")
parser.add_argument("--graphs",type=Path,help="directory of three original K21 files")
folder=parser.parse_args().graphs
FILES = {
    440: (2099, "ec96c3a0a527cbe0ee184fc6b1e7b9b6654f363f0ebb485ba36595beedaa6b52"),
    442: (2100, "4f3b3a55ea559825ddcae760e56bb6ed69889ed2cd86e3596931a6bd3372a379"),
    449: (2198, "58a45c4e653ff63e0218e1dec988e0a532905969dda3fc7bf84a3c83874a3848"),
}

if not __debug__:
    raise RuntimeError("This auxiliary check uses Python assertions.")

# Columns U, V, W are evaluated in the independent zeta, omega basis.
R = [(a,b) for a,b in product(range(1,5),repeat=2) if (a+b)%5]
def row(U,V,s):               # h_i - h_(i+s) = U_i - V_(i-2) - V_(i+2)
    seq=[0]
    for j in range(6):
        i=s*j
        seq.append((seq[-1]-U[i]+V[(i-2)%7]+V[(i+2)%7])%5)
    c=(-3*sum(seq))%5        # 7^(-1) = 3 mod 5
    return [(seq[s*i]+c)%5 for i in range(7)]
def zeros(x,y):
    return frozenset(k for k in range(21) if not (x[-k%7],y[-k%7],(-x[-k%7]-y[-k%7])%5)[-k%3])
nu=nv=0
images=Counter()
for r in product([z for z in R if z[0]==1],*[R]*5):
    a,b=map(list,zip(*r))
    a.append(-sum(a)%5)
    b.append(-sum(b)%5)
    if (a[6],b[6]) not in R:
        continue
    nu+=1
    c=[-x-y for x,y in zip(a,b)]
    v=row(a,c,-1)
    if 0 in v:
        continue
    u=row(b,a,-1)
    if 0 in u or any((x+y)%5==0 for x,y in zip(v,u)):
        continue
    nv+=1
    images[zeros(row(a,b,1),row(b,c,1))]+=1
assert (nu,nv)==(358071,1890)
F=Counter({z:n for z,n in images.items() if all(k%3!=2 for k in z)})
assert sum(F.values())==420 and Counter(map(len,F))=={3:84,4:49,5:21,6:42}
print("U, UV, UV+7:",nu,nv,sum(F.values()),"zero sets:",Counter(map(len,F)))
M={z for z in F if not any(t<z for t in F)}
C=[0,1,6,3,2,4,0]
T={frozenset(3*((i+d*j)%7)+r for j in (-1,0,1))
   for d in (1,2,3) for i in range(7) for r in (0,1)}
T.update(frozenset((3*i+1,3*((i+x)%7),3*((i+y)%7)))
         for i in range(7) for x,y in zip(C,C[1:]))
assert M==T and len(T)==84
S=frozenset(k for k in range(21) if k%3!=2)
def omissions(X,tr):
    return {frozenset(l) for n in range(len(X)+1) for l in combinations(X,n)
            if not any(t.issubset(l) for t in tr)}
D=omissions(S,M)
assert D==omissions(S,F)
B={d for d in D if all(d|{k} not in D for k in S-d)}
ex=S-{0,1,4,6,7,9,12,13,15}
assert ex in B
print("counts:",sorted(Counter(14-len(d) for d in D).items()))
print("maximal omissions:",Counter((len(d),sum(i%3==1 for i in d)) for d in B))
print("example, omitted:",sorted(ex))
assert Counter((len(d),sum(i%3==1 for i in d)) for d in B)=={(5,3):84,(4,2):21,(4,1):14}
assert Counter(14-len(d) for d in D)=={9:84,10:322,11:280,12:91,13:14,14:1}
def pair(d):
    return tuple(''.join(str(k//3) for k in sorted(d) if k%3==r) for r in (0,1))
def decode(x,y):
    return frozenset([3*int(i) for i in x]+[3*int(i)+1 for i in y])
for x in ('01','02','03','013','015'):
    E=[pair(d)[1] for d in B if pair(d)[0]==x]
    blocked=[str(j) for j in range(7) if decode(x,str(j)) not in D]
    print(x,''.join(blocked),sorted(E))
for y,t in (('013','6351120'),('015','3360500')):
    assert all(i!=int(j) and decode(str(i)+j,y) in D for i,j in enumerate(t))
small=(('01','23'),('02','24'),('03','25'),('013','1'),('015','4'))
assert {d for d in B if len(d)==4}=={
    frozenset((k+3*i)%21 for k in decode(x,y)) for x,y in small for i in range(7)}

# Keep only the original 42 pairs fixed. Verify four affine orbits.
def orbit(s):
    return {frozenset((a*j+b)%21 for j in s)
            for b in range(21) for a in (1,4,10,13,16,19)}
patterns=((0,1,2),(0,1,3),(0,3,6),(0,1,4,5))
assert Counter(map(len,images))=={3:315,4:357,5:315,6:252}
representatives={min(tuple(sorted(y)) for y in orbit(z)) for z in images}
assert len(representatives)==12
for p in sorted(representatives,key=lambda t:(len(t),t)):
    sets=orbit(p)
    assert all(images[z]==images[frozenset(p)] for z in sets)
    print('Zero orbit',p,len(sets),images[frozenset(p)],sum(z<=S for z in sets))
H={z for z in images if all(not t<z for t in images)}
assert [len(orbit(t)) for t in patterns]==[126,126,63,126]
assert H==set.union(*map(orbit,patterns)) and len(H)==441
assert {z for z in H if z<=S}==M
X=frozenset(range(21))
front={frozenset()}
omitted=set(front)
while front:
    front={d|{x} for d in front for x in range(max(d,default=-1)+1,21)
                 if not any(z<=d|{x} for z in H)}
    omitted.update(front)
maximal={d for d in omitted if all(d|{x} not in omitted for x in X-d)}
assert Counter(map(len,omitted))=={0:1,1:21,2:210,3:1015,4:1659,5:420,6:21}
assert Counter(map(len,maximal))=={4:315,5:294,6:21}
assert {d for d in maximal if len(d)==6}=={
    frozenset(x for x in X if x%7 in s) for s in combinations(range(7),2)}
def slot(p):
    return frozenset(x for x in X if str(x%7) in p[x%3])
reps=[('01','01','01'), ('124','0','0'), ('124','','01'), ('124','','15'),
      ('01','0','3'), ('01','0','5'), ('01','4','4')]
classes=[orbit(slot(p)) for p in reps]
assert list(map(len,classes))==[21,42,126,126,126,126,63]
assert set.union(*classes)==maximal
print("Full baseline, zero-set and maximal omission counts:",
      Counter(map(len,H)),Counter(map(len,maximal)))

# Missing any part of the starting set can invalidate the converse.
assert frozenset((3,8,19)) in images and {3,8,19}.isdisjoint(S-ex)

# Index i of a group algebra vector denotes (-xi)^i = zeta^(-i) omega^(-i).
def elt(d):
    return [(d[j] if j%2==0 else -d[j]) if j<len(d) else 0 for j in range(21)]
def rot(a,k):
    return [(-1)**(k%2)*a[(j-k)%21] for j in range(21)]
def bar(a):
    return [a[-j] for j in range(21)]
def scale(c,a):
    return [c*x for x in a]
def sub(a,b):
    return [x-y for x,y in zip(a,b)]
def mul(a,b):
    c=[0]*21
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                c[(i+j)%21]+=x*y
    return c
def red(a):
    # 6 dimensions per omega row. CRT(-i,-j)= -15*i-7*j mod21
    def t(i,j): return a[(-15*i-7*j)%21]
    return tuple(t(i,j)-t(6,j)-t(i,2)+t(6,2) for j in (0,1) for i in range(6))
def cmp(a,b):
    assert red(a)==red(b)
def pos(a):
    d=red(a)
    return max(d,tuple(-x for x in d))
def unit(a,n):
    return red(mul(a,bar(a)))==(n*n,)+(0,)*11
A=elt([1])
phi=elt([1,1,0,-1,-1,0,1,0,-1,-1,0,1,1])
cmp(phi,elt([]))
G=elt([0])
for i in range(6):
    G=sub(G,scale(i-6,rot(A,6*i)))
p7=sub(A,rot(A,6))
cmp(mul(p7,G),scale(7,A))
W=mul(G,elt([1,0,-1,0,0,1]))
V=bar(W)
cmp(W,elt([4,-4,-6,1,1,5,1,-2,0,3,1,2]))
cmp(V,elt([3,-2,1,0,4,-2,-3,-2,-2,-2,1,-1]))
D1,D4=[sub(rot(A,k),rot(A,-k)) for k in (6,24)]
cmp(mul(mul(D1,D4),rot(V,4)),scale(7,sub(rot(D4,14),D1)))
assert unit(V,7) and unit(W,7)
U=scale(7,A)
rays={pos(rot(a,i)) for a in (U,V,W) for i in range(21)}
old={pos(rot(a,i)) for a in (U,V) for i in range(21)}
old|={pos(rot(W,i)) for i in range(2,21,3)}
assert len(rays)==63 and len(old)==49
print("Polynomial and both units, delta, 63 rays, 49 old pairs pass.")
# The example with 48 of the 49 starting directions, plus all nine.
tmp=[1,1,1,2,2,4,1,2,4,2,4,1]
def evaluate(v):
    # Convert a power-basis character to the zeta, omega basis.
    for k in range(30):
        v.append((-v[k]-v[k+1]+v[k+3]+v[k+4]-v[k+6]+v[k+8]+v[k+9]-v[k+11])%5)
    h=[v[(6*i+14*j)%42]
       for j in (0,1) for i in range(6)]
    return lambda y:sum(a*b for a,b in zip(h,red(y)))%5
test=evaluate(tmp)
assert all(test(rot(row,i)) for row in (U,V) for i in range(21))
assert {i for i in range(21) if not test(rot(W,i))}=={3,8,19}
F=(1,4,4,3,3,3,3,4,1,1,1,1)
for n in ((440,442,449) if folder else ()):
    raw=(folder/f"G{n}.k21").read_bytes()
    assert sha256(raw).hexdigest()==FILES[n][1]
    h,*rows=raw.decode().splitlines()
    assert h==f"K21 42 12 49 {n}" and len(rows)==n
    points=[]
    for line in rows:
        *p,c=map(int,line.split())
        assert len(p)==12 and 0<=c<5
        points.append((elt(p),c,sum(x*y for x,y in zip(p,F))%5))
    assert len(set(red(d) for d,_,_ in points))==n
    outside=sum(any(a%49 for a in red(mul(d,p7))) for d,_,_ in points)
    assert outside==0
    edges=0
    seen=set()
    for (x,u,f),(y,v,g) in combinations(points,2):
        d=sub(x,y)
        if unit(d,49):
            assert u!=v and f!=g
            edges+=1
            seen.add(pos(d))
    assert seen=={tuple(scale(7,d)) for d in old}
    assert edges=={440:2099,442:2100,449:2198}[n]
    print(n,edges,len(seen),"outside M",outside,"git blob",
          sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest(),"sha256",sha256(raw).hexdigest())
