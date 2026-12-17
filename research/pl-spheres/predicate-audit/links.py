"""PL-PD3. Restrict ambient traces to moving proper faces.
The traces here end at simplex boundaries. The tests require a
fresh vertex in the *link*, even if it already exists in the ambient set.
"""
from collections import Counter
from pathlib import Path
from runpy import run_path

common = run_path(str(Path(__file__).with_name("certificates.py")))
F, need, rim, link, vertices, step, replay, pure = (
    common[n] for n in "F need rim link vertices step replay pure".split())


def as_move(a, b):
    return 0, tuple(sorted(a)), tuple(sorted(b))


def example(d, a0):
    """Supply one legal ambient trace for each ordered exchange size."""
    n = d + 2
    a, b, u = F(range(a0)), F(range(a0, n)), n
    source = {x | y for x in rim(a | {u}) for y in rim(b)}
    vs = vertices(source)
    other = tuple(7 + 13*i for i in reversed(range(len(vs))))
    # The final sweep is the inverse of subdividing B with link bd(A).
    sweep = []
    for r in sorted(a):
        omit = F(i for i in a if i < r)
        sweep.append(as_move((a | b) - {r} - omit, omit | {u}))
    return source, ((1, vs, other), (1, other, vs), as_move(a, b),
                    as_move(b, a)) + tuple((t, y, x) for t, x, y in reversed(sweep))


def follow(d, k, f, path, summary):
    need(0 < len(f) <= d, "proper nonempty face")
    m = d - len(f)
    start = link(k, f)
    word = []
    for op, nxt in path:
        tag, x, y = op
        old = link(k, f)
        transition = None
        if tag:
            phi = dict(zip(x, y))
            s = vertices(old)
            transition = (1, s, tuple(phi[u] for u in s))
            f = F(phi[u] for u in f)
            summary["tracked relabel"] += 1
        else:
            a, b = F(x), F(y)
            if a <= f:
                need(f not in nxt and old == rim(b - f), "deleted face")
                summary["stopped before deletion"] += 1
                break
            if f <= a | b:
                transition = as_move(a - f, b - f)
                summary["induced exchange"] += 1
                if len(b - f) == 1 and (b - f) <= set(vertices(k)):
                    summary["ambient-old link-fresh"] += 1
            else:
                summary["unchanged"] += 1
        k = nxt
        need(f in k, "survival")
        if transition is not None:
            old = step(m, old, transition)
            word.append(transition)
        need(old == link(k, f), "link mismatch")
    else:
        summary["reached target"] += 1
    new = vertices(link(k, f))
    word.append((1, new, tuple(range(m + 2))))
    replay(m, start, word)


def main():
    counts = Counter()
    for d in range(7):
        total = 0
        for a0 in range(1, d + 2):
            k, arrows = example(d, a0)
            states = replay(d, k, arrows)
            path = tuple(zip(arrows, (pure(d, st) for st in states[1:])))
            for f in k:
                if 0 < len(f) <= d:
                    follow(d, k, f, path, counts)
                    total += 1
        print("dimension", d, "traces", d + 1, "tracked faces", total)
    print(sorted(counts.items()))
    need(len(counts) == 6 and min(counts.values()) > 0, "branch coverage")
    print("all restrictions passed")


if __name__ == "__main__":
    main()

