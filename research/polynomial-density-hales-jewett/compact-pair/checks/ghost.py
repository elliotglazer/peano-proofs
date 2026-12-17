"""CP-C2. Exact cyclotomic checks for a nonsplit support at p=2 and p=3."""
from itertools import product

if not __debug__:
    raise SystemExit("requires assertions")


def tensor(p, pars, errors):
    # H=Z/p²Z. S={(x,p y)}, represented by (x,y) in Z/p² × Z/p.
    m = p*p
    N = 8 if p == 2 else 9
    k = N//m
    a, b, c, d, e = pars
    pairs = list(product(range(p), repeat=2))
    support = list(product(range(m), range(p)))
    hs = list(product(range(m), repeat=2))

    def mul(d, s):
        return d*s[0] % m, d*s[1] % p

    def add(s, t):
        return (s[0]+t[0]) % m, (s[1]+t[1]) % p

    def character_norm(phases):
        # Squared absolute value as an integer, using Φ_{p^r}.
        counts = [0]*N
        for i, j in product(phases, repeat=2):
            counts[(i-j) % N] += 1
        step = N//p
        reduced = [counts[i] - counts[i % step + N-step] for i in range(N-step)]
        assert not any(reduced[1:])
        return reduced[0]

    def q(s):
        x, y = s
        return (a*x*x + (N//(4 if p == 2 else p))*b*y*y +
                (N//p)*c*x*y + k*d*x + (N//p)*e*y) % N

    def polar(s, t):
        return (q(add(s, t))-q(s)-q(t)) % N

    def label(s):
        return (1+s[0]) % m, (1+p*s[1]) % m

    def dot(s, t):
        return s[0]*t[0]+s[1]*t[1]

    def affine(hits):
        origin = hits[0]
        for x, y in product(hits, repeat=2):
            z = tuple((i+j-r) % p for i, j, r in zip(x, y, origin))
            if z not in hits:
                return False
        return True

    R = len(support)
    K = [s for s in support if s[0] % p == 0]
    pS = {mul(p, s) for s in support}
    K0 = [s for s in K if not any(polar(s, t) for t in K)]
    assert pS.issubset(K0)
    delta = R * len(K0)//len(pS)
    assert delta >= R
    errors[0] += int(delta != R)
    f, hits = {}, []
    for r, z in product(pairs, repeat=2):
        candidates = [s for s in support if tuple(x % p for x in label(s)) == r]
        phases = [(q(s)+(N//p)*dot(z, tuple(x//p for x in label(s)))) % N
                  for s in candidates]
        value = character_norm(phases)
        assert value in (0, delta)
        if value:
            hits.append(r+z)
        f[r, z] = value
    assert affine(hits)
    # Direct partial Fourier transform of the fiber. Extract the single phase
    # on each nonzero coefficient and verify support and constant differences.
    coeff = {}
    for r, z_dual in product(pairs, repeat=2):
        phases = [(-dot(z, z_dual)) % p for z in pairs if f[r, z]]
        size = character_norm([(N//p)*v for v in phases])
        if size:
            assert size == len(phases)**2 and len(set(phases)) == 1
            coeff[r+z_dual] = (len(phases), phases[0])
    assert affine(list(coeff)) and len(set(n for n, _ in coeff.values())) == 1
    base = next(iter(coeff))
    points = list(coeff)
    for x, y in product(points, repeat=2):
        def shifted(z, d):
            return tuple((u+v-w) % p for u, v, w in zip(z, d, base))

        values = {(coeff[shifted(shifted(z, x), y)][1] - coeff[shifted(z, y)][1]
                   - coeff[shifted(z, x)][1] + coeff[z][1]) % p for z in points}
        assert len(values) == 1
    for C in (0, 1):
        def bC(s, t):
            return (polar(s, t) + C*k*p*(s[0]*t[1]+s[1]*t[0])) % N

        radical = [s for s in support if not any(bC(s, z) for z in support)]
        I = len(radical)
        J = len([s for s in radical if s in K])
        scaled = {mul(p, s) for s in support if
                  all(p*bC(s, z) % N == 0 for z in support)}
        assert scaled == pS.intersection(radical)
        wrong = {s for s in pS if all(bC(s, z) == 0 for z in pS)}
        errors[1] += int(wrong != scaled)
        sq = {}
        for h in hs:
            phases = [q(s)+k*(dot(label(s), h)+C*label(s)[0]*label(s)[1])
                      for s in support]
            sq[h] = character_norm(phases)
        assert set(sq.values()).issubset({0, R*I})
        assert sum(sq.values()) == R*m*m
        for y in pairs:
            def shifted(r, sign=1):
                return (y[0]+sign*C*r[1]) % p, (y[1]+sign*C*r[0]) % p

            T = sum(f[r, shifted(r)] for r in pairs)
            brute = sum(sq[h] for h in hs if tuple(x % p for x in h) == y)
            assert brute == T*len(pairs)
            assert T in (0, R*J)
            errors[2] += int(T != sum(f[r, shifted(r, -1)] for r in pairs))
            ghost = [delta*character_norm([(N//p)*dot(r, u) for r in pairs
                                           if f[r, shifted(r)]]) for u in pairs]
            assert sum(ghost) == T*len(pairs)
            assert all(g*R <= T*T for g in ghost)
            errors[3] += int(sum(ghost)*delta != T*len(pairs))
    return len(hs)*2


if __name__ == "__main__":
    for p in (2, 3):
        pars = list(product(range(p*p), range(p), range(p), range(p*p), range(p)))
        # All 128 binary parameter settings, deterministic 12 odd settings.
        if p == 3:
            pars = [pars[i] for i in (0, 3, 21, 43, 171, 252, 300, 519, 1013, 1257, 1618, 2001)]
        errors = [0, 0, 0, 0]
        count = sum(tensor(p, parameters, errors) for parameters in pars)
        print("CP-C2", p, "tables, original Fourier values", len(pars), count)
        print("negative controls rejected: delta=R, unscaled radical, reversed edge, missing normalization", *errors)
        assert all(errors[i] for i in [0, 1, 3]) and (errors[2] > 0) == (p == 3)

