"""Literal tests for five-set and singleton exclusions. Run at cfsg-transfer."""
from hashlib import sha256
from pathlib import Path
import sys

folder = Path("HighRank/balance").resolve()
if sha256((folder / "small_images.py").read_bytes()).hexdigest() != (
        "12e61adcc25baec8ab9fc668cd6154d1f6c72c3357b26e12ceed09657169f4c1"):
    raise ValueError("unexpected base checker")
sys.path.insert(0, str(folder))
import small_images as si


def check(b, msg):
    if not b:
        raise ValueError(msg)


def load_image(wanted):
    i, name, seed, *_ = next(rec for rec in si.CHOICES if rec[0] == wanted)
    row = rows[i]
    check(row["name"] == name, "unexpected name")
    si.one, si.mul, gens = si.operations(name, images, {})
    letters = si.check_tuple(gens, row)
    h = si.evaluate(seed, dict(zip("aAbB", letters)))
    total, covered = si.cover_involutions(si.power(h, si.order(h) // 2), gens)
    si.reject(si.check_tuple, gens, dict(generators=2, words=[[0]]))
    si.reject(si.cover_involutions, si.one, gens)
    print("index", i, "order", total, "centralizers", sorted(len(c) for _, _, c in covered), flush=True)
    return next((orb, cg, c) for orb, cg, c in covered if len(orb) % 2)


def elementary(c):
    inv = sorted(x for x in c if si.order(x) == 2)
    found = {frozenset([si.one])}
    queue = list(found)
    for e in queue:
        for x in inv:
            if x not in e and all(si.mul(x, y) == si.mul(y, x) for y in e):
                ext = e.union(si.mul(x, y) for y in e)
                if ext not in found:
                    found.add(ext)
                    queue.append(ext)
    return max(map(len, queue))


def primary(cg, c):
    # A whole class lies in O_2 exactly when its closure is a 2-group.
    core = set()
    for cl in si.classes(sorted(c), cg):
        k = si.order(cl[0])
        if k & (k - 1):
            continue
        _, members = si.closure(cl)
        if len(members) & (len(members) - 1) == 0:
            core.update(members)
    check(si.closure(sorted(core))[1] == core and len(core) & (len(core) - 1) == 0, "core")
    return core


def extraspecial(orb, cg, c):
    a = orb[0]
    e = primary(cg, c)
    z = {si.one, a}
    check(len(c) == 1920 and len(e) == 32 and z <= e, "order")
    check(all(si.mul(x, x) in z for x in e), "squares")
    ec = {x for x in c if all(si.mul(x, y) == si.mul(y, x) for y in e)}
    check(ec == z, "centralizer")
    involutions = {x for x in e - z if si.mul(x, x) == si.one}
    check(len(involutions) == 10, "quadratic type")
    check(len(involutions.intersection(orb)) in (0, 10), "singular class")
    print("core", len(e), "centralizer", len(ec), "noncentral involutions", len(involutions),
          "in class", len(involutions.intersection(orb)), flush=True)


if __name__ == "__main__":
    check(len(sys.argv) == 1, "no arguments")
    images = si.load("B5/eights.json", si.DIGESTS[0])
    rows = si.load("Shared/catalogue_data/words.json", si.DIGESTS[2])["rows"]
    _, _, c = load_image(1)
    k = elementary(c)
    check(k == 8 and any(si.order(x) == 8 for x in c), "index one")
    print("maximal elementary order", k, "element order 8 present", flush=True)
    _, cg, c = load_image(2)
    g = si.operations("M22", images, {})[2]
    lengths = [len(si.orbit(cl[0], g)[0]) for cl in si.classes(sorted(c), cg) if si.order(cl[0]) == 3]
    check(lengths == [12320], "index two")
    print("order 3 orbit lengths from the odd-length involution class", lengths, flush=True)
    extraspecial(*load_image(6))
    print("negative controls ok: one-letter relator and identity seed rejected")
