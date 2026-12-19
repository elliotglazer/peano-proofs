"""Check the fixed data of Chapter 28 against the integer implementation.
Usage: python -I -B -X utf8 review17.py PATH_TO_REE
PATH_TO_REE is the directory HighRank/projective/ree in cfsg-transfer.
The two input hashes use LF. Only the Python standard library is used.
"""
import collections
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import platform
import sys


def check(ok):
    if not ok:
        raise ValueError("verification failure")


def dictionary(items):
    d = dict(items)
    check(len(d) == len(items))
    return d


def width(length, distance):
    degree = 507 * 4 * (2 ** length) * 3 ** (distance * (1 + max(3, length) // length)) + 2
    return next(b for b in range(1, 65) if degree < 3 ** b)


def enumerate_pairs():
    # Directly impose every proper subfield and every usable nearest distance.
    for f in range(3, 358, 2):
        for j in range(1, f):
            if (2*j - 1) % f == 0 or math.gcd(j, f) > 1:
                continue
            if math.gcd(3**j + 2, 3**f - 1) > 1:
                continue
            if any(f % d == 0 and (2*j - 1) % d for d in range(2, f)):
                continue
            if f > 7:
                dist = {l: abs((l*j + f//2) % f - f//2) for l in range(1, 8)}
                usable = [l for l, a in dist.items() if 1 <= a <= 14 and (l != 2 or a % 2)]
                if not usable:
                    continue
                if any(min([f] + [dist[i] for i in range(1, l)]) >= width(l, dist[l])
                       for l in usable):
                    continue
            yield f, j


def main(folder):
    print(platform.python_implementation(), platform.python_version(), flush=True)
    for name, digest in [
        ("independent.py", "adc50cc8f54cd94fca102f39629bd3c016eb8881be282018393e3b38b59f56f1"),
        ("witnesses.json", "552fb0aecd07d4f694f78319fba94b59a66ee218313115aa5cd62885f3bf3b38"),
    ]:
        data = (folder / name).read_bytes().replace(b"\r\n", b"\n")
        check(hashlib.sha256(data).hexdigest() == digest)
        print(name, digest)
    obj = json.loads(data, object_pairs_hook=dictionary)
    spec = importlib.util.spec_from_file_location("integer_check", folder / "independent.py")
    impl = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(impl)
    rows = obj["specializations"]
    expected = {(l, a, sign) for l in range(1, 8) for a in range(1, 15) for sign in [1, -1]
                if not (l == 2 and (a % 2 == 0 or sign * a == 1))}
    shape = {(l, a, sign) for k, l, a, sign, labels in rows}
    check(len(rows) == len(expected) == 181 and shape == expected)
    counts = [collections.Counter(r[0] for r in rows)[k] for k in range(3, 8)]
    check(counts == [120, 45, 12, 3, 1])
    check(all(impl.width(l, a) == width(l, a) for l, a, sign in expected))
    maxima = [max(width(l, a) for l, a, sign in expected if (l == 1) == first)
              for first in [True, False]]
    check(maxima == [64, 40])
    print("specialization counts", counts, "maximal widths", maxima, flush=True)
    impl.specialized(rows)
    print("target specialization rejection passed")
    candidates = list(enumerate_pairs())
    check(candidates == list(impl.candidates()))
    degrees = {f for f, j in candidates}
    check(len(candidates) == 1153 and len(degrees) == 71 and max(degrees) == 337)
    check(degrees == {int(f) for f in obj["moduli"]})
    digest = hashlib.sha256("".join(f"{f} {j}\n" for f, j in candidates).encode("ascii")).hexdigest()
    check(digest == "25c50f37a3d06614bd7f948de4341001047a890e467c4820fa530e9ad91d0d2b")
    print("candidate SHA256", digest)
    print("small degrees", [(f,j) for f,j in candidates if f <= 7], flush=True)
    impl.fields(obj["moduli"])
    print("repeated-factor rejection and five target controls passed")
    print("Chapter 28 integer replay complete")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
