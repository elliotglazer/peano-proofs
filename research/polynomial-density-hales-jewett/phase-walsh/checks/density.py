#!/usr/bin/env python3
"""Finite diagnostics on the localized cubic obstruction, Python 3.9 stdlib."""
from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache


def bit(x, i):
    return (x >> i) & 1


def pop(x):
    return bin(x).count("1")


@lru_cache(None)
def cells(k):
    return tuple(1 << i for i in range(k)) + tuple((1 << i) | (1 << j)
                    for i,j in combinations(range(k), 2))


@lru_cache(None)
def planes(k):
    # Each plane of forms gives the quadratic q=1+1_{ann(U)}. Compute
    # its coefficients by differentiating the truth table on cells.
    catalog = {}
    for a,b in combinations(range(1,1 << k), 2):
        def q(z):
            return int(bool((pop(z & a) % 2) or (pop(z & b) % 2)))
        mask = 0
        for j,u in enumerate(cells(k)):
            coeff = sum(q(z) for z in range(1 << k) if z & u == z) % 2
            mask |= coeff << j
        space = frozenset([a,b,a ^ b])
        assert catalog.setdefault(mask, space) == space
    return catalog


def spectra(k):
    full = planes(k)
    sums = {a ^ b for a in full for b in full}
    assert not (set(full) & sums)
    assert not any(t in sums for t in range(1,1 << k))
    return full, sums


def fwht(values):
    # Unnormalized Fourier transform on the word cube.
    v = list(values)
    w = 1
    while w < len(v):
        for i in range(0,len(v),2*w):
            for j in range(i,i+w):
                p,q = v[j], v[j+w]
                v[j],v[j+w] = p+q,p-q
        w *= 2
    return v


def sign_tests(k, cases):
    n = 1 << len(cells(k))
    full,sums = spectra(k)
    t = 0
    seed = 14142135
    for code in range(cases):
        if k == 2:
            table = [(-1)**bit(code,w) for w in range(n)]
        else:
            table = []
            for _ in range(n):
                seed = (1664525*seed + 1013904223) % (1 << 32)
                table.append((-1)**bit(seed,31))
        if sum(table) > 0:
            table = [-x for x in table]
        u = Q(-sum(table),n)
        if u == 1:
            continue
        # Fourier coefficients indexed by mask, denominator n.
        ft = fwht(table)
        assert sum(x*x for x in ft) == n*n
        A = Q(sum(ft[i]**2 for i in full), n*n)
        B = 1-u*u-A
        D = Q(sum(ft[i]**2 for i in sums if i), n*n)
        assert B >= D >= 0
        h = fwht([x if i in full else 0 for i,x in enumerate(ft)])
        assert sum(x**3 for x in h) == 0
        assert sum(x*x for x in h) == n**3*A
        h4 = Q(sum(x**4 for x in h), n**5)
        assert h4 <= 6*A+B
        h2 = fwht([x*x for x in h])
        assert all(not v or i in sums for i,v in enumerate(h2))
        z = Q(sum(x*x*q for x,q in zip(h,table)),n**3)+u*A
        assert z == Q(sum(ft[i]*h2[i] for i in sums if i),n**4)
        r = B/(1-u*u)
        assert z >= A*(2*u-(1+u)*r)
        assert z*z <= D*(h4-A*A)
        t += 1
    print("D1 k=%d nonconstant tables=%d joint cubic, fourth and location" % (k,t))


def bias_penalty():
    # Y=-1 at one of eight points and +1 elsewhere. Its removed mean
    # coefficient cannot just be discarded in the fourth estimate.
    Y = [-1]+[1]*7
    c = Q(sum(Y),len(Y))
    H = Q(sum((x-c)**2 for x in Y),len(Y))
    L = Q(sum((x-c)**4 for x in Y),len(Y))-H*H
    assert L == H+c*c-(H-c*c)**2 and L > H
    # A random table may have a random constant coefficient. The
    # h^2-A product then has genuine pairing on the zero mask.
    # Equally mix the constant +1 and minus one full-rank character.
    joint_mean = Q(1,2)
    pairing = Q((0*(1-joint_mean)+1*(0-joint_mean)),2)
    assert pairing == -Q(1,4)
    print("D2 affine cost=%s > H=%s, cannot erase c^2 by itself" % (L,H))
    print("D2 random constant pairing=%s, cannot delete zero from D" % pairing)


def qeval(k, mask):
    return [sum(bit(mask,j) for j,t in enumerate(cells(k)) if t & z == t) % 2
            for z in range(1 << k)]


def check_rule(k, q):
    def b(x,y):
        return q[x]^q[y]^q[x^y]

    ranks = []
    decisions = []
    for i in range(k):
        # The radical on the suffix V_i is the row-kernel of the polar
        # on that suffix. Its cardinality is a power of two.
        I = list(range(i,k))
        rad = [z for z in range(0,1 << k,1 << i)
               if not any(b(z,1 << j) for j in I)]
        assert (len(rad) & (len(rad)-1)) == 0
        ranks.append(k-i-(len(rad).bit_length()-1))
        u = 1 << i
        y = next((z for z in range(0,1 << k,1 << (i+1))
                  if not any(b(z^u,1 << j) for j in range(i+1,k))),0)
        decisions.append(int(q[y] == q[u]))
    return ranks+[0], decisions


def ranks_and_drops(k):
    full, sums = spectra(k)
    no_drop = total = 0
    for t in sums:
        q = qeval(k,t)
        assert Q((1 << k)-2*sum(q), 1 << k) in [1,Q(1,2),Q(1,4)]
        ranks, success = check_rule(k,q)
        assert ranks[0] <= 4
        assert all(i >= j for i,j in zip(ranks,ranks[1:]))
        for l in range(1,k+1):
            total += 1
            if ranks[0] == ranks[l]:
                no_drop += 1
                assert all(success[:l])
    print("D3 k=%d full=%d sums=%d cuts=%d preserved-rank cuts=%d" %
          (k,len(full),len(sums),total,no_drop))


def bad_tail():
    # Two rank-two linear maps giving q_U+q_W with columns e3,e4,e2,
    # followed by repeated e1 in F_2^4. The long proper tail has
    # polar zero, but all loops equal one. First representative = 0.
    k = 11
    columns = [4,8,2] + [1]*(k-3)
    q = []
    for z in range(1 << k):
        v = 0
        for i,c in enumerate(columns):
            if bit(z,i):
                v ^= c
        q.append(int(bool(v & 3) != bool(v & 12)))
    ranks, success = check_rule(k,q)
    assert sum(q) == 3*(1 << (k-3))
    assert ranks[0] == 4 and ranks[3] == 0
    assert not any(success[3:])
    print("D4 original rank=4, proper tail rank=0, tail loop errors=%d>4" % (k-3))


def ordered_fairness():
    # Loop bits iid fair. The pair coefficient between i and i+1
    # is the later loop. A loop need not be fair given EARLIER pairs.
    k = 8
    success = [0]*k
    first_matches_earlier = 0
    for loops in range(1 << k):
        mask = loops
        for j,t in enumerate(cells(k)):
            if t % 3 == 0 and t//3 and pop(t//3) == 1:
                mask |= bit(loops,(t//3).bit_length()) << j
        q = qeval(k,mask)
        predictions = []
        for i in range(k):
            u = 1 << i
            later = [1 << j for j in range(i+1,k)]
            y = next((z for z in range(0,1 << k,2*u)
                      if all(q[z^u^w]^q[z^u]^q[w] == 0 for w in later)),0)
            predictions.append(q[y] == q[u])
            success[i] += all(predictions)
        first_matches_earlier += bit(mask,k) == bit(loops,1)
    assert success == [1 << j for j in reversed(range(k))]
    assert first_matches_earlier == 1 << k
    print("D5 successes over 256 loop patterns=%s, earlier pair predicts next loop" % success)


def arithmetic():
    a = Q(81,250)
    u,v = 1-2*a, 4*a*(1-a)
    assert Q(44,100)**2 < Q(1,5) < Q(448,1000)**2
    p,q = Q(52,1000),Q(66,1000)
    t = Q(213,10000)
    assert Q(11,200)*Q(2,5) > t
    assert 6+Q(2,3)-Q(3,5)*v < Q(25,4)
    assert 2*u-(1+u)*Q(2,5) > 0
    assert Q(69,100)*Q(12,125) >= q
    minimum = 2*u*p/(1+u)-p*p/(4*q*(1+u)**2)
    assert minimum == Q(59879,2788500) and minimum > t
    target = a*a+a*(1-a)*(-Q(1,2)+t)
    assert target == Q(1292112,10**10) and target>Q(1,10000)
    print("D6 gain minimum=%s, relaxed count=%s>1/10000" % (minimum,target))


if __name__ == "__main__":
    sign_tests(2,256)
    sign_tests(3,4096)
    sign_tests(4,128)
    bias_penalty()
    for k in [2,3,4,5]:
        ranks_and_drops(k)
    bad_tail()
    ordered_fairness()
    arithmetic()
