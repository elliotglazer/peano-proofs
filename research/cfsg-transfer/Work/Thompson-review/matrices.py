"""Independent checks for T1, T6, T7 and T9. No imports from T11."""

import json
from hashlib import sha256
from itertools import combinations
from math import lcm, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
I = tuple(1 << j for j in range(248))
LETTERS = "abcdestu"


def require(test, reason):
    if not test:
        raise ValueError(reason)


def read(path, digest):
    data = (ROOT / path).read_bytes()
    require(sha256(data).hexdigest() == digest, path)
    return data.decode("utf8")


def act(v, g):
    # Only literal matrix rows are used. Strip the highest selected row.
    total = 0
    while v:
        i = v.bit_length() - 1
        total ^= g[i]
        v ^= I[i]
    return total


def product(*args):
    a = args[0]
    for b in args[1:]:
        a = tuple(act(v, b) for v in a)
    return a


def power(a, n):
    p = I
    while n:
        if n & 1:
            p = product(p, a)
        n //= 2
        if n:
            a = product(a, a)
    return p


def exact(a, n):
    require(power(a, n) == I and all(power(a, j) != I for j in range(1, n)
                                    if n % j == 0), "order")
    return n


def walk(start, operations, cap):
    # Breadth-first point numbering and literal words for reaching each point.
    points, ix, words = [start], {start: 0}, [""]
    for j, x in enumerate(points):
        for a, f in operations.items():
            y = f(x)
            if y not in ix:
                require(len(points) < cap, "orbit cap")
                ix[y] = len(points)
                points.append(y)
                words.append(words[j] + str(a))
    return points, ix, words


def orbit(start, gen, size):
    points, ix, words = walk(start, {l: (lambda x, a=a: act(x, a))
                                     for l, a in gen.items()}, size)
    require(len(points) == size, "short orbit")
    return points, ix, words


def rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            p = v & -v
            if p not in pivots:
                pivots[p] = v
                break
            v ^= pivots[p]
    return len(pivots)


tex = read("Work/T11/Thompson.tex",
           "7a22368053739c8aa839e5807ab2eaecdbd8fab8b784fcb5fa38db011b4930a4")
row = json.loads(read("Shared/catalogue_data/words.json",
                      "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198"))["rows"][23]
record = json.loads(read("B7/data/sporadic.json",
                         "72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75"))["Th"]
words = tex.split(r"\begin{verbatim}", 1)[1].split(r"\end{verbatim}", 1)[0].split()
codes = [[2 * LETTERS.index(c.lower()) + int(c.isupper()) for c in w] for w in words]
require(len(words) == 39 and sum(map(len, words)) == 300 and
        row["generators"] == record["generators"] == 8 and row["name"] == "Th" and
        row["words"] == codes == record["words"], "signed list")
rows = read("B7/data/ThImages.txt",
            "cbcb459ea21d52abf86b66273669944dfc70d24445816f9d219de9f137e977cd").splitlines()
require(len(rows) == 1984 and all(len(r) == 62 for r in rows), "dimensions")
gen = {}
for i, (name, d) in enumerate(zip(LETTERS, [2, 2, 2, 2, 2, 7, 3, 4], strict=True)):
    m = tuple(int(r[::-1], 16) for r in rows[i*248:(i+1)*248])
    exact(m, d)
    gen[name], gen[name.upper()] = m, power(m, d - 1)


def word(w, lib=gen):
    return product(I, *(lib[c] for c in w))


def inverse(w):
    return w.swapcase()[::-1]


def sub(w):
    return {l: gen[l] for l in w}


require(all(word(w) == I for w in words), "relators")
require(word("acSuSuSu") != I and word("UuCA") != I, "mutated relators")
print("printed words", len(words), "letters", sum(map(len, words)), "orders 2 2 2 2 2 7 3 4")

# Work with original letters and their inverses for g,h and every conjugating word.
g, h = ["".join((LETTERS[x-1] if x > 0 else LETTERS[-x-1].upper()) for x in w)
        for w in record["std"]]
gh = dict(a=word(g), b=word(h))
c, d = [word(w, gh) for w in record["w"]]
aux = {j: word(w, dict(c=c, d=d)) for j, w in enumerate(record["p"])}
require(len(aux) == 10, "ten words")
x, y = g+h, g+h+h
short = dict(x=word(x), y=word(y), X=word(inverse(x)), Y=word(inverse(y)))
digit = dict(zip("01234567", (gen[l] for l in LETTERS), strict=True))
orders = [exact(gen["s"], 7), exact(word("xy", short), 10),
          exact(word("xxxxyxxxy", short), 13), exact(short["x"], 19),
          exact(word("532171364764043", digit), 31)]
dihedral = {"a": gen["a"]}
for digits, n in [("460152557137300413", 3), ("101274460615527236", 3),
                  ("030610515231612164", 2)]:
    w = "".join(LETTERS[int(j)] for j in digits)
    m = word("a"+inverse(w)+"a"+w)
    exact(m, 2*n)
    dihedral[digits] = power(m, n)
first = lcm(*orders, len(orbit(1, dihedral, 1024)[0]), len(orbit(1, aux, 59049)[0]))
require(first == 16204632837120, "first divisor")
print("element orders", *orders, "orbits 1024 59049 first divisor", first)


def conjugate(a, w):
    return product(word(inverse(w), short), a, word(w, short))


w = power(product(power(short["x"], 5), gh["b"]), 5)
p5 = dict(P=conjugate(gh["a"], "xxxxx"+"yy"), Q=conjugate(w, "y"*17+"x"*8))
p7 = dict(P=conjugate(gh["b"], "x"*5+"y"*8+"xx"), Q=conjugate(w, "x"*10+"y"*9))
seed = 155043379007193295947171499295518164035407916175521110265877299073039182316
U, V = sub("dest"), sub("acdestu")
require(str(seed) in tex and all(act(seed, a) == seed for a in U.values())
        and any(act(seed ^ 1, a) != seed ^ 1 for a in U.values()), "fixed row")
f, r, j, k = [len(orbit(start, gg, n)[0]) for start, gg, n in
              [(1, p5, 1000), (1, p7, 7056), (1, U, 1512), (seed, V, 61440)]]
L = lcm(first, f, r, j*k)
require(L == 90745943887872000 == (17068-4972)*3*17472*(283695*504+144720)
        == 2**15*3**10*5**3*7**2*13*19*31, "order match")
print("orbits", f, r, j, k, "divisor", L)

# Independent primitivity check via actual words and the two candidate blocks.
v = 169720319809010288949091017432519311611331200254331707931486496194912723188
H, H0 = sub("abcdest"), sub("abcdet")
require(str(v) in tex and all(act(v, a) == v for a in H0.values()), "fixed vector")
columns = [sum(((a[i] >> j) & 1) << i for i in range(248)) ^ I[j]
           for a in H0.values() for j in range(248)]
require(rank(columns) == 247, "fixed rank")
points, ix, labels = orbit(v, H, 17472)
# A smaller generating list for a full-rank span, obtained just by multiplying
# the actual H-orbit by successive y's in the eight-generator group.
span = points[:]
for exponent in range(1, 30):
    if rank(span) == 248:
        break
    span.extend(act(a, short["y"]) for a in span[-len(points):])
require(rank(span) == 248, "cyclic span")
print("constraint rank 247 span rank 248 from H orbit and y powers 0 through",
      len(span)//len(points)-1)
perms = {a: [ix[act(x, b)] for x in points] for a, b in H.items()}
require(all(len(set(p)) == len(points) for p in perms.values()), "permutations")
triple = walk((1, 857, 17471),
              {a: (lambda t, p=perms[a]: tuple(p[i] for i in t)) for a in H0}, 36288)
require(len(triple[0]) == 36288, "regular triple")
suborbits = {}
paths = {}
unused = set(range(len(points)))
while unused:
    r = min(unused)
    reached, _, routes = walk(r, {a: perms[a].__getitem__ for a in H0}, len(points))
    block = set(reached)
    paths.update(zip(reached, routes, strict=True))
    require(block <= unused, "partition")
    unused -= block
    suborbits[r] = block
print("triple 36288 suborbits", [(r, len(o)) for r, o in suborbits.items()])
keys = sorted(suborbits)[1:]
possible = [s for i in range(1, len(keys)) for s in combinations(keys, i)
            if len(points) % (1+sum(len(suborbits[j]) for j in s)) == 0]
require(set(possible) == {(1, 259), (13, 173, 259)}, "candidate blocks")
z = word(labels[259])
excluded = set.union(*(suborbits[i] for i in (8, 20, 75, 123, 453, 857)))
t = next(i for i in sorted(suborbits[259]) if ix[act(points[i], z)] in excluded)
u = ix[act(points[t], z)]
r = next(i for i, o in suborbits.items() if u in o)
require(act(v, z) == points[259], "transporter")
print("transporter", labels[259], "0 -> 259 and", t, "->", u, "in suborbit", r)
print("stabilizer paths", "259 ->", t, paths[t], "and", r, "->", u, paths[u])
require(act(points[259], word(paths[t])) == points[t] and
        act(points[r], word(paths[u])) == points[u], "stabilizer paths")

# Check the normal-subgroup arithmetic and use the actual extraspecial words.
index = 143127000
factors = [(2, 3), (3, 5), (5, 3), (19, 1), (31, 1)]
require(prod(p**b for p, b in factors) == index and L//index == 36288*17472
        and (L//index) % 49 == 0 and index % 7 != 0, "Sylow arithmetic")
residues = [prod(p**i-1 for i in range(1, b+1)) % 49 for p, b in factors]
require(all(residues) and word("st") != word("ts"), "automorphisms")
print("GL residues mod 49", *residues)
pq = word("PQ", p5)
exact(pq, 10)
exact(p5["P"], 2)
a = power(pq, 2)
b = product(p5["P"], a, p5["P"])
comm = product(power(a, 4), power(b, 4), a, b)
for m in (a, b, comm):
    exact(m, 5)
    require(product(m, comm) == product(comm, m), "five-center")
winv = power(product(word(inverse(h)), power(short["X"], 5)), 5)
qinv = conjugate(winv, "x"*10+"y"*9)
require(product(qinv, p7["Q"]) == I == product(p7["Q"], qinv), "inverse Q")
st = word("PQ"+"PQQ"*2+"PQQQ", p7)
exact(st, 21)
c = power(st, 3)
d = product(qinv, c, p7["Q"])
exact(c, 7)
exact(d, 7)
require(product(c, d) == product(d, c) and all(d != power(c, i) for i in range(7)),
        "seven-independence")
print("Sylow checks passed at five and seven")
