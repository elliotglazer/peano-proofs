"""Splitting on the specified 2^3 normalizer in M22. See ../FixedFamilies.md."""
from pathlib import Path
from runpy import run_path
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O")

# The fixed solver verifies its own input and prints its verification results.
m = run_path(str(Path(__file__).resolve().parents[1] / "T16" / "m22.py"))
A, B, I, P, x0, y0 = (m[k] for k in ("A", "B", "I", "P", "x0", "y0"))
mul, conj, word, orbit = (m[k] for k in ("mul", "conj", "word", "orbit"))
C, project, twist = (m[k] for k in ("C", "project", "twist"))

# e8W uses the native seeds. The normalizer words use the adjusted pair.
basis = ("2121212122212121221222122121222122",
         "121221212121212221212212121222122",
         "1222122121")
V = [word(A, B, map(int, s)) for s in basis]
E = [I]
for x in V:
    E += [mul(x, h) for h in E]
assert len(set(E)) == 8 and all(mul(x, x) == I for x in E)


def move(g, F):
    return tuple(sorted(conj(g, h) for h in F))


F0 = tuple(sorted(E))
orb = orbit(F0, [A, B], move, 330)[0]
assert len(orb) == 330 and 443520 // 330 == 1344
gens = [word(x0, y0, w) for w in
        ([-2, 1, 2, -1, -2, 1, 1], [1, -2, 1, 2, 2, 2, 1, 2])]
assert [[E.index(conj(g, h)) for h in V] for g in gens] == [[1, 4, 2], [5, 3, 7]]
assert len(orbit(I, gens, mul, 1344)[0]) == 1344

# A Sylow subgroup of a conjugate normalizer lies in P. Take one intersection of maximal size.
J = max(([x for x in P if move(x, F) == F] for F in orb), key=len)
assert len(J) == 64

# Necessary associativity and stability equations on P from m22.py.
rows = set(m['assoc'])
for d in m['intersections']:
    rows.update(project(twist(d), len(d) - 1, 2)[0])


def size(eqs):
    return project(eqs, 28, 2)[1]


def splitrows(K):
    """Coboundary on K, with one unknown per nonidentity element."""
    pos = {x: i for i, x in enumerate(y for y in K if y != I)}
    for x, y in product(K, repeat=2):
        r = [0] * (len(K) - 1)
        for z in (x, y, mul(x, y)):
            if z != I:
                r[pos[z]] ^= 1
        yield tuple(r) + C[x, y]


def splitting(K):
    extra, fibre = project(splitrows(K), len(K) - 1, 2)
    return size(rows | extra), fibre


# The full Sylow P is the negative control. Exactly half the vectors survive there.
counts = size(rows), splitting(J), splitting(P)
print("Conjugates, normalizer, Sylow intersection:", len(orb), 443520 // len(orb), len(J))
print("Candidates, (splitting, fibre) on intersection and full Sylow:", *counts)
assert counts == (32, (32, 8), (16, 8))
