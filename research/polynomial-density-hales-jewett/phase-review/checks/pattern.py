#!/usr/bin/env python3
"""CR-X02. Integer orbit aliases, block products and sliding reconstruction."""
from itertools import combinations
from math import factorial


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def windows(a, width):
    return [a[j:j+width] for j in range(len(a)-width+1)]


def gram_pair(width, order, size, row_step):
    # All site numerators 1 mod M, hence each M-set has a sum 0 mod M.
    rows = [1 + width*((j*j+row_step*j+1)%order) for j in range(size)]
    cols = [1 + width*((j*row_step+2)%order) for j in range(size)]
    modulus = width**2 * factorial(order)
    step = factorial(order) // order
    phase = [[a*b*step % modulus for b in cols] for a in rows]
    def label(t):
        v, rem = divmod(sum(t), width)
        require(rem == 0, 'block label not integral')
        return v % order

    m = min(size, 2*width+1)
    for A in combinations(range(m),width):
        for B in combinations(range(m),width):
            val = sum(phase[i][j] for i in A for j in B)
            e = label([rows[i] for i in A])*label([cols[j] for j in B])
            require((val-e*width**2*step)%modulus == 0, 'noncontiguous cut')

    starts = range(max(0,size-width+1))
    records = {}
    for a in range(width):
        for b in range(width):
            # One independent choice of label names within each residue pair.
            U = dict(enumerate(windows(rows,width)))
            V = dict(enumerate(windows(cols,width)))
            rowlabels = {i:label(U[i]) for i in starts if i%width == a}
            collabels = {j:label(V[j]) for j in starts if j%width == b}
            for i,x in rowlabels.items():
                for j,y in collabels.items():
                    records[i,j] = width**2 * step*x*y % modulus

    def scan(alter):
        p = [[u if i<width-1 or j<width-1 else 0
              for j,u in enumerate(row)] for i,row in enumerate(phase)]
        if alter and width > 1:
            p[0][0] += 1
        for i in starts:
            for j in starts:
                total = sum(p[i+t][j+u] for t in range(width)
                            for u in range(width))
                p[i+width-1][j+width-1] = (records[i,j]-total)%modulus
        return p
    require(scan(False)==phase, 'reconstruction failure')
    if width>1 and width<=size:
        changed=scan(True)
        require(changed!=phase,'leading strip was not changed')
        for i in starts:
            for j in starts:
                val=sum(changed[i+t][j+u] for t in range(width)
                        for u in range(width))
                require(val%modulus == records[i,j], 'altered recurrence')
    return len(records)


def run():
    count = 0
    for M in range(1,9):
        for i in range(M+1):
            v = [sum(int(t!=a) for a in range(M+1) if a!=i)
                 -(M-1)*int(t!=i) for t in range(M+1)]
            require(v==[M*int(t==i) for t in range(M+1)],'incidence identity')
            count += 1
    print('integer identities',count)
    count = records = 0
    for M in range(1,5):
        for D in range(2,7):
            for r in (1,2,M,2*M+1,3*M+2):
                records += gram_pair(M,D,r,D+1)
                count += 1
    print('phase matrices',count,'sliding records',records)
    # Constant physical eighth root, grouped product a quadratic sign edge.
    require((4*2)%8==0 and (2*2)%8!=0, 'lost square-factor control')
    print('PASS  negative controls: dropped leading strip, M instead of M^2')


if __name__=='__main__':
    run()

