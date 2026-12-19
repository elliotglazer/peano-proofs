"""Exact checks for the six families of CFSG.Blueprint.Chevalley.

The matrices are a transcription of Blueprint/Chevalley.lean lines 22-37.
The output is an auxiliary test, not an assumption in the word or Lang argument.
"""
from collections import deque
from hashlib import sha256
from itertools import product


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def cartan(tag):
    if tag == "G2":
        return [[2, -1], [-3, 2]]
    if tag == "F4":
        return [[2, -1, 0, 0], [-1, 2, -1, 0], [0, -2, 2, -1], [0, 0, -1, 2]]
    if tag == "D4":
        return [[2, 0, -1, 0], [0, 2, -1, 0], [-1, -1, 2, -1], [0, 0, -1, 2]]
    require(tag in ("E6", "E7", "E8"), "unknown type")
    r = int(tag[1])
    def entry(i, j):
        a, b = sorted((i, j))
        if a == b:
            return 2
        return -int((a, b) in ((0, 2), (1, 3)) or (2 <= a and a+1 == b))
    return [[entry(i, j) for j in range(r)] for i in range(r)]


def reflect(a, i, v):
    w = list(v)
    w[i] -= sum(x*y for x, y in zip(a[i], v))
    return tuple(w)


def initial(a):
    return [tuple(int(i == j) for j in range(len(a))) for i in range(len(a))]


def generate(a, bound):
    queue = deque(initial(a))
    derivations = {v: () for v in queue}
    while queue:
        v = queue.popleft()
        for i in range(len(a)):
            w = reflect(a, i, v)
            if w not in derivations:
                require(len(derivations) < bound, "root bound exceeded")
                derivations[w] = (v, i)
                queue.append(w)
    return derivations


def verify(a, evidence):
    simple = set(initial(a))
    seen = set()
    for v, witness in evidence.items():
        require(len(v) == len(a), "wrong rank")
        if witness:
            u, i = witness
            require(u in seen and i in range(len(a)), "bad predecessor")
            require(v == reflect(a, i, u), "incorrect derivation")
        else:
            require(v in simple, "spurious start")
        seen.add(v)
    require(simple <= seen, "missing simple root")
    for v, i in product(seen, range(len(a))):
        require(reflect(a, i, v) in seen, "missing image")
    return seen


def reject(a, bad):
    try:
        verify(a, bad)
    except ArithmeticError:
        return
    raise ArithmeticError("mutated evidence accepted")


def run():
    print("tag roots labels max_abs_coordinate words_at_most sorted_roots_sha256")
    for tag, count in (("G2", 12), ("F4", 48), ("D4", 24),
                       ("E6", 72), ("E7", 126), ("E8", 240)):
        a = cartan(tag)
        cert = generate(a, count)
        roots = verify(a, cert)
        require(len(roots) == count, "wrong root count")
        # The final vertex is not a predecessor. Dropping it tests closure.
        last = next(reversed(cert))
        reject(a, {k: v for k, v in cert.items() if k != last})
        reject(a, {**cert, last: ()})
        total = len(a) + len(roots)
        max_abs = max(abs(t) for v in roots for t in v)
        data = ''.join(' '.join(map(str, v))+'\n' for v in sorted(roots))
        print(tag, len(roots), total, max_abs, 2*total**2,
              sha256(data.encode('ascii')).hexdigest())
    print("Rejected 6 missing final images and 6 fabricated initial vertices.")


if __name__ == "__main__":
    run()
