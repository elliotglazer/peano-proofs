"""HR-K2. Test the signed rows, dual transport and deletion in §§26-27."""
from fractions import Fraction as F
from itertools import product, permutations
from math import lcm

# Exact sizes of Aut of these small groups. GL(2,p) and GL(3,2)
# count successive independent columns. For C2 x C4 there are four
# possible images of a generator of order four, two choices left for
# an order two generator outside its cyclic span.
AUT = {(2,): 1, (3,): 2, (4,): 2, (2,2): 6, (5,): 4,
       (6,): 2, (7,): 6, (8,): 4, (2,4): 8, (2,2,2): 168,
       (9,): 6, (3,3): 48}


def check(a):
    if not a:
        raise ValueError('failed equality')


def group(d):
    el = list(product(*(range(q) for q in d)))
    w = len(el)
    ids = {a:i for i,a in enumerate(el)}
    add = [[ids[tuple((x+y)%q for x,y,q in zip(a,b,d))]
            for b in el] for a in el]
    exp = lcm(*d)
    dual = [[sum(x*y*(exp//q) for x,y,q in zip(a,b,d))%exp
             for b in el] for a in el]
    gen = [ids[tuple(int(i==j) for j in range(len(d)))] for i in range(len(d))]
    return el,w,add,dual,gen,exp


def signed(d):
    el,w,add,dual,gen,exp = group(d)
    words = [[gen[j] for j,b in enumerate(x) for _ in range(b)] for x in el]
    words[0] = [gen[0]]*d[0]
    sigma, cells = [], {}
    for j,g in product(range(3),range(w)):
        cells[g,j] = list(range(len(sigma),len(sigma)+len(words[g])))
        sigma.extend(words[g])
    for g in gen:
        sigma.extend([g]*max(0,4*w+2-sigma.count(g)))
    def mask(a,b):
        check(len(a+b)==len(set(a+b)))
        return [(i,1) for i in a]+[(i,-1) for i in b]
    tests = []
    for x in range(w):
        for y in range(w):
            tests.append((mask(cells[x,0]+cells[y,1],cells[add[x][y],2]),True))
            tests.append((mask(cells[x,0],cells[y,1]),x==y))
        tests.append((mask(cells[x,1],cells[x,2]),True))
    for i,g in enumerate(sigma):
        j = int(cells[g,0]==[i])
        tests.append((mask([i],cells[g,j]),True))
    inverse = [r.index(0) for r in add]
    def accepts(labels):
        for terms,should in tests:
            ans = 0
            for i,t in terms:
                ans = add[ans][labels[i] if t==1 else inverse[labels[i]]]
            if (ans==0)!=should:
                return False
        return True
    check(accepts(sigma))
    check(not accepts([0]*len(sigma)))
    for i,g in enumerate(sigma):
        changed = sigma.copy()
        changed[i] = 0
        check(not accepts(changed))
    return len(tests),len(sigma)


def classify(d,e):
    _,w,add,X,_,q = group(d)
    _,v,other,Y,_,r = group(e)
    if v!=w:
        return 0,0,0
    seen = good = pairs = 0
    for a in permutations(range(1,w)):
        u = (0,*a)
        seen += 1
        if any(u[add[i][j]]!=other[u[i]][u[j]]
               for i in range(1,w) for j in range(i,w)):
            continue
        good += 1
        check(q==r)
        # Pullback. Match rows by exact equality of character lists.
        k = [X.index([Y[u[i]][j] for i in range(w)]) for j in range(w)]
        check(sorted(k)==list(range(w)))
        for i,j in product(range(w),repeat=2):
            check(X[i][k[j]]==Y[u[i]][j])
            for h in range(w):
                check(k[other[h][j]]==add[k[h]][k[j]])
            pairs += 1
    check(good==(AUT[d] if d==e else 0))
    return seen,good,pairs


def multiplier(d):
    el,w,add,X,gen,exp = group(d)
    count = bad = 0
    # Include empty W_u in every calculation. Comparing all g_u
    # reduces to this product of one-coordinate sums, with phases
    # kept as additive integers and a separate coefficient count.
    for x in product(range(w),repeat=2):
        for t in product(range(w),repeat=2):
            num,phase = 1,0
            for u in range(1,w):
                value = 0
                for i in range(2):
                    if t[i]==u:
                        value = add[value][x[i]]
                rs = [X[g][u] for g in range(w) if value==g]
                num *= len(rs)
                phase += sum(rs)
            target = sum(X[y][z] for y,z in zip(x,t))
            check(num==1 and (phase-target)%exp==0)
            bad += ((phase+target)%exp!=0)
            count += 1
    return count,bad


def deletion():
    pairs = total = tight = 0
    for n in range(1,10):
        for h,k in product(range(n+1),repeat=2):
            cold = set(product(range(n,2*n+1),repeat=2))
            shifted = {(x-h,y-k) for x,y in cold}
            a = F(len(cold-shifted),len(cold))
            b = F(h+k,n+1)
            check(a==b-F(h*k,(n+1)**2))
            check(a<=b)
            if h+k:
                # A deterministic count shifts disjointly.
                total += (b < 1)
                tight += (a==b)
            pairs += 1
    print('two count intervals',pairs,'nontrivial sharp',tight,
          'deterministic violates bound',total)


def runs():
    a = b = c = p = m = t = s = 0
    for d in AUT:
        tt,ss = signed(d)
        t += tt
        s += ss
        for e in AUT:
            aa,bb,cc = classify(d,e)
            a += aa
            b += bb
            c += cc
        pp,mm = multiplier(d)
        p += pp
        m += mm
    check(m>0)
    print('signed tests',t,'single pin corruptions rejected',s)
    print('zero-preserving permutations',a,'isomorphisms',b,'dual pairs',c)
    print('mask multipliers',p,'wrong sign failures',m)
    deletion()


if __name__=='__main__':
    runs()

