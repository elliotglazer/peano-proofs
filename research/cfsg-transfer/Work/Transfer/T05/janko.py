"""Finite comparisons for Walter, Goldschmidt and NativeSporadic. No imports of source code."""
import hashlib
import json
from pathlib import Path


# AxiomMath/CFSG a41915e0ff87cecea74bdae2913db9b498a39c90
# CFSG/Blueprint/Data/J1G1-f11r7B0.m1 and .m2
SEEDS = (
    ("97329b6558095f9c064f659fcfd319114c4be63c", " 3    11     7     7\n  0  7  9  9 10  7  9\n  7  0  1  4  3  3  4\n  9  1  2  8  3  6  2\n  9  4  8 10  1  6  0\n 10  3  3  1  8  9  1\n  7  3  6  6  9  1  3\n  9  4  2  0  1  3  0\n"),
    ("82ead42fc8a3aede358b142b0a909aa44012e5a1", " 3    11     7     7\n  5  7  1  8  5  8  2\n 10  4 10  0  3  3  8\n  5 10  8  9  1  2  1\n  2  3  3  6  1  2  9\n  7  4  7  2 10  7  3\n  3  9  0  4  2  3  5\n  3  4  3  3  9  4  9\n"),
)

# Numerical entries in row order, Open/WalterAbelianSylowTwoMilestoneDefs.lean
# and Open/GoldschmidtStronglyClosedAbelianMilestoneDefs.lean
MATRICES = (
    (
        (0, 7, 9, 9, 10, 7, 9),
        (7, 0, 1, 4, 3, 3, 4),
        (9, 1, 2, 8, 3, 6, 2),
        (9, 4, 8, 10, 1, 6, 0),
        (10, 3, 3, 1, 8, 9, 1),
        (7, 3, 6, 6, 9, 1, 3),
        (9, 4, 2, 0, 1, 3, 0),
    ),
    (
        (5, 7, 1, 8, 5, 8, 2),
        (10, 4, 10, 0, 3, 3, 8),
        (5, 10, 8, 9, 1, 2, 1),
        (2, 3, 3, 6, 1, 2, 9),
        (7, 4, 7, 2, 10, 7, 3),
        (3, 9, 0, 4, 2, 3, 5),
        (3, 4, 3, 3, 9, 4, 9),
    ),
)
IDENTITY = tuple(tuple(int(i == j) for j in range(7)) for i in range(7))


def check(condition):
    if not condition:
        raise ValueError("seed comparison failed")


def product(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) % 11
                       for col in zip(*b)) for row in a)


def evaluate(alphabet, word):
    result = IDENTITY
    for i in word:
        check(0 <= i < len(alphabet))
        result = product(result, alphabet[i])
    return result


def main():
    for seed, (digest, data) in zip(MATRICES, SEEDS):
        raw = data.encode("ascii")
        prefix = f"blob {len(raw)}\0".encode("ascii")
        check(hashlib.sha1(prefix + raw).hexdigest() == digest)
        header, *rows = [tuple(map(int, line.split())) for line in data.splitlines()]
        check(header == (3, 11, 7, 7))
        check(len(rows) == 7 and all(len(row) == 7 for row in rows))
        check(tuple(rows) == seed)

    a, b = MATRICES
    c = product(a, b)
    for g, n in ((a, 2), (b, 3), (c, 7)):
        check(g != IDENTITY and evaluate((g,), [0] * n) == IDENTITY)
    tape = Path(__file__).resolve().parents[3] / "Shared" / "catalogue_data" / "words.json"
    entry = json.loads(tape.read_bytes())["rows"][5]
    check(entry["name"] == "J1" and entry["generators"] == 2)
    lengths = [len(w) for w in entry["words"]]
    check(lengths == [2, 14, 70, 68, 3])
    alphabet = (a, a, b, product(b, b))
    for w in entry["words"]:
        check(evaluate(alphabet, w) == IDENTITY)
    print("J1: two seeds match, orders 2 3 7, identity products", lengths)


if __name__ == "__main__":
    main()
