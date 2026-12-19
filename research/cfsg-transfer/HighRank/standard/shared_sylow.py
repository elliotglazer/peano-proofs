"""Bounded local checks for SharedSylow through SharedExchange. Python 3."""
from collections import Counter
from itertools import product

F = range(4)
zero = (0, 0, 0)
P = list(product(F, repeat=3))
# Coefficients of 1,w, with w^2=w+1. Addition is xor.
def m(a,b):
    z = a*(b & 1) ^ (a << 1)*(b >> 1)
    return z ^ (7 if z & 4 else 0)


def mul(p,q):
    return p[0]^q[0], p[1]^q[1], p[2]^q[2]^m(p[1],q[0])


def op(p,e):
    u,r,v = p
    if e & 2:
        u,r,v = r,u,v^m(u,r)
    if e & 1:
        u,r,v = m(u,u),m(r,r),m(v,v)
    return u,r,v


def require(cond,msg):
    if not cond:
        raise ValueError(msg)


def reject(f,*args):
    try:
        f(*args)
    except ValueError:
        return
    raise AssertionError("accepted bad input")


def action_test(action):
    for e in F:
        require(set(action(p,e) for p in P)==set(P),"not a permutation")
        for x,y in product(P,repeat=2):
            require(action(mul(x,y),e)==mul(action(x,e),action(y,e)),"action law")
        for p,d in product(P,F):
            require(action(action(p,e),d)==action(p,e^d),"action product")


def group_parents():
    elements = list(product(P,F))
    ind = {x:i for i,x in enumerate(elements)}
    tab = [bytes(ind[mul(x,op(y,i)),i^j] for y,j in elements) for x,i in elements]
    inv = [row.index(0) for row in tab]
    require(all(tab[y][x]==0 for x,y in enumerate(inv)),"right inverses")
    return elements,tab,inv


def span(table,gens):
    seen={0}
    todo=[0]
    for i in todo:
        for j in gens:
            k=table[i][j]
            if k not in seen:
                todo.append(k)
                seen.add(k)
    return seen


def check():
    require(all(m(a,b)==m(b,a) for a,b in product(F,repeat=2)), "coefficient order")
    require([m(2,x) for x in F]==[0,2,3,1],"wrong root")
    action_test(op)
    reject(action_test,lambda p,e: ((p[1],p[0],p[2]) if e & 2 else p))
    els,t,inv=group_parents()
    coset=[{x for x,(_,e) in enumerate(els) if e==i} for i in F]
    P0=coset[0]
    V={x for x in P0 if els[x][0][:2]==(0,0)}
    W={x for x in P0 if els[x][0][1]==0}
    E={x for x in P0 if els[x][0][0]==0}
    v=els.index(((0,0,1),0))
    z=els.index(((0,0,2),0))
    a=els.index(((1,0,0),0))
    invol={x for x in range(1,256) if not t[x][x]}
    def cc(A,x):
        return {i for i in A if t[i][x]==t[x][i]}
    def conjugate(g,x):
        return t[t[g][x]][inv[g]]
    def orbit(A,x):
        return {conjugate(g,x) for g in A}
    for i in (1,2,3):
        require(coset[i]&invol==orbit(P0,i),"outside class")
        print("operator",i,len(coset[i]&invol),len(cc(P0,i)))
    require(P0&invol==(W|E)-{0},"inside involutions")
    for bit in (0,1,2,3,4):
        Y=((0,), (0,1), (0,2), (0,3), (0,1,2,3))[bit]
        H=set.union(*(coset[i] for i in Y))
        elementary={frozenset([0])}
        for rank in range(4):
            following=set()
            for A in elementary:
                for b in invol&H-A:
                    if all(t[x][b]==t[b][x] for x in A):
                        following.add(frozenset(set(A)|{t[x][b] for x in A}))
            elementary=following
        require(elementary=={frozenset(W),frozenset(E)},"four-spaces")
    S=P0|coset[3]
    singular=(V-{0})|(coset[3]&invol)
    attached=(W|E)-V
    Q=span(t,singular)
    require(len(Q)==32 and Q&invol==singular,"Q generators")
    require({x for x in S if t[x][x]==v}==Q-singular-{0},"root test")
    require(all(cc(Q,i)==Q for i in (0,v)),"central line")
    require({i for i in Q if cc(Q,i)==Q}=={0,v},"extraspecial center")
    def coords(i):
        (u,r,w),e=els[i]
        require(i in Q and r==m(u,u),"Q coordinate domain")
        lin=w^m(w,w)^m(u,r)
        return (u,lin,e//3)
    reject(coords,a)
    for x,y in product(Q,repeat=2):
        s=tuple(i^j for i,j in zip(coords(x),coords(y)))
        require(s==coords(t[x][y]),"additive coordinates")
    for x in Q:
        u,b,d=coords(x)
        require(t[x][x]==(v if m(u,m(u,u))^(b*d) else 0),"quadratic form")
    require(cc(Q,a)==V and len(orbit(Q,a))==8,"involution lifts")
    counts=Counter()
    for x in singular:
        for y in orbit(Q,a):
            p=t[x][y]
            counts[v in span(t,[p])]+=1
    require(counts=={True:64,False:24},"pair classes")
    print("singular",len(singular),"roots",len(Q)-len(singular)-1,"attached",len(attached))
    field=P0|coset[1]
    for x in field&invol-E:
        require(len(cc(E,x))==4,"fixed plane")
        require({t[u][conjugate(x,u)] for u in E}==cc(E,x),"image equals kernel")
    require(len(cc(field,a))==32 and len(cc(field,1))==16,"field centralizers")
    require(cc(P0,3)&invol=={v} and len(cc(P0,3))==8,"quaternion")
    require(240*counts[True]*15+1920*195==604800,"group count")
    print("PASS local tables and two negative checks")


if __name__=="__main__":
    check()
