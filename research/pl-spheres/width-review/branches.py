"""Exact oriented-chain models of simultaneous pinches.

Interpret a chain as a dict from increasing tuples of vertex indices to
integer coefficients. Orient before sorting. Tests use no source data.
"""
from itertools import combinations
from collections import Counter


def require(ok, info):
    if not ok:
        raise ValueError(info)


def add(c, vertices, coefficient):
    """Insert an oriented simplex, returning False on a degeneracy."""
    t = tuple(vertices)
    if len(set(t)) != len(t):
        return False
    sign = (-1)**sum(u>v for i,u in enumerate(t) for v in t[i+1:])
    key = tuple(sorted(t))
    c[key] = c.get(key,0)+sign*coefficient
    if not c[key]:
        del c[key]
    return True


def plus(*chains):
    answer = {}
    for c in chains:
        for t,a in c.items():
            add(answer,t,a)
    return answer


def scale(c,a):
    return {t:x*a for t,x in c.items() if x*a}


def faces(t):
    for i in range(len(t)):
        yield t[:i]+t[i+1:],(-1)**i


def boundary(c):
    d = {}
    for t,a in c.items():
        for f,s in faces(t):
            add(d,f,s*a)
    return d


def cone(p,c):
    d = {}
    for t,a in c.items():
        require(add(d,(p,)+t,a),"cone vertex")
    return d


def image(c, f):
    d = {}
    for t,a in c.items():
        add(d,(f.get(v,v) for v in t),a)
    return d


def prism(c, f):
    d = {}
    for t,a in c.items():
        for i in range(len(t)):
            vertices = t[:i+1]+tuple(f[v] for v in t[i:])
            require(add(d,vertices,(-1)**i*a),"prism")
    require(plus(boundary(d),prism_boundary(c,f)) ==
            plus(image(c,f),scale(c,-1)),"prism chain rule")
    return d


def prism_boundary(c,f):
    b=boundary(c)
    return prism(b,f) if b and len(next(iter(b)))>0 else {}


def vertices(c):
    return set(v for t in c for v in t)


def verify_sphere_local(c):
    """Check top cycle, adjacency and sphere links using closed surfaces."""
    require(c and not boundary(c),"integral cycle")
    require(all(abs(a)==1 and len(t)==4 for t,a in c.items()),"facets")
    ridges = Counter(f for t in c for f,_ in faces(t))
    require(set(ridges.values())=={2},"two facets per ridge")
    for v in vertices(c):
        link = [tuple(a for a in t if a!=v) for t in c if v in t]
        edges = Counter(e for t in link for e,_ in faces(t))
        points = vertices(link)
        require(len(points)-len(edges)+len(link)==2,"link Euler")
        require(set(edges.values())=={2},"link edge degree")
        # Link of a vertex of this surface must be a single cycle.
        for u in points:
            arcs = [tuple(z for z in t if z!=u) for t in link if u in t]
            need = vertices(arcs)
            seen = {min(need)}
            while True:
                more = {a for arc in arcs if set(arc)&seen for a in arc}
                if more <= seen:
                    break
                seen |= more
            require(need==seen,"vertex link cycle")
        seen = {min(points)}
        while True:
            more = {a for e in edges if set(e)&seen for a in e}
            if more <= seen:
                break
            seen |= more
        require(points==seen,"connected link")
    # Whole dual graph is connected.
    stars = {}
    for t in c:
        for f,_ in faces(t):
            stars.setdefault(f,set()).add(t)
    pend = [next(iter(c))]
    seen = set()
    while pend:
        t=pend.pop()
        if t in seen:
            continue
        seen.add(t)
        pend.extend(s for f,_ in faces(t) for s in stars[f] if s not in seen)
    require(len(seen)==len(c),"connected complex")


def base():
    # Boundary of a four-simplex, followed by splitting each tetrahedron once.
    c=boundary({(0,1,2,3,4):1})
    d={}
    for j,(t,a) in enumerate(sorted(c.items())):
        d=plus(d,cone(5+j,boundary({t:a})))
    verify_sphere_local(d)
    return d


def construct(k):
    """Retain the outside of k disjoint inner tetrahedra, one per old facet."""
    d=base()
    old = {}
    new = {}
    f = {}
    poles=[]
    ends=[]
    for i,(t,a) in enumerate(sorted(d.items())):
        if i>=k:
            add(old,t,a)
            add(new,t,a)
            continue
        sphere = boundary({t:a})
        offset=10+10*i
        f1={v:offset+j for j,v in enumerate(t)}
        f2={v:offset+4+j for j,v in enumerate(sorted(f1.values()))}
        seam=image(sphere,f1)
        far=image(seam,f2)
        ring=scale(prism(sphere,f1),-1)
        old_pole=offset+8
        new_pole=offset+9
        old_branch=plus(scale(prism(seam,f2),-1),cone(old_pole,far))
        new_branch=cone(new_pole,seam)
        require(boundary(old_branch)==seam==boundary(new_branch),"matched rim")
        require(boundary(plus(ring,old_branch))==sphere,"old boundary")
        require(boundary(plus(ring,new_branch))==sphere,"new boundary")
        # Map the far transverse sphere and its entire cone to the new pole.
        for v in vertices(far)|{old_pole}:
            f[v]=new_pole
        require(image(old_branch,f)==new_branch,"local chain transfer")
        poles.append(new_pole)
        ends.append(vertices(far)|{old_pole})
        old=plus(old,ring,old_branch)
        new=plus(new,ring,new_branch)
    verify_sphere_local(old)
    verify_sphere_local(new)
    return old,new,f,poles,ends


def simplicial(old,new,f):
    low = set()
    for t in new:
        for j in range(1,5):
            low.update(combinations(t,j))
    return all(tuple(sorted(set(f.get(v,v) for v in t))) in low for t in old)


def trial(k):
    old,new,f,poles,ends=construct(k)
    require(simplicial(old,new,f),"bad map")
    require(image(old,f)==new,"degree one")
    require(image(old,f)!=scale(new,-1),"orientation control")
    # A constant map is simplicial but has zero degree.
    bad={v:poles[0] for v in vertices(old)}
    require(simplicial(old,new,bad) and not image(old,bad),"constant control")
    if k>=2:
        bad=f.copy()
        for v in ends[0]:
            bad[v]=poles[1]
        require(not simplicial(old,new,bad),"wrong pole allowed")
    # Every new facet has precisely one nondegenerate inverse facet.
    mult=Counter()
    for t,a in old.items():
        target=tuple(sorted(f.get(v,v) for v in t))
        if len(set(target))==4:
            mult[target]+=1
    require(set(mult)==set(new) and set(mult.values())=={1},"facet multiplicity")
    return len(old),len(new)


if __name__=="__main__":
    print("seams old-facets new-facets")
    for k in range(1,21):
        old_size,new_size=trial(k)
        print(k,old_size,new_size)
    print("20 orientation controls, 20 degree-zero controls, 19 wrong-pole controls")
