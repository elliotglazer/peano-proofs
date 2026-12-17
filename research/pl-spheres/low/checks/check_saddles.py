"""Finite diagnostics for co:schonflies, not a proof for arbitrary PL links."""
from collections import Counter
from functools import lru_cache


def require(p):
    if not p:
        raise ValueError("inconsistent disk surgery")


def matchings(v):
    if not v:
        yield ()
        return
    for j in range(1, len(v), 2):
        for left in matchings(v[1:j]):
            for right in matchings(v[j+1:]):
                yield ((v[0], v[j]),) + left + right


def partner(m):
    p = [None] * (2 * len(m))
    for i, j in m:
        p[i], p[j] = j, i
    return tuple(p)


def walk(p, q, active):
    seen = set()
    i = active[0]
    for k in range(len(active)):
        if i in seen:
            return False
        seen.add(i)
        i = (p if k % 2 == 0 else q)[i]
    return i == active[0] and seen == set(active)


@lru_cache(None)
def regions(p):
    # Ray from gap i (i to i+1 counterclockwise) to the gap before 0.
    # Its crossed chord set determines its disk in the matching complement.
    classes = {}
    out = []
    for i in range(len(p)):
        crossed = tuple(u for u, v in enumerate(p) if u <= i < v)
        out.append(classes.setdefault(crossed, len(classes)))
    require(len(classes) == len(p)//2 + 1)
    return tuple(out)


def trace(p, q, active, history, stats):
    require(walk(p, q, active))
    if len(active) == 2:
        require(p == q)
        require(len(set(history)) == 2)
        require(all(history[i] == history[i % 2] for i in range(len(p))))
        stats["histories"] += 1
        return
    choices = 0
    for ix, i in enumerate(active):
        j = active[(ix + 1) % len(active)]
        if q[i] != j:
            continue
        choices += 1
        a, b = p[i], p[j]
        require(len({i, j, a, b}) == 4)
        v = list(p)
        v[i], v[j], v[a], v[b] = j, i, b, a
        r = tuple(v)
        # Work on the full rim including intervals with inactive endpoints.
        old, new = regions(p), regions(r)
        require(old[i] == old[j-1] and old[i-1] != old[j])
        require(new[i] != new[i-1] and new[i-1] == new[j])
        # Add the next band by pulling back its equalities on the actual
        # rim intervals. It must merge two different space components.
        labels = list(history)
        for s in set(new):
            ids = {labels[z] for z, group in enumerate(new) if group == s}
            labels = [min(ids) if c in ids else c for c in labels]
        require(history[i-1] != history[j] and labels[i-1] == labels[j])
        require(len(set(labels)) == len(set(history)) - 1)
        stats["bridges"] += 1
        trace(r, q, tuple(z for z in active if z not in (i, j)), labels, stats)
    require(choices > 0)


def main():
    print("co:schonflies   all ordered rim matchings, all adjacent-pair choices")
    print("k   one-cycle   excluded   partial bridges   completed histories")
    for k in range(1, 7):
        active = tuple(range(2*k))
        all_pairs = [partner(x) for x in matchings(active)]
        stats = Counter()
        for p in all_pairs:
            for q in all_pairs:
                if not walk(p, q, active):
                    stats["excluded"] += 1
                    continue
                stats["cycle"] += 1
                trace(p, q, active, regions(p), stats)
        print(k, stats["cycle"], stats["excluded"], stats["bridges"],
              stats["histories"])
    for bad in ((2, 3, 0, 1), (3, 4, 5, 0, 1, 2)):
        try:
            regions(bad)
        except ValueError:
            continue
        raise ValueError("crossing negative control accepted")
    print("two crossing controls excluded by the disk-region count")


if __name__ == "__main__":
    main()
