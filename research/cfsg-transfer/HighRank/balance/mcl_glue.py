"""Exact local data for the degree-eight double centralizer.
Run with Python and NumPy. No computer algebra system or class tables.
"""
from pathlib import Path
from itertools import permutations, product, combinations
import sys
import small_images as sm

ROOT = Path(__file__).resolve().parents[2]
from small_images import require, reject


def test_lifts(h,t):
    require(len(h)==6 and all(sm.order(x)==3 for x in h),'six triples')
    for x,y in combinations(h,2):
        require(sm.power(sm.mul(x,y),2)==t,'cover relation')
    require(len(sm.closure(h)[1])==40320,'cover generation')


def model():
    rec = sm.load(ROOT/'B6/rank-data.json',sm.DIGESTS[1])
    row = sm.load(ROOT/'Shared/catalogue_data/words.json',sm.DIGESTS[2])['rows'][10]
    require(row['name']=='McL','label')
    sm.one,sm.mul,G = sm.operations('McL',None,rec)
    a,b = G
    sm.check_tuple(G,row)
    require([sm.order(v) for v in (a,b,sm.mul(a,b))]==[2,5,11],'orders')
    gens = [a,b,sm.inv(b)]
    orbit,hgens,H = sm.centralizer(a,gens)
    H = sorted(H)
    require((len(orbit),len(H))==(22275,40320),'action')
    picks = [H[j] for j in (268,25090,29357,2967,38330,20121)]
    test_lifts(picks,a)
    reject(test_lifts,[picks[0]]*6,a)
    print('index 10, relators',len(row['words']),'orbit',len(orbit),
          'centralizer',len(H),'order',len(orbit)*len(H),'cover generated')
    I = sm.one
    T = [x for x in H if x!=I and sm.mul(x,x)==I]
    require(len(T)==211 and set(T)<=set(orbit),'involution coverage')
    for e,size,expect in ((2,420,12),(4,5040,0)):
        cells = {x for x in H if sm.power(x,e)==a}
        v = min(cells)
        require(len(cells)==size and set(sm.orbit(v,hgens)[0])==cells,'root orbit')
        j = sm.inv(v)
        invs = [u for u in T if sm.conjugate(u,v,u)==j]
        require(len(invs)==expect,'inverting involutions')
        print('root power',e,'size',size,'centralizer',40320//size,'inverters',expect)
    V = [a,H[1],H[72],H[8236]]
    E = frozenset(sm.closure(V)[1])
    require(len(E)==16 and E<={I,*T},'elementary sixteen')
    def act(x,F):
        q = sm.inv(x)
        return frozenset(sm.conjugate(x,v,q) for v in F)
    def suborbit(F,letters):
        L,seen = [F],{F}
        for W in L:
            for g in letters:
                Y = act(g,W)
                if Y not in seen:
                    seen.add(Y)
                    L.append(Y)
                    require(len(L)<=15,'coset bound')
        return L
    sub = suborbit(E,hgens)
    bgens = [H[j] for j in (1,10,24,336,504)]
    require(len(sub)==15 and len(sm.closure(bgens)[1])==2688,'stabilizer order')
    require(all(act(g,E)==E for g in bgens),'stabilizer')
    require(set(suborbit(sub[1],bgens))==set(sub)-{E},'double transitivity')
    y = sm.orbit(a,gens,transport=True)[1][H[1]][0]
    w = sm.mul(y,H[180])
    require(act(w,E)==E and act(w,[a])=={H[1]},'normalizer element')
    require(set(sm.orbit(a,hgens+[w])[0])==set(orbit),'normalizer generation')
    print('H-orbit 15, B order 2688, other orbit 14, generated orbit 22275')


# Small linear action on the 15 nonzero binary words.
ID = bytes(range(16))


def mul(g,h):
    return bytes(g[i] for i in h)


def matrix(cols):
    vals = [0]
    for v in cols:
        vals += [x^v for x in vals]
    return bytes(vals)


def generate(gens):
    seen,L = {ID},[ID]
    for x in L:
        for g in gens:
            h = mul(x,g)
            if h not in seen:
                seen.add(h)
                L.append(h)
                require(len(L)<=2520,'linear subgroup exceeded')
    require(len(L)==2520,'linear subgroup order')
    return L


def natural(D):
    allm = [matrix(v) for v in permutations(range(1,16),4)]
    allm = {w for w in allm if len(set(w))==16}
    require(len(allm)==20160 and set(D)<=allm,'linear group')
    pos,reps = {},[]
    for x in [ID]+sorted(allm):
        if x in pos:
            continue
        for y in D:
            pos[mul(x,y)] = len(reps)
        reps.append(x)
    R = {x:bytes(pos[mul(x,y)] for y in reps) for x in sorted(allm)}
    require(len(set(R.values()))==20160 and len(reps)==8,'faithful coset action')
    require(all(R[x][0]==0 for x in D),'point stabilizer')
    return {x:R[x] for x in D}


def small_characters(R):
    # Fixed k-subsets of the seven letters for k=1,2,3.
    W = []
    for g in R.values():
        labels = range(1,8)
        pi = [sum(set(g[i] for i in q)==set(q)
                  for q in combinations(labels,k)) for k in (1,2,3)]
        a,b,c = pi[0]-1, pi[1]-pi[0], pi[2]-pi[1]
        e = (a*a - sum(g[g[i]]==i for i in labels) + 1)//2
        f = a*b-a-b-c-e
        l = a*c-b-c-f
        W.append((1,a,b,c,e,f,l))
    require((1,6,14,14,15,35,21) in W,'degrees')
    require(all(sum(v[i]*v[j] for v in W)==2520*(i==j)
                for i,j in product(range(7),repeat=2)),'character products')
    require([(a,b) for a in range(1,15) for b in range(a,15)
             if a*a+b*b==200]==[(2,14),(10,10)],'two remaining degrees')
    print('GL(4,2) order 20160, D order 2520, seven ordinary degrees 1 6 14 14 15 35 21')


def dual(x):
    inv = bytes(x.index(j) for j in ID)
    return matrix([sum(((inv[1<<k]>>j)&1)<<k for k in range(4)) for j in range(4)])


def code(u):
    return sum(((z&u).bit_count()%2)<<(z-1) for z in range(1,16))


def move(x,v):
    return sum(1<<(x[i]-1) for i in range(1,16) if v>>(i-1)&1)


def cocycle(D,R):
    C = [x for x in D if x[1]==1]
    require(len(C)==168 and {x[2] for x in C}==set(range(2,16)),'point orbits')
    require(len({(R[x][1],R[x][2]) for x in C})==42,'seven-letter pairs')
    require(len({dual(x)[1] for x in C})==8 and len({dual(x)[2] for x in C})==7,
            'dual orbits')
    sub = {code(j) for j in ID}
    require(len(sub)==16 and all(move(dual(x),code(j))==code(x[j])
             for x in D[:4] for j in ID),'evaluation code')
    k = {x[2]:dual(x) for x in C}
    p = next(x for x in D if x[1]==2)
    check = [(x,dual(x)) for x in [p]+[x for x in C if x[2]==2]]
    mask = sum(1<<(i-1) for i in (1,2,4,8))
    def test(v):
        w = [0,0]+[move(k[i],v) for i in range(2,16)]
        return all((w[x[i]]^w[x[1]]^move(y,w[i])) in sub
                   for x,y in check for i in range(1,16))
    require([v for v in range(32768) if v&mask==0 and test(v)]==[0],
            'relative cocycle')
    require(not test(4),'bad cochain')
    print('dual orbits 8 7, cochain representatives 2048, survivors 1 (zero)')


def main():
    model()
    D = generate([matrix((2,12,5,3)),matrix((4,10,6,13))])
    reject(generate,[ID])
    R = natural(D)
    small_characters(R)
    cocycle(D,R)
    print('PASS local model and linear gluing, three negative controls')


if __name__=='__main__':
    sys.stdout.reconfigure(newline='\n')
    main()
