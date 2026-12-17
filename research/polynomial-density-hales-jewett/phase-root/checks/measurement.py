"""Small exact tests for §§3 and 5 of the sharp counts paper.

All complex numbers are pairs of integers. A local input letter a encodes
all of the physical bits on that support, so the two constant letters
are 0 and size-1. Integer effects store four or eight times a matrix.
The common score denominator for the two-score measurement is 2.
For the four-score case it is 1. No random samples and no files.
"""
from collections import defaultdict
from itertools import product
from math import prod
import sys


def check(ok, code):
    if not ok:
        raise ValueError(code)


def reject(code, f, *args):
    try:
        f(*args)
    except ValueError as e:
        if str(e) == code:
            return
        raise
    raise ValueError('accepted faulty ' + code)


def conj(z):
    return (z[0], -z[1])


def mul(z, w):
    x, y = z
    u, v = w
    return (x*u-y*v, x*v+y*u)


def scalar(t, z):
    return (t*z[0], t*z[1])


def add(z, w):
    return (z[0]+w[0], z[1]+w[1])


def norm(z):
    return z[0]**2+z[1]**2


def total(a):
    x, y = 0, 0
    for u, v in a:
        x += u
        y += v
    return x, y


ZERO = (0, 0)
ONE = (1, 0)
UNITS = (ONE, (-1, 0), (0, 1), (0, -1))


def kernel(x, y):
    def F(x):
        a, b, c = x
        if (a+2*b+3*c) % 5 == 3:
            return ZERO
        return UNITS[(a+2*b+3*c+a*b+a*c+b*c) % 4]
    return mul(conj(F(x)), F(y))


def local(size, four):
    last = size-1
    effects = []
    scores = []
    for z in UNITS:
        effects.append([(0, 0, ONE), (last, last, ONE),
                        (0, last, conj(z)), (last, 0, z)])
        T = scalar(2, z)
        scores.append((ZERO, T, conj(T), ZERO) if four else (T, ONE))
    if four:
        for i, a in enumerate([0, last]):
            effects.append([(a, a, (4, 0))])
            scores.append(tuple((2, 0) if j == 3*i else ZERO for j in range(4)))
    base = 8 if four else 4
    effects.append([(a, a, (base, 0)) for a in range(1, last)])
    scores.append((ZERO,)*(4 if four else 2))
    for x, y in product(range(size), repeat=2):
        check(total(v for P in effects for i, j, v in P if (i,j) == (x,y)) ==
              ((base,0) if x == y else ZERO), 'identity')
    return effects, scores


def matrix_sum(choices):
    result = ZERO
    for triple in product(*choices):
        x, y, z = zip(*triple)
        term = kernel(x, y)
        for v in z:
            term = mul(term, v)
        result = add(result, term)
    return result


def experiment(sizes, four):
    base = 8 if four else 4
    effects, scores = zip(*(local(s, four) for s in sizes))
    masses = {}
    for outcomes in product(*(range(len(seq)) for seq in effects)):
        mass = matrix_sum([P[i] for P, i in zip(effects, outcomes)])
        check(mass[1] == 0 and mass[0] >= 0, 'positivity')
        masses[outcomes] = mass[0]
    trace = total(kernel(x, x) for x in product(*(range(s) for s in sizes)))
    check(0 < trace[0] < prod(sizes), 'variable diagonal')
    check(sum(masses.values()) == base**3 * trace[0], 'normalization')
    if sizes[2] > 2:
        no_star = sum(v for u,v in masses.items() if u[2] < len(scores[2])-1)
        check(no_star < base**3 * trace[0], 'residual seen')
    return masses, scores


def conditional(masses, scores, four):
    checked = 0
    for i in range(3):
        other = [j for j in range(3) if i != j]
        for use in product([0, 1], repeat=2):
            groups = defaultdict(list)
            for u, weight in masses.items():
                if weight:
                    key = tuple(u[j] for bit, j in zip(use, other) if bit)
                    groups[key].append((weight, scores[i][u[i]]))
            for group in groups.values():
                p = sum(w for w, _ in group)
                entries = [total(scalar(w, z[j]) for w,z in group)
                           for j in range(4 if four else 2)]
                if four:
                    a,b,c,d = entries
                    check(a[1] == d[1] == 0 and min(a[0],d[0]) >= 0 and
                          a[0]+d[0] <= p and b == conj(c) and
                          norm(b) <= a[0]*d[0], 'conditional matrix')
                else:
                    z,w = entries
                    check(w[1] == 0 and 0 <= w[0] <= p and norm(z) <= w[0]**2,
                          'conditional disk')
                checked += 1
    return checked


def insertion(sizes, masses, scores, four, reverse=False):
    identities = 0
    nonreal = 0
    for test in product(range(4 if four else 2), repeat=3):
        result = ZERO
        for u, mass in masses.items():
            term = (mass, 0)
            for i,t in enumerate(test):
                term = mul(term, scores[i][u[i]][t])
            result = add(result, conj(term) if reverse else term)
        cells = []
        for size, t in zip(sizes, test):
            last = size-1
            if four:
                cells.append([((t//2)*last, (t%2)*last, (8,0))])
            elif t == 0:
                cells.append([(0, last, (8,0))])
            else:
                cells.append([(0, 0, (4,0)), (last, last, (4,0))])
        reference = matrix_sum(cells)
        check(result == reference, 'insertion')
        nonreal += reference[1] != 0
        identities += 1
    check(nonreal > 0, 'orientation exercised')
    return identities


def run():
    for cross in [2, 4, 64]:
        sizes = (2, 2, cross)
        for four in (False, True):
            masses, scores = experiment(sizes, four)
            k = conditional(masses, scores, four)
            m = insertion(sizes, masses, scores, four)
            reject('insertion', insertion, sizes, masses, scores, four, True)
            print(cross.bit_length()-1, 'mixed bits,', 4 if four else 2, 'scores,',
                  len(masses), 'outcome lists,', k, 'conditional tests,', m, 'products.')
    print('Rejected all six reversed insertion conventions.')


if __name__ == '__main__':
    run()
