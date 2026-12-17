"""HR-K3. Enumerate order, orbit and frequency identities from §84."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def check(cond):
    if not cond:
        raise ValueError('failed identity')


def group(j,kind):
    if kind=='ordered':
        return [tuple(range(j))]
    if kind=='cyclic':
        return [tuple((i+t)%j for i in range(j)) for t in range(j)]
    if kind=='symmetric':
        return list(permutations(range(j)))
    raise ValueError(kind)


def images(t,h):
    return {tuple(t[i] for i in p) for p in h}


def count_orbits(n,j,kind):
    # Independent count by fixed words.
    h = group(j,kind)
    count = 0
    for p in h:
        unvisited = set(range(j))
        cycles = 0
        while unvisited:
            v = next(iter(unvisited))
            while v in unvisited:
                unvisited.remove(v)
                v = p[v]
            cycles += 1
        count += n**cycles
    check(count%len(h)==0)
    return count//len(h)


def tuples():
    tests = changes = 0
    for kind in ('ordered','cyclic','symmetric'):
        for n,j in product(range(1,6),range(1,5)):
            h = group(j,kind)
            orbit = {t:images(t,h) for t in product(range(n),repeat=j)}
            reps = {min(x) for x in orbit.values()}
            check(len(reps)==count_orbits(n,j,kind))
            if kind=='ordered':
                check(len(reps)==n**j)
            if kind=='symmetric':
                check(len(reps)==comb(n+j-1,j))
            for m in range(1,min(3,n)+1):
                for pi in product(range(-1,m),repeat=n):
                    used = [q for q in pi if q>=0]
                    if used!=sorted(used) or set(used)!=set(range(m)):
                        continue
                    exterior = 0
                    internal = set()
                    def project(t):
                        return tuple(pi[x] for x in t)
                    for t in reps:
                        actual = {project(u) for u in orbit[t]}
                        if -1 in project(t):
                            check(all(-1 in a for a in actual))
                            exterior += 1
                        else:
                            expected = images(project(t),h)
                            check(actual==expected)
                            internal.add(min(expected))
                            changes += project(t)!=min(expected)
                        tests += 1
                    check(exterior==len(reps)-count_orbits(len(used),j,kind))
                    check(len(internal)==count_orbits(m,j,kind))
    # A lexicographic representative can cease to be first under collapse.
    check(changes>0)
    print('orbit tests',tests,'order changes in projected representatives',changes)


def frequency():
    checks = wrong = 0
    for kind in ('ordered','cyclic','symmetric'):
        for v in range(2,6):
            for n in range(v,8):
                for m,k,b in product(range(1,4),range(1,3),range(1,3)):
                    lists = [x for x in product(range(k,v+1),repeat=m)
                             if sum(x)<=v and all(i%b==0 for i in x)]
                    if not lists:
                        continue
                    def ext(q,h):
                        return 2**sum(count_orbits(q,j,kind)-count_orbits(h,j,kind)
                                      for j in range(1,4))
                    costs = {h:ext(v,h) for h in range(1,v+1)}
                    z = sum(comb(v,sum(x))*costs[sum(x)] for x in lists)
                    mass = Counter()
                    for pool in combinations(range(n),v):
                        for x in lists:
                            for sites in combinations(pool,sum(x)):
                                mass[x,sites] += costs[sum(x)]
                    check(sum(mass.values())==comb(n,v)*z)
                    for (x,sites),w in mass.items():
                        h = len(sites)
                        prob = F(w,comb(n,v)*z)
                        check(prob==F(comb(v,h)*ext(v,h),comb(n,h)*z))
                        check(ext(n,v)*ext(v,h)==ext(n,h))
                        wrong += prob!=F(1,len(lists)*comb(n,h))
                        checks += 1
    check(wrong)
    print('weighted block tests',checks,'uniform sizes disagree',wrong)


def transforms():
    # At each of four addresses use permutations of that coordinate
    # of {0,1,2}^4. The two letters there are noncommuting transpositions.
    # Exhaust all completions at v=2, d=2 and one active block. The
    # two pairs with distinct entries are identity at either letter.
    pts = list(product(range(3),repeat=4))
    ops = [(1,0,2),(0,2,1)]
    check(ops[0][ops[1][0]]!=ops[1][ops[0][0]])
    def image(x,w,indices):
        return tuple(ops[w[i]][a] if i in indices else a for i,a in enumerate(x))
    events = [{x for x in pts if (sum((i+1)*a for i,a in enumerate(x))%t)!=c}
              for t in range(2,8) for c in range(t)]
    address = set(range(4))
    hits = tests = 0
    for active in ({0,2},{1,3},address):
        inactive = address-active
        words = [(a,a,b,b) for a,b in product(range(2),repeat=2)]
        for event in events:
            def good(y):
                return all(image(y,u,active) in event for u in words)
            target = sum(good(y) for y in pts)
            for exterior in product(range(2),repeat=4):
                actual = 0
                for x in pts:
                    z = image(x,exterior,inactive)
                    ok = True
                    for u in words:
                        w = [u[i] if i in active else exterior[i] for i in range(4)]
                        y = image(x,w,address)
                        check(y==image(z,u,active))
                        ok &= y in event
                    actual += ok
                check(actual==target)
                hits += actual
                tests += 1
    check(hits)
    print('recurrence tests',tests,'joint successes over finite inputs',hits)


if __name__=='__main__':
    tuples()
    frequency()
    transforms()

