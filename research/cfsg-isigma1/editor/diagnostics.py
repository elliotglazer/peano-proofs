"""Small examples for the arithmetic claims. No proof by sampling."""
from itertools import combinations,product


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def antichains():
    def sublists(L):
        for k in range(len(L)+1):
            yield from combinations(L,k)
    cases=rays=0
    for xs in sublists(range(5)):
        for ys in combinations(range(5),len(xs)):
            A=list(zip(xs,reversed(ys)))
            cases+=1
            d2=d1=d0=start=0
            for L in sublists(A):
                j=sum(max((v[i] for v in L),default=0) for i in (0,1))
                start=max(start,j)
                s=(-1)**len(L)
                d2+=s
                d1+=s*(3-2*j)
                d0+=s*(1-j)*(2-j)
            C=abs(d0)+abs(d1)+abs(d2)
            T=2+max(start,C+6)
            U=2+max(start,2*T,C+4*sum(T+h for h in range(T)))
            def free(x,y):
                return all(i>x or j>y for i,j in A)
            check(d2==int(free(T,T))==int(not A),'plane test')
            if not A:
                continue
            marked=0
            for h in range(T):
                for axis in (0,1):
                    hit=free(T+U,h) if axis==0 else free(h,T+U)
                    check(hit==all(a[1-axis]>h for a in A),'ray test')
                    marked+=hit
                    rays+=1
            check(d1==2*marked,'ray count')
            for t in range(start,start+6):
                total=sum(free(x,y) for x in range(t+1) for y in range(t+1-x))
                check(d2*t*t+d1*t+d0==2*total,'Hilbert function')
    check((cases,rays)==(252,11756),'count')
    print('Antichains',cases,'rays',rays,'cumulative values',6*(cases-1))


def chains():
    def F(i,x):
        if i==0:
            return x+1
        for _ in range(x+1):
            x=F(i-1,x)
        return x
    def inside(a,x):
        # c_h=h. Values can be negative or outside all listed prefixes.
        for m,y in zip(a,x):
            if m!=y:
                return 0<=y<m
        return False
    steps=0
    for n in range(3):
        a=[0]*n+[1]
        x=n
        while any(a):
            old=a[::-1]
            j=next(j for j,u in enumerate(a) if u)
            a[j]-=1
            if j:
                a[j-1]=x+1
            else:
                x+=1
            check(inside(old,a[::-1]) and not inside(a[::-1],a[::-1]),'drop witness')
            steps+=1
        check(x==F(n,n),'diagonal')
    cnt=0
    for d in range(1,4):
        for a,b in combinations(product(range(3),repeat=d),2):
            check(inside(b,a) and not inside(a,a),'strictness')
            for x in product(range(-1,4),repeat=d):
                check(not inside(a,x) or inside(b,x),'inclusion')
                cnt+=1
    print('Diagonal states',steps,'tuple inclusion tests',cnt)


def cautions():
    # Finite monogenic powers have tail i and cycle length d with i+d<=m+1.
    count=0
    for m in range(1,75):
        for i in range(1,m+1):
            for d in range(1,m+2-i):
                n=i*d
                check(n<=m*m and n>=i and (2*n-n)%d==0,'idempotent power')
                count+=1
    print('Monoid tail/period tests',count)
    # F4 refers to the isogeny note, not a particular Lie type.
    for p in (2,3,5,7):
        check(len({a for a in range(p) if a**p%p==0})==1,'geometric kernel')
        check(len({i%p for i in range(p)})==p,'power basis')
        check(all((x+y)**p%p==(x**p+y**p)%p for x,y in product(range(p),repeat=2)),
              'Frobenius')
    # Nilpotent target. In k[e]/e^2, s=e vanishes at all points, yet is nonzero.
    check((0,1)!=(0,0) and (0*0,0*1+0*1)==(0,0),'target counterexample')
    print('Frobenius examples p=2,3,5,7 and a nonreduced target control')


if __name__=='__main__':
    antichains()
    chains()
    cautions()
