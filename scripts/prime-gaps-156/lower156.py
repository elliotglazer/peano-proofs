"""One elementary integral of the strict-positivity criterion.

A term in dimension d is a polynomial times exp(a) divided by the
product of the b's on a subpolytope of [0,1]^d. Affine forms are
(constant, x_1 coefficient, ..., x_d coefficient). Each inequality
is a pair (affine form, strict) requiring it to be > 0 or >= 0.
Each denominator is paired with a positive rational lower cutoff.
All arithmetic is rational. The examples do not evaluate the full
integral for the 34 shifts.
"""
from fractions import Fraction as Q
from itertools import product
from math import ceil, factorial, prod

if not __debug__:
    raise RuntimeError("Assertions are required. Run without -O.")


def lin(a, x):
    return a[0] + sum(t*y for t, y in zip(a[1:], x, strict=True))


def rat(x):
    assert type(x) is int or isinstance(x, Q)
    return Q(x)


def constants(poly, a, denominators=(), constraints=()):
    assert len(a) >= 1
    d = len(a)-1
    def form(t):
        assert len(t) == d+1
        return tuple(map(rat, t))
    a = form(a)
    den = [(form(b), rat(c)) for b, c in denominators]
    assert all(c > 0 for b, c in den)
    tests = [(form(b), flag) for b, flag in constraints]
    assert all(type(flag) is bool for b, flag in tests)
    for b, c in den:
        tests.append(((b[0]-c,)+b[1:], False))
    terms = [(powers, rat(v)) for powers, v in poly.items()]
    for powers, _ in terms:
        assert len(powers) == d and all(type(n) is int and n >= 0 for n in powers)
    p = sum(abs(v) for _, v in terms)
    dp = sum(abs(v)*sum(ex) for ex, v in terms)
    A = sum(map(abs, a))
    C = Q(3**ceil(A))/prod(c for b, c in den)
    B = C*p
    L = C*(dp+p*(A+sum(sum(map(abs, b[1:]))/c for b, c in den)))
    return d, a, A, den, tests, terms, B, L


def envelope(*term):
    d, a, A, den, tests, terms, B, L = constants(*term)
    return 2*L+4*B*d*len(tests)+B*3**ceil(2*A)


def index(terms, precision):
    """The binary length of 1+ceil(precision*total envelope)."""
    assert type(precision) is int and precision > 0
    E = sum(envelope(*term) for term in terms)
    return (1+ceil(precision*E)).bit_length()


def bound(m, poly, a, denominators=(), constraints=()):
    assert type(m) is int and m >= 0
    M = 1 << m
    d, a, A, den, tests, terms, B, L = constants(poly, a, denominators, constraints)
    error = L/M + B*A**(m+1)/factorial(m+1)
    scaled = [(b, flag, sum(map(abs, b[1:]))/(2*M)) for b, flag in tests]
    lower = upper = Q(0)
    for cell in product(range(M), repeat=d):
        z = tuple(Q(2*i+1, 2*M) for i in cell)
        uncertain = False
        for f, strict, radius in scaled:
            v = lin(f, z)
            if v+radius < 0 or (strict and v+radius == 0):
                break
            if v-radius < 0 or (strict and v-radius == 0):
                uncertain = True
        else:
            if uncertain:
                lower -= B
                upper += B
            else:
                value = sum(v*prod(t**n for t, n in zip(z, ex, strict=True))
                            for ex, v in terms)
                u = lin(a, z)
                taylor = sum(u**i/factorial(i) for i in range(m+1))
                approx = value*taylor/prod(lin(b, z) for b, c in den)
                lower += approx-error
                upper += approx+error
    assert lower <= upper
    return lower/M**d, upper/M**d


def whole_mesh():
    """Check the integer inequalities in the fixed-index estimate of §15.2."""
    Y, delta = Q(".2866"), Q(".000002")
    cap = Y//delta
    assert cap == 143300 and cap+1 < 2**18 and 2*cap < 2**19
    assert 2*cap+35 < 300000 and 2*cap+68*5+34 < 300000
    tests = 2*(cap+1)*34*16 + 2*cap*64 + 2*34*28*575 + 10**6
    assert tests < 2**28
    assert tests+36*35+38*cap+10000 < 2**29
    assert 1+164*4/Y < 2300 and 68*7*4 < 2**12
    assert 24*2300*Q("1.4")*4*5**3 < 2**32
    assert 10+10**4*(4*34+1) < 2**24
    assert 1/Q(".006")**2*1000 < 2**32
    assert Q(".012167617920776337")/(34*Y/3477)<5
    # At most 68 shape factors, 34 site weights, two radial pieces,
    # 64 bits for remaining scalar multipliers and 10 for degree.
    assert 68*4+34*2+2<2**10
    assert 32*(68+34)+2*24+64+10 < 10000
    assert 1/delta < 2**19
    logC=2*2**12+19*300000
    assert logC<6000000
    # Divide a summand of (15.3) by 2**(6000000+10000).
    ratio=2*(1+2**12+300000*2**12*2**19)+4*300000*tests+3**(2*2**12)
    assert 6000000+10000+ratio.bit_length() < 7000000
    assert 2**29+7000000+17 < 2**30 and 10**5 < 2**17
    print("Whole integral: at most",cap,"parts per side, below 300000 variables")
    print("Fixed mesh index",2**30,"absolute error below 1e-5 by the envelope")


def examples():
    # The two decisions for an identical wall, as can arise after substitution.
    for strict in (True, False):
        interval = bound(0, {(): -7}, (0,), constraints=[((0,), strict)])
        assert interval == ((0, 0) if strict else (-7, -7))
    # A polynomial on a triangle with a negative part. Integral x-y-1/3.
    lo, hi = bound(5, {(1,0): 1, (0,1): -1, (0,0): -Q(1,3)}, (0,0,0),
                   constraints=[((1,-1,-1), False)])
    assert lo <= -Q(1,6) <= hi
    # A Taylor exponential with a reciprocal. Its integrand is the
    # negative derivative of exp(-x)/(1+x), so the integral is 1-1/(2e).
    lo, hi = bound(10, {(0,): 2, (1,): 1}, (0,-1), [((1,1), 1)]*2)
    e = sum(Q(1, factorial(i)) for i in range(16))
    assert lo < 1-1/(2*e) <= 1-1/(2*(e+Q(2, factorial(16)))) < hi
    assert lo > Q(3,4) and hi-lo < Q(1,10)
    # The denominator would be zero outside the admitted range.
    lo, hi = bound(9, {(1,): 1}, (0,0), [((0,1), Q(1,2))])
    assert lo <= Q(1,2) <= hi and hi-lo < Q(1,20)
    try:
        bound(0, {(0,): 1}, (0,0), [((0,1), 0)])
    except AssertionError:
        pass
    else:
        raise AssertionError("Accepted zero cutoff")
    print("Elementary lower-sum examples and the zero-cutoff rejection passed")
    # Include one strict constant and one cut meeting a grid face.
    terms = [({(): -1}, (0,), (), [((0,), True)]),
             ({(1,): 1}, (0,0), [((0,1), Q(1,2))])]
    m = index(terms, 8)
    E = sum(envelope(*t) for t in terms)
    assert E/(1 << m)<Q(1,8)
    intervals = [bound(m,*t) for t in terms]
    lo,hi = map(sum,zip(*intervals))
    assert lo<=Q(1,2)<=hi and hi-lo<=E/(1 << m)
    # Test the Taylor part and addition of envelopes without a large grid.
    terms = [({(): 3}, (-1,)), ({(): -2}, (-3,))]
    m = index(terms, 10**5)
    lo,hi = map(sum,zip(*(bound(m,*t) for t in terms)))
    E = sum(envelope(*t) for t in terms)
    assert lo>1 and hi-lo<=E/(1 << m)<Q(1,10**5)
    print("Binary-length mesh index passed on a cut and a signed exponential sum")


if __name__ == "__main__":
    examples()
    whole_mesh()
