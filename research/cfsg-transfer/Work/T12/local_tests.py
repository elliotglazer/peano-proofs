"""Finite corroboration for §§1–5 of the square-line supplement."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "HighRank" / "balance"))
import small_images as sm
import twelve as tw


def expect(ok, label):
    if not ok:
        raise AssertionError(label)


def odd_completion_geometry():
    points = {x for x in range(1, 32) if not x.bit_count() % 2}
    red = {x for x in points if x.bit_count() == 2}
    fours = {frozenset((x,y,x^y)) for x,y in combinations(points, 2)}
    planes = {frozenset(x for x in points if not (x & u).bit_count() % 2)
              for u in range(1, 31)}
    expect([len(xs) for xs in (points,red,fours,planes)] == [15,10,35,15], "counts")
    expect(all(len(w)==7 for w in planes), "planes")
    def test(edges):
        shared = Counter(len(w & v & edges) for w, v in combinations(planes, 2))
        trial = Counter(sum(f <= w & edges for f in fours) for w in planes)
        return (shared, trial)
    common, trials = test(red)
    expect(0 not in common and 0 not in trials, "missing point")
    for a in red:
        common_bad, trials_bad = test(red-{a})
        expect(0 in common_bad and 0 in trials_bad, "deleted edge")
        triangle = {b for b in red if not a & b}
        expect(triangle in fours, "complementary triangle")
        hyperplane = triangle | {a} | {a^b for b in triangle}
        expect(hyperplane in planes, "kernel of sign")
        for b in triangle:
            crosses = {c for c in red if a&c and b&c}
            expect(len(crosses) == 4 and not (crosses & hyperplane), "edge sign")
        expect(any(c^e in triangle for c,e in combinations(red-hyperplane,2)),
               "subfield pair")
    print("plane intersections by red count", sorted(common.items()))
    print("planes by number of red fours", sorted(trials.items()))
    print("all ten edge deletions break both conditions")


def closure(identity, multiply, gens, cap):
    seen = {identity}
    queue = [identity]
    for u in queue:
        for g in gens:
            v = multiply(u, g)
            if v not in seen:
                seen.add(v)
                queue.append(v)
                expect(len(queue) <= cap, "group cap")
    return seen


def field_generation(p):
    """F_{p^2} with coordinates a + b*t for t^2 the first nonsquare."""
    q = p*p
    n = q*(q*q-1)//2
    nonsquare = min(set(range(1,p))-{x*x % p for x in range(1,p)})
    def add(x, y):
        return (x%p + y%p)%p + p*((x//p + y//p)%p)
    def mul(x, y):
        a,b = x%p,x//p
        c,d = y%p,y//p
        return (a*c+nonsquare*b*d)%p + p*((a*d+b*c)%p)
    inv = [None] + [next(j for j in range(1,q) if mul(i,j)==1) for i in range(1,q)]
    def power(x, a):
        y = 1
        for _ in range(a):
            y = mul(x,y)
        return y
    fields = [power(x,p) for x in range(q)]
    expect([x for x in range(q) if fields[x]==x] == list(range(p)), "fixed field")
    primitive = next(x for x in range(2,q) if
                     len({power(x,j) for j in range(q-1)}) == q-1)
    minus = p-1
    def norm(row):
        d = inv[next(x for x in row if x)]
        return tuple(mul(x,d) for x in row)
    def prod(x,y):
        a,b,c,d=x
        e,f,g,h=y
        return norm([add(mul(a,e),mul(b,g)),add(mul(a,f),mul(b,h)),
                     add(mul(c,e),mul(d,g)),add(mul(c,f),mul(d,h))])
    def inverse(x):
        a,b,c,d=x
        return norm([d,mul(minus,b),mul(minus,c),a])
    def conj(x,y):
        return prod(prod(y,x),inverse(y))
    identity = (1,0,0,1)
    h = (1,1,1,minus)
    a = (1,0,0,minus)
    b = conj(a,h)
    expect(a != b and prod(a,b) == prod(b,a), "commuting pair")
    tor = norm([power(primitive,2),0,0,1])
    expect(len(closure(identity,prod,[tor],n)) == (q-1)//2, "torus")
    two = closure(identity,prod,[tor,conj(tor,h)],n)
    expect((len(two) == n) == (q>=25), "two tori exceptional case")
    small_prim = power(primitive,p+1)
    small = [(1,1,0,1),(0,1,1,0),norm([small_prim,0,0,1])]
    sub = closure(identity,prod,small,n)
    expect(len(sub) == p*(q-1) < n, "negative repeated subfield")
    shift = (1,p,0,1)
    larger = closure(identity,prod,small + [conj(g,shift) for g in small],n)
    expect(len(larger) == n, "distinct subfields")
    print("q",q,"subfield",len(sub),"two subfields",len(larger),"two tori",len(two))


def removal_of_cyclic_factor():
    for m in (8,16,32,64):
        d=m//2
        # D_m = (rotation exponent, parity) with reflections in parity one.
        elements = [(s,b) for s in range(d) for b in (0,1)]
        for j in (2**e for e in range(1,d.bit_length()-1)):
            for t in range(j):
                rotations = {s for s in range(d) if 2*s % j == 0}
                reflections = {s for s in range(d) if 2*(s-t) % j == 0}
                expect(len(rotations) + len(reflections) == 4*d//j,
                       "dihedral normalizer")
        count=0
        for j in (2**e for e in range(1,d.bit_length())):
            for x in range(0,d,j):
                for y,b in elements:
                    if not (x or y or b):
                        continue
                    z=(x,y,b)
                    h=2
                    while True:
                        a,c,e=z
                        doubled=(2*a % d, (2*c if not e else 0) % d, 0)
                        if doubled == (0,0,0):
                            break
                        z=doubled
                        h*=2
                        expect(h<=d, "exponent")
                    if z==(d//2,0,0):
                        expect(next(k for k in range(1,d+1) if not k*x % d)==h,
                               "involution power")
                        expect((x//j % 2 == 1) == (h == d//j), "Sylow order")
                        count+=1
        print("dihedral order",m,"cyclic powers",count)


def four_images():
    eights = sm.load(ROOT/"B5"/"eights.json", sm.DIGESTS[0])
    words = sm.load(ROOT/"Shared"/"catalogue_data"/"words.json", sm.DIGESTS[2])
    cases = [(1,"M12",95040),(5,"J1",175560),(6,"J2",604800),(9,"HS",44352000)]
    for i,name,n in cases:
        row = words["rows"][i]
        expect(row["name"] == name, "wrong name")
        sm.one,sm.mul,gens = sm.operations(name,eights,None)
        letters=sm.check_tuple(gens,row)
        if i == 1:
            expect(gens == (tw.A,tw.B), "twelve-point permutations")
        seed = next(r[2] for r in sm.CHOICES if r[0] == i)
        g = sm.evaluate(seed,dict(zip("aAbB",letters)))
        x = sm.power(g,sm.order(g)//2)
        expect(sm.order(x)==2, "involution")
        orbit,_,central = sm.centralizer(x,gens)
        expect(len(orbit)*len(central)==n, "image order")
        sm.reject(sm.check_tuple,(sm.one,gens[1]),row)
        sm.reject(sm.check_tuple,gens,dict(row,words=row["words"]+[[0]]))
        print(i,name,"relators",len(row["words"]),"order",len(orbit),"*",len(central),"=",n)
    print("four generator substitutions and four bad relators rejected")


if __name__ == "__main__":
    odd_completion_geometry()
    for p in (3,5,7):
        field_generation(p)
    removal_of_cyclic_factor()
    four_images()
    print("PASS")
