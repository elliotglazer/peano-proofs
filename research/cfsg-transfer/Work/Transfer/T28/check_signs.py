"""Replay the E6/E7 sign comparisons and minuscule root tables without Lean evaluation."""
import ast
import hashlib
import os
import re
import subprocess
import sys

BLOBS = {
    "Minuscule/CertInputs": "8ed28d14887ac2ea78bf333c3c798448314cff8d",
    "Adjoint/CertE6Inputs": "e0ede28adf306a7544bc5e7dc111076d248497f2",
    "Adjoint/CertE7Data": "208c24c7c01153b76de365846fbab98506880efd",
}


def source(name):
    oid = BLOBS[name]
    data = subprocess.check_output(
        ["git", "-C", sys.argv[1], "cat-file", "blob", oid],
        env=dict(os.environ, GIT_NO_LAZY_FETCH="1"),
    )
    header = ("blob %d\0" % len(data)).encode("ascii")
    if hashlib.sha1(header + data).hexdigest() != oid:
        raise ValueError("mismatched source blob")
    return data.decode("utf-8")


def numbers(text, marker):
    raw = text.split(marker, 1)[1].split("[", 1)[1].split("]", 1)[0]
    if not re.fullmatch(r"(?:0x[0-9a-fA-F]+|[0-9]+|[\s,])+", raw):
        raise ValueError("nonliteral input")
    return [int(x.strip(), 0) for x in raw.split(",") if x.strip()]


def decode(r):
    name = "Adjoint/CertE6Inputs" if r == 6 else "Adjoint/CertE7Data"
    adj = source(name)
    small = source("Minuscule/CertInputs").split(f"def e{r}Data :", 1)[1]

    def chunks(key):
        width = 320 if r == 6 else 352
        tag = key + " := chunksToNat 320 " if r == 6 else "def e7Adj" + key.title() + " : List"
        ds = numbers(adj, tag)
        if max(ds) >= 1 << width:
            raise ValueError("chunk too large")
        return sum(d << (width * j) for j, d in enumerate(ds))

    return (numbers(small, "signs :="), numbers(small, "pairTable :="),
            chunks("signs"), chunks("pairs"), chunks("negs"))


def compare(r, signs, pairs, ads, adp, neg):
    count = {6: 72, 7: 126}[r]
    if len(signs) != count or len(pairs) != count:
        raise ValueError("unexpected root count")
    tested = []
    for a in range(count):
        for j in range(r):
            i = a * r + j
            if (ads >> i) % 2 != (signs[a] >> j) % 2:
                raise ValueError("Weyl sign")
            digit = (adp >> (16 * i)) % 65536
            if a != (neg >> (8 * j)) % 256 and digit:
                if digit % 8 - 4 != 1 - 2 * ((pairs[a] >> (8 * j)) % 2):
                    raise ValueError("pair sign")
                tested.append(i)
    if not all((ads >> (j * r + j)) % 2 for j in range(r)):
        raise ValueError("diagonal sign")
    return count * r, tested


def reject(tag, *args):
    try:
        compare(*args)
    except ValueError as exc:
        if str(exc) == tag:
            return
        raise
    raise ValueError("missed mutation")


for rank in (6, 7):
    s, p, a, b, n = decode(rank)
    total, tested = compare(rank, s, p, a, b, n)
    reject("Weyl sign", rank, s, p, a ^ 1, b, n)
    reject("pair sign", rank, s, p, a, b ^ (1 << (tested[0] * 16)), n)
    reject("diagonal sign", rank, [s[0] ^ 1] + s[1:], p, a ^ 1, b, n)
    print(f"E{rank} Weyl={total} pair={len(tested)} diagonal={rank} rejected=3")

# The tests below implement MinData.check and checkExtra, using a direct
# comparison with every root for the zero cases of checkPairs.
BLOBS["roots"] = "bbcaf5a0fadb5b192486a63a5353f6964825ab64"


def require(ok, test):
    if not ok:
        raise ValueError(test)


def verify(r, root_text, raw):
    d = int(re.search(r"\bd := (\d+)", raw).group(1))
    count = {6: 72, 7: 126}[r]
    require(d == {6: 27, 7: 56}[r] and d <= 127, "dimension")
    I, J = range(r), range(d)
    edges = {(0, 2), (1, 3)} | {(j, j+1) for j in range(2, r-1)}
    C = [[2 if i == j else -int((min(i, j), max(i, j)) in edges)
          for j in I] for i in I]
    def unit(i):
        return tuple(int(t == i) for t in I)

    def step(v, a, w):
        return tuple(v[t]+a*w[t] for t in I)

    def dig(x, i):
        return (x >> (8*i)) & 255

    def unpack(x, n):
        return tuple(dig(x, j) for j in range(n))

    def vec(x, b, offset):
        return tuple(((x >> (b*j)) % (1 << b))-offset for j in I)

    R = [vec(x, 4, 8) for x in numbers(root_text, "roots :=")]
    tab = [unpack(x, r) for x in numbers(root_text, "table :=")]
    pars = numbers(root_text, "parents :=")
    require(len(set(R)) == len(R) == len(tab) == count, "root count")
    for k, v in enumerate(R):
        if k < r:
            require(v == unit(k), "basis")
        else:
            a, i = divmod(pars[k-r], 16)
            require(a < k and i < r and tab[a][i] == k, "parents")
        for j in I:
            z = -sum(C[j][i]*v[i] for i in I)
            require(tab[k][j] < count and R[tab[k][j]] == step(v, z, unit(j)), "root action")
    weights = numbers(raw, "weights :=")
    require(len(weights) == len(set(weights)) == d and max(weights) < 4**r, "weights")
    W = [vec(x, 2, 1) for x in weights]
    require(all(max(v) <= 1 for v in W), "weight digits")
    P = [unpack(x, r) for x in numbers(raw, "weylTable :=")]
    require(len(P) == d, "weight action count")
    for a in J:
        for i in I:
            require(P[a][i] < d and W[P[a][i]] == step(W[a], -W[a][i], C[i]), "weight action")
    ops = numbers(raw, "ops :=")
    require(len(ops) == count and max(ops) < 256**d, "operator count")
    A = [unpack(x, d) for x in ops]
    require(all(t == 0 or 2 <= t < 2*(d+1) for op in A for t in op), "extra")

    def prod(f, g):
        def apply(y):
            x = f[(y >> 1)-1] if y else 0
            return x ^ (y & 1) if x else 0
        return tuple(apply(y) for y in g)

    def minus(f):
        return tuple(x ^ 1 if x else 0 for x in f)

    def inv(p):
        out = [0]*d
        for a, x in enumerate(p):
            out[(x >> 1)-1] = 2*(a+1) + (x & 1)
        require(all(out), "permutation")
        return tuple(out)

    B = [tuple(2*(P[a][i]+1) + int(W[a][i] == 1) for a in J) for i in I]
    signs = numbers(raw, "signs :=")
    pairs = numbers(raw, "pairTable :=")
    num = 0
    for i in I:
        w, winv = B[i], inv(B[i])
        for t, op in [(-1, A[i]), (1, A[tab[i][i]])]:
            require(any(op) and op == tuple(2*(P[a][i]+1) if W[a][i] == t else 0
                                             for a in J), "simple operator")
        for k, root in enumerate(R):
            dest = A[tab[k][i]]
            require(prod(w, prod(A[k], winv)) == (minus(dest) if signs[k] >> i & 1 else dest),
                    "operator reflection")
            c = dig(pairs[k], i)
            v = step(root, 1, unit(i))
            left, right = prod(A[i], A[k]), prod(A[k], A[i])
            if not c:
                require(not any(v) or (v not in R and left == right), "zero pair")
                continue
            num += 1
            target = (c >> 1)-1
            require(0 <= target < count and R[target] == v, "pair root")
            require(all(not x or not y for x, y in zip(left, right)), "domains")
            bracket = tuple(x or y for x, y in zip(left, minus(right)))
            require(bracket == (minus(A[target]) if c & 1 else A[target]), "pair sign")
            require(not any(prod(left, A[i])) and not any(prod(right, A[k])), "nilpotence")
        for j in I:
            x, y = prod(w, B[j]), prod(B[j], w)
            if i != j:
                require(x == y if not C[i][j] else prod(x, w) == prod(y, B[j]), "braid")
    pgen_data = raw.split("pgen :=", 1)[1].split("grading :=", 1)[0].strip()
    require(re.fullmatch(r"[\d,()\[\]\s-]+", pgen_data), "generator input")
    pgen = ast.literal_eval(pgen_data)
    require(len(pgen) == r, "generator count")
    for j, row in enumerate(pgen):
        require(all(0 <= a < d for a, c in row), "generator index")
        require(tuple(sum(c * W[a][i] for a, c in row) for i in I) == unit(j), "generation")
    gr = numbers(raw, "grading :=")
    scale = int(re.search(r"scale := (\d+)", raw).group(1))
    require(len(gr) == r and scale > 0 and
            all(sum(gr[j]*C[i][j] for j in I) == scale for i in I), "grading")
    return d, num


for rank in (6, 7):
    data = source("Minuscule/CertInputs").split(f"def e{rank}Data :", 1)[1]
    roots = source("roots").split(f"def e{rank}Certificate :", 1)[1]
    dim, nonzero = verify(rank, roots, data)
    for change, tag in [("weights", "weights"), ("ops", "extra"),
                        ("grading", "grading")]:
        prefix, tail = data.split(change + " :=", 1)
        value = {"weights": 4**rank, "ops": 1, "grading": 0}[change]
        new = re.sub(r"(\[\s*)(?:0x[0-9a-fA-F]+|\d+)", lambda m: m[1]+str(value), tail, 1)
        try:
            verify(rank, roots, prefix + change + " :=" + new)
        except ValueError as exc:
            if str(exc) != tag:
                raise
        else:
            raise ValueError("missed data mutation")
    print(f"E{rank} dimension={dim} nonzero_pairs={nonzero} check=ok extra=ok rejected=3")
