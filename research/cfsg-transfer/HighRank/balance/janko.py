"""Replay the input-side tests at index 7 using packed binary linear algebra.
python -B -X utf8 janko.py eights.json words.json
Run with the adjacent small_images.py, verified below by digest.
"""
import base64
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np

helper = Path(__file__).with_name("small_images.py")
if sha256(helper.read_bytes()).hexdigest() != "12e61adcc25baec8ab9fc668cd6154d1f6c72c3357b26e12ceed09657169f4c1":
    raise ValueError("unexpected small_images.py")
import small_images as sm
sm.require(Path(sm.__file__).resolve() == helper.resolve(), "import path")

n = 80
width = n // 8
blocks = np.arange(width)
one = np.packbits(np.eye(n, dtype=np.uint8), axis=1, bitorder="little").tobytes()


def view(x):
    return np.frombuffer(x, np.uint8).reshape(n, width)


@lru_cache(maxsize=128)
def table(y):
    # Entry (b,m) is the sum of rows of y indicated by the byte mask m in block b.
    rows = view(y).reshape(width, 8, width)
    out = np.zeros((width, 256, width), np.uint8)
    for i in range(8):
        k = 1 << i
        np.bitwise_xor(out[:, :k], rows[:, i:i+1], out=out[:, k:2*k])
    return out


def product(x, y):
    return np.bitwise_xor.reduce(table(y)[blocks, view(x)], axis=1).tobytes()


def dense(x, y):
    # Independent comparison on short words. Dot products are bounded by 80.
    def mat(z):
        return np.unpackbits(view(z), axis=1, bitorder="little")
    return np.packbits((mat(x) @ mat(y)) & 1, axis=1, bitorder="little").tobytes()


def main(paths):
    sm.require(len(paths) == 2, "two input paths required")
    rec = sm.load(paths[0], sm.DIGESTS[0])["J3"]
    row = sm.load(paths[1], sm.DIGESTS[2])["rows"][7]
    sm.require((rec["n"], rec["p"], row["name"]) == (80, 2, "J3"), "wrong row")
    a, b = gens = tuple(base64.b64decode(x, validate=True) for x in rec["out"])
    sm.require(len(a) == len(b) == 800, "bad matrix length")
    sm.one, sm.mul = one, product
    letters = sm.check_tuple(gens, row)
    tests = [one, *letters, product(a,b), product(b,a)]
    for x in tests:
        for y in tests:
            sm.require(product(x,y) == dense(x,y), "different multiplications")
    sm.reject(sm.check_tuple, (one,one), row)
    sm.reject(sm.check_tuple, gens, dict(generators=2, words=[[0]]))
    sm.reject(sm.cover_involutions, one, gens)
    sm.require(sm.order(a) == 2, "first generator")
    total, data = sm.cover_involutions(a, gens)
    sm.require(total == 50232960 and len(data) == 1, "group order or involution classes")
    cl, cg, c = data[0]
    odd, threes = sm.odd_check(cg, c)
    sm.require((len(cl), len(c), odd) == (26163, 1920, [80,192,192]), "odd classes")
    print("J3 7 order", total, "involution", len(cl), len(c), "odd", *odd, flush=True)
    sm.reject(sm.triple_check, total, cl, (a,)*3)
    sm.reject(sm.outer_test, total, data, (0,143,2,0,83))
    h = next(g for g in c if sm.order(g) == 6)
    sm.reject(sm.odd_check, *sm.closure([h]))
    bound, info = sm.outer_test(total, data, (0,143,6,0,83))
    sm.alternating(total, data, gens, threes, bound, info)
    sm.require(total % 7 != 0 and bound <= 2, "index test")
    print("PASS 49 multiplication comparisons, 6 negative controls")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main(sys.argv[1:])
