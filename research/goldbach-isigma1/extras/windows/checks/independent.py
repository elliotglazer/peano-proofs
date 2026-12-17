"""TG-W03. Recompute and challenge the eight certificate rows.
Input: bands.txt in this directory. No code is imported from bands.py.
"""
from pathlib import Path
from math import gcd, isqrt

limit = 2**16
phi = list(range(limit+1))
mu = [0]*(limit+1)
mu[1] = 1
for d in range(1, limit+1):
    for q in range(2*d, limit+1, d):
        phi[q] -= phi[d]
        mu[q] -= mu[d]
bounds = [32,128,625,1024,2048,4096,16384,65536]
targets = [476,140,160,49,68,69,138,137]
scale = 1000000


def check(table, lower):
    if len(table) != 8 or len(lower) != 8:
        raise ValueError("length")
    start = 1
    for (a,b,n,total),end,h in zip(table,bounds,lower):
        if (a,b)!=(start,end):
            raise ValueError("range")
        if n!=sum(x*x for x in mu[a:b+1]):
            raise ValueError("count")
        if total!=sum(scale*mu[q]**2//phi[q] for q in range(a,b+1)):
            raise ValueError("mass")
        if 100*total<scale*h:
            raise ValueError("lower")
        start = b+1


def reject(table, lower, label):
    try:
        check(table,lower)
    except ValueError as e:
        if str(e)!=label:
            raise
        print("rejected", label)
        return
    raise ValueError("false acceptance",label)


rows = Path(__file__).with_name("bands.txt").read_text().splitlines()
table = [list(map(int,line.split())) for line in rows[1:]]
check(table,targets)
if any(abs(m)>1 for m in mu) or any(6*phi[q]<q for q in range(1,limit+1)):
    raise ValueError("totient")
print("eight rows verified by divisor recurrences")
reject(table[1:],targets,"length")
for col,label in [(0,"range"),(2,"count"),(3,"mass")]:
    tmp = [row[:] for row in table]
    tmp[-1][col] += 1
    reject(tmp,targets,label)
reject(table,targets[:-1]+[138],"lower")

# Check the signed average on all prime powers below 512 for q up to 128.
powers = {}
for p in range(2,512):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):
        continue
    n = p
    while n<512:
        powers[n]=p
        n*=p
count = 0
for q in range(1,129):
    if not mu[q]:
        continue
    divisors = [d for d in range(1,q+1) if q%d==0]
    for n,p in powers.items():
        ramanujan = sum(d*mu[q//d] for d in divisors if n%d==0)
        if mu[q]*ramanujan != (1-p if q%p==0 else 1):
            raise ValueError("signed character sum",q,n)
        count+=1
print("signed sums verified",count)
if mu[4] or mu[4]*(mu[4]+2*mu[2]+4*mu[1])==1-2:
    raise ValueError("squareful control")
print("q=4, n=4 rejects extension to nonsquarefree moduli")

