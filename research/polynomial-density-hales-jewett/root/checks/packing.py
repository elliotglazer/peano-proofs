"""Replay the finite 47/100 example on the old branch, independently of Node."""
from hashlib import sha256
from itertools import permutations
from math import comb
from pathlib import Path

def require(q):
    if not q:
        raise ValueError("invalid packing")

def search():
    bit = {(i,j): 1 << k for k,(i,j) in enumerate(
           (i,j) for i in range(5) for j in range(i,5))}
    def mask(*ix):
        return sum(bit[i,j] for i in ix for j in ix if i <= j)
    pool = []
    for a,b,c in permutations(range(5),3):
        line = [0]
        for ix in [(a,b),(a,),(a,c),(b,),(c,),(b,c)]:
            line.append(line[-1]^mask(*ix))
        outside = ((1<<15)-1) ^ mask(a,b,c)
        j = outside
        while True:
            pool.append(tuple(v|j for v in line))
            if not j:
                break
            j = (j-1) & outside
    state = 42
    order = list(range(len(pool)))
    best = []
    for _ in range(25):
        for i in range(len(order)-1,0,-1):
            state ^= (state << 13) & 0xffffffff
            state ^= state >> 17
            state ^= (state << 5) & 0xffffffff
            j = state % (i+1)
            order[i], order[j] = order[j], order[i]
        used = set()
        chosen = []
        for i in order:
            if used.isdisjoint(pool[i]):
                chosen.append(pool[i])
                used.update(pool[i])
        if len(chosen)>len(best):
            best = chosen
    print(len(pool), 'candidates,',len(best),'chosen')
    return best

def check(cycles):
    seen = set()
    for cycle in cycles:
        require(len(cycle)==7)
        for u,v in zip(cycle, cycle[1:] + cycle[:1]):
            require(type(u) is int and 0<=u<32768 and u not in seen)
            require(type(v) is int and 0<=v<32768)
            seen.add(u)
            # Use the diagonal of the change to infer its unique possible side.
            lo,hi = sorted([u,v])
            diff = u^v
            require(diff and (lo & diff)==0)
            side = [diff>>k & 1 for k in (0,5,9,12,14)]
            k=0
            for a in range(5):
                for b in range(a,5):
                    require((diff>>k & 1)==side[a]*side[b])
                    k+=1
    require(len(seen)==13804)
    return sha256(b''.join(int(v).to_bytes(2,'little') for C in cycles for v in C)).hexdigest()

def density(count):
    # Count ordered pairs of five-sets by the intersection with the first.
    total = sum(comb(5,j)*comb(37,5-j)*2**comb(j,2) for j in range(6))
    bad = total - comb(42,5)
    require((total,bad)==(987666,136998))
    gap = 47*65536*total**3-100*((32768-count)*total**3 + count*bad**3)
    require(gap>0)
    return gap

def reject(fn, x):
    try:
        fn(x)
    except ValueError:
        return
    raise ValueError('bad control')

if __name__=='__main__':
    p = search()
    print('Packing digest',check(p))
    print('Positive integer slack',density(len(p)))
    reject(check,[p[0]]+p[:-1])
    reject(check,[p[0][:-1]]+p[1:])
    reject(check,[(0,2,*p[0][2:])]+p[1:])
    reject(check,[(32,1,*p[0][2:])]+p[1:])
    reject(density,1966)
    print('Rejected overlap, short cycle, nondiagonal change, mixed change and insufficient count.')
