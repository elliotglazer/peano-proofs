"""T14. Replay the two GH presentation inputs from the pinned CFSG tree.

Pass an unpacked source root, or a JSON mapping these exact paths to UTF-8
contents. The files are treated only as data, with Git blob checks.
"""
from hashlib import sha1
import json
from pathlib import Path
import re
import sys


INPUTS = {
    "CFSG/LocalAnalysis/ComponentClassification/HSFLitGHCertCheckInputs.lean":
        "eaa251f5b625da0915dcd517e279dde83096eb7c",
    "CFSG/Blueprint/Data/HSG1-f2r20B0.m1": "9dd11cb3f749cbfd2bfc0ef653101dd2daadb36e",
    "CFSG/Blueprint/Data/HSG1-f2r20B0.m2": "cd35e2eafedd6bc773a00333f7c88084af831a4d",
}


def require(ok):
    if not ok:
        raise ValueError("check failed")


def read(root):
    data = json.loads(root.read_text(encoding="utf-8")) if root.is_file() else None
    for path, oid in INPUTS.items():
        raw = (root / path).read_bytes() if data is None else data[path].encode()
        require(sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == oid)
        yield raw.decode()


def parse(src):
    def take(decl):
        body = src.split("def " + decl + " :", 1)[1].split(":=", 1)[1]
        return body.split("@[", 1)[0].strip()
    signed = re.sub(r"\((\d+),\s*(true|false)\)",
                    lambda m: str((1 + int(m[1])) * (1 if m[2] == "true" else -1)),
                    take("ghWordsD"))
    rels, words = json.loads(signed), json.loads(take("abWords"))
    require(len(words) == 9 and all(0 < abs(c) <= 2 for w in words for c in w))
    require(all(0 < abs(c) <= 9 for r in rels for c in r))
    return rels, words


def triangular(rels):
    squares, pairs = set(), set()
    for r in rels:
        if len(r) >= 2 and r[0] == r[1] > 0:
            j = r[0]
            squares.add(j)
            tail = r[2:]
        elif len(r) >= 4 and r[0] != r[1] and r[0] * r[1] > 0:
            i, j = sorted([abs(r[0]), abs(r[1])])
            if r[2:4] != [-r[0], -r[1]] or (r[0] > 0 and len(r) != 4):
                return False
            pairs.add((i, j))
            tail = r[4:]
        else:
            return False
        if any(not 0 < abs(c) < j for c in tail):
            return False
    return len(rels) == 45 and squares == set(range(1, 10)) and pairs == {
        (i, j) for j in range(2, 10) for i in range(1, j)
    }


I = tuple(1 << i for i in range(20))


def matrix(src):
    rows = src.split()
    require(rows[:4] == ["1", "2", "20", "20"] and len(rows) == 24)
    require(all(re.fullmatch("[01]{20}", r) for r in rows[4:]))
    return tuple(int(row[::-1], 2) for row in rows[4:])


def multiply(a, b):
    def row(r):
        y = 0
        while r:
            bit = r & -r
            y ^= b[bit.bit_length() - 1]
            r -= bit
        return y
    return tuple(row(r) for r in a)


def power(a, e):
    b = I
    for _ in range(e):
        b = multiply(b, a)
    return b


def action(gens, word):
    a = I
    for c in word:
        a = multiply(a, gens[c])
    return a

def verify(rels, words, a, b):
    if a == I or b == I or power(a, 2) != I or power(b, 5) != I:
        return False
    base = {1: a, -1: a, 2: b, -2: power(b, 4)}
    g = {j: action(base, w) for j, w in enumerate(words, 1)}
    for j in range(1, 10):
        if power(g[j], 4) != I:
            return False
        g[-j] = power(g[j], 3)
    if any(action(g, w) != I for w in rels):
        return False
    normal = {
        action(g, [j + 1 for j in range(9) if k & (1 << j)]) for k in range(512)
    }
    return len(normal) == 512


def main():
    source, a, b = read(Path(sys.argv[1]))
    rels, words = parse(source)
    require(triangular(rels))
    print("3 pinned blobs, 9 squares and 36 triangular pair relations")
    a, b = matrix(a), matrix(b)
    require(verify(rels, words, a, b))
    print("45 matrix relations, 512 distinct ordered products")
    require(not triangular(rels[1:]))
    bad = [[2, 2, -2]] + rels[1:]
    require(not triangular(bad))
    require(not verify(rels, words, b, a))
    require(not verify(rels, [words[1]] + words[1:], a, b))
    require(not verify([[2, 2]] + rels[1:], words, a, b))
    print("5 negative controls rejected")


if __name__ == "__main__":
    main()
