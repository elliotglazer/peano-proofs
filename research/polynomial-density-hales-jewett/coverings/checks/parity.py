"""Independent binary-row reduction. No truth of a paper theorem is inferred."""
from itertools import combinations
def proof():
    n=5
    bits=1<<n
    edges=tuple(combinations(range(n),2))
    one=lambda g,z:1<<(bits*g+z)
    def assignments(g,u,z):
        return sum(one(g,z|b) for b in range(bits) if not (b&~u))
    pivots={}
    def reduce(v):
        while v and v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        return v
    rows=0
    masks=[sum(1<<e for e,(i,j) in enumerate(edges) if u & (1<<i) and u & (1<<j)) for u in range(32)]
    for g in range(1<<len(edges)):
        for u,e in enumerate(masks):
            if not e or g&e:continue
            for z in range(bits):
                if z&u:continue
                vec=assignments(g,u,z)^one(g|e,z)^one(g|e,z|u)
                rows+=1
                rem=reduce(vec)
                if rem:pivots[rem.bit_length()]=rem
    print('rank',len(pivots),'rows',rows,flush=True)
    target=assignments(7,19,4)
    print('target residual zero',reduce(target)==0)
    print('all-one residual nonzero',reduce(one(7,0))!=0)
    return len(pivots)==29935 and not reduce(target) and reduce(one(7,0))!=0
if __name__=='__main__':
    if not proof(): raise SystemExit('witness test failed')
