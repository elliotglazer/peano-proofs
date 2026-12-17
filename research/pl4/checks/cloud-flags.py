#!/usr/bin/env python3
"""Small checks of orientation and substitution on kernel flags.

The degree of the top interval letter is odd. The letters 0, 1 denote
its ends, and 2 denotes the interval chain. All arithmetic is exact.
"""

from collections import defaultdict
from itertools import combinations, permutations, product


def require(x, msg):
    if not x:
        raise ValueError(msg)


def parity_sign(a):
    return 1-2*(a % 2)


def multiply(a, x):
    return {key: a*b for key, b in x.items() if a*b}


def add(*xs):
    out = defaultdict(int)
    for x in xs:
        for key, value in x.items():
            out[key] += value
    return {key: val for key, val in out.items() if val}


def apply(f, x):
    return add(*(multiply(value, f(key)) for key, value in x.items()))


def tensor(x, y):
    return {a+b: r*s for a, r in x.items() for b, s in y.items()}


def dx(x):
    return {} if x < 2 else {(1,): 1, (0,): -1}


def boundary(pair):
    a, b = pair
    return add(tensor(dx(a), {(b,): 1}),
               multiply(parity_sign(a == 2), tensor({(a,): 1}, dx(b))))


def diagonal(index):
    return {(index, index): 1} if index < 2 else {(0, 2): 1, (2, 1): 1}


def maximum(pair):
    if 2 not in pair:
        return {(max(pair),): 1}
    return {(2,): 1} if 0 in pair else {}


def exchange(row):
    a, b, c, d = row
    return multiply(parity_sign((b == 2)*(c == 2)),
                    tensor(maximum((a, c)), maximum((b, d))))


def check_interval():
    proj = lambda q: diagonal(q[0])
    diff = lambda q: dx(q[0])
    for a in range(3):
        require(apply(boundary, diagonal(a)) == apply(proj, dx(a)), "diagonal chain")
        left = lambda q: tensor(diagonal(q[0]), {(q[1],): 1})
        right = lambda q: tensor({(q[0],): 1}, diagonal(q[1]))
        require(apply(left, diagonal(a)) == apply(right, diagonal(a)),
                "diagonal coassociativity")
    for a, b in product(range(3), repeat=2):
        require(apply(diff, maximum((a, b))) == apply(maximum, boundary((a, b))),
                "maximum chain")
        require(apply(exchange, tensor(diagonal(a), diagonal(b)))
                == apply(proj, maximum((a, b))), "tensor of degeneracies")
        for c in range(3):
            require(apply(maximum, tensor(maximum((a, b)), {(c,): 1})) ==
                    apply(maximum, tensor({(a,): 1}, maximum((b, c)))),
                    "maximum associativity")
    print("interval | chain maps, associativities and tensor interchange checked")


def subsets(values, empty=False):
    return (t for n in range(0 if empty else 1, len(values)+1)
            for t in combinations(values, n))


def orientation(m, S):
    r = len(S)
    return parity_sign(m + r*(r+1)//2 + sum(S))


def cuts():
    total = wrong = 0
    for m in range(2, 11):
        for S in subsets(tuple(range(1, m))):
            for A in subsets(S):
                if A == S:
                    continue
                B = tuple(i for i in S if i not in A)
                reduced = tuple(i-sum(a < i for a in A) for i in B)
                perm = sum(a > b for a in A for b in B)
                sign = parity_sign(m-len(S)+len(B)-1+perm)
                require(sign*orientation(m, S)
                        == -orientation(m, A)*orientation(m-len(A), reduced),
                        "relative sign in the square")
                wrong += int(sign*orientation(m, S)
                             != -orientation(m, A)*orientation(m-len(A), B))
                total += 1
    require(wrong != 0, "gap-renumbering control")
    print(f"partitions through 10 changes | {total} cuts | "
          f"{wrong} failures without renumbering")


def fused():
    count = 0
    for r in range(2, 8):
        columns = defaultdict(int)
        for flag in permutations(range(r)):
            inv = sum(a > b for a, b in combinations(flag, 2))
            for j in range(1, r):
                key = (flag[:j-1], tuple(sorted(flag[j-1:j+1])), flag[j+1:])
                columns[key] += parity_sign(inv+r-j)
                count += 1
        require(not any(columns.values()), "uncancelled fusing face")
    print(f"flags through 7 gaps | {count} oriented fused faces cancel")


def unsuspend(degrees):
    return parity_sign(sum(sum(degrees[:i]) for i in range(len(degrees))))


def insertion():
    count = 0
    for m in range(2, 9):
        for old in product(range(2), repeat=m):  # shifted parities
            for i, j in combinations(range(m), 2):
                r = j-i
                mid = old[i:j+1]
                new = old[:i] + ((sum(mid)+1) % 2,) + old[j+1:]
                global_sign = (unsuspend(old) * unsuspend(new)
                               * parity_sign((1-r)*(sum(old[:i])+i))
                               * orientation(m, tuple(range(i+1, j+1))))
                local_sign = (unsuspend(mid)*parity_sign(sum(old[:i]))
                              * orientation(r+1, tuple(range(1, r+1))))
                require(global_sign == local_sign, "shifted insertion")
                count += 1
    print(f"insertion through 8 changes | {count} positions and parity assignments")


if __name__ == "__main__":
    check_interval()
    fused()
    cuts()
    insertion()

