from math import gcd,isqrt,prod
def primes_list(X):
    ok=[0]+[1]*((isqrt(X)-1)//2)
    for p in range(3,isqrt(isqrt(X))+1,2):
        if ok[p//2]:
            for a in range(p*p//2,len(ok),p):
                ok[a]=0
    return [2*j+1 for j,x in enumerate(ok) if x]
def greedy(rows):
    curr=0
    for a,p in rows.items():curr|=p
    goal=curr
    taken=[]
    visits=0
    while curr:
        visits+=popcnt(curr)
        a=max(rows,key=lambda q:popcnt(curr&rows[q]))
        wins=popcnt(curr&rows[a])
        curr &= ~rows[a]
        taken.append((a,wins))
    return taken,visits,goal
popcnt=lambda n:bin(n).count('1')
def main(X,W,H,B,nrows,pr,P,A,M,blow,bhigh):
    L=(1<<(W//2))-1
    low=[a for a in range(1,blow+1,2) if gcd(a,W)==1]
    high=[a for a in range(1,bhigh+1,2) if gcd(a,H)==1]
    vals={a: P>>(a//2+1)&L for a in low}
    verts={i:{a:vals[a] for a in low if gcd(i*W-a,A)==1} for i in range(1,B//W)}
    ind=[greedy(r) for r in verts.values()]
    if any(hit!=L for take,v,hit in ind):return None
    aux=[len(take) for take,v,hit in ind]
    print('auxiliary min',sum(aux),max(aux),aux, 'low options',len(low))
    curr=[L for i in verts]
    use=[];visits=0
    while any(curr):
        candidate=lambda a:sum(popcnt(curr[i-1]&x[a]) for i,x in verts.items() if a in x)
        a=max(low,key=candidate)
        visits+=sum(x!=0 for x in curr)
        use.append(a)
        low.remove(a)
        for i,x in verts.items():curr[i-1]&=~x.get(a,0)
    print('common',len(use),visits,use)
    ph={a:sum(1<<(i-1) for i in range(1,nrows+1) if gcd(i*H+a,M)==1) for a in high}
    highs,cnt,goal=greedy(ph)
    if goal!=(1<<nrows)-1:print('high failed'); return
    print('high',len(highs),cnt,highs)
    return len(use),visits,cnt
if __name__=='__main__':
    X=2**26-1
    W=7560;B=16*W;H=120120
    pr=primes_list(X);P=sum(1<<(p//2) for p in pr)
    A=prod(p for p in pr if p*p<=B)
    M=prod(pr)
    print(main(X,W,H,B,X//H,pr,P,A,M,631,839))
