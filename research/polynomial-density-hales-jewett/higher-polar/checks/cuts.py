"""HP-T03. Exact checks for transverse and nontransverse translations in §55."""

from itertools import product
from pathlib import Path
from runpy import run_path

s = run_path(str(Path(__file__).with_name("states.py")))
K, check, rr, forms = (s[x] for x in ("K", "check", "rr", "forms"))
f = s["frames"]
cyclo, phase_counts, product_counts = (f[x] for x in ("cyclo", "phase_counts", "product_counts"))


def quad(k, m, t):
    add, mul = k.add, k.mul
    v = 0
    for i, xi in enumerate(t):
        for j, xj in enumerate(t):
            if k.binary and j <= i:
                continue
            v = add[v][mul[mul[k.star[xi]][m[i][j]]][xj]]
    return v


def numerator(k, c):
    # omega_c with denominator sqrt(q), used only at odd q in symmetric type.
    return phase_counts(k.p, (-k.qphase(c, 1, x) for x in k.elements))


def orbit(k, d, a, r, m, b):
    el, p, q = k.elements, k.p, k.q
    # Translation dimension d, support includes the first a translations
    # and the r untouched coordinates, with zeros on the other d-a.
    # Codimension s'=s-d+2a-b=a-b, s=d-a.
    xt = list(product(el, repeat=a))
    zr = list(product(el, repeat=r))
    phases = [[quad(k, m, x+z) for x in xt] for z in zr]
    corrections = list(product(el, repeat=a)) if k.binary else [()]
    saw_failure = False
    for corr in corrections:
        linear = [sum(k.tr[k.mul[u][v]] for u,v in zip(corr,x)) % p for x in xt]
        signs = set()
        for c in k.charges:
            active = 0
            for iz, row in enumerate(phases):
                entries = [(t if k.hermitian else k.tr[k.mul[c][t]]) + l
                           for t,l in zip(row,linear)]
                v = phase_counts(p, entries)
                v2 = product_counts(v, [v[-i % p] for i in range(p)])
                val = cyclo(v2)
                if not any(val):
                    check(k.binary or iz)
                    continue
                check(val == (q**(2*a-b),)+(0,)*(p-1))
                active += 1
                if iz == 0 and not k.binary:
                    if k.hermitian:
                        check(cyclo(v) == ((-1)**b * k.p**(2*a-b),)+(0,)*(p-1))
                    else:
                        for _ in range(b):
                            v = product_counts(v, numerator(k, c))
                        check(cyclo(v) in [(z*q**a,)+(0,)*(p-1) for z in [-1,1]])
                        signs.add(cyclo(v)[0])
            # For a probability-norm-one line the output norm squared is
            # active * q^(a-b) / q^r.
            saw_failure |= active*q**(a-b) != q**r
        check(len(signs) <= 1)
    return len(corrections), saw_failure


def trial(k, d, r):
    cuts, drop, flips = 0, 0, 0
    for a in range(d+1):
        for m in forms(k, a+r):
            b = len(rr(k, [row[:a] for row in m[:a]])[0])
            trans = len(rr(k, m[:a])[0]) == a
            n, failure = orbit(k, d, a, r, m, b)
            check(failure != trans)
            if not trans:
                drop += 1
                continue
            if k.binary:
                check(b % 2 == 0)
                flips += n * int((d-a-(a-b)) % 2 != 0)
            cuts += n
    if k.binary:
        check(flips == (cuts if d == 1 else 0))
    return cuts, drop, flips


def main():
    print("HP-T03 supports and exact phases under translation averages")
    print("format (transverse signed cuts, excluded forms failing norm, binary parity flips)")
    for p, f, h, r in [(2,0,0,2),(2,1,0,1),(3,0,0,1),(5,0,0,0),
                       (3,1,0,0),(2,1,1,1),(3,1,1,0)]:
        k = K(p, bool(f), bool(h))
        label = "hermitian" if h else ("binary" if p == 2 else "symmetric")
        result = trial(k, 2, r)
        control = " single=%s" % (trial(k, 1, r),) if k.binary else ""
        print("q=%d %s r=%d double=%s%s" % (k.q,label,r,result,control))


if __name__ == "__main__":
    main()
