from math import gcd,prod,isqrt,factorial
W,B,H,X=7560,120960,120120,(1<<26)-1 
def prime_list(n):
    b=[0]+[1]*((n-1)//2)
    for p in range(3,isqrt(n)+1,2):
        if b[p//2]:
            for i in range(p*p//2,len(b),p):
                b[i]=0
    return [2*i+1 for i,x in enumerate(b) if x]
def exponent(x,p,h,kind):
    if kind=='pow':
        return 64
    if kind=='bound':
        e=0;m=p
        while m<=x:
            e+=(h+m-1)//m
            m*=p
        return e
    if kind=='simple':
        return 1+(2*h)//p
    if kind=='tight':
        return 1+int(h*1.25)//p
    if kind=='noisy':
        return 1+h//p
    if kind=='min':
        return 1
    if kind=='quant':
        return 1+h//p*2
    raise ValueError(kind)
def mask(pr,x,h,kind,seive):
    if kind=='fact':return factorial(max(isqrt(x),1024))
    return prod(p**exponent(x,p,h,kind) for p in pr if p*p<=x and seive%p)
def cover(kind,prt=False):
    pr=prime_list(isqrt(X))
    P=sum(1<<(p//2) for p in pr)
    A0=prod(p for p in pr if p*p<=B)
    M0=prod(pr)
    A=prod(p for p in pr if p<100)
    M=prod(p for p in pr if p<100)
    if prt:print(kind,'lengths', A.bit_length(), M.bit_length())
    F=lambda q: pow(2,q-1,q)==1
    aa=[a for a in range(1,464) if gcd(a,W)==1]
    hh=[a for a in range(1,104) if gcd(a,H)==1]
    goal=(1<<(W//2))-1
    low=[]; high=[]; total=0; gw=0
    for i in range(1,16):
        y=[i*W-a for a in aa]
        n=1
        z=n//gcd(A,n)
        gw+=1
        v=0
        for a,q in zip(aa,y):
            total+=1
            k=(gcd(A0,q)==1 if kind=='all' else F(q) if kind=='power' else gcd(A,q)==1 and F(q))
            if k:
                low.append(q)
                v|=P>>((a+1)//2)
                if v&goal==goal:break
        assert v&goal==goal
    rows=list(range(1,559))
    for a in hh:
        y=[i*H+a for i in rows]
        if not y:break
        n=1
        z=n//gcd(M,n)
        gw+=1
        ix=[]
        for i,q in zip(rows,y):
            total+=1
            k=(gcd(M0,q)==1 if kind=='all' else F(q) if kind=='power' else gcd(M,q)==1 and F(q))
            if k: high.append(q)
            else: ix.append(i)
        rows=ix
    assert not rows
    highok= gcd(prod(high),M0)==1 and gcd(prod(low),A0)==1
    if prt:
        print('result',len(low),len(high),total,gw,'false',sum(gcd(q,A0)>1 for q in low),sum(gcd(q,M0)>1 for q in high))
        print([q for q in low if gcd(q,A0)>1],[q for q in high if gcd(q,M0)>1])
if __name__=='__main__':
    from timeit import timeit
    for k in ['all','power','combo']:
        cover(k,True)
        print('runtime',timeit(lambda:cover(k),number=10)*100)

