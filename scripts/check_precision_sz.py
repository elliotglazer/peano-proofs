"""Exact finite examples for the two-jump paper on polynomial recurrence.
Run with Python 3.11+, standard library only. These calculations illustrate
the estimates in Sections 1, 5 and 7. They cannot establish a jump bound.
"""
from fractions import Fraction as Q
from itertools import product


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def check_square():
    # X is a weighted nine-point probability space over three base atoms.
    # The action transports unequal fibre weights and has nontrivial holonomy.
    Z = I = range(3)
    X = tuple(product(Z, I))
    XX = tuple(product(Z, I, I))
    D = range(6)

    def step(x):
        z, i = x
        c = (i-z) % 3
        if z == 2 and c < 2:
            c = 1-c
        return (z+1) % 3, (c+z+1) % 3

    def shift(x, s):
        for _ in range(s % 6):
            x = step(x)
        return x

    def pair(z, i, j, s):
        zz, ii = shift((z, i), s)
        zz2, jj = shift((z, j), s)
        check(zz == zz2, "zz == zz2")
        return zz, ii, jj

    def w(z, i):
        return Q((1, 1, 3)[(i-z) % 3], 5)

    for x in X:
        check(w(*x) == w(*step(x)), "w(*x) == w(*step(x))")
        check(step(shift(x, 5)) == x, "step(shift(x, 5)) == x")

    def base(z, v):
        return sum(w(z, i)*v[z, i] for i in I)

    def dot(u, v):
        return sum(w(*x)*u[x]*v[x] for x in X)/3

    def convolve(K, v):
        return {(z, i): sum(w(z, j)*K[z, i, j]*v[z, j] for j in I)
                for z, i in X}

    a = [{(z, i): Q((i == t)*(1+(z == t))) for z, i in X} for t in I]
    a.append({(z, i): Q(4-z-i, 5) for z, i in X})
    J = len(a)
    B = 1+sum(max(map(abs, ai.values()))**2 for ai in a)
    K = {(z, i, j): sum(ai[shift((z, i), s)]*ai[shift((z, j), s)]
                         for ai in a for s in D)/len(D)
          for z, i, j in XX}
    for t in XX:
        check(K[t] == K[pair(*t, 1)], "K[t] == K[pair(*t, 1)]")

    # A nonconstant input whose entire orbit is represented with eta = 0.
    f = {(z, i): Q((i+2*z+2*i*z) % 7, 7) for z, i in X}
    for s in D:
        c = {(z, t): f[shift((z, t), s)]/a[t][z, t] for z, t in X}
        check(max(map(abs, c.values())) <= 1, "max(map(abs, c.values())) <= 1")
        for z, i in X:
            check(f[shift((z, i), s)] == sum(a[t][z, i]*c[z, t] for t in I), "f[shift((z, i), s)] == sum(a[t][z, i]*c[z, t] for t in I)")

    def energy(v):
        return sum(sum(w(z, i)*ai[z, i]*v[shift((z, i), s)] for i in I)**2
                   for z in Z for ai in a for s in D)/(3*len(D))

    u = [f]
    q = []
    Nmax = 64
    for h in range(2*Nmax+1):
        v = u[-1]
        Kv = convolve(K, v)
        q.append(dot(v, Kv))
        check(q[-1] == energy(v) >= 0, "q[-1] == energy(v) >= 0")
        check(dot(f, v)**2 <= J*q[-1], "dot(f, v)**2 <= J*q[-1]")
        if h:
            check(q[-1] <= q[-2], "q[-1] <= q[-2]")
        y = {x: v[x]-Kv[x]/B for x in X}
        check(dot(y, y) <= dot(v, v)-q[-1]/B, "dot(y, y) <= dot(v, v)-q[-1]/B")
        u.append(y)
    phi = {x: Q(0) for x in X}
    for N in range(1, Nmax+1):
        phi = {x: phi[x]+u[N-1][x]/B for x in X}
        Kphi = convolve(K, phi)
        check(all(f[x]-Kphi[x] == u[N][x] for x in X), "all(f[x]-Kphi[x] == u[N][x] for x in X)")
        check(max(map(abs, phi.values())) <= (2**N-1)/B, "max(map(abs, phi.values())) <= (2**N-1)/B")
        check(dot(u[N], u[N]) == dot(f, u[2*N]), "dot(u[N], u[N]) == dot(f, u[2*N])")
        check((N+1)*q[2*N] <= sum(q[N:2*N+1]) <= B*dot(u[N], u[N]), "(N+1)*q[2*N] <= sum(q[N:2*N+1]) <= B*dot(u[N], u[N])")
        check(dot(u[N], u[N]) <= J*B/(N+1), "dot(u[N], u[N]) <= J*B/(N+1)")
    print(f'Kernel bound verified at {Nmax} truncations, J={J}, B={B}.')

    # Compare the scalar conditional-norm average in Section 7 to the
    # norm on the relative square. Test translated short boxes as well.
    def length2(tensor):
        return sum(w(z, i)*w(z, j)*tensor[z, i, j]**2
                   for z, i, j in XX)/len(Z)

    def tensor_average(F):
        return {t: sum(tensor[pair(*t, s)] for s in F)/len(F) for t in XX}

    tensor = {(z, i, j): f[z, i]*f[z, j] for z, i, j in XX}
    full = tensor_average(D)
    exact = length2(full)
    moments = [{x: f[x]*f[shift(x, s)] for x in X} for s in D]
    value = sum(base(z, h)**2 for h in moments for z in Z)/(len(D)*len(Z))
    ordinary = sum(dot(f, {x: f[shift(x, s)] for x in X})**2 for s in D)/len(D)
    check(value == exact and ordinary < value, (value, exact, ordinary))
    boxes = 0
    for start, size in product(range(-5, 6), range(1, 14)):
        avg = tensor_average(range(start, start+size))
        err = length2({t: avg[t]-full[t] for t in XX})
        check(length2(avg)-err == value, (start, size))
        boxes += 1
    check(boxes == 143, boxes)
    print(f"Relative norm squared {value}, ordinary-product control {ordinary}, boxes {boxes}.")

    # Test (14) for an invariant kernel and a noninvariant tensor sum L.
    phi = {(z, i): Q(i+2*z+1, 100) for z, i in X}
    g = convolve(K, phi)
    f = {(z, i): g[z, i]+Q(z == 2, 10) for z, i in X}
    check(0 <= min(f.values()) <= max(f.values()) <= 1, "0 <= min(f.values()) <= max(f.values()) <= 1")
    L = {t: K[t]+Q(t == (1, 0, 1), 10) for t in XX}
    M = max(map(abs, phi.values()))
    e1 = {z: 2*base(z, {x: (f[x]-g[x])**2 for x in X}) for z in Z}
    e2 = {z: 2*M**2*sum(w(z, i)*w(z, j)*(K[z, i, j]-L[z, i, j])**2
                         for i in I for j in I) for z in Z}
    bad1, bad2 = [], []
    for s in D:
        phis = {x: phi[shift(x, s)] for x in X}
        check(convolve(K, phis) == {x: g[shift(x, s)] for x in X}, "convolve(K, phis) == {x: g[shift(x, s)] for x in X}")
        Gs = convolve(L, phis)
        for z in Z:
            loss = base(z, {x: (f[shift(x, s)]-Gs[x])**2 for x in X})
            check(loss <= e1[(z+s) % 3]+e2[z], "loss <= e1[(z+s) % 3]+e2[z]")
            if loss > e1[z]+e2[z]:
                bad1.append((z, s, loss))
            if loss > e1[(z+s) % 3]+e2[(z+s) % 3]:
                bad2.append((z, s, loss))
    check(bad1 and bad2, "both incorrect shifts should fail")
    check(bad1[0] == (1, 1, Q(1229147, 125000000)), bad1[0])
    check(bad2[0] == (1, 2, Q(3, 31250000)), bad2[0])
    print('All 18 conditional bounds verified.')
    print('Counterexamples (z,s,loss) to dropping the translation of e1 and '
          'adding a translation of e2:', bad1[0], bad2[0])


def check_periodic_models():
    # Mixture of the all-one law and the uniform translates of a periodic law.
    # The finite word distribution is perturbed before periodic extension.
    S = [(0, 0), (-2, 0), (2, 0), (0, -1), (0, 1)]
    R = 2
    masses = (Q(1, 3), Q(2, 9), Q(2, 9), Q(2, 9))
    noise = Q(1, 100)
    weights = (masses[0]-noise, masses[1]+noise, masses[2], masses[3])
    kappa = sum(abs(a-b) for a, b in zip(masses, weights))
    words = tuple(product((0, 1), repeat=len(S)))

    def label(t, i, j):
        return int(t == 0 or (i+2*j+t) % 3 == 0)

    p = {word: Q(0) for word in words}
    for t, mass in enumerate(masses):
        p[tuple(label(t, i, j) for i, j in S)] += mass
    for L in (6, 17, 34):
        q = {word: Q(0) for word in words}
        for x, y in product(range(L), repeat=2):
            for t, mass in enumerate(weights):
                word = tuple(label(t, (x+i) % L, (y+j) % L) for i, j in S)
                q[word] += mass/L**2
        check(sum(q.values()) == 1, "sum(q.values()) == 1")
        tv = sum(abs(p[w]-q[w]) for w in words)/2
        check(tv <= kappa+Q(4*R, L), "tv <= kappa+Q(4*R, L)")
        print(f'Side {L}: all 32 atoms and their unions controlled, TV={tv}.')


def check_markers():
    # The omission of the test for intervening starts would identify a
    # period-six marker with one of spacing twelve, for every choice of bits.
    markers = pairs = false_positives = 0
    for q in range(6,26):
        for x,y in product((0,1),repeat=2):
            word = [1,1,0,x]+[0]*(q-4)+[1,1,0,y]+[0]*(q-4)
            for r in range(q):
                def start(i):
                    return word[(i+r)%(2*q)] and word[(i+r+1)%(2*q)]
                for p in range(6,26):
                    test = start(0) and start(p) and not any(start(i) for i in range(1,p))
                    if bool(test) != (p == q and r == 0):
                        raise ValueError(('marker',q,x,y,r,p))
                    if q == 6 and r == 0 and p == 12:
                        if test or not (start(0) and start(p)):
                            raise ValueError('marker control')
                        false_positives += 1
                    markers += 1
    for L,B in product(range(1,5),(8,16,32,64,128)):
        H = B*L//4
        bad = 0
        for a,b in product(range(1,H+1),repeat=2):
            pairs += 1
            if min(a,b,abs(a-b)) < L:
                bad += 1
                continue
            for r in range(L):
                if len({((i+r)//L)%B for i in (0,a,b,a+b)}) != 4:
                    raise ValueError(('collision',L,B,a,b,r))
        if bad > 4*L*H:
            raise ValueError(('mass',L,B,bad))
    for t in range(1,25):
        if (t+4)**2 + (t+3) + (t+6) != (t+5)**2:
            raise ValueError(('tail',t))
    if (markers, pairs, false_positives) != (24800, 40920, 4):
        raise ValueError('counts')
    print(markers,pairs,'marker control passed, 24 tail identities')


if __name__ == "__main__":
    check_square()
    check_periodic_models()
    check_markers()
