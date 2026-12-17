"""TG-D10. Small conductor tests and exact adversarial frequency."""
from fractions import Fraction as F
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path
from sys import argv

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def finite(slot_path):
    h=sha256(Path(slot_path).read_bytes()).hexdigest()
    assert h=="116a81a985854648e5fafcba5090074c0700eeeefe01daa182a63d51a41320d8"
    z=run_path(slot_path)
    units=z["units"]
    total=ramified=slack=overlaps=0
    for q in range(4,257,4):
        chars=z["character_test"](q)
        n=len(chars)
        parity=[sum(ch[(-1)%d]==a for d,ch in chars) for a in (0,n)]
        assert sum(parity)==n
        if q==4:
            assert parity==[0,n]
        else:
            assert parity==[n//2,n//2]
        total+=n
        # Sum of the logarithmic credits is equivalent to their product.
        credit=1
        hits=[0]*n
        for p in z["factors"](q):
            if p==2:
                continue
            m=q
            while m%p==0:
                m//=p
            pa=q//m
            slots=[i for i,(d,ch) in enumerate(chars) if d%p!=0]
            ramified+=len(slots)
            assert len(slots)*len(units(pa))==n
            assert all(m%chars[i][0]==0 for i in slots)
            for i in slots:
                hits[i]+=1
            credit*=pa**len(slots)
        overlaps+=sum(t>1 for t in hits)
        available=prod(q//d for d,ch in chars)
        assert available%credit==0
        slack+=int(available>credit)
    assert overlaps>0 and slack>0
    print("D10 selected slots, descents, overlapping slots, strict credit moduli",
          total,ramified,overlaps,slack)


def adversarial():
    n,k=2**28+1,18769
    t=F(n,2)
    a=F(1,2*k)
    # Minor since all major centers are 0 or at least 1/430 away from 0.
    assert 24/t < a < F(1,430)-24/t
    lower,upper=F("3.14159"),F("3.14160")
    assert k%2==1
    assert F("1.62")**2*t < k*k < lower*t
    assert (lower*t/k)**2 > F("1.62")**2*t
    # Nearest-even companion. 6 is the next difference after 2.
    assert 36*(lower*t/k)**2 > 4*((k-1)**2+(upper*t/k)**2)
    assert 4*((k-1)**2+(lower*t/k)**2) > F("5.053")**2*t
    assert 4*((k-1)**2+(upper*t/k)**2) < F("5.054")**2*t
    assert 4*((k-1)**2+(F("3.142")*t/k)**2)<F("5.06")**2*t
    assert (2*k-2)%4==0
    assert F("5.05")**2*t < 4*((k-1)**2+(lower*t/k)**2)
    print("D10 obstruction",n,a,2*k-2,"5.053<X/sqrt(T)<5.054")


if __name__=="__main__":
    finite(argv[1])
    adversarial()

