#!/usr/bin/env python3
"""CR-X01. Integer check of the orbit filter, with nonconstant diagonal."""
from collections import defaultdict
from itertools import product


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def powers(count):
    return tuple(product((0, 1), repeat=count))


def sign(character, word):
    return (-1) ** sum(a * b for a, b in zip(character, word))


def gauss(j):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[j % 4]


def phase(word):
    # f(x) = i^a, or 0 on explicitly omitted words.
    serial = sum(k << (2 * j) for j, k in enumerate(word))
    if serial % 13 in (4, 9):
        return None
    return (sum((j+1)*x for j,x in enumerate(word)) +
            2 * word[0] * word[2] + word[1] * word[-1]) % 4


def amplitude(word):
    p = phase(word)
    return (0, 0) if p is None else gauss(p)


def gram(u, v):
    # F(x,y) = f(x) conjugate(f(y)).
    a, b = amplitude(u)
    c, d = amplitude(v)
    return (a*c + b*d, b*c - a*d)


def exercise(width, active):
    # Supports are arranged with all active supports first.
    k, a = len(width), active
    dim = tuple(1 << w for w in width)
    ell = sum(width)
    normalizer = 2 ** ell * 4 ** k
    occupied = 2 ** (sum(width[:a]) - a)
    denom = 2 ** (ell - sum(width[:a]))
    mu = defaultdict(int)
    # Effects = outer products (1,i^c)/2 on the two endpoint strings,
    # or the sum of coordinate projections on all residual letters.
    for arms in product(*(range(d + 2) for d in dim)):
        free = [j for j,c in enumerate(arms) if c < 4]
        base = [max(c-3, 0) for c in arms]
        nums = [0, 0]
        for bits in powers(len(free)):
            x = base.copy()
            p = 0
            for b, j in zip(bits, free):
                x[j] = b * (dim[j]-1)
                p += arms[j]*b
            f = phase(x)
            if f is not None:
                re, im = gauss(p+f)
                nums[0] += re
                nums[1] += im
        weight = sum(x*x for x in nums) * 4 ** (k - len(free))
        mu[tuple(min(c,4) for c in arms)] += weight

    mass = sum(gram(x, x)[0] for x in product(*map(range,dim)))
    require(sum(mu.values()) == mass * 4 ** k, 'trace identity')
    require(0 < mass < 2 ** ell, 'singular example lost')
    flags = defaultdict(int)
    for z,w in mu.items():
        flags[tuple(c<4 for c in z)] += w
    for status, weight in flags.items():
        upper = 4 ** k
        for flag,d in zip(status,dim):
            upper *= 2 if flag else d-2
        require(weight <= upper, 'status domination')

    cond = 0
    for i in range(k):
        atoms = defaultdict(lambda: [0,0,0])
        for z, w in mu.items():
            if z[i] < 4:
                atom = atoms[z[:i]+z[i+1:]]
                re, im = gauss(z[i])
                atom[0] += w * 2 * re
                atom[1] += w * 2 * im
                atom[2] += w
        for re, im, w in atoms.values():
            require(re*re+im*im <= w*w, 'conditional disk')
            cond += int(w>0)

    direct = {}
    for x in powers(a):
        for y in powers(a):
            def extend(bits):
                return tuple(b*(d-1) for b,d in zip(bits, dim))
            terms = [gram(extend(x)+u, extend(y)+u)
                     for u in product(*map(range,dim[a:]))]
            direct[x,y] = tuple(map(sum,zip(*terms)))
    eig = []
    for mask in powers(a):
        val = sum(sign(mask,u)*sign(mask,v)*entry[0]
                  for (u,v),entry in direct.items())
        require(val >= 0, 'Walsh positivity')
        rhs = 0
        for z,w in mu.items():
            if 4 in z[:a]:
                continue
            t = w * occupied
            for b,j in zip(mask,z):
                t *= 1 + (-1)**b * 2 * gauss(j)[0]
            rhs += t
        require(rhs * denom * 2**a == val * normalizer, 'Walsh interpolation')
        eig.append(val)

    orientations = 0
    complex_cases = 0
    for kind in product((-1,0,1),repeat=a):
        switched = sum(c!=0 for c in kind)
        lhs = [0,0]
        for (x,y),entry in direct.items():
            if all(v-u==c for u,v,c in zip(x,y,kind)):
                lhs = [u+v for u,v in zip(lhs,entry)]
        rhs = [0,0]
        for z,w in mu.items():
            if 4 in z[:a]:
                continue
            val = gauss(sum(u*c for u,c in zip(z,kind)))
            rhs = [r + w * occupied * 2**switched * t
                   for r,t in zip(rhs,val)]
        require(all(L*normalizer == R*denom*2**(a-switched)
                    for L,R in zip(lhs,rhs)), 'ordered comparison')
        orientations += 1
        complex_cases += int(lhs[1]!=0)
    require(complex_cases>0, 'reversed unit not detected')
    diag = sum(direct[x,x][0] for x in powers(a))
    require(sum(eig)==2**a*diag, 'total Walsh mass')
    if occupied > 1:
        require(diag>0 and diag*occupied != diag, 'omitted scaling not detected')
        require(any(4 in z[:a] and w>0 for z,w in mu.items()),
                'empty residual sector')
    print('widths',width,'active',a,'diagonal',mass,'/',2**ell,
          'atoms',len(mu),'disk_tests',cond,'orientations',orientations,
          'nonreal',complex_cases,'masks',len(eig),'filter',occupied)


if __name__ == '__main__':
    exercise((1,1,1),3)
    exercise((1,1,2),3)
    exercise((1,1,2,1,2,2),3)
    exercise((1,1,2,1,2,2),6)
    print('PASS  negative controls: transposed off-diagonal, missing orbit scale')

