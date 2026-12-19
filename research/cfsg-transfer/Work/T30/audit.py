"""Supplementary examples and direct textual input inventory for T30."""

import argparse
import hashlib
import itertools
import operator
import re
from functools import reduce
from pathlib import Path
from urllib.parse import unquote


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SNAPSHOT = HERE / "Inputs.sha256"


def check(value, detail):
    if not value:
        raise AssertionError(detail)


def compose(g, h):
    return tuple(g[i] for i in h)


def inverse(g):
    return tuple(g.index(i) for i in range(len(g)))


def table(points):
    index = {v: i for i, v in enumerate(points)}
    return tuple(tuple(index[compose(g, h)] for h in points) for g in points)


def test_transport():
    points = tuple(itertools.permutations(range(3)))
    product = table(points)
    generators = (points.index((1, 2, 0)), points.index((1, 0, 2)))
    signs = generators + tuple(points.index(inverse(points[a])) for a in generators)
    old = {(g, c): product[g][a] for g in range(6) for c, a in enumerate(signs)}
    labels = mismatches = 0
    for tail in itertools.permutations(range(1, 6)):
        theta = (0,) + tail
        inv = inverse(theta)
        new = table(tuple(points[i] for i in theta))
        for g, c in old:
            want = inv[old[theta[g], c]]
            a = inv[signs[c]]
            check(new[g][a] == want, "right transition did not transport")
            mismatches += new[a][g] != want
        labels += 1
    check(labels == 120 and mismatches > 0, "left/right sensitivity")
    print("transport", labels, "labelings", len(old), "signed edges each",
          mismatches, "wrong-side mismatches")


def sections(product):
    def closed(h):
        return 0 in h and all(product[x][y] in h for x in h for y in h)

    for word in itertools.product(range(3), repeat=len(product)):
        u = {i for i, j in enumerate(word) if j}
        v = {i for i, j in enumerate(word) if j == 2}
        if not (closed(u) and closed(v)):
            continue
        cosets = {x: frozenset(product[x][y] for y in v) for x in u}
        if any(cosets[x] != {product[y][x] for y in v} for x in u):
            continue
        reps = sorted(set(min(c) for c in cosets.values()))
        image = {x: reps.index(min(c)) for x, c in cosets.items()}
        quotient = tuple(tuple(image[product[x][y]] for y in reps) for x in reps)
        yield u, v, image, quotient


def test_sections():
    points = tuple(itertools.permutations(range(3)))
    product = table(points)
    all_sections = list(sections(product))
    lookup = {(frozenset(u), frozenset(v)): (image, quotient)
              for u, v, image, quotient in all_sections}
    check(len(lookup) == len(all_sections), "duplicate ternary pair")
    nested = proper = 0
    for u, v, image, quotient in all_sections:
        for b, d, second, result in sections(quotient):
            w = frozenset(i for i in u if image[i] in b)
            z = frozenset(i for i in u if image[i] in d)
            lift, direct = lookup[w, z]
            theta = {lift[i]: second[image[i]] for i in w}
            check(len(set(theta.values())) == len(direct) == len(result),
                  "preimage cardinality")
            check(all(theta[lift[i]] == second[image[i]] for i in w),
                  "preimage map")
            check(all(theta[direct[i][j]] == result[theta[i]][theta[j]]
                      for i in theta for j in theta), "section multiplication")
            nested += 1
            if len(b) < len(quotient):
                check(2 * len(result) <= len(quotient), "halving")
                proper += 1
    transposition = points.index((1, 0, 2))
    check((frozenset(range(6)), frozenset([0, transposition])) not in lookup,
          "nonnormal subgroup accepted")
    check(any(len(q) > 1 and 2 * len(q) > 6 for _, _, _, q in all_sections),
          "missing equality case")
    print("sections", len(all_sections), "of", 3 ** 6, "ternary words",
          nested, "nested", proper, "proper upper subgroups")


def test_dihedral():
    odd = even = 0
    for order in range(2, 97):
        # Rotation powers multiplying a fixed reflection.
        conjugates = lambda a: {(a + 2 * i) % order for i in range(order)}
        x = conjugates(0)
        y = conjugates(1)
        if order % 2:
            check(1 in x, "odd product")
            odd += 1
        else:
            d = order // 2
            wanted = (x, y) if d % 2 == 0 else (y, x)
            check(d in wanted[0] and (d + 1) % order in wanted[1],
                  "dihedral half-turn")
            check(d not in wanted[1], "parity swap negative control")
            even += 1
    print("dihedral", odd, "odd orders", even, "even orders")

def test_forms():
    vectors = range(8)
    maps = []
    for columns in itertools.product(vectors, repeat=3):
        u = tuple(reduce(operator.xor,
                         (c for i, c in enumerate(columns) if e >> i & 1), 0)
                  for e in vectors)
        if len(set(u)) == 8:
            maps.append(u)
    counts = {"premises": 0, "odd": 0, "even_violation": 0}
    for bits in range(1, 8):
        pairs = list(itertools.combinations(range(3), 2))

        def form(x, y):
            return sum(((x >> a & 1) * (y >> b & 1)
                        + (x >> b & 1) * (y >> a & 1))
                       for i, (a, b) in enumerate(pairs) if bits >> i & 1) % 2

        radical = {e for e in vectors if all(not form(e, h) for h in vectors)}
        for u in maps:
            if any(form(u[x], u[y]) != form(x, y) for x in vectors for y in vectors):
                continue
            if any(form(e, u[e]) for e in vectors):
                continue
            counts["premises"] += 1
            check(all((u[u[e]] ^ e) in radical for e in vectors), "polarization")
            w = tuple(vectors)
            for k in range(1, 169):
                w = compose(u, w)
                if w == tuple(vectors):
                    break
            else:
                raise AssertionError("failed order bound")
            if k % 2:
                counts["odd"] += 1
                check(all((u[e] ^ e) in radical for e in vectors), "odd order")
            if k == 2 and u != tuple(vectors):
                counts["even_violation"] += 1
    check(len(maps) == 168 and counts["even_violation"] > 0,
          "order-two negative control")
    print("alternating forms", len(maps) * 7, "tests",
          counts["premises"], "with premises", counts["odd"], "odd",
          counts["even_violation"], "nontrivial involutions")


def test_signs():
    # Negative spaces are normalized by the requirement to fix a five-space.
    triples = tuple(itertools.combinations(range(8), 3))
    bad = possible = 0
    for negative in triples:
        u = set(negative)
        for mask in range(1, 255):
            a = {i for i in range(8) if mask >> i & 1}
            if not a < u:
                continue
            bad += 1
            complement = set(range(8)) - (u - a)
            check(len(complement) >= 6 and a < complement, "exceptional sign")
            possible += (not a.intersection(complement) or complement <= a)
    check(bad == 336 and not possible, "3+5 support test")
    print("exceptional sign", bad, "proper nonempty supports", possible, "scalar")


def linked_inputs():
    sources = {}
    tasks = set()
    total = 0
    for source in sorted(HERE.glob("*.md")):
        body = source.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^()\s]+)\)", body):
            if link.startswith(("http://", "https://")):
                continue
            dest, _, anchor = link.partition("#")
            target = (source.parent / unquote(dest)).resolve() if dest else source
            check(REPO in target.parents, f"{source.name} link escapes repository")
            check(target.is_file(), f"{source.name} missing {dest}")
            lines = re.fullmatch(r"L(\d+)(?:-L?(\d+))?", anchor)
            if lines:
                start, end = (int(x) if x else 0 for x in lines.groups())
                check(0 < start <= (end or start)
                      <= len(target.read_text(encoding="utf-8").splitlines()),
                      f"{source.name} line range {link}")
            if HERE not in target.parents:
                path = target.relative_to(REPO).as_posix()
                data = target.read_bytes().replace(b"\r\n", b"\n")
                sources[path] = hashlib.sha256(data).hexdigest()
                match = re.search(r"/Work/T([0-9]{2})/", path)
                if match:
                    tasks.add(int(match[1]))
            total += 1
    check(tasks == set(range(1, 30)), "missing row in ledger references")
    return total, tasks, sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--inputs", action="store_true",
                      help="print a digest list of current direct textual inputs")
    mode.add_argument("--compare", action="store_true",
                      help="compare current direct inputs with Inputs.sha256")
    args = parser.parse_args()
    total, tasks, sources = linked_inputs()
    if args.inputs:
        for path in sorted(sources):
            print(sources[path], path, sep="  ")
    elif args.compare:
        old = {path: digest for digest, path in
               (line.split("  ", 1) for line in SNAPSHOT.read_text("utf-8").splitlines())}
        changed = sorted(p for p in old.keys() | sources.keys()
                         if old.get(p) != sources.get(p))
        for path in changed:
            print("changed" if path in old and path in sources else
                  "new" if path in sources else "removed", path)
        print("different inputs", len(changed))
        raise SystemExit(int(bool(changed)))
    else:
        test_transport()
        test_sections()
        test_dihedral()
        test_forms()
        test_signs()
        print("local links", total, "external inputs", len(sources),
              "other numbered rows", len(tasks))


if __name__ == "__main__":
    main()
