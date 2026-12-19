"""Reproduce the T03 checks, including the two pinned polynomial replays."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path
from subprocess import run
from sys import executable

HERE = Path(__file__).resolve().parent
REE = HERE.parents[1] / "HighRank" / "projective" / "ree"
PIN = {
    "witnesses.json": "552fb0aecd07d4f694f78319fba94b59a66ee218313115aa5cd62885f3bf3b38",
    "independent.py": "adc50cc8f54cd94fca102f39629bd3c016eb8881be282018393e3b38b59f56f1",
    "exponent.py": "3265c08f61a242d3cffe32e29962ed035fb1b74c5b9b2cc12b882316ce03d039",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pinned(name):
    spec = spec_from_file_location(name, REE / (name + ".py"))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def width(length, distance):
    m = max(length, 3)
    bound = 507 * 2**(length+2) * 3**(distance*(m//length+1)) + 2
    return next(b for b in range(1, 65) if 3**b > bound)


def direct_pairs():
    """Direct test by division, Euclid, and the signed residue distances."""
    for f in range(3, 358, 2):
        for j in range(1, f):
            r = 2*j-1
            if r % f == 0 or gcd(f, j) != 1 or gcd(3**j+2, 3**f-1) != 1:
                continue
            if any(f % t == 0 and r % t != 0 for t in range(2, f)):
                continue
            if f > 7:
                dist = {l: abs((l*j+f//2) % f - f//2) for l in range(1, 8)}
                use = [l for l, a in dist.items()
                       if 1 <= a <= 14 and (l != 2 or a % 2)]
                if not use:
                    continue
                if any(f >= width(l, dist[l]) and
                       all(dist[i] >= width(l, dist[l]) for i in range(1, l))
                       for l in use):
                    continue
            yield f, j


def inspect_bounds():
    for name, expected in PIN.items():
        contents = (REE / name).read_bytes().replace(b"\r\n", b"\n")
        require(sha256(contents).hexdigest() == expected, "input changed: " + name)
    print("three pinned inputs OK")
    a = pinned("independent")
    b = pinned("exponent")
    rows = list(a.relations())
    require(len(rows) == len(set(rows)) == 181, "triple list")
    require(all(width(l, d) == a.width(l, d) for l, d, sign in rows), "widths")
    maxima = [max(width(l, d) for l, d, sign in rows if (l == 1) == first)
              for first in (True, False)]
    require(maxima == [64, 40], "width maxima")
    print("maximal widths", *maxima)
    candidates = list(direct_pairs())
    require(candidates == list(a.candidates()) == list(b.candidates()), "pair mismatch")
    require(len(candidates) == 1153, "pair count")
    print("three identical ordered candidate lists", len(candidates))
    data = "".join(f"{f} {j}\n" for f, j in candidates).encode("ascii")
    print("candidate SHA256", sha256(data).hexdigest())
    print("degrees up to seven", [p for p in candidates if p[0] <= 7], flush=True)


if __name__ == "__main__":
    inspect_bounds()
    for path in (HERE / "local_checks.py", HERE / "small_action.py",
                 REE / "exponent.py", REE / "independent.py"):
        print("==", path.name, "==", flush=True)
        run([executable, "-B", "-X", "utf8", str(path)], check=True)
    print("T03 replay OK")
