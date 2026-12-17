"""HG-C05. Exact tests of the marker defect and alternating reductions."""
from itertools import product, combinations


def require(b, why):
    if not b:
        raise ArithmeticError(why)


def dot(u, v, p):
    return sum(x*y for x, y in zip(u, v)) % p


def rank(rows, p):
    pivots = {}
    for row in rows:
        w = list(row)
        for i in range(len(w)):
            x = w[i]
            if not x:
                continue
            if i not in pivots:
                a = pow(x, -1, p)
                pivots[i] = [(y*a) % p for y in w]
                break
            w = [(a-x*b) % p for a, b in zip(w, pivots[i])]
    return len(pivots)


def markers():
    p = 3
    allcols = tuple(product(range(p), repeat=4))
    binary = tuple(product(range(2), repeat=4))
    f = (1, 1, 0, 0)
    good = [h for h in binary if dot(h, f, p) == 0]
    sharp = [v for v in allcols if all(dot(h, v, p) == 0 for h in good)]
    require(rank(sharp, p) == 2, "Boolean correction absent")
    for t in ((1, 0, 0, 0), (1, 0, 1, 0)):
        rows = [v for v in allcols if dot(t, v, p) == 0]
        delta = rank([v for v in sharp if all(dot(v, w, p) == 0 for w in rows)], p)
        counts = []
        for b in range(p):
            totals = [v for v in allcols if dot(t, v, p) == b]
            allow = [v for v in totals if all(dot(v, x, p) == 0 for x in sharp)]
            counts.append(len(allow))
            if b == 0 or not delta:
                require(len(allow)*p**2 == len(totals)*p**delta, "marked pairing rank")
        require(counts == ([9, 0, 0] if delta == 1 else [3, 3, 3]), "translated costs")
        print("marker", t, "sharp rank 2, delta", delta, "allowed", *counts, "of", len(rows))
    # Repetitions of the same residual must use the same actual charge.
    two = sum(dot(h, f, p) == 0 and dot(h, f, p) == 0 for h in binary)
    require(two*len(binary) != len(good)**2, "dependent residuals")


def singular_three(p):
    # Each singular space in split rank 3 has a unique reduced echelon basis.
    for piv in combinations(range(6), 3):
        free = [(i, j) for i, x in enumerate(piv) for j in range(x+1, 6) if j not in piv]
        for choices in product(range(p), repeat=len(free)):
            B = [[int(j == x) for j in range(6)] for x in piv]
            for (i, j), x in zip(free, choices):
                B[i][j] = x
            if any(dot(b[:3], b[3:], p) for b in B):
                continue
            if any((dot(x[:3], y[3:], p) + dot(y[:3], x[3:], p)) % p
                   for x, y in combinations(B, 2)):
                continue
            yield B


def points(B, p):
    for coeff in product(range(p), repeat=len(B)):
        yield tuple(dot(col, coeff, p) for col in zip(*B))


def reductions(p):
    D = list(singular_three(p))
    require(len(D) == 2*(1+p)*(1+p*p), "split total")
    bits = tuple(product(range(2), repeat=3))[1:]
    masks = [(x,) for x in bits] + list(combinations(bits, 2))
    checked = broken = parity_changes = 0
    ker = lambda space: 3-rank((z[3:] for z in space), p)
    for B in D:
        orig = ker(B)
        for A in D:
            require((orig-ker(A)-rank(A+B, p)+3) % 2 == 0, "adjacent parity")
        for H in masks:
            m = len(H)
            L = [(0, 0, 0)+h for h in H]
            Bt = list(points(B, p))
            allowed = [z for z in Bt if all(dot(z[:3], h, p) == 0 for h in H)]
            R = [z for z in allowed if rank(H+tuple([z[3:]]), p) == m]
            if rank(B+L, p) != m+3:
                # The projected kernel may shrink nontrivially here.
                broken += 1
                continue
            require(len(allowed) == p**(3-m), "charge rank")
            require(rank(allowed+L, p) == 3, "horizontal injectivity")
            projected = rank([z[:3] for z in R], p)
            require(p**projected == len(R), "vertical multiplicity")
            require((projected + m - orig) % 2 == 0, "compressed parity")
            parity_changes += (projected-orig) % 2
            # A proper core can be used only if it fills every charge.
            C = B[:2]
            images = [[dot(z[:3], h, p) for h in H] for z in C]
            if rank(images, p) == m:
                C0 = [z for z in points(C, p) if all(dot(z[:3], h, p) == 0 for h in H)]
                require(rank(C0, p) == 2-m, "core rank")
                require(rank(allowed+C, p) == 3, "diagram representatives")
                checked += 1
    require(checked and broken and parity_changes, "negative controls")
    print("split", p, "spaces", len(D), "masks", len(masks),
          "core tests", checked, "not injective", broken, "parity changed", parity_changes)


if __name__ == "__main__":
    markers()
    for prime in (2, 3):
        reductions(prime)

