"""Independent transcription and multiplicity checks for the triple argument."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

import dual85 as t


def require(ok):
    if not ok:
        raise ArithmeticError('failed transcription or counting test')


def table():
    require((t.N,t.Y,t.M)==(84,10000*t.S,458))
    require(t.NB==(83,42,83,42))
    tex = Path(__file__).with_name('manuscript.tex').read_text(encoding='utf-8')
    body = tex.split(r'\begin{tabular}{r|rrrrrr}', 1)[1].split(r'\end{tabular}', 1)[0]
    lines = [row.rstrip('\\').strip() for row in body.splitlines() if '&' in row]
    read = [[field.strip() for field in row.split('&')] for row in lines[1:]]
    names = (['$' + str(i) + '/8$' for i in range(17)]
             + ['$' + str(i) + '/4$' for i in range(8, 25)] + ['unit'])
    require(len(read) == len(names) == len(t.DATA) == 35)
    require([row[0] for row in read] == names)
    require(tuple(tuple(int(z) for z in row[1:]) for row in read) == t.DATA)
    print('checked 35 rows and 210 coefficients')


def multiplicities():
    # Attach a formal variable to each non-edge and one common variable
    # to all triangles. Compare enumeration by unit edge and by opposite pair.
    V = range(5)
    edges = list(combinations(V, 2))
    for mask in range(1 << len(edges)):
        E = {edge for j, edge in enumerate(edges) if mask & (1 << j)}
        inc = {x: set() for x in V}
        for a, b in E:
            inc[a].add(b)
            inc[b].add(a)
        by_edge = [0] * (len(edges) + 1)
        by_pair = [0] * (len(edges) + 1)
        def index(a, b):
            return -1 if b in inc[a] else edges.index(tuple(sorted((a, b))))
        for a, b in E:
            for c in V:
                if c in (a, b):
                    continue
                if c in inc[a]:
                    by_edge[index(b, c)] += 1
                elif c in inc[b]:
                    by_edge[index(a, c)] += 1
        for a, b in edges:
            by_pair[index(a, b)] += (2 - int((a, b) in E))*len(inc[a] & inc[b])
        require(by_edge == by_pair)
    print('checked multiplicities on 1024 labelled graphs')


def cheb(x):
    return 2*x*x-1, 4*x**3-3*x, 8*x**4-8*x*x+1, 16*x**5-20*x**3+5*x


def spot_checks():
    # At selected exact grid arguments take the midpoint of each verified
    # phi interval, with 1 and 0 fixed. Evaluate the displayed formulas in
    # fractions, checking the scaling and the sign of the integer estimates.
    def phi(r):
        if r in (0, 1):
            return (r, r)
        return tuple(Q(u+v, 2*t.P) for u,v in t.phi(int(r*t.S)))
    def data(r):
        row = t.U if r == 1 else t.table(int(r*t.S), r > 2)
        return tuple(Q(z, t.Y) for z in row)
    def h(r, s):
        a = data(r)
        value = sum(w*z*(1+p-q)/t.N for w,z,p,q in zip(t.A,a,phi(r),phi(s)))
        if r:
            cosines = cheb((1+r*r-s*s)/(2*r))
            value += sum(w*z*f/d for w,z,f,d in zip(t.B,a[2:],cosines,(83,42,83,42)))
        return value
    for i in range(193):
        r = Q(i, 32)
        x = int(r*t.S)
        a = data(r)
        for c in range(3 if r <= 2 else 1):
            cost = c + 2*int(r>2)
            cost += sum(w*(c*(p-2)-(l+z)**2*p/t.N)
                        for w,l,z,p in zip(t.A,t.L,a,phi(r)))
            cost -= sum(w*(c*f+z*z/d)
                        for w,z,f,d in zip(t.B,a[2:],cheb(1-r*r/2),(83,42,83,42)))
            if c:
                cost += c*(2-int(r==1))*(h(r,Q(1))+h(Q(1),r)-t.G)
            cost -= t.ETA*int(r==1)
            floor = Q(t.cost(c,x,x,r>2,r==1), t.SCALE)
            require(0 <= cost-floor <= Q(1, 10**6))
        for s in (abs(1-r), min(1+r,Q(6)), max(r,1-r)):
            if 1 in (r,s):
                continue
            y = int(s*t.S)
            floor = Q(t.corner(x,y,r>2,s>2),t.Z*t.Y*t.P)
            require(0 <= h(r,s)+h(s,r)-floor <= Q(1, 10**6))
    print('checked integer enclosures against rational formulas at 193 distances')


if __name__ == '__main__':
    table()
    multiplicities()
    spot_checks()
