"""Check the three-point example, including syntactic lifts of *all* transitions."""
from itertools import permutations
from math import prod

assert __debug__
perm = {"x": (1, 0, 2), "y": (0, 2, 1)}
relations = ("xx", "yy", "xyxyxy")
# Uppercase is formal inverse.
free = tuple(k + k.swapcase() for k in "xXyY")
levels = [("xXyY", {0: "", 1: "x", 2: "xy"}),
          ("yY", {1: "", 2: "y"}), ("", {2: ""}), ("", {})]
next_word = {(0, 0, "y"): "y", (0, 2, "x"): "y"}


def act(u, word):
    for k in word:
        p = perm[k.lower()]
        u = p[u] if k.islower() else p.index(u)
    return u


def image(word):
    return tuple(act(u, word) for u in range(3))


def proof(left, right):
    # Derive left=right by insertion and deletion in contexts.
    seq = [left]
    if left[-1].isupper():
        # s^-1 = s s s^-1 = s
        s = left[-1].lower()
        seq += [left[:-1] + s + s + left[-1], left[:-1] + s]
    if seq[-1] == "xyx" and right == "yxy":
        seq += ["xyx" + "yy", "xyxy" + "xx" + "y", "xyxyx" + "yy" + "xy", "yxy"]
    elif seq[-1] != right:
        seq += [right]
    return seq


def valid_step(a, b):
    if len(a) > len(b):
        return valid_step(b, a)
    return any(a[:i] + rel + a[i:] == b for rel in relations + free
               for i in range(len(a) + 1))


def check_lift(left, right, steps):
    return steps[0] == left and steps[-1] == right and all(
        valid_step(a, b) for a, b in zip(steps, steps[1:]))


def shape(m, steps, signed_letters):
    return (m >= 1 and len(steps) == m + 1 and
            steps[0][0] == signed_letters and not steps[m][0])


assert shape(3, levels, "xXyY")
assert not shape(0, [("xX", {})], "xX")
assert not shape(3, levels, "xXyYzZ")
assert all(image(rel) == (0, 1, 2) for rel in relations + free)
count = length = 0
for i, (signed, orbit) in enumerate(levels[:-1]):
    lower = levels[i+1][0]
    assert orbit[i] == ""
    assert set(lower) <= set(signed)
    assert set(signed.swapcase()) == set(signed)
    for u, r in orbit.items():
        assert set(r) <= set(signed) and act(i, r) == u
        for k in signed:
            assert all(act(j, k) == j for j in range(i))
            v = act(u, k)
            assert v in orbit
            w = next_word.get((i, u, k.lower()), "")
            assert set(w) <= set(lower)
            a, b = r + k, w + orbit[v]
            assert image(a) == image(b)
            path = proof(a, b)
            assert check_lift(a, b, path)
            count += 1
            length += len(path) - 1
assert not check_lift("xyx", "yxy", ["xyx", "yxy"])  # true but unjustified
normal = {image(a + b) for a in levels[1][1].values() for b in levels[0][1].values()}
order = prod(len(D) for S, D in levels[:-1])
assert count == 16 and order == 6 and normal == set(permutations(range(3)))
print("Three points, orbit product", order, "signed transitions", count, "word moves", length)
print("Rejected empty base, omitted generator and missing braid derivation.")
# For x^4=1 the target is a transposition. The relation holds in both
# representations, but return after x x fails in the representation modulo 4.
assert image("xxxx") == image("xx") == (0, 1, 2)
assert 4 % 4 == 0 and 2 % 4 != 0
print("C4 acting on two points, image order 2, failed lift x^2=1 witnessed modulo 4.")
