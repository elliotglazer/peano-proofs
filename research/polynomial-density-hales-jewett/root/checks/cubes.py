"""Independent enumeration and exact arithmetic for Lemma rj:cube."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as Q
from math import isqrt

def test(value, text):
    if not value:
        raise ValueError(text)

def pairs(U):
    return combinations(sorted(U), 2)

def local(occupied):
    vertices = set(range(8))
    blank = vertices - occupied
    directions = {1, 2, 4}
    edges = {(a,b) for a,b in pairs(vertices) if a ^ b in directions}
    s = len(occupied)
    p = sum((a ^ b) == 7 for a,b in pairs(occupied))
    j = len(edges & set(pairs(occupied)))
    q = sum(sum(((u ^ v) in directions) for v in occupied) % 2 == 0 for u in blank)
    core = edges & set(pairs(blank))
    same = core | (edges & set(pairs(occupied)))
    t = 2 * sum(any((x ^ y) == (a ^ b) and
                    ({a ^ x,a ^ y} & directions) - {a ^ b}
                    for x,y in same) for a,b in core)
    return s,p,j,q,t,2*q+t

def bound(data, left=10, right=26):
    s,p,j,_,_,C = data
    return left*(4-s-2*p) + right*j - C

def dot(v,w):
    return bin(v & w).count('1') % 2

def matrix(v):
    return sum(((v >> i) & (v >> j) & 1) << k
               for k,(i,j) in enumerate([(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]))

def add(*values):
    s = 0
    for v in values:
        s ^= v
    return s

def global_checks():
    nonzero = set(range(1,8))
    planes = {frozenset((u,v,u ^ v)) for u,v in pairs(nonzero)}
    test(len(planes) == 7, 'plane count')
    for v in nonzero:
        through = {P for P in planes if v in P}
        test(len(through) == 3, 'incidence count')
        for P in planes - through:
            test({frozenset([v,w,w^v]) for w in P} == through, 'complement')
            for one,two in product(range(8),repeat=2):
                test(dot(one,7)*dot(two,7) == 0 or (one^two)!=7, 'odd triples')
    for P in planes:
        a = [matrix(v) for v in P]
        test(len({add(*(w for i,w in enumerate(a) if (mask>>i)&1))
                  for mask in range(8)})==8,'cube span')
        for u in range(64):
            test(dot(u,add(*a)) <= sum(dot(u,v) for v in a), 'character bound')
    return len(planes)

def main():
    exception_rows = set()
    slacks = Counter()
    for mask in range(256):
        occ = {i for i in range(8) if (mask >> i) & 1}
        v = s,p,j,q,t,C = local(occ)
        slack = bound(v)
        slacks[slack] += 1
        test(slack >= 0 and C <= 40-8*s+2*j, 'cube bound')
        test(p*(s-p-1)<=j,'antipodal lower bound')
        if 2*s+20*p>24*j or not s:
            exception_rows.add((s,p,j,q,t,C,C+slack))
    test(exception_rows == {
        (0,0,0,8,24,40,40),(1,0,0,4,18,26,30),
        (2,0,0,4,8,16,20),(3,0,0,4,0,8,10),
        (4,0,0,0,0,0,0),(2,1,0,0,0,0,0),(3,1,1,2,4,8,16)
    },'exception rows')
    test(bound(local(set()),left=9) < 0,'empty negative control')
    test(bound(local({0,7,1,6}),right=25) < 0,'two opposite pairs negative control')
    test(10*Q(1,4)+38*Q(1,2)-990*Q(1,2)
         == -28-990*Q(9,20) == -Q(947,2), 'good and bad cases')
    test(Q(9,20)**2>Q(1,5)>Q(2,5)**2, 'order five')
    D = Q(333,1000)
    test(2871*D**2-931*D-8 == Q(339319,10**6) > Q(18,100), 'endpoint')
    test(5742*D>931,'derivative')
    print('Checked 256 cubes, %s tight, %s exceptional rows, %s planes, 64 signs.' %
          (slacks[0],len(exception_rows),global_checks()))
    print('Both altered cube coefficients fail. Passed order-five, slope and endpoint checks.')

if __name__ == '__main__':
    main()
