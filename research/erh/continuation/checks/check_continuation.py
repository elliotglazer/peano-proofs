"""ER-RF-AN9. Five fields, alternate generators and phase errors.

Extracted from continuation-referee.md. Resolve the module by physical
path and reject optimized runs. These are finite regression examples.
"""
from fractions import Fraction as Q
from runpy import run_path
from pathlib import Path
import sys
if sys.flags.optimize:
    raise SystemExit("enable assertions")
z=run_path(str(Path(__file__).resolve().with_name("check_zero.py")))
calc,Record,lp=z["calculation"],z["Record"],z["log_phase"]
irreducible,decode,encode=z["irreducible"],z["decode"],z["encode"]
def quadratic_counts(f,n):
    prod, a = 1,n
    for p in range(2,n+1):
        h=0
        while a%p==0:
            a//=p
            h+=1
        if h:
            r=sum((i*i+f[1]*i+f[0])%p==0 for i in range(p))
            prod*= (1-h%2,1,h+1)[r]
    return prod
H=[Q(0),Q(13,2),Q(-13,2)]
num=0
for D,F in [(4,[(1,0,1),(4,0,1)]),(3,[(1,1,1),(3,0,1)]),(20,[(5,0,1)]),(12,[(-3,0,1)]),(5,[(-1,-1,1),(-5,0,1)])]:
    counts=tuple(quadratic_counts(F[0],n) for n in range(1,17))
    last={}
    for f in F:
        assert irreducible(f)
        for T in H:
            rec=Record(f,T,Q(1,4096),Q(1,16384),4,2,2,1,2)
            assert decode(encode(rec))==rec
            t=calc(rec)
            assert t.ring.D==D and t.ideals==counts
            if T in last:
                assert last[T][1:]==t[1:]
            last[T]=t
            assert t.lhs<t.rhs
            num+=1
        assert last[H[1]].E==last[H[2]].E
        assert tuple(map(z['conjugate'],last[H[1]].p))==last[H[2]].p
    print(D,counts)
print(num,"records")
checks=0
failed=0
ex=None
for T in H:
    for n in range(1,17):
        u,b,e,h=lp(n,T,1,2)
        v,g,f,k=lp(n,T,24,96)
        for j in range(5):
            m=(u+b)**j-u**j+u**j*h
            r=(v+g)**j-v**j+v**j*k
            assert m>=r and sum((x*u**j-y*v**j)**2 for x,y in zip(e,f))<=(m-r)**2
            bad=(u+b)**j-u**j+u**j*abs(T)*b
            if sum((x*u**j-y*v**j)**2 for x,y in zip(e,f))>(bad+r)**2:
                failed+=1
                if ex is None:ex=(T,n,j)
            checks+=1
print(checks,"rational comparisons")
print(failed,ex)
