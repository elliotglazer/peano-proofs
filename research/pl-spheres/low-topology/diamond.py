"""Integer cell check for the elementary saddle. Scale b=2.
Cells are convex intersections within closed coordinate quadrants.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


def require(ok,why):
    if not ok:
        raise ValueError(why)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cross(x,y):
    return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))


def intersect(eq):
    (a,b,c) = (row[:3] for row in eq)
    d,e,f = (row[3] for row in eq)
    det = dot(a,cross(b,c))
    if not det:
        return None
    return tuple(Q(v*d+w*e+u*f,det) for v,w,u in zip(cross(b,c),cross(c,a),cross(a,b)))


def part(sx,sy,lift):
    # Each row denotes a linear form <= right hand side.
    rows = ((-sx,0,0,0),(0,-sy,0,0),(sx,sy,0,8),(0,0,1,2),
            (0,0,-1,2),(lift*sx,-lift*sy,-lift,0))
    vv = set()
    for subset in combinations(rows,3):
        p = intersect(subset)
        if p is not None and all(dot(row,p)<=row[3] for row in rows):
            vv.add(p)
    require(all(q.denominator==1 for p in vv for q in p), "unexpected fractional vertex")
    vv = {tuple(map(int,p)) for p in vv}
    faces = {frozenset(p for p in vv if dot(row,p)==row[3]) for row in rows}
    faces = {f for f in faces if len(f)>=3}
    edges = {f & g for f,g in combinations(faces,2) if len(f & g)>=2}
    require(all(len(e)==2 for e in edges), "bad polyhedral edge")
    require(len(vv)-len(edges)+len(faces)==2, "cell boundary")
    return faces,edges


def topology(faces, all_edges, name):
    """Count edge-adjacent components and Euler characteristics."""
    ee = {f:{e for e in all_edges if e<=f} for f in faces}
    for f in faces:
        require(len(f)==len(ee[f]), name+" not polygonal")
    count = Counter(e for f in faces for e in ee[f])
    require(set(count.values())<={1,2},name+" nonmanifold edge")
    boundary = [e for e,k in count.items() if k==1]
    if boundary:
        require({*Counter(v for e in boundary for v in e).values()}=={2},name+" open rim")
    unseen = set(faces)
    stats = []
    while unseen:
        component = {unseen.pop()}
        stack = list(component)
        while stack:
            f = stack.pop()
            add = {g for g in unseen if ee[g]&ee[f]}
            component |= add
            unseen -= add
            stack.extend(add)
        vset = set().union(*component)
        eset = set().union(*(ee[f] for f in component))
        stats.append(len(vset)-len(eset)+len(component))
    return sorted(stats),len(boundary)


def test(lift):
    counts = Counter()
    edges = set()
    for sx,sy in product((-1,1),repeat=2):
        f,e = part(sx,sy,lift)
        counts.update(f)
        edges |= e
    require(set(counts.values())=={1,2},"bad cell count")
    outer = {f for f,k in counts.items() if k==1}
    top = {f for f in outer if all(t==2 for x,y,t in f)}
    bottom = {f for f in outer if all(t==-2 for x,y,t in f)}
    wall = {f for f in outer if all(abs(x)-abs(y)==t for x,y,t in f)}
    side = {f for f in outer if all(abs(x)+abs(y)==8 for x,y,t in f)}
    layers = (top,bottom,wall,side)
    require(sum(map(len,layers))==len(outer) and set.union(*layers)==outer,
            "unexpected quadrant wall")
    require(topology(outer,edges,"outer")==([2],0),"whole polyhedral side")
    expect = ([1],[1,1]) if lift==1 else ([1,1],[1])
    for name,faces,exp in zip(("top","bottom","wall","side"),layers,expect+([1],[1,1])):
        chi,rim = topology(faces,edges,name)
        require(chi==exp and rim>0,"wrong section type")
    attaching = bottom|side
    require(topology(attaching,edges,"attaching")[0]==expect[1],"side does not extend bottom")
    tracks = {e for e in edges if all(abs(x)+abs(y)==8 and abs(x)-abs(y)==z for x,y,z in e)}
    for e in tracks:
        require({v[2] for v in e}=={-2,2},"track not through the band")
        for x,y,t in e:
            require(2*abs(x)==8+t and 2*abs(y)==8-t,"wrong signs")
    require(len(tracks)==4,"tracks missing")
    print("lift",lift,"outer faces",len(outer),"inner faces",len(counts)-len(outer),
          "side tracks",len(tracks),"top/bottom disks",len(expect[0]),len(expect[1]),
          "attaching disks",len(topology(attaching,edges,"attach")[0]))
    return outer


def main():
    plus = test(1)
    minus = test(-1)
    reflected = {frozenset((y,x,-t) for x,y,t in f) for f in plus}
    require(reflected==minus,"reflection")
    require(len(plus & minus)==4,"wrong common wall")
    # Deliberately use half-width b, rather than 4b.
    def endpoints(half_width,t):
        x,y = half_width+t,half_width-t  # twice the coordinates
        return {(i*x,j*y) for i,j in product((-1,1),repeat=2)}
    require(len(endpoints(8,2))==4 and len(endpoints(8,-2))==4,"safe endpoints")
    require(len(endpoints(2,2))==2 and len(endpoints(2,-2))==2,"collapsed control")
    print("reflection and four common faces verified")
    print("half-width b control has only two endpoints at either end")


if __name__=="__main__":
    main()
