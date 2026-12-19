"""Additional table and marking tests for the Higman-Sims argument.

Run with python -B -X utf8 hs_checks.py here. Use with HSSecond.md.
"""
from collections import Counter
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "balance"))
import hs_fusion as f
import hs_four as four
import hs_pure as pure


def check(ok):
    if not ok:
        raise ArithmeticError("additional table check")


def group(M):
    n = len(M)
    a = np.arange(n)
    check(M.shape == (n, n) and n == 1 << (n.bit_length() - 1))
    check(M.min() == 0 and M.max() == n-1)
    check(np.array_equal(M[0], a) and np.array_equal(M[:, 0], a))
    check(np.all(np.sort(M, axis=1) == a))
    for i in range(n.bit_length()-1):
        g = 1 << i
        check(np.array_equal(M[:g, g], a[g:2*g]))
        check(np.array_equal(M[M, g], M[:, M[:, g]]))


def negative():
    a = np.arange(4, dtype=np.int32)
    C = (a[:, None] + a) % 4
    E = a[:, None] ^ a
    # Not injective. Not a homomorphism. Square not fixed. Wrong square action.
    check(f.extend(C, [0, 2], 0) is None)
    check(f.extend(C, [2, 1], 0) is None)
    check(f.extend(C, [3, 2], 1) is None)
    check(f.extend(E, [2, 3], 0) is None)
    # A correctly constructed quaternion group and a damaged one.
    Q = f.extend(C, [3, 2], 2)
    group(Q)
    damaged = Q.copy()
    damaged[5, 6], damaged[5, 7] = Q[5, 7], Q[5, 6]
    for trial in (lambda: group(damaged),
                  lambda: f.change_basis(Q, Q, [1, 4, 2])):
        try:
            trial()
        except ArithmeticError:
            continue
        raise ArithmeticError("negative test accepted")
    print("negative tests", 6)


def closure(M, generators):
    seen = {0}
    todo = [0]
    for x in todo:
        for g in generators:
            u = int(M[x, g])
            if u not in seen:
                todo.append(u)
                seen.add(u)
    return seen


def center(M, X):
    return {g for g in X if all(M[g, h] == M[h, g] for h in X)}


def marks(M):
    P = set(range(len(M)))
    Q1, Q2, Q3 = (closure(M, g) for g in
                  [(32, 64, 128), (8, 32, 128, 320), (4, 24, 64, 384)])
    Y = Q2 & Q3
    check([len(q) for q in (Q1, Q2, Q3, Y)] == [256, 256, 128, 64])
    W = center(M, Q1)
    C = center(M, Q2)
    check(W == set(range(4)) and C == {0, 1, 6, 7})
    check(C == center(M, Y) and center(M, Q3) == {0, 1})
    check(center(M, P) == {0, 1} and M[6, 6] == 1)
    check({x for x in P if M[x, 6] == M[6, x]} == Q2)
    # Compute the conjugacy relation directly from a*h=h*b.
    inv = {x for x in P if x and not M[x, x]}
    classes = {}
    while inv:
        x = min(inv)
        cl = {int(np.flatnonzero(M[g, :] == M[x, g])[0]) for g in P}
        check(cl <= inv)
        classes[x] = cl
        inv -= cl
    labels = classes[32] | classes[68] | classes[320]
    plain = set().union(*classes.values()) - labels
    check({x: len(cl) for x, cl in classes.items()} ==
          {1: 1, 2: 2, 28: 4, 32: 8, 40: 8, 64: 16, 68: 16, 320: 16, 448: 16})
    check(plain - Y == classes[64])
    check(plain & Y == {x for x in Y if x and not M[x, x]})
    check(len(labels) == 40 and len(plain) == 47)
    S = closure(M, [32, 64, 256, 2])
    J = closure(M, [32, 64, 4, 2])
    check(len(S) == 64 and len(J) == 32)
    check({x for x in S-J if not M[x, x]} == classes[320] & (S-J))
    check(len(classes[320] & (S-J)) == 8)
    # Test the central-extension marking on all pairs.
    def autom(img):
        w = [0]
        for i in img:
            w += [int(M[j, i]) for j in w]
        check(len(set(w)) == 512 and {w[x] for x in labels} == labels)
        check(np.array_equal(M[np.ix_(w, w)], np.take(w, M)))
        return np.array(w)
    w = autom([1, 2, 5, 8, 16, 32, 66, M[128, 4], M[256, 2]])
    F = closure(M, [4, 8, 128])
    for U in [W, Y, F, Q1, set(range(128)), set(range(32))]:
        check({w[x] for x in U} == U)
    a = autom([1, 2, 4, 8, 16, 32, 64, 129, 256])
    b = autom([1, 2, 4, 8, 16, 33, 64, 128, M[256, 4]])
    e = np.arange(512)
    check(np.array_equal(a[b], b[a]) and np.array_equal(a[a], e))
    check(not np.array_equal(b[b], e) and np.array_equal(b[b[b[b]]], e))
    print("involutions", len(labels), len(plain), "diagonal involutions in S", len(classes[320] & (S-J)))
    print("interchange stable sets", 6, "commuting twists of orders", 2, 4)


def main():
    negative()
    last = None
    for name, it, num in [("HF", f.groups, 24), ("HP0", pure.eps0, 8),
                          ("HP1", pure.eps1, 8), ("H40", four.eps0, 4),
                          ("H41", four.eps1, 8)]:
        sizes = Counter()
        for key, M in it():
            group(M)
            sizes[len(M)] += 1
            if name == "HF" and key == (1, 0, 0, 0, 10):
                last = M
        check(sum(sizes.values()) == num)
        print(name, sorted(sizes.items()))
    marks(last)


if __name__ == "__main__":
    main()
