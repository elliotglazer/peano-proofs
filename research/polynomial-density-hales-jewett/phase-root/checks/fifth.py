"""Independent exact minimization for the exploratory odd-vector search."""
from collections import Counter
from itertools import product
from math import isqrt

# Store 5 times the quadratic form as a + b sqrt(5).  No rounded decisions.
def compare(a,b):
    if b < 0:
        return -compare(-a,-b)
    if b == 0:
        return (a>0)-(a<0)
    if a>=0:
        return 1
    return (5*b*b>a*a)-(5*b*b<a*a)


def entries():
    for i in range(8):
        for j in range(i):
            di,dj,dk=(((i>>r)&1)-((j>>r)&1) for r in (0,1,2))
            det=di*dj-dk*dk
            yield i,j,(-1 if det==-2 else int(det!=0)),-int(det==0)


pairs=list(entries())
assert len(pairs)==28
values=Counter()
where={}
for c in product(range(-2,3),repeat=8):
    if sum(c)%2==0:
        continue
    a,b=5*sum(x*x for x in c),0
    for i,j,r,s in pairs:
        t=2*c[i]*c[j]
        a+=r*t
        b+=s*t
    values[a,b]+=1
    where.setdefault((a,b),c)
assert sum(values.values())==(5**8-1)//2
winner=(27,-10)
assert winner in values and all(compare(a-27,b+10)>0 for a,b in values if (a,b)!=winner)
assert compare(27-5,-10)<0
assert compare(0,0)==0
assert where[winner]==(-1,-1,-1,-1,0,1,1,1)
c=where[winner]
walsh=sum(c[i]*c[j]*(4 if i==j else -2 if i^j in (1,2,7) else 1)
          for i,j in product(range(8),repeat=2))
assert walsh==4
print('odd vectors',sum(values.values()),'distinct values',len(values),'minimizers',values[winner])
print('first',c,'minimum 27/5 - 2 sqrt(5), second form 1')
s=10**16
r=isqrt(5*s*s)
assert r*r<5*s*s<(r+1)**2
print('strict bounds in units 10^-16',27*s//5-2*(r+1),27*s//5-2*r)

