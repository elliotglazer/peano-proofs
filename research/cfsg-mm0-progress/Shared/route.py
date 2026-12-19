"""Exact local diagnostics on the entire subgroup lattice of a supplied table."""
from sections import contained, require, elements, mask
from cyclic import abelian


def power_two(k):
    return k>0 and not k&(k-1)


def elementary(G,H):
    """Return (prime,rank), or None for the identity and nonelementary groups."""
    size=H.bit_count()
    if size==1: return None
    p=next(k for k in range(2,size+1) if size%k==0)
    r=0
    while size%p==0:
        size//=p
        r+=1
    if size!=1: return None
    gens=G.generators[H]
    for x in gens:
        if any(G.T[x][y]!=G.T[y][x] for y in gens): return None
        y=0
        for _ in range(p): y=G.T[x][y]
        if y: return None
    return p,r


def commuting_graph(G):
    vertices={x for x in range(1,G.n) if G.T[x][x]==0}
    parts=[]
    while vertices:
        comp=[min(vertices)]
        vertices.remove(comp[0])
        for x in comp:
            more=[y for y in vertices if G.T[x][y]==G.T[y][x]]
            comp.extend(more)
            vertices.difference_update(more)
        parts.append(mask(comp))
    return parts


def strong(G,H):
    if H==G.full or H.bit_count()%2: return False
    for g in elements(G.full^H):
        conj=G.conjugate[g]
        # In a finite subgroup, evenness is equivalent to containing an involution.
        if any((1<<conj[x])&H for x in elements(H^1) if G.T[x][x]==0):
            return False
    return True


def central_modulo(G,D,L,N):
    """Preimage of C_(D/N)(L/N). N normal in D and N <= L <= D."""
    def commutes(x,y):
        # xy and yx lie in the same N-coset.
        return (1<<G.inverses[G.T[x][y]][G.T[y][x]])&N
    return mask(x for x in elements(D) if all(commutes(x,g) for g in G.generators[L]))


def char_two(G,D,N=1):
    normals=G.normals[D]
    require(N in normals,"denominator must be normal")
    core=max((Q for Q in normals if contained(N,Q) and power_two(Q.bit_count()//N.bit_count())),
             key=int.bit_count)
    return contained(central_modulo(G,D,core,N),core)


def component(G,D,N):
    """Find L/N subnormal perfect in D/N with L/Z simple."""
    reached={D}
    sequence=[D]
    for L in sequence:
        if L==N: continue
        ns=[A for A in G.normals[L] if A!=L and contained(N,A)]
        for A in ns:
            if A not in reached:
                reached.add(A)
                sequence.append(A)
        Z=central_modulo(G,L,L,N)
        if (L,Z) not in G.simple: continue
        # Perfectness in the quotient is exactly absence of a nontrivial
        # abelian quotient whose kernel in L contains N.
        if not any(central_modulo(G,L,L,A)==L for A in ns):
            return L
    return None


def facts(G,check=True):
    parts=commuting_graph(G)
    if check:
        exists=any(strong(G,H) for H in G.generators)
        require(exists==(len(parts)>1),"strong embedding comparison")
        if exists:
            for part in parts:
                stabilizer=mask(g for g,c in enumerate(G.conjugate)
                                if all((1<<c[x])&part for x in elements(part)))
                require(stabilizer in G.generators and strong(G,stabilizer),
                        "component stabilizer is not strongly embedded")
    prime_ranks={H:r for H in G.generators if (r:=elementary(G,H))}
    r2=max((r for p,r in prime_ranks.values() if p==2),default=0)
    locals2={G.normalizer[H] for H in G.generators if H!=1 and power_two(H.bit_count())}
    e=max((r for H,(p,r) in prime_ranks.items() if p!=2 and any(
        contained(H,L) for L in locals2)),default=0)
    T=all(char_two(G,L) for L in locals2)
    M=False
    O=True
    for D in {G.normalizer[H] for H in G.generators if H.bit_count()==2}:
        odd=max((N for N in G.normals[D] if N.bit_count()%2),key=int.bit_count)
        O &= odd==1
        present=component(G,D,odd) is not None
        if check:
            require(present!=char_two(G,D,odd),"component criterion")
        M |= present
    require(T==((not M) and O),"characteristic-two criterion")
    row=None
    if (G.full,1) in G.simple:
        if abelian(G.T): row="tag0"
        elif G.n%2: row="B1"
        elif len(parts)>1: row="B2"
        elif r2<=2: row="B3"
        elif M: row="B5"
        elif not T: row="B4 obstruction"
        elif e<=2: row="B6"
        elif e==3: row="B7"
        else: row="B8"
    return dict(r2=r2,e=e,involution_components=sorted(x.bit_count() for x in parts),
                component_type=M,odd_cores_trivial=O,characteristic_two_type=T,route=row)
