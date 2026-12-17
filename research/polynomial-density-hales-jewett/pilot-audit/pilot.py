"""Finite diagnostic for the two-outcome correlation and sampler objections."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

ROOTS = ((1,0), (0,1), (-1,0), (0,-1))


def check(value):
    if not value:
        raise ValueError("unexpected comparison")


def experiment(n, ordered):
    # Vertex slots are deliberately observed last.
    cells = [(i,j) for i in range(n) for j in range(n) if ordered or i<=j]
    bit = {c:1<<k for k,c in enumerate(cells)}
    d = len(cells)
    pairs = [(i,j) for i in range(n) for j in range(i+1,n)]
    ends = pairs + [(i,i) for i in range(n)]
    masks = [[bit[i,j], bit[j,i]] if ordered and i!=j else [bit[i,j]] for i,j in ends]
    strides = [2**len(row) for row in masks]
    b = len(ends)
    values = [((7*x*x + 11*x + x//5 + 3) % 13)-6 for x in range(1<<d)]
    # g(x) = values[x]/6. Denominators cancel on multiplying through.
    mass = sum(u*u for u in values)
    den = (4**b) * mass
    weighted = defaultdict(int)
    for x,value in enumerate(values):
        good = tuple(int(len(p)==1 or bool(p[0]&x)==bool(p[1]&x)) for p in masks)
        weighted[good] += 4**b * value**2

    # At an eligible slot, the unscaled amplitude is (1, conjugate(xi)).
    # For two ordered bits refine the complement into the basis 01 and 10.
    outcomes = defaultdict(int)
    for obs in product(*(range(6 if len(p)==2 else 4) for p in masks)):
        eligible = [(sum(p),v) for p,v in zip(masks,obs) if v<4]
        base = sum(p[v-4] for p,v in zip(masks,obs) if v>=4)
        r = s = 0
        for choices in product((0,1), repeat=len(eligible)):
            x, phase = base, 0
            for use,(mask,v) in zip(choices,eligible):
                if use:
                    x += mask
                    phase -= v
            a,c = ROOTS[phase%4]
            r += values[x]*a
            s += values[x]*c
        outcomes[tuple(min(v,4) for v in obs)] += (r*r+s*s)*4**(b-len(eligible))
    check(sum(outcomes.values())==den)

    history = defaultdict(lambda:[0,0,0])
    eligible_mass = defaultdict(int)
    for obs,p in outcomes.items():
        good = tuple(int(v<4) for v in obs)
        eligible_mass[good] += p
        for j,v in enumerate(obs):
            r,s = ROOTS[v] if v<4 else (0,0)
            record = history[(good,obs[:j])]
            record[0] += p
            record[1] += r*p
            record[2] += s*p
    check(eligible_mass==weighted)
    for p,r,s in history.values():
        check(4*(r*r+s*s) <= p*p)

    checked = 0
    for subset in range(1,1<<n):
        inside = lambda v: bool(subset & (1<<v))
        active = [j for j,(a,c) in enumerate(ends) if inside(a) and inside(c)]
        mask = sum(bit[i,j] for i,j in cells if inside(i) and inside(j))
        actual = 0
        for x in range(1<<d):
            # Fix the two endpoints over a common exterior.
            actual += values[x & ~mask]*values[x | mask]
        r = s = 0
        for obs,p in outcomes.items():
            scale,phase = 1,0
            for j in active:
                scale *= strides[j] if obs[j]<4 else 0
                phase += obs[j]
            a,c = ROOTS[phase%4]
            r += p*scale*a
            s += p*scale*c
        check(r==actual*4**b and s==0)
        checked += 1
    print(n, "ordered" if ordered else "symmetric", len(outcomes), len(history), checked)


def controls():
    # N=2, constant g. Evaluate the wrong ordered factor h=2.
    pair_mean = 4*F(1,2)*F(1,2)
    check(pair_mean==1 and pair_mean/2!=1)
    print("ordered h=2 gives",pair_mean/2,"instead of 1")
    check(sum(x*x for x in [-1,1])==2 and sum([-1,1])**2==0)
    print("exterior sign gives 1 on a common exterior and 0 on fresh endpoints")
    # Exact moments of t(x) = 3x-5x^2/2-3/4 for the progression stress test.
    p = [F(1)]
    moments = []
    for _ in range(4):
        q = [F(0)]*(len(p)+2)
        for i,a in enumerate(p):
            for j,b in enumerate([-F(3,4),3,-F(5,2)]):
                q[i+j] += a*b
        moments.append(sum(a/(j+1) for j,a in enumerate(q)))
        p = q
    check(moments[1]==F(1,16) and moments[3]==F(1403,80640))
    lower = 1-5*moments[1]+F(81,30)*moments[3]
    result = -lower*F(70,99)+F(6,1024)
    check(result < -F(51,100))
    print("single progression rational upper bound", result, "< -51/100")


if __name__=="__main__":
    print("n model outcome-lists conditioning-tests squares")
    for n in range(1,4):
        for ordered in (True,False):
            experiment(n,ordered)
    controls()
