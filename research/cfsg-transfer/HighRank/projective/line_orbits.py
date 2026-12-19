"""Literal image checks for 47-lines.md §§2–5. Requires Python 3 and NumPy."""
from pathlib import Path
from math import prod
import sys
import numpy as np

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / 'HighRank' / 'balance'))
from rotation import INPUTS, read, decode, check_assignment, require, reject


def matrices(index, name, n, p):
    table = read(BASE, *INPUTS[4])['rows'][index]
    require(table['name'] == name, 'wrong index')
    data = (read(BASE,*INPUTS[0]) if index == 18
            else read(BASE,*INPUTS[2])['groups'])
    record = data[name]
    require((record['p'],record['n']) == (p,n), 'wrong field or dimension')
    generators = np.array(list(decode(record)))
    unit = np.eye(n,dtype=np.uint16)
    check_assignment(table, generators, p, unit)
    bad = dict(table, words=[[0]])
    reject(check_assignment, bad, generators, p, unit)
    return generators.astype(np.int16)


def null(a,p):
    """One row for each free variable in increasing column order."""
    a = a.copy() % p
    rows,cols = a.shape
    step = 0
    pivots,free = [],[]
    for j in range(cols):
        hits = np.flatnonzero(a[step:,j])
        if not len(hits):
            free.append(j)
            continue
        k = hits[0]+step
        a[[step,k]] = a[[k,step]]
        a[step] = (a[step]*pow(int(a[step,j]),-1,p))%p
        other = np.flatnonzero(a[:,j])
        other = other[other!=step]
        a[other] = (a[other]-a[other,j,None]*a[step])%p
        pivots.append(j)
        step += 1
    b = np.zeros((len(free),cols),dtype=np.int16)
    b[np.arange(len(free)),free] = 1
    b[:,pivots] = -a[:step,free].T % p
    return b


def powers(t,h,p):
    a = np.eye(len(t), dtype=np.int16)
    for _ in range(h):
        a = (a@t)%p
    return a


def verify_perms(g,n):
    unit = np.arange(n,dtype=np.int32)
    for x in g:
        require(np.array_equal(np.sort(x),unit), 'invalid permutation')


def fi_stabilizers(edges):
    """Incremental stabilizer chain with exact full-array comparisons."""
    n = 3510
    unit = np.arange(n,dtype=np.int32)
    generators = list(edges)
    base = []
    for count in range(17):
        levels = []
        current = generators
        for i in range(5):
            if not current:
                break
            if len(base)==i:
                base.append(int(np.flatnonzero(current[0]!=unit)[0]))
            seed = base[i]
            tree = {seed:(unit,unit)}
            points = [seed]
            for y in points:
                for g in current:
                    z = int(g[y])
                    if z in tree:
                        continue
                    t = g[tree[y][0]]
                    inv = np.empty_like(unit)
                    inv[t] = unit
                    tree[z] = t,inv
                    points.append(z)
            levels.append((current,points,tree))
            current = [h for h in current if h[seed]==seed]
        require(not current, 'Fi22 base short')
        added = False
        for i in reversed(range(len(levels))):
            current,points,tree = levels[i]
            for y in points:
                for g in current:
                    t = tree[int(g[y])][1][g[tree[y][0]]]
                    for j in range(i+1,len(levels)):
                        z = int(t[base[j]])
                        if z==base[j]:
                            continue
                        if z not in levels[j][2]:
                            break
                        t = levels[j][2][z][1][t]
                    if not np.array_equal(t,unit):
                        generators.append(t)
                        added = True
                        break
                if added:
                    break
            if added:
                break
        if not added:
            lengths = [len(b) for a,b,c in levels]
            require(base==[1,0,3,6,11] and count==16,'Fi22 discovery')
            require(lengths==[3510,2816,1680,243,16], 'Fi22 lengths')
            require([len(a) for a,b,c in levels]==[18,16,12,7,4], 'Fi22 lists')
            require(prod(lengths)==64561751654400,'Fi22 order')
            print(18,base,lengths,prod(lengths),flush=True)
            return
    raise ValueError('Fi22 insertion bound')


def fi22():
    x,y = matrices(18,'Fi22',77,3)
    unit = np.eye(77,dtype=np.int16)
    inverses = [x,powers(y,12,3)]
    require(all(np.array_equal(g@h%3,unit)
                for g,h in zip((x,y),inverses)), 'Fi22 inverse')
    points = [x]
    seen = {x.tobytes():0}
    edges = [[],[]]
    counts = [0]*4
    for t in points:
        u = x@t%3
        for k in range(1,4):
            if np.array_equal(powers(u,k,3),unit):
                counts[k] += 1
                break
        for i,g in enumerate((x,y)):
            w = ((g@t%3)@inverses[i])%3
            key = w.tobytes()
            if key not in seen:
                require(len(points)<3510, 'Fi22 overrun')
                seen[key] = len(points)
                points.append(w)
            edges[i].append(seen[key])
    require(counts==[0,1,693,2816], 'Fi22 products')
    edges = np.asarray(edges,np.int32)
    verify_perms(edges,3510)
    fi_stabilizers(edges)


def invert(generators):
    n = generators.shape[1]
    inv = np.empty_like(generators)
    labels = np.arange(n,dtype=np.int32)
    for j,g in enumerate(generators):
        inv[j,g] = labels
        require(np.all(inv[j,g]==labels),'inverse')
    return inv


def level_tree(gens,unit,root,length,depth):
    n = len(unit)
    parent = np.full(n,-1,np.int32)
    last = np.full(n,-1,np.int32)
    height = np.zeros(n,np.int32)
    points = [root]
    parent[root] = root
    for x in points:
        for j,y in enumerate(gens[:,x].tolist()):
            if parent[y]==-1:
                points.append(y)
                parent[y],last[y],height[y] = x,j,height[x]+1
        require(len(points)<=length, 'orbit cap')
    require(len(points)==length and height.max()==depth,'orbit data')
    return gens,np.array(points,np.int32),parent,last,invert(gens),depth


def samples(level,unit):
    gens,points,parent,last,inverse,depth = level
    root = points[0]
    def path(y,reverse):
        out = unit
        for _ in range(depth):
            if y==root:
                break
            j = last[y]
            out = inverse[j][out] if reverse else out[gens[j]]
            y = parent[y]
        require(y==root,'parent chain')
        return out
    chosen = []
    for j in range(1,90):
        u = points[(108*j+19*j*j)%len(points)]
        g = gens[(j+1)%len(gens)]
        h = path(g[u],True)[g[path(u,False)]]
        if np.array_equal(h,unit) or any(np.array_equal(h,z) for z in chosen):
            continue
        chosen.append(h)
        if len(chosen)==7:
            break
    return np.array(chosen,dtype=np.int32)


def strip(level,targets,images):
    """Left multiply the rows by the inverses on their target-to-root paths."""
    _,points,parent,last,inverse,depth = level
    root = points[0]
    active = np.flatnonzero(targets!=root)
    for _ in range(depth):
        if not len(active):
            break
        y = targets[active]
        require(np.all(parent[y]!=-1),'unreached strip target')
        images[active] = inverse[last[y,None],images[active]]
        targets[active] = parent[y]
        active = active[targets[active]!=root]
    require(not len(active), 'strip depth')
    return images


def short_orders(index,edges,base,spec,expected):
    n = edges.shape[1]
    verify_perms(edges,n)
    unit = np.arange(n,dtype=np.int32)
    levels = []
    current = edges
    for i,(m,size,depth) in enumerate(spec):
        require(len(current)==m,'list size')
        require(np.all(current[:,base[:i]]==base[:i]), 'earlier points')
        level = level_tree(current,unit,base[i],size,depth)
        levels.append(level)
        current = samples(level,unit)
        print(index,'level',i,m,size,depth,flush=True)
    require(not len(current),'unterminated chain')
    for i,level in enumerate(levels):
        generators,points,parent,last,_,_ = level
        images = np.empty((n,len(base)),np.int32)
        images[points[0]] = base
        for y in points[1:]:
            images[y] = generators[last[y]][images[parent[y]]]
        for g in generators:
            for start in range(0,len(points),32768):
                chunk = points[start:start+32768]
                out = strip(level,g[chunk],g[images[chunk]])
                for j in range(i+1,len(levels)):
                    out = strip(levels[j],out[:,j].copy(),out)
                require(np.all(out==base),'residue moves base')
        print(index,'all edges checked at',i,flush=True)
    order = prod(len(level[1]) for level in levels)
    require(order==expected,'group order')
    print(index,order,flush=True)


def suz_base(entries,base):
    mats = [np.frombuffer(entries[i],np.uint8).reshape(64,64).astype(np.int16)
            for i in base]
    unit = np.eye(64,dtype=np.int16)
    w = null(sum(mats[j] for j in (0,3,4,5,6,7))-unit,3)
    require(len(w)==1,'Suz initial eigenspace')
    for dim in (11,64):
        ann = null(np.vstack([w]+[w@g.T%3 for g in mats]),3)
        require(64-len(ann)==dim,'Suz generated span')
        w = null(ann,3)


def suz():
    a = matrices(13,'Suz',64,3)
    require(all(np.array_equal(g@g%3,np.eye(64)) for g in a),'Suz involutions')
    cap = 135135
    gens = a.astype(np.float32)
    entries = [a[0].astype(np.uint8).tobytes()]
    seen = {entries[0]:0}
    edges = np.full((7,cap),-1,np.int32)
    pos = 0
    while pos<len(entries):
        end = min(pos+384,len(entries))
        b = np.frombuffer(b''.join(entries[pos:end]),np.uint8).reshape(-1,64,64)
        for j,g in enumerate(gens):
            new = np.flatnonzero(edges[j,pos:end]<0)
            if not len(new):
                continue
            # Nonnegative integers at most 8*64**2. No rounding.
            batch = (g@b[new].astype(np.float32)@g).astype(np.uint16)%3
            for i,t in zip(new.tolist(),batch.astype(np.uint8)):
                h = t.tobytes()
                if h not in seen:
                    require(len(entries)<cap,'Suz bound')
                    seen[h] = len(entries)
                    entries.append(h)
                y = seen[h]
                require(edges[j,y] in (-1,pos+i),'Suz involution edge')
                edges[j,pos+i] = y
                edges[j,y] = pos+i
        pos = end
    require(len(entries)==cap,'Suz orbit')
    base = [0,12345,60341,1,2,3,4,5,34,11709,13891]
    suz_base(entries,base)
    reject(suz_base,entries,[0]*len(base))
    del entries,seen
    short_orders(13,edges,base,[(7,135135,24),(7,55296,8),(7,60,3)],
                 448345497600)


def normalize(a):
    """First nonzero entry to one over F5, and leave zero rows at zero."""
    pivot = a[np.arange(len(a)),np.argmax(a!=0,axis=1)]
    return (np.array([0,1,3,2,4],np.int16)[pivot,None]*a)%5


def hn_form(gens,unit,v):
    w = null(np.vstack([g.T-unit for g in gens[:4]]),5)
    require(len(w)==1,'HN dual line')
    dual = [powers(g,m-1,5).T for g,m in zip(gens,(4,7,4,2,5))]
    require(all(np.array_equal(h.T@g%5,unit) for g,h in zip(gens,dual)), 'dual')
    # Echelonize pairs of columns with first component as pivot block.
    n = 133
    rows = np.zeros((n,2*n),np.int16)
    def add(x,y):
        z = np.hstack([x,y])%5
        z = (z-z[:n]@rows)%5
        indices = np.flatnonzero(z[:n])
        if not len(indices):
            return False
        j = indices[0]
        z = z*pow(int(z[j]),-1,5)%5
        rows[:] = (rows-rows[:,j,None]*z)%5
        rows[j] = z
        return True
    add(v,w[0])
    seq = [(v,w[0])]
    for x,y in seq:
        for g,h in zip(gens,dual):
            a,b = g@x%5,h@y%5
            if add(a,b):
                seq.append((a,b))
            if len(seq)==n:
                break
        if len(seq)==n:
            break
    require(np.array_equal(rows[:,:n],unit),'HN pair span')
    f = rows[:,n:]
    require(np.array_equal(f,f.T) and len(null(f,5))==0,'HN nonsingular form')
    require(all(np.array_equal(((g.T@f)%5)@g%5,f) for g in gens),'HN invariance')
    require((v@f%5)@v%5!=0,'HN norm')
    return f


def hn_base(entries,base,form):
    n = 133
    def batch(data):
        return np.frombuffer(b''.join(data),np.uint8).reshape(-1,n)
    v = batch([entries[i] for i in base]).astype(np.int16)
    u = v@form%5
    require(np.all(u@v.T%5!=0),'HN pair positivity')
    codes = []
    wt = 5**np.arange(len(base),dtype=np.uint64)
    b = u.astype(np.float32)
    for i in range(0,len(entries),6000):
        q = batch(entries[i:i+6000]).astype(np.float32)
        z = (q@b.T).astype(np.int16)%5
        codes.append(normalize(z).astype(np.uint64)@wt)
    k,idx,count = np.unique(np.concatenate(codes),return_index=True,return_counts=True)
    singleton = np.sort(idx[(count==1)&(k!=0)])
    require(len(singleton)==66909,'HN singleton count')
    m = batch([entries[j] for j in singleton[:512]]).astype(np.int16)
    require(len(null(m,5))==0,'HN singleton span')


def hn():
    a = matrices(21,'HN',133,5)
    unit = np.eye(133,dtype=np.int16)
    v = null(np.vstack([g-unit for g in a[:4]]),5)
    require(len(v)==1,'HN seed line')
    f = hn_form(a,unit,v[0])
    gens = a.astype(np.float32)
    cap = 1539000
    entries = [normalize(v)[0].astype(np.uint8).tobytes()]
    seen = {entries[0]:0}
    edges = np.full((5,cap),-1,np.int32)
    pos = 0
    while pos<len(entries):
        end = min(pos+4096,len(entries))
        block = np.frombuffer(b''.join(entries[pos:end]),np.uint8)
        b = block.reshape(-1,133).astype(np.float32)
        for j,g in enumerate(gens):
            t = normalize((b@g.T).astype(np.int16)%5).astype(np.uint8)
            for i,w in enumerate(t):
                h = w.tobytes()
                if h not in seen:
                    require(len(entries)<cap,'HN bound')
                    seen[h] = len(entries)
                    entries.append(h)
                edges[j,pos+i] = seen[h]
        pos = end
    require(len(entries)==cap,'HN orbit')
    print(21,len(entries),'lines',flush=True)
    base = [0,12345,60341,871930,515238,732928,832249,1111111,906255,1377914]
    hn_base(entries,base,f)
    reject(hn_base,entries,base,np.zeros_like(f))
    del entries,seen
    short_orders(21,edges,base,[(5,1539000,26),(7,354816,9),(7,500,5)],
                 273030912000000)


if __name__=='__main__':
    tests = {'13':suz,'18':fi22,'21':hn}
    chosen = sys.argv[1:] or list(tests)
    require(all(j in tests for j in chosen),'choose 13, 18 and/or 21')
    reject(verify_perms,np.array([[0,0,1]],np.int32),3)
    tx = np.array([[1,0,2]],np.int32)
    level = level_tree(tx,np.arange(3,dtype=np.int32),0,2,1)
    reject(strip,level,np.array([2],np.int32),np.array([[0]],np.int32))
    for j in chosen:
        tests[j]()
    print('PASS',*chosen)

