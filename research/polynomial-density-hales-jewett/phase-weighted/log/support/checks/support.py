"""Small exact diagnostics for the support model and physical comparison."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def supports(indices,d):
    return [frozenset(a) for j in range(1,d+1) for a in combinations(indices,j)]


def derivative():
    trials = 0
    negatives = 0
    for k,d in ((6,2),(7,3),(8,4)):
        sites=range(k)
        pool=frozenset(range(3,k))
        rows=[frozenset(j for j in range(3) if i>>j & 1) for i in range(8)]
        coeff={s:(len(s)+sum((i+1)**2 for i in s)+3*prod(i+1 for i in s))%13
               for s in supports(sites,d)}
        def phase(a):
            return sum(c for s,c in coeff.items() if s<=a)%13
        def pair_coeff(x,xp,s):
            return sum(c*(int((b-pool)<=x)-int((b-pool)<=xp))
                       for b,c in coeff.items() if b&pool==s)%13
        for x,xp in product(rows,repeat=2):
            if len(x)<=len(xp):
                continue
            arr={s:pair_coeff(x,xp,s) for s in supports(pool,d)}
            assert all(a==0 for s,a in arr.items() if len(s)==d)
            for s,a in arr.items():
                if len(s)==d-1:
                    assert a==sum((int(i in x)-int(i in xp))*coeff[s|{i}]
                                  for i in range(3))%13
            for y in [frozenset()] + supports(pool,len(pool)):
                goal=(phase(x|y)-phase(xp|y)-phase(x)+phase(xp))%13
                assert goal==sum(a for s,a in arr.items() if s<=y)%13
                wrong=(phase(x|y)-phase(x)-phase(y))%13
                negatives+=goal!=wrong
                trials+=1
    print("SP-C1 derivative tests",trials,"omitting second assignment fails",negatives)
    assert negatives


# Exact arithmetic for fourth roots, indexed by powers of i.
roots=((1,0),(0,1),(-1,0),(0,-1))


def prediction():
    d=3
    k=5
    top=list(combinations(range(k),d))
    slots=len(top)
    code=sorted(set(tuple((t*sum(s)+r*prod(j+1 for j in s)+t+r)%4 for s in top)
                    for t in range(4) for r in range(3)))
    target=code[7]
    observed_arc=Q(3,4)
    totals=Counter()
    discrepancies=0
    success=[]
    paths=set()
    for bits in product((0,1),repeat=slots):
        weights=[Q(1) for _ in code]
        path=[]
        p=Q(1)
        mistakes=0
        penalties=0
        for j,negative in enumerate(bits):
            mass=[sum(w for x,w in zip(code,weights) if x[j]==v) for v in range(4)]
            u=mass.index(max(mass))
            path.append((u+2*negative)%4)
            z=observed_arc*roots[(target[j]-u)%4][0]
            p*=(1+(-1)**negative*z)/2
            if negative:
                mistakes+=1
                penalties+=u==target[j]
                weights=[w/2 if x[j]==u else w for x,w in zip(code,weights)]
        assert Q(1,2**penalties)<=sum(weights)<=len(code)*Q(7,8)**mistakes
        path=tuple(path)
        assert path not in paths
        paths.add(path)
        err=min(sum(x!=y for x,y in zip(path,c)) for c in code)
        totals['all']+=p
        totals['numbers']+=p*mistakes
        totals['penalties']+=p*penalties
        if err<=2:
            totals['successful']+=p
            success.append(path)
        else:
            discrepancies+=1
    assert totals['all']==1
    assert 0<totals['successful']<1
    assert totals['penalties']<=slots*(1-observed_arc)/2
    assert discrepancies
    # Any two path columns are orthogonal by a coordinate of opposite roots.
    assert all(any((x-y)%4==2 for x,y in zip(a,b)) for a,b in combinations(paths,2))
    # If a measurement could use its own sign, both leaves could coincide.
    assert (0+2*0)%4==(2+2*1)%4
    print("SP-C2",len(code),"candidate arrays",len(paths),"orthogonal paths")
    print("SP-C2 negative signs mean",totals['numbers'],"penalties",totals['penalties'])
    print("SP-C2 success paths",len(success),"disk mass",totals['successful'])

    # For a real sign, total squared norm in this path basis equals one.
    M=2**slots
    words=[[i for i in range(slots) if y>>i&1] for y in range(M)]
    function=[1 if (sum(t)+len(t)**2)%3 else -1 for t in words]
    def score(path):
        a=b=0
        for s,inds in zip(function,words):
            x,y=roots[sum(path[i] for i in inds)%4]
            a+=s*x
            b+=s*y
        return a*a+b*b
    mass={p:score(p) for p in paths}
    assert sum(mass.values())==M**2
    good=Q(sum(mass[p] for p in success),M**2)
    assert 0<good<1
    print("SP-C2 sign success mass",good,"future-sign control duplicates a column")


def physical():
    # d=3, full symmetry. Each two-site support has two orbit bits.
    # One comparison among h old sites. Additional equalities on
    # two-site supports force the repeated chart.
    n,k,h=8,5,2
    marked=frozenset(range(h))
    extensions=[marked|set(t) for t in combinations(range(h,n),k-h)]
    def equalities(a):
        return set(combinations(sorted(a),2))-set(combinations(marked,2))
    costs=[equalities(a) for a in extensions]
    powers=Counter()
    for i,a in enumerate(extensions):
        for j,b in enumerate(extensions):
            overlap=len(a&b)
            shared=len(costs[i]&costs[j])
            assert shared==comb(overlap,2)-comb(h,2)
            prob=Q(1,2**len(costs[i]|costs[j]))
            weight=2**(len(costs[i])+len(costs[j]))
            assert prob*weight==2**shared
            powers[overlap-h]+=1
    assert powers[0] and powers[k-h]
    print("SP-C3 physical repeated-bit overlap counts",sorted(powers.items()))
    # A function supported on a mixed two-site support has zero chart restriction.
    words=list(product((0,1),repeat=4))
    table={bits:int(bits[2]!=bits[3]) for bits in words}
    chart={bits:table[bits] for bits in words if bits[2]==bits[3]}
    assert Q(sum(table.values()),len(table))==Q(1,2)
    assert sum(chart.values())==0
    print("SP-C3 physical mean 1/2 vs copied-bit mean 0")


if __name__=="__main__":
    derivative()
    prediction()
    physical()
