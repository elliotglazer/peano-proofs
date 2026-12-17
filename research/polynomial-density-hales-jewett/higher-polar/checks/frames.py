"""HP-T01. Exact finite checks for the phase and Weyl conventions, §§55,57,59."""

from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("failed exact Weyl comparison")


class K:
    # Encode x+yX as x+p*y, with X^2=X+1 or X^2=-1.
    def __init__(self, p, quadratic, hermitian=False):
        self.p = p
        self.q = q = p**(1 + int(quadratic))
        self.elements = list(range(q))
        self.hermitian = hermitian
        self.binary = p == 2 and not hermitian
        check(not hermitian or quadratic)
        check(not quadratic or p in [2, 3])
        f, g = (1, 1) if p == 2 else (-1, 0)

        def op(a, b):
            y, x = divmod(a, p)
            t, z = divmod(b, p)
            return ((x*z + f*y*t) % p + p*((x*t+y*z+g*y*t) % p))

        self.mul = [[op(i, j) for j in range(q)] for i in range(q)]
        self.add = [[(i % p + j % p) % p + p*((i//p + j//p) % p)
                     for j in range(q)] for i in range(q)]
        self.neg = [row.index(0) for row in self.add]
        self.inv = [0] + [row.index(1) for row in self.mul[1:]]
        self.frob = [self.power(i, p) for i in range(q)]
        self.star = self.frob if hermitian else self.elements
        self.tr = ([self.add[i][self.frob[i]] for i in range(q)]
                   if quadratic else self.elements)
        check(set(self.tr) == set(range(p)))
        self.fixed = [x for x in range(q) if self.star[x] == x]
        self.charges = [1] if hermitian or self.binary else self.elements[1:]
        self.us = ([0] if self.binary else
                   [u for u in self.elements if self.add[u][self.star[u]] == 1])
        check(self.us)
        self.squares = {self.mul[x][x] for x in self.elements}
        check({self.mul[a][self.star[a]] for a in self.elements} ==
              (set(self.fixed) if hermitian else self.squares))

    def power(self, a, j):
        x = 1
        for _ in range(j):
            x = self.mul[x][a]
        return x

    def chi(self, x):
        return 0 if not x else (1 if x in self.squares else -1)

    def qphase(self, c, m, x):
        v = self.mul[c][self.mul[m][self.mul[self.star[x]][x]]]
        if self.hermitian:
            check(v < self.p)
            return v
        return self.tr[v]


def weyl(k):
    # Entries are the exponents on a basis delta at the required input.
    # The check is coefficientwise for each source and output position.
    p, el, st, mul, add, neg = k.p, k.elements, k.star, k.mul, k.add, k.neg
    pairs, exchanges, shears = 0, 0, 0
    bad_trans, bad_trace, bad_mod, bad_shear = 0, 0, 0, 0
    for c, u in product(k.charges, k.us):
        ch = [k.tr[mul[c][x]] for x in el]

        def mphase(a, b, x):
            return ch[add[mul[st[b]][x]][mul[u][mul[st[b]][a]]]]

        def prodcoef(a, b, d, e):
            return (mphase(a, b, 0) + mphase(d, e, a)
                    - mphase(add[a][d], add[b][e], 0)) % p

        for a, b, d, e in product(el, repeat=4):
            v = prodcoef(a, b, d, e)
            w = prodcoef(d, e, a, b)
            bracket = add[mul[st[a]][e]][neg[mul[st[b]][d]]]
            check((v-w-ch[bracket]) % p == 0)
            if k.binary:
                check(v == ch[mul[e][a]])
            else:
                check(v == ch[mul[u][bracket]])
            if k.hermitian:
                bad_trace += v != ch[mul[st[e]][a]]
                bad_mod += ch[bracket] != ch[add[mul[a][e]][neg[mul[b][d]]]]
            x, y = d, e
            left = ch[mul[st[y]][x]] + mphase(a, b, x)
            right = (mphase(b, neg[a], y)
                     + ch[mul[st[add[y][b]]][add[x][a]]])
            corr = ch[mul[b][a]] if k.binary else 0
            check((left - right - corr) % p == 0)
            wrong = (mphase(b, a, y)
                     + ch[mul[st[add[y][b]]][add[x][a]]])
            bad_trans += (left - wrong - corr) % p != 0
            pairs += 1
            exchanges += 1

        for a, b, x, m in product(el, el, el, k.fixed):
            phase = k.qphase
            M = m if k.hermitian else add[m][m]
            out = add[b][neg[mul[M][a]]]
            left = phase(c, m, x)-phase(c, m, add[x][a])+mphase(a, b, x)
            corr = phase(c, m, a) if k.binary else 0
            check((left - mphase(a, out, x)-corr) % p == 0)
            bad_shear += (left - mphase(a, b, x)) % p != 0
            shears += 1

        # Vertical reference delta(0), acted on by the logical translation -d.
        for d, b in product(el, repeat=2):
            support = [x for x in el if add[neg[d]][x] == 0]
            check(support == [d])
            check(mphase(0, b, d) == ch[mul[st[b]][d]])
        if k.binary:
            for a, b in product(el, repeat=2):
                fixes_square = all(
                    prodcoef(mul[t][a], mul[t][b], mul[t][a], mul[t][b]) == 0
                    for t in el)
                check(fixes_square == (mul[b][a] == 0))
    check(bad_shear)
    check(bool(bad_trans) == (p != 2))
    check(bool(bad_trace) == k.hermitian)
    check(bool(bad_mod) == k.hermitian)
    return (pairs, exchanges, shears), (bad_trans, bad_trace, bad_mod, bad_shear)


def cyclo(v):
    return tuple(i-v[-1] for i in v)


def phase_counts(p, exponents):
    hist = [0]*p
    for u in exponents:
        hist[u % p] += 1
    return hist


def product_counts(lhs, rhs):
    p = len(lhs)
    return [sum(lhs[i] * rhs[(j-i) % p] for i in range(p)) for j in range(p)]


def gauss(k):
    p, q, el = k.p, k.q, k.elements
    add, mul, st, neg = k.add, k.mul, k.star, k.neg
    unit = [1]+[0]*(p-1)
    ref = phase_counts(p, (k.qphase(1, 1, x) for x in el))
    odd = not k.binary and not k.hermitian
    if odd:
        check(cyclo(product_counts(ref, ref)) ==
              cyclo([q*k.chi(neg[1])*i for i in unit]))
    if k.hermitian:
        check(cyclo(ref) == cyclo([-p*i for i in unit]))
    checks, wrong_herm, wrong_bin = 0, 0, 0
    for c in k.charges:
        ch = [k.tr[mul[c][x]] for x in el]
        if odd:
            # Numerator in omega_c, with denominator sqrt(q).
            omega = [k.chi(c)*ref[(-j) % p] for j in range(p)]
            check(cyclo(product_counts(omega, omega)) ==
                  cyclo([k.chi(neg[1])*q*i for i in unit]))
        for m, y in product(k.fixed, el):
            v = phase_counts(p, (k.qphase(c, m, x)+ch[mul[st[y]][x]] for x in el))
            if k.binary:
                # For q=2,4 the coefficient of x under trace is sqrt(m).
                target = next(t for t in el if mul[t][t] == m)
                pred = [q if y == target else 0, 0]
                check(cyclo(v) == cyclo(pred))
                wrong_bin += cyclo(v) != cyclo([q if y == 0 else 0, 0])
            elif not m:
                check(cyclo(v) == cyclo([q*int(y == 0)*i for i in unit]))
            else:
                center = mul[k.inv[m if k.hermitian else add[m][m]]][y]
                j = (-k.qphase(c, m, center)) % p
                if k.hermitian:
                    check(cyclo(v) == cyclo([-p*int(i == j) for i in range(p)]))
                    wrong_herm += cyclo(v) != cyclo([p*int(i == j) for i in range(p)])
                else:
                    pred = [k.chi(m)*q*int(i == j) for i in range(p)]
                    check(cyclo(product_counts(omega, v)) == cyclo(pred))
            checks += 1
    # Deliberately invert omega by using its unconjugated numerator.
    if odd:
        w = sum(cyclo(product_counts([k.chi(c)*z for z in ref],
                        phase_counts(p, (k.qphase(c, m, x) for x in el)))) !=
                cyclo([q*k.chi(m)] + [0]*(p-1))
                for c, m in product(k.charges, k.fixed[1:]))
        check(bool(w) == (k.chi(neg[1]) == -1))
    else:
        w = 0
    return checks, (w, wrong_herm, wrong_bin)


def main():
    print("HP-T01 exact Weyl products / Fourier labels / shears / Gauss sums")
    print("controls A exchange sign, omit u, omit involution, omit shear or binary sign")
    print("controls B reverse omega, omit Hermitian sign, drop binary affine shift")
    for p, f, h in [(2,0,0),(2,1,0),(3,0,0),(5,0,0),(3,1,0),(2,1,1),(3,1,1)]:
        k = K(p, bool(f), bool(h))
        counts, wrong = weyl(k)
        n, wrong2 = gauss(k)
        label = "hermitian" if h else ("binary" if p == 2 else "symmetric")
        print("q=%d %s %s controls A%s B%s" %
              (k.q, label, counts+(n,), wrong, wrong2))


if __name__ == "__main__":
    main()
