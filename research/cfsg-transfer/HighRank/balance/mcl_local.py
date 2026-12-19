"""Additional local tests for the 275-point reference group."""
from pathlib import Path
from collections import Counter
import sys
import small_images as sm
from small_images import require, reject

ROOT = Path(__file__).resolve().parents[2]


def centralizer(g,pool):
    return [u for u in pool if sm.mul(u,g)==sm.mul(g,u)]


def even(letters,H,t):
    T = [x for x in H if x!=sm.one and sm.mul(x,x)==sm.one]
    require(len(T)==211 and t in T,'involution count')
    rows = []
    classes = list(sm.classes(H,letters))
    require(sum(map(len,classes))==40320,'class count')
    for W in classes:
        x = W[0]
        n = sm.order(x)
        if n%2 or sm.power(x,n//2)!=t:
            continue
        c = 40320//len(W)
        ix = sm.inv(x)
        count = sum(sm.conjugate(w,x,w)==ix and w!=x for w in T)
        rows.append((n,c,count,ix in W))
    expected = [(2,40320,210,True),(4,96,12,True),(6,36,6,True),
                (6,360,0,True),(8,8,0,True),(10,30,0,True),
                (12,12,0,True)]+[(14,14,0,False),(30,30,0,False)]*2
    require(sorted(rows)==sorted(expected),'root column check')
    for line in sorted(rows):
        print('even',*line)
    mixed = [W for W in classes if sm.order(W[0])==15]
    require(len(mixed)==2 and all(len(v)==1344 for v in mixed)
            and sm.inv(mixed[0][0]) in mixed[1],'fifteens')
    print('fifteen',len(mixed),'inverse classes, H-centralizer 30')


def quintic(T,H,t):
    x = H[173]
    require(sm.order(x)==5,'five')
    fixes = centralizer(x,T)
    CH = centralizer(x,H)
    require(len(fixes)==25 and len(CH)==30 and t in fixes,'five fixes')
    C = sm.closure(fixes+CH)[1]
    require(len(C)==750,'centralizer')
    diffs = [sm.mul(t,z) for z in fixes]
    gens,P = sm.closure(diffs)
    require(len(P)==125 and all(sm.power(v,5)==sm.one for v in P),'exponent')
    Z = [sm.power(x,j) for j in range(5)]
    require(all(v in P for v in Z) and
            [v for v in P if all(sm.mul(v,g)==sm.mul(g,v) for g in gens)
             and v not in Z]==[],'centre')
    y = next(v for v in diffs if v not in Z)
    steps = [w for w in H if sm.conjugate(w,x,sm.inv(w)) in Z]
    Ngen,N = sm.closure(steps+fixes)
    require(len(steps)==120 and len(N)==3000,'normalizer')
    require(set(sm.orbit(x,Ngen)[0])==set(Z)-{sm.one},'central orbit')
    require(set(sm.orbit(y,Ngen)[0])==P-set(Z),'other orbit')
    require(not centralizer(y,T) and len(centralizer(y,P))==25,'y centralizers')
    require(len(centralizer(y,H))==5 and sm.conjugate(t,y,t)==sm.inv(y),
            'y inverter')
    print('five',len(fixes),'centralizer',len(C),'Sylow',len(P),'normalizer',len(N))
    print('five orbits 4 120, second class fixes 0 involutions, centralizer in P 25')


def main():
    rec = sm.load(ROOT/'B6/rank-data.json',sm.DIGESTS[1])
    row = sm.load(ROOT/'Shared/catalogue_data/words.json',sm.DIGESTS[2])['rows'][10]
    sm.one,sm.mul,G = sm.operations('McL',None,rec)
    sm.check_tuple(G,row)
    a,b = G
    orb,letters,H = sm.centralizer(a,[a,b,sm.inv(b)])
    H = sorted(H)
    require(len(H)==40320 and len(orb)==22275,'reference sizes')
    even(letters,H,a)
    quintic(orb,H,a)
    reject(even,letters,H[1:],a)
    reject(quintic,orb,H,b)
    reject(quintic,[],H,a)
    print('PASS reference tests and three negative controls')


if __name__=='__main__':
    sys.stdout.reconfigure(newline='\n')
    main()
