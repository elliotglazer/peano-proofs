"""Marked count, positivity, skew-form and intensity diagnostics over F_2.

Three ordinary sites, two marks. The physical old color 2 coincides
with coded 1. Color 3 is a frozen unavailable edge. All 64 contact
matrices from ordinary sites to the marks are used.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from verify_marked import check, sign, mul


def verify():
    O=range(8)
    M=range(4)
    D=(0,1,2,3)
    # Each column amplitude f is 16 at one assigned mixed argument
    # and zero elsewhere. A Fourier coefficient list is obtained by
    # inverse Walsh in the argument. Each r has a fixed marked label
    # on available colors. The unavailable edge changes one of them.
    def marked_s(r,c):
        return (r%4) ^ int(r==6 and c==3)
    def position(r,c):
        return (r*r+3*r+5+4*int(c==3 and r in (1,3,4)))%8, (3*r+1+int(c==3 and r==2))%4
    words=list(product(D,M))
    contacts=[(i,j) for i in range(3) for j in range(3,5)]
    pairs=list(combinations(range(3),2))
    hits=[(r,z) for r in O for z in O]
    counters=Counter()
    for mask in range(64):
        J=[p for i,p in enumerate(contacts) if mask & (1<<i)]
        def expand(r,z,w):
            c,y=w
            s=marked_s(r,c)
            u=z ^ mul(J,s<<3)
            v=y ^ (mul(J,r)>>3)
            if c in (1,2):
                v ^= mul([(0,1)],s)
            return (u,v)==position(r,c)
        records={}
        for r,z in hits:
            present=[w for w in words if expand(r,z,w)]
            if not present:
                continue
            labels={marked_s(r,w[0]) for w in present}
            if len(labels)>1:
                counters['dropped_conflicts']+=1
                continue
            s,=labels
            bits=tuple(int(w in present) for w in words)
            for y in M:
                check(((1,y) in present)==((2,y) in present),"old switch")
                if s==0:
                    check(((0,y) in present)==((1,y) in present),"zero label switch")
                    counters['zero_label_switches']+=1
                elif ((0,y) in present)!=((1,y) in present):
                    counters['nonzero_label_negative']+=1
            records[r,z]=(s,bits)
        # Enumerate all X, and all y in E^O. Verify P_{H,O}Q and
        # second factorial mixed moments with the skew correction.
        types=Counter(records.values())
        points={i:[p for p,t in records.items() if t==i] for i in types}
        factorial=Counter()
        for X in range(8):
            edges=[p for k,p in enumerate(pairs) if X & (1<<k)]
            check(all(sign(r & mul(edges,r))==1 for r in O),"symmetric zero diagonal")
            rates=Counter()
            for y in O:
                live=[records[r,y^mul(edges,r)] for r in O if (r,y^mul(edges,r)) in records]
                rates.update(live)
                factorial.update((a,b) for j,a in enumerate(live) for k,b in enumerate(live) if j!=k)
            check(rates==types,"fixed X intensity")
            counters["intensity"]+=1
        for i,j in product(types,repeat=2):
            predicted=sum(1+sign((r^s)&(z^w)) for r,z in points[i] for s,w in points[j] if r!=s)
            check(predicted==factorial[i,j],"pair formula")
            counters['skew_pair']+=1
            if predicted!=sum(1 for r,z in points[i] for s,w in points[j] if r!=s):
                counters['drop_skew_rejected']+=1
        # Unnormalized transform on E^O x E^O. Verify all normalizations
        # and the Γ≤λ^3 bound of the affine branch.
        sums=Counter((r^s,z^w) for r,z in records for s,w in records)
        additive=sum(x*x for x in sums.values())
        f4=sum(sum(sign((r&u)^((z&v)<<3)) for r,z in records)**4 for u,v in hits)
        check(f4==64*additive,"unnormalized transform")
        check(Fraction(additive,8**3)<=Fraction(len(records),8)**3,"energy")
        counters['energy']+=1
    check(min(counters.values())>0 and len(counters)==7,"exercise all branches")
    print("count diagnostics",dict(counters))


if __name__=="__main__":
    verify()

