"""Exact diagnostics for the detector (B2), clipping (B7), and orbit energy.
Only these finite tests are asserted. The paper uses proofs for arbitrary sizes.
"""
from fractions import Fraction as F
from itertools import combinations, product


def require(cond, why):
    if not cond:
        raise ValueError(why)


def detector():
    # Root exponents modulo six. H = Z/3, B(a,b) = 2ab/3.
    desired = (0,0,0,1,1,1,2,2,2)
    edges = list(combinations(range(9),2))
    matching = {(3,6), (4,7), (5,8)}

    def pair(i,j):
        return 4*desired[i]*desired[j] % 6

    def forbid(i,j):
        if (i,j) in matching:
            return 0
        if i < 3:
            return {3:2, 4:4}.get(j,3)
        if (i,j)==(3,4):
            return 3
        return (-pair(i,j)) % 6

    restrictions = [(i,j,forbid(i,j)) for i,j in edges]
    require(all(b!=pair(i,j) for i,j,b in restrictions),'normalization')
    restrictions.sort(key=lambda item: 0 if item[2]==0 else 1)

    def survivors(d,c,rule):
        return [a for a in product(range(d),repeat=9)
                if all((c*a[i]*a[j])%6 != b for i,j,b in rule)]

    counts = []
    selected = [desired, tuple(-x % 3 for x in desired)]
    for d,c in ((1,0),(2,0),(2,3),(3,2),(3,4)):
        living=survivors(d,c,restrictions)
        counts.append(len(living))
        require(set(living)==(set(selected) if (d,c)==(3,4) else set()),
                'wrong pairing or minimum order')
    # Q(x)=(x^2+x)/3. For each group element two of its copies
    # forbid, one each, the two possible competing loop phases.
    loops=[]
    for i in (0,3,6):
        x=desired[i]
        wrong=sorted({0,2,4}-{(2*(x*x+x))%6})
        loops.extend([(i,wrong[0]), (i+1,wrong[1])])
    accepted=[]
    for a in selected:
        for c in range(3):
            if all((2*(a[i]**2+c*a[i]))%6!=b for i,b in loops):
                accepted.append((a,c))
    require(accepted==[(selected[0],1),(selected[1],2)],'refinement isomorphism')
    weaker=[row for row in restrictions if row[:2]!=(3,4)]
    require(survivors(2,3,weaker),'smaller pairing control')
    require(any(a==desired and c==0 for a,c in product(selected,range(3)))
            and (desired,0) not in accepted,'linear loop control')
    print('Detector on nine anchors. Edge survivors',counts,'refined',len(accepted))
    print('Dropping one edge admits order two. Dropping loop tests admits the wrong refinement.')


def cap():
    # Each chart restricts a 4-by-4 symmetric array to a two-site subset.
    cells = [(i,j) for i in range(4) for j in range(i,4)]
    choices = list(combinations(range(4),2))
    words = list(range(1<<len(cells)))

    def mask(bit):
        return 1<<cells.index(bit)

    def orbit(x,sites):
        i,j=sites
        bits=[mask(b) for b in [(i,i), (i,j), (j,j)]]
        return [x ^ sum(a*bit for a,bit in zip(pattern,bits))
                for pattern in product(range(2),repeat=3)]

    def weight(x,sites):
        others = tuple(sorted(set(range(4))-set(sites)))
        return F(2*bool(x & mask(others)))

    b=[sum(weight(x,u) for u in choices)/6 for x in words]
    require(sum(b)==len(words) and min(b)==0 and max(b)==2,'base law')
    factors=[min(1,F(1,r)) if r else F(1) for r in b]
    capped=[]
    bad=0
    for x in words:
        vals=[]
        for u in choices:
            o=orbit(x,u)
            require(len(set(o))==8,'orbit size')
            w=weight(x,u)
            require(all(weight(y,u)==w for y in o),'invariance at input')
            v=w*min(factors[y] for y in o)
            require(all(v<=weight(y,u)*factors[y] for y in o),'orbit minimum')
            vals.append(v)
            if len(set(w*factors[y] for y in o))>1:
                bad+=1
        capped.append(sum(vals)/6)
    loss=sum(x-z for x,z in zip(b,capped))/len(words)
    plus=sum(max(x-1,0) for x in b)/len(words)
    require(all(x<=1 for x in capped) and 0<loss<=8*plus,'loss bound')
    require(bad>0,'pointwise cap control')
    print('Marginal cap',len(words)*len(choices),'rooted charts, loss',loss,
          'positive excess',plus,'pointwise cap changes within',bad,'charts')


def energy():
    # A two-site symmetric logical word uses loop bits 0,2 and edge bit 1.
    # Project to functions of the loops. Avoidance includes the two singleton
    # flips, and the simultaneous change between words 0 and 7.
    edges=[(u,u^s) for u in range(8) for s in (1,4) if not u&s]+[(0,7)]

    def proj(f):
        return [F(f[i]+f[i^2],2) for i in range(8)]

    def norm(f):
        return F(sum(x*x for x in f),8)

    tested=0
    allowed=[]
    failures=0
    for f in product(range(2),repeat=8):
        if any(f[i] and f[j] for i,j in edges):
            continue
        best=norm(proj(f))
        allowed.append(best)
        for a,b in product((-2,0,1),repeat=2):
            lower=[a+b*int(i%2!=0)-int(i>=4) for i in range(8)]
            r=[x-y for x,y in zip(f,lower)]
            require(norm(proj(r))==best-norm(f)+norm(r),'energy identity')
            broken=[x-int(i==0) for i,x in enumerate(r)]
            failures+=norm(proj(broken))!=best-norm(f)+norm(broken)
            tested+=1
    require(max(allowed)<1 and failures>0,'restriction control')
    print('Avoiding two-site tables',len(allowed),'maximal energy',max(allowed),
          'valid decompositions',tested,'non-loop perturbations rejected',failures)


if __name__=='__main__':
    detector()
    cap()
    energy()
