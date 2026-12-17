"""Optional exact tests of the conventions in core 04 / evolution.tex.

At the origin g is I. The coordinate variables have weight 1 and t has
weight 2. Key (d,) is t in dimension d. All coefficients are integers.
Only the first time derivative at the origin is tested.
"""
from itertools import combinations_with_replacement, product

def require(condition, *context):
    if not condition:
        raise ValueError(context)

def combine(weighted):
    out = {}
    for multiplier, poly in weighted:
        for key, coeff in poly.items():
            out[key] = out.get(key, 0) + multiplier * coeff
    return {k: a for k, a in out.items() if a}

def replace(tup, idx, q):
    return tup[:idx] + (q,) + tup[idx+1:]

def run(d, seed, first):
    dim = range(d)
    t = (d,)
    cases = [(i, j) for i in dim for j in dim]
    triples = list(product(dim, repeat=3))
    fours = list(product(dim, repeat=4))
    numbers = seed
    def coefficient():
        nonlocal numbers
        numbers = numbers * 16807 % 2147483647
        return 2 * (numbers % 9 - 4)
    def mult(p, q, order):
        z = {}
        for x, a in p.items():
            rem = order - len(x) - x.count(d)
            if rem < 0:
                continue
            for y, b in q.items():
                if len(y) + y.count(d) <= rem:
                    xy = tuple(sorted(x + y))
                    z[xy] = z.get(xy, 0) + a * b
        return {k: a for k, a in z.items() if a}
    def partial(T, i):
        return {k[:k.index(i)] + k[k.index(i)+1:]: a*k.count(i)
                for k,a in T.items() if i in k}
    def const(p):
        return p.get((),0)
    def inv(g):
        # sum_{k=0}^4 (I-g)^k
        eye = {(i,j): ({():1} if i==j else {}) for i,j in cases}
        r = {k:combine(((1,eye[k]),(-1,g[k]))) for k in cases}
        out = term = eye
        for _ in range(4):
            term = {(i,j):combine((1,mult(term[i,q],r[q,j],4)) for q in dim)
                    for i,j in cases}
            out = {k:combine(((1,out[k]),(1,term[k]))) for k in cases}
        for i,j in cases:
            check = combine((1,mult(out[i,k],g[k,j],4)) for k in dim)
            require(check == eye[i,j],'inverse',i,j)
        return out
    def data(g):
        a = inv(g)
        low = {}
        for k,i,j in triples:
            temp = combine(((1,partial(g[j,k],i)),(1,partial(g[i,k],j)),
                            (-1,partial(g[i,j],k))))
            require(all(b%2==0 for b in temp.values()),'denominator',k,i,j)
            low[k,i,j] = {key:b//2 for key,b in temp.items()}
        conn = {(k,i,j):combine((1,mult(a[k,z],low[z,i,j],3)) for z in dim)
                for k,i,j in triples}
        upper = {}
        for i,j,k,l in fours:
            pieces = [(1,partial(conn[k,j,l],i)),(-1,partial(conn[k,i,l],j))]
            for p in dim:
                pieces += [(1,mult(conn[k,i,p],conn[p,j,l],2)),
                           (-1,mult(conn[k,j,p],conn[p,i,l],2))]
            upper[i,j,k,l] = combine(pieces)
        curv = {(i,j,k,l):combine((1,mult(g[k,p],upper[i,j,p,l],2)) for p in dim)
                for i,j,k,l in fours}
        ric = {(j,l):combine((1,upper[i,j,i,l]) for i in dim) for j,l in cases}
        scal = combine((1,mult(a[j,l],ric[j,l],2)) for j,l in cases)
        return conn,curv,ric,scal
    def gradient(arr, conn):
        out = {}
        for idx, term in arr.items():
            for i in dim:
                pieces = [(1,partial(term,i))]
                for slot,j in enumerate(idx):
                    pieces.extend((-1,mult(conn[p,i,j],arr[replace(idx,slot,p)],1))
                                  for p in dim)
                out[(i,)+idx] = combine(pieces)
        return out
    def laplacian(arr, conn):
        grad = gradient(arr,conn)
        hess = gradient(grad,conn)
        return {idx:sum(const(hess[(i,i)+idx]) for i in dim) for idx in arr}
    def frame(arr, idx):
        return sum(const(ric[i,p])*const(arr[replace(idx,slot,p)])
                   for slot,i in enumerate(idx) for p in dim)
    # First build arbitrary smooth spatial metric germs with g(0)=I.
    g = {}
    for i,j in cases:
        if i<=j:
            poly = {():1} if i==j else {}
            for deg in range(1 if first else 2,5):
                for m in combinations_with_replacement(dim,deg):
                    a = coefficient()
                    if a:
                        poly[m] = a
            g[i,j] = g[j,i] = poly
    c0,r0,b0,s0 = data(g)
    # Insert t times the prescribed velocity. This comparison uses neither
    # the connection variation formula nor the claimed curvature evolution.
    flowed = {idx:combine(((1,g[idx]),(-2,mult({t:1},b0[idx],4)))) for idx in g}
    conn,rm,ric,scal = data(flowed)
    for idx in fours:
        spatial = {key:a for key,a in rm[idx].items() if d not in key}
        require(spatial == r0[idx],'spatial term',idx)
    grad_ric = gradient(ric,conn)
    grad_rm = gradient(rm,conn)
    lap_rm = laplacian(rm,conn)
    lap_ric = laplacian(ric,conn)
    lap_scal = laplacian({():scal},conn)[()]
    wrong_gamma = wrong_frame = wrong_cross = wrong_trace = 0
    for k,i,j in triples:
        def D(u,v,w):
            return const(grad_ric[u,v,w])
        lhs = conn[k,i,j].get(t,0)
        rhs = -D(i,j,k)-D(j,i,k)+D(k,i,j)
        require(lhs==rhs,'connection variation',d,k,i,j,lhs,rhs)
        wrong_gamma += int(lhs != -rhs)
        div = sum(const(grad_rm[p,p,k,i,j]) for p in dim)
        require(div==D(i,k,j)-D(j,k,i),'contracted Bianchi',k,i,j)
    def R(i,j,k,l):
        return const(rm[i,j,k,l])
    for idx in fours:
        i,j,k,l = idx
        convective = frame(rm,idx)
        lhs = rm[idx].get(t,0)+convective-lap_rm[idx]
        gram = sum(R(i,j,p,q)*R(k,l,p,q) for p,q in cases)
        cross = sum(R(i,p,k,q)*R(j,p,l,q)-R(i,p,l,q)*R(j,p,k,q)
                    for p,q in cases)
        require(lhs == gram+2*cross,'curvature reaction',d,idx,lhs,gram+2*cross)
        wrong_frame += int(lhs-convective != gram+2*cross)
        wrong_cross += int(lhs != gram+cross)
    for i,j in cases:
        lhs = ric[i,j].get(t,0)+frame(ric,(i,j))-lap_ric[i,j]
        rhs = 2*sum(R(i,p,j,q)*const(ric[p,q]) for p,q in cases)
        require(lhs==rhs,'Ricci trace',d,i,j,lhs,rhs)
        wrong_trace += int(lhs != -rhs)
    lhs = scal.get(t,0)-lap_scal
    rhs = 2*sum(const(ric[i,j])**2 for i,j in cases)
    require(lhs==rhs,'scalar evolution',d,lhs,rhs)
    return wrong_gamma,wrong_frame,wrong_cross,wrong_trace

if __name__=='__main__':
    print('d cases gamma+bianchi Rm Ric scal | mismatches for wrong gamma, frame, mixed coefficient, trace')
    for n in (2,3,4):
        rows = [run(n,s,f) for s in (237,571,804) for f in (False,True)]
        bad = [sum(col) for col in zip(*rows)]
        require(all(bad[i]>0 for i in (0,1,3)), 'undetected control',n,bad)
        require(bad[2]>0 if n>=3 else bad[2]==0, 'cross control',n,bad)
        m = len(rows)
        print(n,m,2*m*n**3,m*n**4,m*n**2,m,'|',*bad)

