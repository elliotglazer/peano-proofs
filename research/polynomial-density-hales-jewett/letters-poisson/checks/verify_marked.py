"""Exact supplementary tests for masks, marked words and the shifted pair.

H=F2 x F2, C={(v,0)}, B((u,r),(v,y))=u*y+r*v.
Coded pairs vary over 0 and 1, with two representatives of the old
class of 1. Missing marked pairs use a separate frozen parameter.
No random sampling, no third-party imports.
"""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction


def check(test, case):
    if not test:
        raise ValueError(case)


def sign(n):
    return -1 if bin(n).count('1') % 2 else 1


def walsh(x):
    a = list(x)
    step = 1
    while step < len(a):
        for i in range(0,len(a),2*step):
            for j in range(i,i+step):
                a[j],a[j+step] = a[j]+a[j+step],a[j]-a[j+step]
        step *= 2
    return a


def mul(edges,x):
    result = 0
    for i,j in edges:
        result ^= ((x>>i)&1)<<j
        result ^= ((x>>j)&1)<<i
    return result


def masked_transform():
    # O={0,1}, marks={2,3}. All ordinary contacts and interior bits vary.
    # The 2,3 color uses 0, 1 or its old alias 2, or unavailable 3 or 4.
    N = 16
    V = range(N)
    all_pairs = list(combinations(range(4),2))
    tests = Counter()
    for mask in range(32):
        prev = {}
        for color in range(5):
            bits = mask + (32 if color in (1,2) else 0)
            edges = [p for i,p in enumerate(all_pairs) if bits & (1<<i)]
            param = color if color>=3 else 0
            def coef(r,u):
                return ((r*r + r*u + u*u*3 + 7*u + 2*r + param*(3*u+r)) % 11)-5
            # Two independent routes to the values of g.
            # (1) Full Walsh transform of the coefficient array with
            # B(a_i,a_j) written separately on each edge.
            data = []
            for u in V:
                for r in V:
                    phase = sum(((u>>i)&(r>>j)&1) + ((u>>j)&(r>>i)&1) for i,j in edges)
                    data.append(coef(r,u)*(-1)**phase)
            g = walsh(data)
            if color==2:
                check(g==prev[1],"old color representative")
                tests['old_alias'] += 1
            if color>=3:
                tests['unavailable_is_not_zero'] += int(g!=prev[0])
            prev[color] = g
            # (2) Compare every coefficient projection with the split
            # formula using J and J^T separately.
            fs = [walsh(coef(r,u) for u in V) for r in V]
            ordinary = [p for p in edges if p[1]<2]
            marked = [p for p in edges if p[0]>=2]
            contacts = [p for p in edges if p[0]<2<=p[1]]
            for y in V:
                row = g[y*N:(y+1)*N]
                Y = walsh(row)
                for a in V:
                    r,s = a & 3,a & 12
                    z = (y & 3)^mul(ordinary,r)
                    yr = z^mul(contacts,s)
                    ys = (y & 12)^mul(contacts,r)^mul(marked,s)
                    check(yr^ys==y^mul(edges,a),"both contact directions")
                    check(Y[a]==N*fs[a][yr^ys],"C projection")
                    tests['mass'] += 1
                    bad = yr^ys^mul(contacts,r)
                    tests['missing_transpose'] += int(Y[a]**2 != (N*fs[a][bad])**2)
                    if color>=3:
                        mis = yr^ys^mul([(2,3)],a)
                        tests['missing_as_one'] += int(Y[a]**2 != (N*fs[a][mis])**2)
                # The averaged ghost uses the positive squared modulus.
                W = walsh((v//N)**2 for v in Y)
                for t in V:
                    check(N*W[t]==sum(row[v]*row[v^t] for v in V),"pair shift")
                    tests['W_equalities'] += 1
            # Verify deletion of t for total-phase-preserving simultaneous labels
            # is separate from freezing a missing edge.
    for key in ('missing_transpose','missing_as_one','unavailable_is_not_zero'):
        check(tests[key]>0, key)
    print('masked wave and paired average',dict(tests))


def block_tests():
    # Two disjoint blocks, with arbitrary exterior edges and exterior colors.
    # The only matrix change is their complete rectangle and its transpose.
    good=bad=0
    for q in (2,4,6):
        for sizes in ((1,1),(1,2),(2,2),(2,3)):
            left,right=sizes
            length=left+right
            for labels in product(range(q),repeat=length):
                expected = not(sum(labels[:left])%q or sum(labels[left:])%q)
                d = [0]*length
                for i in range(left):
                    for j in range(left,length):
                        d[i]+=labels[j]
                        d[j]+=labels[i]
                check(expected==all(x%q==0 for x in d), "rectangle switch")
                good+=1
                # Remove one edge from the rectangle. Then a zero
                # label-sum test can fail, exactly why a clique is needed.
                d[0]-=labels[-1]
                d[-1]-=labels[0]
                bad+=int(expected and any(x%q for x in d))
    check(bad>0,"partial rectangle negative")
    print("rectangle changes",good,"broken by partial change",bad)


def rigidity():
    # A function of the three marked shifts. The actual argument applies
    # to a projected amplitude at one fixed reservoir label.
    checks=0
    for code in range(256):
        f=[1-2*((code>>u)&1) for u in range(8)]
        F=[Fraction(x,8) for x in walsh(f)]
        for s in range(8):
            defect=[]
            for i in range(3):
                eig = -1 if s & (1<<i) else 1
                defect.append(max(Fraction(abs(f[u]-eig*f[u^(1<<i)]),2)
                                  for u in range(8)))
            remainder=max(abs(f[u]-sign(u&s)*F[s]) for u in range(8))
            check(remainder<=sum(defect),"telescoping")
            for t in range(8):
                if s!=t:
                    j=(s^t)&-(s^t)
                    check(abs(F[t])<=defect[j.bit_length()-1],"wrong full amplitude")
            checks+=1
    chirp=[1,1,1,-1]
    # Fixing the second coordinate gives a single active first-site label
    # in both slices. It is not a common label, and all four full
    # Fourier coefficients are nonzero.
    slices = [walsh(chirp[:2]),walsh(chirp[2:])]
    check(slices==[[2,0],[0,2]] and set(map(abs,walsh(chirp)))=={2},"chirp")
    # A bijection on each bit separately need not be onto intersections.
    pos1,pos2={(0,1)},{(0,0)}
    prefix=lambda A:{u[:1] for u in A}
    check(len(prefix(pos1))==len(pos1) and len(prefix(pos2))==len(pos2)
          and len(pos1&pos2)<len(prefix(pos1)&prefix(pos2)),"intersection")
    # Checking the commuting square prevents this error for decorated rows.
    squares=0
    labels=list(product(range(2),repeat=3))  # prefix, tail, mark
    for m in range(1<<len(labels)):
        full=[v for k,v in enumerate(labels) if m & (1<<k)]
        p={v[:1] for v in full}
        t={v[:2] for v in full}
        u={(v[0],v[2]) for v in full}
        if len(full)==len(p)==len(t)==len(u):
            for a,b,s in full:
                check([w for w in u if w[0]==a]==[(a,s)],"square label")
            squares+=1
    print("rigidity projections",checks,"commuting squares",squares,
          "rejected chirp and false intersection bijection")


def columns():
    # For E=Z/q and two ordinary columns, compare group membership,
    # annihilating relations and existence of a simultaneous t-translation.
    pos=neg=masked=0
    for q in (4,6):
        V=list(product(range(q),repeat=2))
        for x,y in product(V,repeat=2):
            generated={((a*x[0]+b*y[0])%q,(a*x[1]+b*y[1])%q) for a,b in V}
            perp=[(a,b) for a,b in V if (a*x[0]+b*x[1])%q==0 and (a*y[0]+b*y[1])%q==0]
            for z in V:
                relations=all((a*z[0]+b*z[1])%q==0 for a,b in perp)
                check(relations==(z in generated),"lift over nonprime cyclic group")
                if relations:
                    pos+=1
                else:
                    neg+=1
        # Test fixed-mask prediction candidates. Revealing a nonconstant
        # pattern and hiding the constant pair leaves two equiprobable
        # updates. An opposite pair cancels the second reading only.
        for R in product(V,repeat=2):
            b=(R[0][0]+R[1][0])%q
            if b and (R[0][1]+R[1][1])%q==0:
                outcomes=[((a*R[0][0]+c*R[1][0])%q,
                           (a*R[0][1]+c*R[1][1])%q)
                          for a,c in product((0,1),repeat=2) if a==c]
                check(outcomes==[(0,0),(b,0)],"hidden bit")
                masked+=1
    check(pos and neg and masked,"column checks")
    print("joint phase lifting",pos,"admissible",neg,"rejected","masks",masked)


def pair_section():
    # v is sampled only after the W diagram. On a single two-point fiber
    # averaging an arbitrary pre-v test preserves the paired mean.
    for f in product((-2,0,1),repeat=2):
        for t in (0,1):
            T=[f[v]*f[v^t] for v in (0,1)]
            W=Fraction(sum(T),2)
            for test in (0,1,W,int(W>0),2*W*W-1):
                check(Fraction(sum(a*test for a in T),2)==W*test,"pre-v test")
    check(Fraction(4+1,2)!=4,"conditioning on v is invalid")
    # A t section can be a non-allowed physical map if t applies only at beta.
    # It acts by offset one at beta and zero at alpha on the same site.
    check(not any(all(u==int(a=='b') for a in ('a','b')) for u in (0,1)),
          "offsets cannot depend on the singleton")
    print("pre-v tests pass, post-v conditioning and variable offset rejected")


if __name__=="__main__":
    masked_transform()
    block_tests()
    rigidity()
    columns()
    pair_section()

