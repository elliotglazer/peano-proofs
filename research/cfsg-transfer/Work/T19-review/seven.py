"""Supplementary checks for the 7-primary reduction. See Seven.md."""
from base64 import b64decode
from collections import deque
from pathlib import Path
import json

import numpy as np


path = Path(__file__).resolve().parents[2] / "B6" / "held-data.json"
data = json.loads(path.read_text(encoding="utf-8"))
n = 8330


def vector(s):
    assert len(set(s) - set("0123456")) == 0
    return np.fromiter(map(int, s), dtype=np.int32)


root = vector(data["root"])
seeds = [vector(m).reshape(50, 50) for m in data["seeds"]]
vectors = [root]
labels = {root.tobytes(): 0}
generators = [np.zeros(n, np.uint16) for _ in seeds]
for i, v in enumerate(vectors):
    for m, g in zip(seeds, generators):
        w = m @ v % 7
        key = w.tobytes()
        if key not in labels:
            labels[key] = len(vectors)
            vectors.append(w)
            assert len(vectors) <= n
        g[i] = labels[key]
assert len(vectors) == n
identity = np.arange(n, dtype=np.uint16)
for g in generators:
    assert np.array_equal(np.sort(g), identity)
registers = list(generators)
for i, j in data["prog"]:
    registers.append(registers[i][registers[j]])
gens = [registers[i] for i in data["q"]]
sylow = [identity]
keys = {identity.tobytes()}
for p in sylow:
    for g in gens:
        pg = p[g]
        key = pg.tobytes()
        if key not in keys:
            sylow.append(pg)
            keys.add(key)
            assert len(keys) <= 1024
assert len(sylow) == 1024
z = sylow[5]
assert all(np.array_equal(z[g], g[z]) for g in gens)

base = np.array([0, 1, 3, 4, 2])
codes = {tuple(p[base]): i for i, p in enumerate(sylow)}
assert len(codes) == len(sylow)
left = np.stack(sylow)
targets = left[:, base]


def central_next(indices):
    active = np.arange(len(sylow))
    for g in gens:
        test = left[active][:, g[base]]
        candidates = g[left[active][:, targets[indices]]]
        active = active[(test[:, None, :] == candidates).all(axis=2).any(axis=1)]
    return active


centers = [np.array([0])]
for k in range(3):
    centers.append(central_next(centers[-1]))
assert [len(s) for s in centers] == [1, 2, 8, 64]
keep = np.arange(len(sylow))
for i in centers[-1]:
    g = sylow[i]
    keep = keep[(left[keep][:, g[base]] == g[targets[keep]]).all(axis=1)]
assert len(keep) == 16


def orbit_length(subgroup, letters):
    fixed = np.flatnonzero((left[subgroup] == identity).all(axis=0))
    first = fixed.astype(np.uint16).tobytes()
    seen = {first}
    queue = deque([first])
    while queue:
        x = np.frombuffer(queue.popleft(), np.uint16)
        for g in letters:
            y = np.sort(g[x]).tobytes()
            if y not in seen:
                queue.append(y)
                seen.add(y)
                assert len(seen) <= 437325
    return len(fixed), len(seen)


for subgroup, expected in [(centers[1], (42, 187425, 21504)), (keep, (10, 437325, 9216))]:
    size, orbit = orbit_length(subgroup, generators)
    order, rem = divmod(4030387200, orbit)
    assert rem == 0
    assert (size, orbit, order) == expected and order % 49 != 0
    print('He', len(subgroup), size, orbit, order)

# A deliberately incorrect list of generators cannot certify the orbit.
assert orbit_length(keep, [identity]) == (10, 1)

record = json.loads((path.parents[1] / "B5" / "eights.json").read_text(encoding="utf-8"))["J1"]


def decode(word):
    bits = int.from_bytes(b64decode(word), "little")
    assert bits >> 196 == 0
    values = np.fromiter(((bits >> (4 * i)) & 15 for i in range(49)), dtype=np.int32)
    assert np.all(values < 11)
    return values.reshape(7, 7)


a, b = [decode(word) for word in record["out"]]
unit = np.eye(7, dtype=np.int32)
letters = {"a": a, "b": b, "B": b @ b % 11}
assert np.array_equal(a @ a % 11, unit) and np.array_equal(b @ letters["B"] % 11, unit)


def conjugate(word):
    y = a
    for letter in reversed(word):
        opposite = {"a": "a", "b": "B", "B": "b"}[letter]
        y = (letters[letter] @ y @ letters[opposite]) % 11
    return y


def product_count(words):
    group = [unit]
    for word in words:
        u = conjugate(word)
        assert all(np.array_equal(u @ p % 11, p @ u % 11) for p in group)
        group.extend([u @ p % 11 for p in group])
    return len({x.tobytes() for x in group})


words = ["", "baBaBabaBababaBabab", "BaBabaBabaBaBabaBabab"]
assert product_count(words) == 8
assert product_count(words[:2] + [words[1]]) == 4
print("J1 commuting involutions span", product_count(words))
print("Both negative controls detected")
