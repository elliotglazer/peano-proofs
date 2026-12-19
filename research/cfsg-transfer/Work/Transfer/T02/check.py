"""Replay finite witnesses in the T02 signalizer branch, with no Lean invocation.

Run python -B check.py /path/to/axiom.git (or a checkout containing the pin).
Read the named blobs with local Git only. Input lists are literal integers.
"""
from ast import literal_eval
from functools import reduce
from itertools import product
from math import comb, factorial, prod
from operator import xor
from pathlib import Path
from subprocess import check_output
import os
import re
import sys

PIN = "a41915e0ff87cecea74bdae2913db9b498a39c90"
SFT = "SignalizerFunctorTheorem/"
CB = SFT + "CatalogBridge/"
N = SFT + "NonLocal/"
E = SFT + "NonLocalExc/"


def source(path):
    cmd = ["git", "-C", str(Path(sys.argv[1]).resolve()), "cat-file", "blob",
           f"{PIN}:CFSG/{path}.lean"]
    return check_output(cmd, env=dict(os.environ, GIT_NO_LAZY_FETCH="1")).decode("utf8")


def extract(pattern, data):
    hit = re.search(pattern, data, re.S)
    if not hit:
        raise ValueError(pattern)
    return hit.group(1)


def literal(seq):
    if not re.fullmatch(r"[\s\d,()\[\]\-]+", seq):
        raise ValueError("expected an integer array")
    return literal_eval(seq)


def array(data, name):
    row = extract(r"\bdef " + name + r" +:[^=]+:=\s*(\[.*?\])\s*\n\s*\n", data + "\n\n")
    return literal(row)


def plus(x, y, t=1):
    return tuple(a + t*b for a, b in zip(x, y))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def decode(n, code):
    return tuple((code >> (4*i) & 15) - 8 for i in range(n))


def unit(n, j):
    return tuple(int(i == j) for i in range(n))


def root_set(certificate, n, cartan):
    # Enumerate Weyl orbits of the simple roots independently of the certificate.
    rows = [unit(n, i) for i in range(n)]
    seen = set(rows)
    for a in rows:
        for i, c in enumerate(cartan):
            b = plus(a, unit(n, i), -dot(a, c))
            if b not in seen:
                seen.add(b)
                rows.append(b)
    codes = literal(extract(fr"def [efg]{n}Certificate [^\n]*\n\s*roots := (\[.*?\])", certificate))
    given = [decode(n, c) for c in codes]
    assert len(given) == len(seen) and set(given) == seen
    return given


def exceptional_systems(certificate):
    data = source(E + "HeisRoots")
    for n, a, dim in [(6, 10, 78), (7, 16, 133), (8, 28, 248)]:
        edges = {(0, 2), (1, 3)} | {(i, i+1) for i in range(2, n-1)}
        cartan = [[2 if i == j else -int((min(i,j), max(i,j)) in edges)
                   for j in range(n)] for i in range(n)]
        roots = set(root_set(certificate, n, cartan))
        assert len(roots) + n == dim < 2**a
        alpha = decode(n, int(extract(fr"\| \.E{n} => (\d+)", data)))
        codes = literal(extract(fr"\| \.E{n} => (\[.*?\])", data))
        left = [decode(n, c) for c in codes]
        right = [plus(alpha, b, -1) for b in left]
        assert len(left) == len(set(left)) == a and alpha in roots
        assert set(left + right) <= roots
        assert all(0 < 2*sum(b) < sum(alpha) for b in left)
        for x, y in product(left + right + [alpha], repeat=2):
            z = plus(x, y)
            sq = sum(i*dot(c, z) for i, c in zip(z, cartan))
            assert (sq == 2) == (z == alpha)
        if n == 6:
            tw = source(N + "E6Heis")
            def perm(b):
                return tuple(b[i] for i in [5, 1, 4, 3, 2, 0])
            pairs = [[decode(n, c) for c in literal(extract(r"def e6" + side +
                      r"Codes [^\n]*!(\[.*?\])", tw))] for side in "BR"]
            assert perm(alpha) == alpha
            assert len(set(sum(pairs, []))) == 6 and set(sum(pairs, [])) <= set(left)
            assert list(map(perm, pairs[0])) == pairs[1]
        print(f"E{n} roots {len(roots)}, pairs {a}, dimension {dim}")


def mv(cols, bits):
    return reduce(xor, (c for i, c in enumerate(cols) if bits >> i & 1), 0)


def mul(x, y):
    return [mv(x, c) for c in y]


def binary_roots(certificate, cartan):
    n = len(cartan)
    roots = root_set(certificate, n, cartan)
    index = {a: i+n for i, a in enumerate(roots)}
    eye = [1 << i for i in range(n+len(roots))]

    def root_op(i, sign):
        # Blueprint/Chevalley 96-121 at parameter 1, modulo two.
        a = tuple(sign*x for x in unit(n, i))
        neg = tuple(-x for x in a)
        out = eye.copy()
        for j in range(n):
            if cartan[j][i] % 2:
                out[j] ^= eye[index[a]]
        for b, k in index.items():
            if b == neg:
                out[k] ^= eye[i] ^ eye[index[a]]
            elif b != a:
                down = max(t for t in range(5) if plus(b, a, -t) in index)
                for t in range(1, 5):
                    c = plus(b, a, t)
                    if c in index and comb(down+t, t) % 2:
                        out[k] ^= eye[index[c]]
        return out

    return eye, root_op


def g2_small(certificate):
    # G2(2), acting on the 14-dimensional adjoint space. Use the full
    # subfield group, so any kernel checked here is normal in the full group.
    eye, root = binary_roots(certificate, [[2,-1], [-3,2]])
    I = tuple(eye)
    gen = [tuple(root(i,sign)) for i in range(2) for sign in (1,-1)]
    def apply(cols, bits):
        y = 0
        while bits:
            k = bits & (-bits)
            y ^= cols[k.bit_length()-1]
            bits -= k
        return y

    def mat(x,y):
        return tuple(apply(x,c) for c in y)

    assert all(mat(g,g) == I for g in gen)
    def closure(gs):
        queue, seen = [I], {I}
        for x in queue:
            for g in gs:
                y = mat(x,g)
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
                    assert len(queue) <= 12096
        return queue
    J = closure(gen)
    assert len(J) == 12096
    z = mat(gen[2],gen[3])
    zz = mat(z,z)
    assert z in J and z != I and mat(z,zz) == I
    B = [x for x in J if mat(x,z) in [mat(z,x),mat(zz,x)]]
    assert len(B) == 432
    P = [x for x in B if mat(mat(x,x),x)==I]
    assert len(P)==27
    assert all(mat(x,y) in P for x,y in product(P,repeat=2))
    assert all(mat(z,x)==mat(x,z) for x in P)
    assert any(mat(x,y)!=mat(y,x) for x,y in product(P,repeat=2))
    assert all({mat(g,x) for x in P}=={mat(x,g) for x in P} for g in B)
    maxN = max(sum(mat(g,a) in [mat(a,g),mat(mat(a,a),g)] for g in B)
               for a in P if a not in (I,z,zz))
    assert maxN <= 36
    assert all(sum(mat(g,a)==mat(a,g) for g in P)==9
               for a in P if a not in (I,z,zz))
    # In every action of degree <=14, z fixes all points, hence so do its
    # conjugates. Check containment of the two regular-element commutators.
    queue, conjugates = [z], {z}
    for x in queue:
        for g in gen:
            y = mat(mat(g,x),g)
            if y not in conjugates:
                conjugates.add(y)
                queue.append(y)
    gs,H = [],{I}
    for g in queue:
        if g not in H:
            gs.append(g)
            H = set(closure(gs))
    assert len(H)==6048
    x,y,t,u = gen
    for a,b in [(t,mat(mat(x,y),x)),(x,mat(mat(t,u),t))]:
        assert mat(mat(a,b),mat(a,b)) in H
    print(f"G2(2) order {len(J)}, normal closure {len(H)}, B {len(B)}, P {len(P)}, line normalizer {maxN}")


def tits(certificate):
    # Columns indexed by the four Cartan vectors and then the 48 roots.
    cartan = [[2,-1,0,0], [-1,2,-1,0], [0,-2,2,-1], [0,0,-1,2]]
    roots = root_set(certificate, 4, cartan)
    index = {a: i+4 for i, a in enumerate(roots)}
    eye, root_op = binary_roots(certificate, cartan)

    matrices = source("LieType/Simplicity/TitsBits")
    ops = {}
    for i in range(4):
        x, y = root_op(i, 1), root_op(i, -1)
        for tag, z in [("x", x), ("n", mul(mul(x, y), x))]:
            spec = matrices.split(f"def {tag}Cols ", 1)[1]
            assert z == literal(extract(fr"\| {i} =>\s*(\[.*?\])", spec))
            assert mul(z, z) == eye
            ops[tag, i] = z
    words = source("LieType/Simplicity/TitsElements")
    letters = {}
    for i, name in enumerate(["G0", "G1", "Z1", "Z2"], 1):
        word = extract(r"def tits" + name + r"Word [^\n]*:= (\[.*?\])", words)
        seq = [ops[t, int(j)] for t, j in re.findall(r"([xn]) ([0-3])", word)]
        assert len(seq) == word.count(",") + 1
        letters[i] = reduce(mul, seq, eye)
        letters[-i] = reduce(mul, reversed(seq), eye)
        assert mul(letters[i], letters[-i]) == eye

    def word(w):
        return reduce(mul, (letters[t] for t in w), eye)

    def comm(a, b):
        return word(a + b + [-i for i in reversed(a)] + [-i for i in reversed(b)])

    data = source(CB + "TitsHeis")
    A, X = array(data, "heisA"), array(data, "heisX")
    assert len(A) == 4 and len(X) == 16
    z = comm(X[1], A[0])
    assert z != eye and mul(z,z) == eye
    assert all(mul(word(w), z) == mul(z, word(w)) for w in A + X)
    assert all(comm(a,b) == eye for a,b in product(A, repeat=2))
    for i, x in enumerate(X):
        for j, a in enumerate(A):
            assert comm(x,a) == (z if (i >> j) & 1 else eye)
    block = source(CB + "TitsModuleData")
    stab = [comm(*p) for p in array(block, "modStab")]
    spread = [comm(*p)[48] for p in array(block, "modSpan")]
    assert stab == array(block, "stabCols") and len(stab) == 2
    assert spread == array(block, "spanVec") and len(spread) == 26
    assert all(M[48] == eye[48] for M in stab)
    eq = [sum((((c ^ eye[j]) >> i) & 1) << j for j,c in enumerate(M))
          for M in stab for i in range(52)]
    assert eq == array(block, "eqRows")
    short = [2, 3] + [index[b] for b in roots if
            sum(w*i*dot(c, b) for w,i,c in zip([2,2,1,1], b, cartan)) == 2]
    assert short == array(block, "modShortPos") and 48 in short and 47 not in short
    fix, span = array(block, "fixCert"), array(block, "spanCert")
    assert all(mv(eq, fix[i]) == eye[i] for i in range(52) if i not in [47,48])
    assert all(mv(spread, span[i]) == eye[i] for i in short)
    print("Tits 8 generators, 64 commutators, 50 row witnesses, 26 span witnesses")


def permutation_checks():
    def comp(*parts):
        return reduce(lambda a,b: [a[i] for i in b], parts)

    def power(perm, n):
        return comp(*([perm]*n))

    ree = source("LieType/Ree/SmallReeThreeData")
    u, n, v, ni = [array(ree, s) for s in ("srPermU0","srPermN","srPermU0Inv","srPermNInv")]
    ident = list(range(56))
    assert sorted(u) == sorted(n) == comp(u,v) == comp(n,ni) == ident
    g, w, t = comp(u,n), comp(u,n,v,n), comp(v,n,u,n,v,n,u)
    assert power(g, 7) == ident != g and power(w, 9) == ident != power(w, 3)
    assert comp(t,t) == ident
    involutions = [t]
    for _ in range(6):
        involutions.append(comp(g, involutions[-1], power(g, 6)))
    assert len(set(map(tuple, involutions))) == 7
    assert all(comp(x,y) == comp(y,x) for x,y in product(involutions, repeat=2))
    print("Small Ree degree 56, orders 7 and 9, seven commuting involutions")
    # Sparse entries are input column, output row, coefficient in F_3.
    def vector(coords):
        out = [0]*14
        for i,c in coords:
            out[i] = (out[i] + c) % 3
        return tuple(out)
    orbit = list(map(vector, array(ree, "srOrbit")))
    assert len(orbit) == len(set(orbit)) == 56
    for name,perm in [("U0",u), ("N",n)]:
        entries = array(ree, "srEntries"+name)
        for i,x in enumerate(orbit):
            y = vector([(j,c*x[k]) for k,j,c in entries])
            assert tuple((a+b) % 3 for a,b in zip(x,y)) == orbit[perm[i]]
    span = array(ree, "srSpan")
    assert len(span) == 14
    for k,row in enumerate(span):
        assert vector([(j,t*c) for i,t in row for j,c in enumerate(orbit[i])]) == unit(14,k)

    def orbit_of(seed, action):
        queue, seen = [seed], {seed}
        for x in queue:
            for y in action(x):
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
                    assert len(seen) <= 504
        return seen

    group = orbit_of(tuple(ident), lambda x: [tuple(comp(x,h)) for h in (u,n)])
    assert len(group) == 504
    sizes = []
    while group:
        cls = orbit_of(next(iter(group)), lambda x: [tuple(comp(u,x,v)), tuple(comp(n,x,ni))])
        assert cls <= group
        group -= cls
        sizes.append(len(cls))
    assert sorted(sizes) == [1,56,56,56,56,63,72,72,72]
    orders = {1}
    for size in sorted(sizes)[1:]:
        orders.update([k+size for k in orders])
    assert {k for k in orders if 504 % k == 0} == {1,504}
    print("Small Ree orbit and span, simple subgroup of order 504")
    data = source(N + "SpTwoTwo")
    ident = list(range(6))
    perms = []
    for name in "ABG":
        section = extract("private def perm" + name + r" [^=]*:=(.*?)\n\n", data)
        swaps = re.findall(r"Equiv\.swap (\d) (\d)", section)
        assert len(swaps) % 2 == 0
        y = ident.copy()
        for a, b in swaps:
            i, j = int(a), int(b)
            y[i], y[j] = y[j], y[i]
        perms.append(y)
    a, b, g = perms
    assert comp(a,b) == comp(b,a) and a != ident == power(a, 3) == power(b, 3)
    assert comp(g,a) == comp(b,g) and comp(g,b) == comp(a,a,g)
    print("A6 commuting pair and normalizer")


def symplectic():
    def block(row):
        a,b,c,d = [list(map(int, re.findall(r"\d", m))) for m in
                   re.findall(r"!!\[(.*?)\]",row)]
        return [a[:2]+b[:2], a[2:]+b[2:], c[:2]+d[:2], c[2:]+d[2:]]

    def matrix(*parts):
        return reduce(lambda x,y: [[dot(row,col) % 3 for col in zip(*y)]
                                    for row in x], parts)

    lines = source(N + "SpTwoThree").splitlines()
    C,Ci,G,Gi = [block(lines[i-1]) for i in [82,83,87,88]]
    I = [list(unit(4,i)) for i in range(4)]
    J = [I[2], I[3], [2,0,0,0], [0,2,0,0]]
    for X,Y in [(C,Ci),(G,Gi)]:
        assert matrix(X,Y) == I
        assert matrix(list(zip(*X)),J,X) == J
    assert C != I == matrix(C,C,C,C,C)
    assert matrix(G,C,Gi) == matrix(C,C)

    def gl(d,t):
        return prod(t**d - t**i for i in range(d))

    assert gl(4,2) == 20160 < 25920 and gl(3,5) % 25920 and gl(3,3) % 360
    print("Sp4(3) order-five pair and three GL exclusions")


def exponents():
    for j,t in [(2,3), (3,7), (4,5), (5,31), (8,17), (10,11), (12,13)]:
        assert all(t % a for a in range(2,t))
        assert next(h for h in range(1,j+1) if pow(2,h,t)==1) == j
    for r in range(3,53,2):
        assert factorial(14) % r**6 and factorial(52) % r**24
    assert factorial(14) % 2**12 and factorial(26) % 2**24
    for q, t in [(3,73), (4,241)]:
        assert t > 28 and (q**8 + q**4 + 1) % t == 0
        assert all(t % i for i in range(2,t))
    assert (4**8 - 1) % 257 == 0 and all(257 % i for i in range(2,257))
    for n,p,v in [(14,2,11),(14,3,5),(52,3,23),(26,2,23),(28,2,25),
                  (28,3,13),(28,5,6),(78,2,74),(78,3,36)]:
        assert factorial(n) % p**v == 0 and factorial(n) % p**(v+1)
    print("Seven small primitive divisors and the exceptional factorial bounds")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run python -B check.py /path/to/axiom.git without optimization")
    cert = source("Blueprint/ChevalleyRootsInputs")
    g2_small(cert)
    exceptional_systems(cert)
    tits(cert)
    permutation_checks()
    symplectic()
    exponents()
