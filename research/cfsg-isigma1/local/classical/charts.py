"""Finite checks for the classical matrix inputs, independent of any Lean build."""
from hashlib import sha256
from itertools import product

def check(ok, message):
    if not ok:
        raise ValueError(message)

def bit(x,i):
    return x >> i & 1

def signs(x):
    return (-1)**bin(x).count("1")

def transpose(edges):
    return {(s,t):v for (t,s),v in edges.items()}

def chart(family,r):
    """Weights and sparse raising matrices with (target,source) keys."""
    if family=="A":
        weights=[tuple((a==i)-(a==i+1) for i in range(r)) for a in range(r+1)]
        return weights,[{(i,i+1):1} for i in range(r)]
    if family=="C":
        weights=[tuple(h*((a==i)-(a==i+1)) for i in range(r))
                 for h in (1,-1) for a in range(r)]
        u=[{(i,i+1):1,(r+i+1,r+i):-1} for i in range(r-1)]
        return weights,u+[{(r-1,2*r-1):1}]
    check(family in ("B","D"),"unknown family")
    weights=[]
    for s in range(1<<r):
        w=[bit(s,i)-bit(s,i+1) for i in range(r-1)]
        w+=[2*bit(s,r-1)-1 if family=="B" else bit(s,r-2)+bit(s,r-1)-1]
        weights.append(tuple(w if family=="B" else w[::-1]))
    u=[{(s^(3<<i),s):1 for s in range(1<<r) if (s>>i)&3==2}
       for i in range(r-1)]
    h=1<<(r-1)
    if family=="B":
        return weights,u+[{(s+h,s):1 for s in range(h)}]
    return weights,[{(s+3*h//2,s):1 for s in range(h//2)}]+u[::-1]

def exterior(r,ops):
    """Apply rightmost factor first. G is the grade sign, C and A toggle a bit."""
    edges={}
    for s in range(1<<r):
        t,v=s,1
        for op,i in reversed(ops):
            if op=='G':
                v*=signs(t)
                continue
            if bit(t,i)==(op=='C'):
                v=0
                break
            v*=signs(t&((1<<i)-1))
            t^=1<<i
        if v:
            edges[t,s]=v
    return edges

def spin_check(f,r,roots):
    for i,u in enumerate(roots):
        j=i if f=='B' else r-1-i
        if j<r-1:
            plus=[('C',j),('A',j+1)]
            minus=[('C',j+1),('A',j)]
        elif f=='B':
            plus=[('C',j),('G',0)]
            minus=[('G',0),('A',j)]
        else:
            plus=[('C',j-1),('C',j)]
            minus=[('A',j),('A',j-1)]
        check(exterior(r,plus)==u and exterior(r,minus)==transpose(u),"exterior signs")
    if f=='B':
        check(roots[-1]!=exterior(r,[('C',r-1)]),"missing grade sign control")

def mul(a,b):
    out={}
    columns={k:(j,c) for (k,j),c in b.items()}
    for (i,k),d in a.items():
        if k in columns:
            j,c=columns[k]
            out[i,j]=c*d
    return out

def cartan(f,r,i):
    edges=[(j,j+1) for j in range(r-1)]
    if f=='D':
        edges=[(0,2)]+edges[1:]
    row=[2*(i==k)-int((i,k) in edges or (k,i) in edges) for k in range(r)]
    if f=='C' and i==r-1: row[r-2]=-2
    if f=='B' and i==r-2: row[r-1]=-2
    return tuple(row)

def verify(f,r):
    w,u=chart(f,r)
    m=len(w)
    if f in ('B','D'): spin_check(f,r,u)
    check(len(set(w))==m and all(sum(col)==0 for col in zip(*w)),"weight sum")
    for i,a in enumerate(u):
        rows={t for t,s in a}
        cols={s for t,s in a}
        check(len(rows)==len(a)==len(cols) and not rows&cols and a,"arrow support")
        check(all(abs(x)==1 for x in a.values()),"unit signs")
        check(all((t in rows)-(t in cols)==w[t][i] for t in range(m)),"coroot diagonal")
        delta={tuple(v-z for v,z in zip(w[t],w[s])) for t,s in a}
        check(delta=={cartan(f,r,i)},"Cartan row")
        for j,b in enumerate(u):
            if i!=j:
                check(mul(a,transpose(b))==mul(transpose(b),a),"mixed bracket")
        if f=='A':
            check({(r-s,r-t):(-1)**(t+s+1)*v for (t,s),v in a.items()}==u[r-1-i],
                  "A graph")
        if f=='C':
            jmat={(i,i+r):1 for i in range(r)}
            jmat.update({(i+r,i):-1 for i in range(r)})
            check(mul(transpose(a),jmat)=={k:-v for k,v in mul(jmat,a).items()},
                  "symplectic signs")
            check(not mul(mul(transpose(a),jmat),a),"symplectic quadratic")
        if f=='D':
            h=1<<(r-1)
            check({(t^h,s^h):signs(t)*signs(s)*v for (t,s),v in a.items()}==
                  u[1-i if i<2 else i],"D graph")
    for s,wt in enumerate(w):
        if f=='A':
            check(w[r-s]==tuple(-x for x in wt[::-1]),"A torus")
        if f=='D':
            t=s^(1<<(r-1))
            check(signs(s)*signs(t)==-1,"D negative scalar square")
            check(w[t]==(wt[1],wt[0])+wt[2:],"D torus")
    return m,sum(map(len,u)),str((w,[sorted(a.items()) for a in u])).encode()

def corner_check():
    """One short-chain subgroup in twisted A, rank 2 over q=5."""
    # In F_25 choose c^2=2 so c^5=-c, c^-1=3c.
    check(pow(2,2,5)==4 and 2*3%5==1,"trace-zero choice")
    def mm(a,b):
        i,j,k,l=a
        u,v,w,z=b
        return tuple(x%5 for x in (i*u+j*w,i*v+j*z,k*u+l*w,k*v+l*z))
    def inv(a):
        i,j,k,l=a
        return l,-j%5,-k%5,i
    def x(t): return (1,t%5,0,1)
    def y(t): return (1,0,t%5,1)
    def comm(a,b): return mm(mm(a,b),mm(inv(a),inv(b)))
    def w(s): return mm(mm(x(s),y(-pow(s%5,3,5))),x(s))
    h=mm(w(2),w(-1))
    check(h==(2,0,0,3),"rank-one torus")
    for u in (x,y):
        check({comm(h,u(t)) for t in range(5)}=={u(t) for t in range(5)},
              "derived transvections")
    generators=(x(1),y(1))
    elements={x(0)}
    for _ in range(5**4):
        larger=elements|{mm(a,b) for a in elements for b in generators}
        if larger==elements: break
        elements=larger
    check(elements=={(i,j,k,l) for i,j,k,l in product(range(5),repeat=4)
                     if (i*l-j*k)%5==1},"SL2 subgroup")
    # An element has corners (i,c*j,c^-1*k,l), determinant 1.
    # Frobenius negates the off-diagonals. Apply inverse, transpose and reversal.
    def reverse(a):
        i,j,k,l=a
        return l,j,k,i
    for i,j,k,l in elements:
        check(reverse(inv((i,-j%5,-k%5,l)))==(i,j,k,l),"twisted fixed corner")
    centre={a for a in elements if all(mm(a,b)==mm(b,a) for b in generators)}
    check(len(elements)==120 and len(centre)==2,"subgroup centre")
    print("Twisted A rank 2, q=5, corner subgroup 120, subgroup centre 2")

if __name__=="__main__":
    for family,low,high in [('A',1,15),('B',2,9),('C',3,12),('D',4,9)]:
        digest=sha256()
        total=0
        for rank in range(low,high+1):
            m,count,data=verify(family,rank)
            total+=count
            digest.update(data)
        print(f'{family} {low}..{high}, last dimension {m}, total raising entries {total}, SHA256 {digest.hexdigest()}')
    corner_check()
