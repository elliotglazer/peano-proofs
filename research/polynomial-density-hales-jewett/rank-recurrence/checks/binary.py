"""RR-T3. Finite binary checks using integer and Gaussian integer arithmetic."""
from collections import Counter
from itertools import product
from math import comb, factorial, prod
from fractions import Fraction

def check(ok):
    if not ok:
        raise ArithmeticError("binary check failed")


def mixing():
    # The full uniform-ring bound can fail by an exponential factor
    # over binary bits. E=Z/3, e_1 has 2^n equally likely images.
    cases=[]
    for n in range(1,6):
        shape=[(i,j) for i in range(n) for j in range(i,n)]
        sparse=Counter()
        full=Counter()
        for values in product((0,1),repeat=len(shape)):
            row=[0]*n
            col=[0]*n
            for (i,j),v in zip(shape,values):
                row[i]+=v
                if i!=j:
                    row[j]+=v
                if i==0:
                    col[j]+=v
            sparse[tuple(col)]+=1
            full[tuple(x%3 for x in row)]+=1
        scale=Fraction(3**n,2**len(shape))
        check(len(sparse)==2**n and max(sparse.values())*scale==Fraction(3,2)**n)
        diff=max(abs(full[z]*scale-1) for z in product(range(3),repeat=n))
        cases.append(str(diff))
    print("Z3 dense rows max error n<=5", *cases,
          "sparse n=5 density", max(sparse.values())*scale)
    # All-ones columns in F2 detect why loop prescriptions must be local.
    n=5
    words=0
    for loops in (False,True):
        shape=[(i,j) for i in range(n) for j in range(i if loops else i+1,n)]
        law=Counter()
        for values in product((0,1),repeat=len(shape)):
            a=[0]*n
            for (i,j),v in zip(shape,values):
                a[i]^=v
                if i!=j:
                    a[j]^=v
            law[tuple(a)]+=1
        check(set(law)=={s for s in product((0,1),repeat=n) if loops or sum(s)%2==0})
        check(len(set(law.values()))==1)
        words+=len(law)
    print("F2 outputs loops free or all zero", words-16,16)


def turn(z,k):
    x,y=z
    return ((x,y),(-y,x),(-x,-y),(y,-x))[k%4]

def isum(vals):
    x=y=0
    for u,v in vals:
        x+=u
        y+=v
    return x,y

def sq(z):
    x,y=z
    return x*x+y*y

def profile():
    # H=(Z/4)^2 with q(u,v)=uv+u mod 4, C=Z/4 x 0, D=C.
    # B((u,v),(w,z))=uz+vw. All angles measured in quarters.
    # At two sites, labels are (u,r) and h=(t,w). All wave
    # coefficients are non-normalized integers. All X words run.
    Z=range(4)
    E=tuple(product(Z,repeat=2))
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    c={(u,r):(u[0]*u[1]+3*r[0]*r[1]+u[0]*r[1]+u[1]-r[0])%7-3
       for u,r in product(E,repeat=2)}
    f={(r,z):sq(isum(turn((c[u,r],0),dot(u,z)) for u in E))
       for r,z in product(E,repeat=2)}
    spectrum={(r,j):sq(isum(turn((f[r,z],0),-dot(j,z)) for z in E))
              for r,j in product(E,repeat=2)}
    # Every measured square is multiplied by 4^4 to clear denominators.
    for m in (2,4):
        # Frequencies restricting identically to a fixed F of order m.
        same=sum(v for (r,j),v in spectrum.items() if (j[0]-j[1])%m==0)
        trivial=sum(v for (r,j),v in spectrum.items() if j[0]%m==j[1]%m==0)
        check(trivial < same <= m*trivial)
        print("constant restriction |F|",m,"weight",same,"zero",trivial)
    totals=Counter()
    for X in product(range(2),repeat=3):
        a,b,d=X
        def P(u,r):
            return a*(u[0]*r[0]+u[0])+b*(u[0]*r[1]+u[1]*r[0])+d*(u[1]*r[1]+u[1])
        def image(r,w):
            return ((w[0]+a*r[0]+b*r[1]+a)%4,
                    (w[1]+b*r[0]+d*r[1]+d)%4)
        def raw(r,w):
            return isum(turn((c[u,r],0),P(u,r)+dot(u,w)) for u in E)
        g={(r,w):raw(r,w) for r,w in product(E,repeat=2)}
        check(all(sq(v)==f[r,image(r,w)] for (r,w),v in g.items()))
        # H-Fourier characters x=(j,0) of |P_r g|^2. No use of any
        # chart at the prefix in this independent calculation.
        actual={(r,j):sq(isum(turn((sq(g[r,w]),0),-dot(j,w)) for w in E))
                for r,j in product(E,repeat=2)}
        check(actual==spectrum)
        # F=mC. Its annihilator imposes m |delta w|=0, all delta t
        # allowed. Average |Y_r|^2 over these directions on first
        # site. Repeat after summing Y_r over r2 to obtain prefix.
        for m in (1,2,4):
            shifts=[v for v in Z if m*v%4==0]
            full=sum(v for (r,j),v in actual.items() if j[0]%m==j[1]%m==0)
            first=sum(v for (r,j),v in actual.items() if j[0]%m==0)
            direct=prefix=0
            for w in E:
                S=[((w[0]+v)%4,w[1]) for v in shifts]
                direct+=sum(sum(sq(g[r,z]) for z in S)**2 for r in E)
                prefix+=sum(sum(sq(isum(turn(g[(r1,r2),z],r2*t2) for r2 in Z))
                                  for z in S)**2 for r1,t2 in product(Z,repeat=2))
            direct*=16//len(S)**2
            check((prefix*4)%(len(S)**2)==0)
            prefix=prefix*4//len(S)**2
            check(first==direct and full<=first<=prefix)
            totals["prefix"]+=1
            totals["strict1"]+=(full<first)
            totals["strict2"]+=(first<prefix)
    check(totals["strict1"]>0 and totals["strict2"]>0)
    print("prefix tests",totals["prefix"],"strict sides",totals["strict1"],totals["strict2"])
    # Nonhomogeneous loop issue. A fixed r=(1,3) has zero block
    # label, but the edit from zero to all ones shifts z by (1,1).
    # Use c=1 on that r and all u, zero elsewhere, threshold 1.
    r=(1,3)
    def full(D,k):
        return sq(isum(turn((1,0),D*(sum(u)*sum(r)+sum(u))+k*sum(u)) for u in E))
    hits=[[k for k in Z if full(D,k)] for D in (0,1)]
    check(hits==[[0],[3]])
    print("zero-mark logical loop positions before and after", *hits)


def bonferroni():
    # Ordered factorial identity and truncation remainder.
    def tuples(d, k):
        if k==1:
            yield d,
        else:
            for i in range(d+1):
                for tail in tuples(d-i,k-1):
                    yield (i,)+tail
    checks=negative=0
    for V in range(9):
        for counts in tuples(V,3):
            for d in range(min(4,V)+1):
                for target in tuples(d,3):
                    upper=prod(comb(c,u) for c,u in zip(counts,target))
                    alternating=0
                    for j in range(V-d+2):
                        val=upper*comb(V-d,j)
                        raw=list(tuples(j,3))
                        oracle=sum(prod(comb(c,u)*comb(c-u,v) if c>=u else 0
                                        for c,u,v in zip(counts,target,vs)) for vs in raw)
                        check(oracle==val)
                        wrong=sum(prod(comb(c,u)*comb(c-u,v)*factorial(v) if c>=u else 0
                                       for c,u,v in zip(counts,target,vs)) for vs in raw)
                        negative+=(wrong!=val)
                        if j:
                            check(abs(alternating-int(counts==target))<=val)
                        alternating+=(-1)**j*val
                        checks+=1
    check(negative>0)
    print("factorial checks",checks,"missing factorial errors",negative)


if __name__=="__main__":
    mixing()
    profile()
    bonferroni()
