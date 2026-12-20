"""Exact numerical subcalculations for the uniform abc manuscript, Python 3.11+.

The polynomial variable in growth() is N-2. A coefficientwise
nonnegative difference proves the step for all N >= 2. No tower,
tensor, Witt ring or maximizing triple is enumerated here.
"""
from dataclasses import dataclass, replace
from fractions import Fraction as F
from math import comb, factorial


def require(ok, point):
    if not ok:
        raise ValueError(point)


@dataclass(frozen=True)
class Inputs:
    contact: int = 99       # numerator with denominator 100
    extra: F = F(1, 200)    # in units of tau
    offset: int = 590
    slope: int = 168
    lower_log: F = F(69, 100)
    upper_log: F = F(7, 10)
    count_cost: F = F(67, 25)
    taylor_gap: F = F(1, 4)
    rank_power: int = 24
    site_loss: int = 16


def growth(coeffs, start, factor, name):
    # coeffs[j] is the coefficient of x^j at x=N-2, before translating x to x+1.
    require(coeffs[0] <= start, name + ' base')
    difference = tuple(factor * a - sum(comb(j, i) * b
                                       for j, b in enumerate(coeffs) if j >= i)
                       for i, a in enumerate(coeffs))
    require(min(difference) >= 0, name + ' step')
    return difference


def S(x):
    return sum(x**j / factorial(j) for j in range(8))


def calculations(c=Inputs()):
    s0 = 2**8
    tau0 = 600 * s0**2
    results = []

    require(S(c.lower_log) + 2 * c.lower_log**8 / factorial(8) < 2 < S(c.upper_log),
            'log two')
    require(S(F(11, 10)) > 3 and F(174, 1000) * S(F(7, 4)) > 1 and
            1 / S(F(1, 6)) + 1 / S(F(188, 100)) < 1, 'tail estimates')
    require(F(s0 - 1, 2*s0) + F(7, 6) - F(11, 10) > F(56, 100), 'harmonic')
    base = F(7, 4) + F(1, 2) - F(56, 100) + 3 * F(174, 1000) * F(188, 100)
    loss = 4 + 3 * F(174, 1000) * 6
    slack = c.count_cost - base - loss / tau0  # P >= 1, t >= tau >= tau0
    require(slack > 0, 'weighted surplus')
    results.append('Count: tau >= %s, surplus in units of tau*P at least %s.' %
                   (tau0, slack))

    require(F(7, 4) + F(1, tau0) < 8*(1-c.upper_log), 'ceiling')
    require(600 * c.count_cost / 2 == 804, 'integral degree')
    deg = growth([600*8 + 804, 2400], s0*s0, 256, 'degree')
    elim = growth([3+20*2, 20], F(s0, 3), 16, 'eliminant')
    val = growth([240, 240, 60], s0, 16, 'prime groups')
    results.append('Growth coefficients in N-2: degree %s, eliminant %s, grouping %s.' %
                   (deg, elim, val))
    require(s0**2 > 6*s0+8 and 6*s0**3 <= 2**s0 and
            (s0+1)**3 <= 2*s0**3, 'slot estimates')
    require(12*s0**6 < 2**(s0*s0) and (s0+1)**6 < 2*s0**6, 'group degrees')

    require((27 + F(9, s0)) / 600 < F(47, 1000), 'derivative cost')
    gain = F(c.contact, 100)
    constant = 4 * gain * c.lower_log - F(47, 1000)
    remainder = gain * F(7, 4) - F(2, 5)
    room = constant - c.count_cost - c.extra
    require(room > 0 and remainder > 0, 'contact gain')
    require(c.extra * tau0 > 2, 'digit cost')
    require(0 < c.taylor_gap < F(1, 3), 'row saving')
    results.append('Contact: constant %s, coefficient of 1/N %s, reserve %s.' %
                   (constant, remainder, room))

    # R, B and RB are powers of two. Record exponent pairs (intercept,slope).
    R = (80, 6*4)
    B = (c.rank_power + 6*R[0], 6*R[1])
    RB = tuple(a+b for a, b in zip(R, B))
    require(c.slope == RB[1] and c.offset == RB[0]+6, 'tower exponent')
    require(3*20 + 3 < 2**6, 'height slack')
    require(c.offset + 2*c.slope == 926 and c.offset + 3*c.slope == 1094,
            'endpoint indices')
    results.append('Height: log2(RB) = %s + %s*N, indices 926 and 1094 at N=2,3.' % RB)

    # Envelope after cancelling the displayed powers of s, R and n.
    require(max(4*10**17*128, 10**17*128, 110) < 2**80, 'mask and dimension')
    require(6 * 200**2 <= 2**18, 'detour')
    lower = 85 * F(2)**(c.rank_power-18) - c.site_loss
    require(lower > 1 and c.site_loss >= 9+4+2+1, 'comparison')
    require((1-F(1,50))-F(2,50)-F(9,10) >= F(2,50),
            'Koszul loss at cap two and above')
    results.append('Price: Gamma/(n*R^2) >= %s.' % lower)

    # At M=ceil(99*N/100) and N=1+ceil(v/u) respectively.
    require(2*c.contact > 100 and 0 < c.contact < 100, 'reindex')
    # Expand (100N-contact)(v+u)-100Nv in the ordered monomials Nu,u,v.
    left = (100, -c.contact, -c.contact)
    right = (100-c.contact+c.contact, -c.contact, -c.contact)
    require(left == right and 100-c.contact == 1, 'maximizer')
    results.append('Maximum: excess exponent Nu + 99*((N-1)u-v).')
    return results


def negative_tests():
    tests = [
        (dict(lower_log=F(7, 10)), 'log two'),
        (dict(count_cost=F(267, 100)), 'weighted surplus'),
        (dict(contact=98), 'contact gain'),
        (dict(extra=F(3, 100)), 'contact gain'),
        (dict(extra=F(1, 600*256**2)), 'digit cost'),
        (dict(taylor_gap=F(1, 3)), 'row saving'),
        (dict(slope=167), 'tower exponent'),
        (dict(offset=589), 'tower exponent'),
        (dict(site_loss=5440), 'comparison'),
    ]
    for changed, expected in tests:
        try:
            calculations(replace(Inputs(), **changed))
        except ValueError as error:
            require(str(error) == expected, 'wrong rejection: %s' % changed)
        else:
            raise ValueError('missed altered value: %s' % changed)
    return len(tests)


def report():
    return '\n'.join(calculations() + ['Rejected %d altered inputs.' % negative_tests()]) + '\n'


if __name__ == '__main__':
    print(report(), end='')
