"""Small finite diagnostics for the fifth-dimensional review.

The manuscript proof uses no computer hypothesis. All test inputs are here.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product, permutations
import platform


def require(condition, data):
    if not condition:
        raise ArithmeticError(data)


def face_chains(d):
    """A vertex of Sd^2 of a simplex, as a strictly increasing face chain."""
    def build(chain):
        if chain:
            yield chain
        last = chain[-1] if chain else 0
        remaining = ((1 << (d + 1)) - 1) ^ last
        more = remaining
        while more:
            yield from build(chain + (last | more,))
            more = (more - 1) & remaining
    return build(())


def horn(c, d, k, keep=True):
    full = (1 << (d + 1)) - 1
    opposite = full ^ (1 << k)
    def ok(f):
        return f and (f & opposite) != opposite
    value = 0
    for f in c:
        value |= f if ok(f) else ((1 << k) if keep else 0)
    require(ok(value), ("missed horn", c, d, k, value))
    if ok(c[-1]):
        require(value == c[-1], ("not last face", c, k))
        require(value.bit_length() - 1 ==
                max(f.bit_length() - 1 for f in c), ("wrong last vertex", c))
    return value


def check_horns():
    vertices = pairs = nontrivial = 0
    for d in range(1, 6):
        chains = list(face_chains(d))
        for k in range(d + 1):
            values = {}
            for c in chains:
                maxima = sum(1 << j for j in {f.bit_length()-1 for f in c})
                require(maxima | c[-1] == c[-1], ("order comparison", c))
                nontrivial += maxima != c[-1]
                values[c] = horn(c, d, k)
                vertices += 1
            for c in chains:
                if len(c) <= 1:
                    continue
                for j in range(len(c)):
                    a = c[:j] + c[j+1:]
                    require(values[a] | values[c] == values[c], ("non-monotone", a, c))
                    pairs += 1
    print("horn vertices", vertices, "chain covers", pairs, "unequal order comparisons", nontrivial)
    try:
        horn((7,), 2, 1, False)
    except ArithmeticError:
        print("rejected missing horn apex")
    else:
        raise ArithmeticError("defective horn passed")


@lru_cache(maxsize=None)
def basis(b, t):
    return {x: i for i, x in enumerate(combinations(range(1, b+1), t))}


@lru_cache(maxsize=None)
def cocycle(b, t, simplex):
    """Values on all integral generators, given by coboundaries off vertex 0."""
    indices = basis(b,t)
    answer = [0] * len(indices)
    if len(set(simplex)) == t+1:
        for i in range(t+1):
            face = simplex[:i] + simplex[i+1:]
            if 0 not in face:
                answer[indices[face]] += (-1)**i
    return tuple(answer)


@lru_cache(maxsize=None)
def twist(b, t, carrier, subset):
    tail = tuple(carrier[j] for j in subset)
    before = cocycle(b,t,(carrier[0],)+tail)
    after = cocycle(b,t,(carrier[1],)+tail)
    return tuple(x-y for x,y in zip(before, after))


def one_shuffled_column(b, q, t, positions, counter, enforce=True):
    """Test AW front and twisted back even before the simplicial group inclusion."""
    m = b + q
    carrier = [0]
    for j in range(m):
        carrier.append(carrier[-1] + (j in positions))
    carrier = tuple(carrier)
    require(carrier[-1] == b, carrier)
    for U in combinations(range(1, m+1), t):
        value = twist(b,t,carrier,U)
        if carrier[1] == 0:
            require(not any(value), ("twist on s0", carrier, U))
            counter["s0"] += 1
        # d0 d0 = d0 d1 with the face-zero translations.
        if U[0] > 1:
            sub = tuple(j-1 for j in U)
            left = twist(b,t,carrier[1:],sub)
            right = twist(b,t,carrier[:1]+carrier[2:],sub)
            require(tuple(x+y for x,y in zip(value,left)) == right,
                    ("twisted faces",carrier,U))
            counter["d0d0"] += 1
    for a in range(max(0,b-2), min(b,m-1)+1):
        front = carrier[1:a+2]
        if any(x == y for x,y in zip(front,front[1:])):
            continue
        counter["front"] += 1
        for U in combinations(range(a+1, m+1), t):
            values = twist(b,t,carrier,U)
            if a >= b-1:
                counter["high"] += len(values)
                if enforce:
                    require(not any(values), ("unexpected surviving twist",carrier,a,t,U))
            elif any(values):
                counter["sharp"] += 1


def check_twists():
    counter = Counter()
    for b in range(1, 7):
        for q in range(6):
            for t in range(2, min(b+1,5)+1):
                for positions in combinations(range(b+q),b):
                    one_shuffled_column(b,q,t,positions,counter)
    require(counter["sharp"] > 0, "expected sharp examples")
    print("twisted checks", sorted(counter.items()))
    try:
        one_shuffled_column(1,0,1,(0,),Counter())
    except ArithmeticError as exc:
        require(exc.args[0][0] == "unexpected surviving twist", exc)
        print("rejected t=1 at b=1, q=0")
    else:
        raise ArithmeticError("false drop for t=1")


def determinant(rows):
    result = 0
    for p in permutations(range(len(rows))):
        prod = 1
        for i,j in enumerate(p):
            prod *= rows[i][j]
            if not prod:
                break
        if prod:
            inversions = sum(i > j for m, i in enumerate(p) for j in p[m+1:])
            result += prod * (-1)**inversions
    return result


def check_signs():
    def e(i,s=1):
        return tuple(s*int(i==j) for j in range(6))
    signed = {}
    for sx, sy, x in product((-1,1), repeat=3):
        p = [(1,-2*x,0,0,0,0), e(2,sx), e(3)]
        q = [e(0), e(4,sy), e(5)]
        sign = determinant(p+q)
        require(sign == 2*x*sx*sy and determinant(q+p) == -sign, (p,q))
        signed[(x,sx*sy)] = sign
    count = 0
    for a,b in product((-1,1),repeat=2):
        for u,v in product((-1,1),repeat=2):
            opposite = signed[(-1,a*b)] == -signed[(1,u*v)]
            require(opposite == (a*b == u*v), (a,b,u,v))
            count += 1
    print("corner orientation pairs", count, "incorrect signs excluded", count//2)


if __name__ == "__main__":
    print("Python", platform.python_version())
    check_horns()
    check_twists()
    check_signs()

