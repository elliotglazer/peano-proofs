"""Integer checks for the proper shared-involution cases. No file inputs."""
from collections import Counter
from itertools import combinations
from math import gcd, prod


def check(value, name):
    if not value:
        raise ValueError(name)


def gl_odd(n):
    return prod(2**i-1 for i in range(1,n+1))


def rank(columns):
    rows = {}
    for x in columns:
        while x:
            j = x.bit_length()
            if j not in rows:
                rows[j] = x
                break
            x ^= rows[j]
    return len(rows)


def arithmetic():
    grid = [45 + 288*i + 336*j for i in range(3) for j in range(5)]
    order_odd = 63 * prod(4**i-1 for i in range(1,6))
    check([x for x in grid if order_odd % x == 0] == [45], "grid three pairs")
    grid = [(33+660*i+696*j, 33+2*16*i-2*32*j-(3*16*i+32*j)//4)
            for i in range(3) for j in range(2)]
    check([(x,r) for x,r in grid if x%27==0] == [(729,-39)], "five matchings")
    check(96*(-39+32)<0, "negative square contradiction")
    possibilities = []
    for m in range(4,15,2):
        for k in range(m//2,2*m-8+1):
            for sign,scalar in (("+",4),("-",2)):
                if (scalar*k) % (2**(m//2)) == 0:
                    possibilities.append((m,k,sign))
    check(possibilities == [(6,4,"+"),(6,4,"-"),(8,4,"+"),(8,8,"+"),
                            (8,8,"-"),(10,8,"+"),(12,16,"+")], "proper rows")
    check([1+140*i+30*j for i in range(1,9) for j in range(2)
           if gl_odd(11)%(1+140*i+30*j)==0] == [561], "width twelve")
    check(gcd(433, gl_odd(15)) == 1, "minus sixteen")
    check([i for i in (561,591,621,651) if gl_odd(15)%i == 0]
          == [561,621,651], "plus sixteen")
    orbit17 = {pow(2,i,17) for i in range(8)}
    orbit23 = {pow(2,i,23) for i in range(11)}
    check(len(orbit17)==8 and all(sum(t)%17 for t in combinations(orbit17,3)),
          "order seventeen")
    check(len(orbit23)==11 and all((23-a) not in orbit23 for a in orbit23),
          "order twenty-three")
    check([37+6*j for j in range(3) if gl_odd(9)%(37+6*j)==0] == [49],
          "plus ten")
    check(651*2**17*174182400*6 == 135*2**15*prod(64-2**i for i in range(6)),
          "Grassmann index")
    check(gcd(44971, gl_odd(27))==1 and gl_odd(27)%139503==0, "width twenty-eight")
    print("proper rows", possibilities)
    print("grid, degree, orbit, weight and stabilizer checks passed")


def mul(a, b):
    # F4 = F2[z]/(z^2+z+1), z is 2.
    return ((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))[a][b]


def mat(x, twisted):
    if not twisted:
        return [[(x>>(3*i+j))&1 for j in range(3)] for i in range(3)]
    a = [[int(i==j)*((x>>i)&1) for j in range(3)] for i in range(3)]
    for k, (i,j) in enumerate(combinations(range(3),2)):
        a[i][j] = v = (x>>(3+2*k))&3
        a[j][i] = mul(v,v)
    return a


def determinant(a):
    def pair(i,j):
        return mul(a[1][i],a[2][j]) ^ mul(a[1][j],a[2][i])
    d = (mul(a[0][0],pair(1,2)) ^ mul(a[0][1],pair(0,2))
         ^ mul(a[0][2],pair(0,1)))
    check(d in (0,1), "binary determinant")
    return d


def matrix_rank(a):
    a = [row[:] for row in a]
    i = 0
    for j in range(3):
        p = next((k for k in range(i,3) if a[k][j]), None)
        if p is None:
            continue
        a[p], a[i] = a[i], a[p]
        for k in range(i+1,3):
            u, v = a[i][j], a[k][j]
            a[k] = [mul(u,x)^mul(v,y) for x,y in zip(a[k],a[i],strict=True)]
        i += 1
    return i


def contraction_rank(x, bits, values):
    cols = []
    for i in range(bits):
        a = 1 << i
        col = 0
        for j in range(bits):
            b = 1 << j
            c = (values[x^a^b] ^ values[x^a] ^ values[x^b] ^ values[a^b]
                 ^ values[x] ^ values[a] ^ values[b] ^ values[0])
            col |= c << j
        cols.append(col)
    return rank(cols)


def tally(rows, typ):
    h = tuple(rows[i,0]+rows[i,1] for i in (1,2,3))
    j = tuple(rows[i,1] for i in (1,2,3))
    check(sum(h)+1 == 2**(typ-1), "total")
    return h,j


def determinant_table(twisted):
    matrices = [mat(x,twisted) for x in range(512)]
    f = [determinant(a) for a in matrices]
    rows = Counter()
    for x in range(1,512):
        r = matrix_rank(matrices[x])
        check((r==3) == bool(f[x]), "determinant")
        check(contraction_rank(x,9,f)==2+2*r, "determinant contraction")
        rows[r,x&1] += 1
    return tally(rows,10)


def matchings(items):
    if not items:
        yield ()
    else:
        i, *rest = items
        for j in rest:
            for t in matchings([x for x in rest if x!=j]):
                yield ((i,j),) + t


def pfaffian_table():
    pairs = list(combinations(range(6),2))
    masks = [sum(1<<pairs.index(p) for p in m) for m in matchings(list(range(6)))]
    check(len(set(masks))==15, "matchings")
    values = [sum((x&m)==m for m in masks)%2 for x in range(1<<15)]
    rows = Counter()
    for x in range(1,1<<15):
        a = [0]*6
        for k,(i,j) in enumerate(pairs):
            if x & (1<<k):
                a[i] |= 1<<j
                a[j] |= 1<<i
        r = rank(a)
        check((r==6)==bool(values[x]), "Pfaffian")
        rows[r//2,x&1] += 1
    three = [sum(1<<pairs.index(p) for p in ((0,1),(2,3),(4,5))[:j])
             for j in (1,2,3)]
    check([contraction_rank(x,15,values) for x in three] == [6,10,14],
          "Pfaffian contraction")
    return tally(rows,16)


def spin_tables():
    # C_i on the 16 even subsets of a five-set, output in the odd indices.
    bits = [b for b in range(32) if b.bit_count()%2==0]
    letters = []
    quads = []
    for i in range(5):
        for delete in (0,1):
            active = [b for b in bits if (b>>i)&1 == delete]
            pairs = []
            for b in active:
                c = b ^ 31 ^ (1<<i)
                if b<c:
                    pairs.append((1<<bits.index(b)) | (1<<bits.index(c)))
            check(len(pairs)==4, "spin complementary pairs")
            quads.append(pairs)
            columns = [0 if b not in active else 1<<(b^(1<<i)) for b in bits]
            table = [0]
            for v in columns:
                table += [c^v for c in table]
            letters.append(table)
    distribution = Counter()
    totals = Counter()
    for x in range(1<<16):
        d = 10-rank([c[x] for c in letters])
        distribution[d] += 1
        # Norm count on one insertion, and on its sum with its opposite.
        q = sum((x&m)==m for m in quads[0]) % 2
        q_dual = sum((x&m)==m for m in quads[1]) % 2
        totals[q,q^q_dual] += 1
        if d in (5,10):
            check(not (q or q_dual), "pure spinor")
            check(all(sum((x&m)==m for m in pairs)%2 == 0 for pairs in quads),
                  "spinor equations")
    check(distribution[5]==2295 and distribution[10]==1, "annihilator size")
    full_zero = totals[0,0]+totals[1,0]
    singular_ones = totals[1,0]+totals[1,1]
    check((full_zero,singular_ones)==(32896,120*256), "spin norm totals")
    # Direct enumeration of the ten-dimensional hyperbolic coordinate p.
    counts = Counter(sum((p>>(2*i))&3==3 for i in range(5))%2
                     for p in range(1,1<<10))
    check(counts=={0:527,1:496}, "hyperbolic parameter")
    h1 = 1+2*distribution[5]+counts[0]*256
    j1 = 1+distribution[5]+counts[0]*(singular_ones//256)
    h3 = counts[1]*(1<<16)+2*counts[0]*singular_ones
    j3 = counts[1]*full_zero + counts[0]*singular_ones
    print("spin annihilator dimensions", sorted(distribution.items()))
    return (h1,2**27-1-h1-h3,h3),(j1,2**26-j1-j3,j3)


def solve(w, h, j, scale, marked_points, small=False):
    """Bound first variable by the character inequality before testing n."""
    n0 = 1+2*h[0]
    rh = [(hi-2*ji)*c for hi,ji,c in zip(h,j,scale,strict=True)]
    nh = [(hi+2*ji)*c for hi,ji,c in zip(h,j,scale,strict=True)]
    limit = 2**w
    amax = 1 if small else 2**(w-1)//scale[0]-1
    sols = []
    for b in range(1+2**(w-1)//scale[1]):
        for c in (0,1):
            free = n0+rh[1]*b+rh[2]*c
            low, high = 1, amax
            if not small:
                check(rh[0] > 0, "positive leading coefficient")
                low = max(low, -((limit+free)//rh[0]))
                high = min(high,(limit-free)//rh[0])
            for a in range(low,high+1):
                r = free+rh[0]*a
                n = n0+sum(d*e for d,e in zip(nh,(a,b,c),strict=True))
                if abs(r)<=limit and (n*h[0])%marked_points==0:
                    sols.append((a,b,c,n,(n-r)//2))
    return sols


def main():
    arithmetic()
    data = [
        ("det",10,determinant_table(False),(16,64,512),35,1395),
        ("Herm",10,determinant_table(True),(16,64,512),27,891),
        ("Pf",16,pfaffian_table(),(64,1024,32768),135,75735),
        ("Cay",28,spin_tables(),(2**10,2**18,2**27),2079,277347807)
    ]
    for name,w,(h,j),scale,m,n in data:
        sols = solve(w,h,j,scale,m,name=="Herm")
        print(name, h, j, sols)
        check(sols==[(1,0,0,n,2**(w-1))], "character filter")
        altered = (j[0]-1,j[1],j[2])
        check(solve(w,h,altered,scale,m,name=="Herm")!=sols,
              "mistaken evaluation count escaped")
    print("all four altered evaluation counts rejected")


if __name__ == "__main__":
    main()
