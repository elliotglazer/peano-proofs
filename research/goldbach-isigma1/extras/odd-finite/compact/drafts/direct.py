from math import gcd,isqrt,prod
X=2**26-1
exec(open('greedy.py').read().split('def greedy')[0])
pr=primes_list(X)
M=prod(pr)
P=sum(1<<(p//2) for p in pr)
A=prod(p for p in pr if p<=600)
def scan(W):
    goal=(1<<(W//2))-1
    x=[a for a in range(1,8192-W,2) if gcd(a,W)==1]
    p={a:P>>(a//2+1) for a in x}
    sets=[]
    for i in range(1,40):
        z={a for a in x if gcd(i*W-a,A)==1}
        sets.append(z)
        u=0
        for a in z:u|=p[a]
        if u&goal!=goal:
            sets.pop();break
    # Search cyclic order.
    lo={}
    for x0 in x:
        idx=x.index(x0)
        cyc=x[idx:]+x[:idx]
        used=tr=0
        for j,z in enumerate(sets,2):
            u=0
            for a in cyc:
                tr+=1
                if a in z:
                    used+=1
                    u|=p[a]
                    if u&goal==goal:break
            if lo.get(j,(10**9,))[0]>tr:lo[j]=(tr,used,x0)
    return lo
def large(H):
    i=X//H
    a=[q for q in range(1,840,2) if gcd(q,H)==1]
    result=[]
    if X%H<850:return None
    cum=0
    for j in range(1,i+1):
        for k in a:
            cum+=1
            if gcd(j*H+k,M)==1:
                result.append(k)
                break
    return (cum,max(result),X%H)
allw={W:scan(W) for W in range(5460,7800,210)}
tr=[]
for H in range(2310*36,2310*90,2310):
    m=large(H)
    if m is None:continue
    for W in allw:
        j=(H+m[1]+W)//W
        if j not in allw[W]:continue
        t,u,start=allw[W][j]
        tr.append((t+m[0],H,W,j,t,m[0],u,start,m[1]))
for v in sorted(tr)[:20]:print(v)

