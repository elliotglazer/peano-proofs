"""PL-PD2. Exact-face tests of the H3 interchange and PL4 collapses.
Uses the companion certificates.py for face enumeration and checks.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

common = run_path(str(Path(__file__).with_name("certificates.py")))
F, need, reject, simplex, rim, link, vertices, pure, complex_code = (
    common[n] for n in "F need reject simplex rim link vertices pure complex_code".split())


def join(*parts):
    out = {F()}
    for z in parts:
        need(not set(vertices(out)) & set(vertices(z)), "overlapping factors")
        out = {x | y for x in out for y in z}
    return out


def replace(k, a, b, factor):
    """One generalized exchange on its whole link, not a trace step."""
    need(a and b and not a & b, "exchange arguments")
    need(a in k, "exchange center")
    need(b not in k, "ambient target occupied")
    need(link(k, a) == join(rim(b), factor), "ambient cofaces")
    z = {f for f in k if not a <= f} | join(rim(a), simplex(b), factor)
    need(a not in z and link(z, b) == join(rim(a), factor), "reverse link")
    d = max(map(len, k)) - 1
    need(pure(d, complex_code(d, z)) == z, "exchange purity")
    return z


def interchange(a0, b0, c0, d0, s0, t0, guard=True):
    """Source = bd(A D) * bd B * S * T * bd(C w), with D in exterior."""
    offset = 0
    def take(n):
        nonlocal offset
        offset += n
        return F(range(offset - n, offset))
    a, b, c, d, s, t, w, v = map(take, (a0, b0, c0, d0, s0, t0, 1, 1))
    s, t = rim(s), rim(t)
    l = join(rim(d), t, rim(c | w))
    x = join(rim(a | d), rim(b), s, t, rim(c | w))
    y = replace(x, a, b, join(s, l))
    need(d not in l and d in x and d in y, "unoccupied test")
    if guard and len(d) > 1:
        u = F((min(d),))
        common = join(s, link(l, u))
        x = replace(x, a | u, v, join(rim(b), common))
        y = replace(y, b | u, v, join(rim(a), common))
        d = (d - u) | v
        l = join(rim(d), t, rim(c | w))
        need(replace(x, a, b, join(s, l)) == y, "relabel square")
    elif guard:
        d = v  # Missing vertex absent from L, even when occupied elsewhere.
    lp = replace(l, c, d, t)
    x = replace(x, a | c, d, join(rim(b), s, t))
    y = replace(y, b | c, d, join(rim(a), s, t))
    need(replace(x, a, b, join(s, lp)) == y, "interchange square")


def split(k, e, v):
    if e not in k:
        return k
    need(len(e) == 2 and v not in vertices(k), "edge insertion")
    old = {f for f in k if not e <= f}
    for t in k:
        if e <= t:
            for u in e:
                old.update(simplex((t - {u}) | {v}))
    return old


def delete(k, pair, keep=frozenset()):
    a, b = pair
    need(a and a in k and a < b and len(b) == len(a) + 1, "collapse format")
    need(a not in keep and b not in keep, "protected mark")
    need({t for t in k if a < t} == {b}, "nonfree collapse")
    return k - {a, b}


def collapse(k, trace, keep=frozenset()):
    for pair in trace:
        k = delete(k, pair, keep)
    return k


def split_trace(k, face, pairs, edge, v, events):
    """Move the deleted facet and transport an entire collapse along an edge split."""
    k2 = split(k, edge, v)
    e, q = edge, F((v,))
    a, b = sorted(e)
    new = []
    if e <= face:
        events["facet-hit"] += 1
        target = (face - {a}) | q
        new.append(((face - e) | q, (face - {b}) | q))
    else:
        events["facet-miss"] += 1
        target = face
    old, fresh = k - {face}, k2 - {target}
    fresh = collapse(fresh, new)
    need(fresh == split(old, edge, v), "puncture mismatch")
    for sig, tau in pairs:
        sub = []
        if not e <= tau:
            events["off-coface"] += 1
            sub.append((sig, tau))
        elif e <= sig:
            events["in-free-face"] += 1
            for h in sorted(e):
                sub.append(((sig - {h}) | q, (tau - {h}) | q))
            sub.append(((sig - e) | q, (tau - e) | q))
        else:
            events["other-end"] += 1
            sub.append((sig, sig | q))
            sub.append(((tau - e) | q, (tau - sig.intersection(e)) | q))
        old = delete(old, (sig, tau))
        fresh = collapse(fresh, sub)
        new.extend(sub)
        need(fresh == split(old, edge, v), "prefix mismatch")
    need(len(fresh) == 2 and F() in fresh, "not a point")
    return k2, target, new


def test_relative(k, t, pairs, events):
    v = max(vertices(k)) + 1
    w = v + 1
    protected = join(simplex((w,)), k)
    other = join(simplex((v,)), k)
    source = (protected | other) - {t | {v}}
    names = vertices(collapse(k - {t}, pairs))
    need(len(names) == 1, "apex neighbor")
    sequence = [(u | {v}, z | {v}) for u, z in pairs]
    sequence.append((F((v,)), F((v,) + names)))
    end = collapse(source, sequence, protected)
    need(end == protected, "relative endpoint")
    events["lifted-pair"] += len(sequence)


def main():
    tests = Counter()
    for aa, bb, cc, dd, ss, tt in product((1, 2), (1, 2), (1, 2, 3), (1, 2, 3),
                                           (1, 2), (1, 2)):
        if min(cc, dd) > 1:
            continue  # C against D models a single stellar step or its inverse.
        interchange(aa, bb, cc, dd, ss, tt)
        tests["new-label" if dd == 1 else "outer-subdivision"] += 1
    print("generalized squares", sorted(tests.items()))
    reject("ambient target occupied", lambda: interchange(2, 2, 1, 3, 2, 2, guard=False))
    reject("ambient target occupied", lambda: interchange(1, 1, 2, 1, 1, 1, guard=False))

    events = Counter()
    top = F(range(5))
    k, face = rim(top), top - {0}
    order = sorted(rim(face) - {F()}, key=lambda t: (-len(t), tuple(sorted(t))))
    pairs = [(t, t | {0}) for t in order]
    need(collapse(k - {face}, pairs) == simplex((0,)), "initial cone")
    iters = 0
    for e in combinations(sorted(top), 2):
        k2, t, f = split_trace(k, face, pairs, F(e), 5, events)
        test_relative(k2, t, f, events)
        for g in sorted((tuple(sorted(q)) for q in k2 if len(q) == 2)):
            k3, t2, f2 = split_trace(k2, t, f, F(g), 6, events)
            test_relative(k3, t2, f2, events)
            iters += 1
    print("two consecutive edge splits on punctured boundary of a 4-simplex", iters)
    print("collapse counts", sorted(events.items()))
    reject("protected mark", lambda: delete(k - {face}, pairs[0], {pairs[0][0]}))
    reject("nonfree collapse", lambda: delete(k - {face}, pairs[-1]))
    reject("collapse format", lambda: delete(simplex((0,)), (F(), F((0,)))))
    print("all controls passed")


if __name__ == "__main__":
    main()

