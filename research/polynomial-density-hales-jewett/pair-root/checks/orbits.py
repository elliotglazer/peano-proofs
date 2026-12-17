"""Two sites, pure support, finite edit and vertical equations. No floating point.

Each phase value is represented in the basis (1,i) or (1,zeta_3).
For every pure ray on the two sites over F2 or F3 build the function,
independently compute all its shift/modulation symmetries on raw values,
and test the direct Fourier update for each nonzero coded edit (both signs).
Only these finite cases are tested.
"""
from itertools import product


def require(test, label):
    if not test:
        raise AssertionError(label)


def run(p):
    zero, one = (0, 0), (1, 0)
    eps = 0 if p == 2 else 1

    def plus(a, b):
        return a[0] + b[0], a[1] + b[1]

    def prod(a, b):
        return (a[0] * b[0] - a[1] * b[1],
                a[0] * b[1] + a[1] * b[0] - eps * a[1] * b[1])

    def norm(a):
        return a[0]**2 - eps * a[0] * a[1] + a[1]**2

    roots = [one, (0, 1), (-1, 0), (0, -1)] if p == 2 else [one, (0, 1), (-1, -1)]
    e = lambda i: roots[(i*(2 if p == 2 else 1)) % len(roots)]
    field = range(p)
    sites = list(product(field, repeat=2))
    origin = (0, 0)
    add = lambda a,b: tuple((u+v) % p for u,v in zip(a,b))
    scale = lambda c,v: tuple((c*z) % p for z in v)
    dot = lambda a,b: (a[0]*b[0]+a[1]*b[1]) % p
    phases = {(y,x): e(dot(y,x)) for y in sites for x in sites}

    def relation(f):
        i = next(x for x in sites if f[x] != zero)
        out = set()
        for u in sites:
            shift = {x: f[add(x,u)] for x in sites}
            if shift[i] == zero:
                continue
            for y in sites:
                numerator = shift[i]
                denominator = prod(f[i], phases[y,i])
                if all(prod(shift[x], denominator) ==
                       prod(numerator, prod(f[x], phases[y,x])) for x in sites):
                    out.add((u,y))
        return out

    def verify(f,L):
        size = [norm(z) for z in f.values()]
        occ = len([a for a in size if a])
        v = sum(u == origin for u,y in L)
        require(occ * v == len(sites) and len(L) == len(sites), "codimension")
        require(len(sites)*sum(a*a for a in size) == v * sum(size)**2, "fourth moment")
        require(len(set(a for a in size if a)) == 1, "constant modulus")
        return v

    def action(L, g):
        return {(add(u, scale(-g, (y[1],y[0]))),y) for u,y in L}

    def kernel(g, x, z):
        return e(-pow(g,-1,p)*(x[0]-z[0])*(x[1]-z[1]))

    def update(f,g):
        # Fourier multiplication by e(g*a1*a2), result multiplied by p.
        result = {}
        for x in sites:
            t = zero
            for z,val in f.items():
                t = plus(t, prod(kernel(g,x,z),val))
            result[x] = t
        return result

    direct = 0
    for a in sites:
        f = {x:phases[a,x] for x in sites}
        for g in field[1:]:
            mult = e(g*a[0]*a[1])
            updated = update(f,g)
            for x in sites:
                v = prod(mult, f[x])
                require(updated[x] == (p*v[0],p*v[1]), "test a Fourier basis vector")
                direct += 1
    rays = set()
    changes = wrong_sign = rebased = flipped = sparse = 0
    directions = [(),((0,1),)] + [((1,v),) for v in field] + [((1,0),(0,1))]
    for basis in directions:
        d = len(basis)
        pairs = list((i,j) for i in range(d) for j in range(i,d))
        supps = set()
        for b in sites:
            coords = {}
            for x in product(field, repeat=d):
                pt = b
                for a,u in zip(x,basis):
                    pt = add(pt,scale(a,u))
                coords[x] = pt
            supp = frozenset(coords.values())
            if supp in supps:
                continue
            supps.add(supp)
            for coeffs in product(field, repeat=len(pairs)):
                for linear in product(field, repeat=d):
                    f = dict.fromkeys(sites,zero)
                    for t,u in coords.items():
                        q = sum((2 if i != j else 1)*a*t[i]*t[j]
                                for a,(i,j) in zip(coeffs,pairs))
                        lin = sum(x*y for x,y in zip(t,linear))
                        if p == 2:
                            z = roots[(q+2*lin)%4]
                        else:
                            z = e(q*pow(2,-1,p)+lin)
                        f[u] = z
                    key = tuple(f[x] for x in sites)
                    require(key not in rays, "duplicate ray")
                    rays.add(key)
                    L = relation(f)
                    old = verify(f,L)
                    require(old == p**(2-d), "support used wrong carrier")
                    for g in field[1:]:
                        new = update(f,g)
                        R = relation(new)
                        require(R == action(L,g), "shear sign or indices")
                        now = verify(new,R)
                        changes += 1
                        wrong_sign += R != action(L,-g)
                        rebased += L != R
                        flipped += (new[origin] == zero) != (f[origin] == zero)
                        sparse += now != old
    # For each support, the number of refinements is p^(d(d+1)/2+d).
    expected = p*p + (p+1)*p*p**2 + p**5
    require(len(rays) == expected and changes == (p-1)*expected, "exhaustion")
    require(rebased and flipped and sparse, "vacuous control")
    require(bool(wrong_sign) == (p==3), "negation diagnostic")
    print(f"F{p} rays={len(rays)} mode_values={direct} edits={changes} changed_relation={rebased}"
          f" origin_support_changed={flipped} vertical_changed={sparse} wrong_sign_rejected={wrong_sign}")


if __name__ == "__main__":
    for prime in (2,3):
        run(prime)
