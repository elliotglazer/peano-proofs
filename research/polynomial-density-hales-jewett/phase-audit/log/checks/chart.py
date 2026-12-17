"""Exact diagnostics for pal:linear and prl:obstacle. No large-asymptotic premise."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from units import check


def bit(x, j):
    return (x >> j) & 1


def walsh(values):
    v = list(values)
    i = 1
    while i < len(v):
        for j in range(0,len(v),2*i):
            for a in range(j,j+i):
                v[a],v[a+i] = v[a]+v[a+i], v[a]-v[a+i]
        i *= 2
    return v


def exterior(copied):
    # Two retained chart sites in an ordered four-site square.
    # The first three logical bits are the retained chart. The other three
    # are a fixed extension to site 2 or 3. Bits on opposite addresses
    # of an unordered pair are separate in the physical exterior.
    totals = 0
    for w in range(1 << 12):
        values = [((x*19+w*13+(w^x)*7) % 5)-2 for x in range(8)]
        hat = walsh(values)
        g = Q(sum(hat[m]**2 for m in (1,2,5)), 4*8**2)
        check(0 <= g <= 1)
        indicators = [1 if (bit(w,r)==bit(w,r+1) and
                           bit(w,r+2)==bit(w,r+3)) else 0 for r in (0,5)]
        totals += g * (2*sum(indicators) if copied else 1)
    return totals/(1<<12)


def projection():
    physical = exterior(False)
    tied = exterior(True)
    check(physical!=tied)
    # Sum over the 2 possible placements and all 2^7 untouched physical bits.
    total = 0
    cases = 0
    for r in (0,5):
        unused = [i for i in range(12) if i<r or i>=r+5]
        for h in range(128):
            F = []
            for y in range(8):
                w = sum(bit(h,b)<<i for b,i in enumerate(unused))
                w += ((3*bit(y,0)+12*bit(y,1)+16*bit(y,2))<<r)
                F.extend(((x*19+w*13+(w^x)*7)%5)-2 for x in range(8))
            fh = walsh(F)
            left = sum(fh[m]**2 for m in range(64) if m%8 in (1,2,5))
            right = 8*sum(walsh(F[j:j+8])[m]**2 for m in (1,2,5)
                         for j in range(0,64,8))
            check(left==right)
            total += Q(left,4*64**2)
            cases += 1
    check(total/cases==tied)
    # The second moment bound applies per fixed assignment of the 5 physical
    # bits. Equal extension has overlap 1, distinct ones have disjoint bits.
    for side in range(32):
        weights=[16*((side==(w&31))+(side==((w>>5)&31))) for w in range(4096)]
        check(sum(weights)==4096)
        check(Q(sum((x-1)**2 for x in weights),4096)==Q(31,2))
    print('v2 k3 Parseval placements',cases,'overlap prescriptions',32)
    print('uniform exterior',physical,'copied extension',tied,'false equality rejected')


def rank(rows):
    pivots={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j in pivots:
                x ^= pivots[j]
            else:
                pivots[j]=x
                break
    return len(pivots)


def lists():
    for n in range(1,7):
        edges=list(combinations(range(n),2))
        low=0
        for sig in range(1<<len(edges)):
            rows=[0]*n
            for e,(i,j) in enumerate(edges):
                if bit(sig,e):
                    rows[i]^=1<<j
                    rows[j]^=1<<i
            if rank(rows)<=2:
                low+=1
                if sig==0:
                    continue
                a,b=edges[(sig&-sig).bit_length()-1]
                x,y=rows[a],rows[b]
                check(all(rows[i]==(bit(x,i)*y ^ bit(y,i)*x) for i in range(n)))
        check(low==1+((1<<n)-1)*((1<<n)-2)//6 and low<=1<<(2*n))
        print('v',n,'alternating rank<=2',low)
    # Over all R>=2**29 the margins are weakest for the smallest instance.
    R,J=1<<29,1<<37
    alpha=Q(1,8*R)
    a=(Q(1,2)-Q(7,8*R))/(Q(1,2)+Q(512,J))
    check(a>Q(99,100))
    gain=Q(3,4)*(a/16-2*alpha)-Q(1,256)-Q(1,32)
    check(gain>0)
    print('approximation margin above 1/32',gain)


def obstacle():
    cases=0
    for d in range(2,8):
        D=1<<d
        q=[Q(3+2*(i%2),4*D) for i in range(D)]
        law=[Q(i==0) for i in range(D)]
        for h in range(1,34):
            law=[sum(law[i]*q[i^j] for i in range(D)) for j in range(D)]
            check(law[0]==Q(1,D)*(1+Q(-1,4)**h))
            cases+=1
    check((Q(-1,4)+Q(1,16))/2+Q(1,192)<Q(-1,12))
    check(Q(1,16)+Q(6,1024)<Q(1,12))
    # No negative margin with the first interval removed.
    check(sum(Q(-1,4)**j for j in range(4,9))>0)
    for t in range(1,170):
        p=sum(comb(t,j) for j in range(t//4+1))
        check(p**10<=1<<(9*t))
    print('biased xor convolutions',cases,'grid counts',169)
    print('first interval omission rejected')


if __name__=='__main__':
    projection()
    lists()
    obstacle()
