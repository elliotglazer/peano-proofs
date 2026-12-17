"""Find short word sizes for the two progressions. Not a proof input."""
from math import isqrt,gcd
X=1<<32
S=bytearray([1])*65536
S[:2]=b'\0\0'
for i in range(2,256):
    if S[i]: S[i*i::i]=bytes(1+(65535-i*i)//i)
primes=[i for i in range(3,len(S),2) if S[i]]
best=(10**9,)
for h in (2*3*5*7*11*13,2*3*5*7*11*6,2*3*5*7*11*7, 2*3*5*7*11*8,2*3*5*7*13*6,2*3*5*7*17*5,2*3*5*7*19*4,2*3*5*11*17*3):
    L=(X-2)//h+1
    pairs=[(p,pow(h,-1,p)) for p in primes if h%p]
    record=(10**9,)
    for a in range(1,h,2):
        if gcd(h,a)>1:continue
        s=bytearray([1])*L
        if a==1:s[0]=0
        for p,u in pairs:
            offset=max(0,(p*p-a+h-1)//h)
            j=offset+(-a*u-offset)%p
            if j<L:s[j::p]=bytes(1+(L-1-j)//p)
        t=s.rfind(b'\1',0,(X-5-a)//h+1)
        w=s[:t+1]
        mid=w.strip(b'\0')
        gap=max(map(len,mid.split(b'\1')))+1
        begin=a+h*w.find(b'\1')
        end=X-1-(a+t*h)
        b=max(h*gap+2, end, begin-1)
        rec=(max(b//2,L),h,a,gap,b,L,begin,end,b//2+L)
        if a==1 or rec<best:
            print(rec,flush=True)
        best=min(best,rec)
        record=min(record,rec)
        if best[0]<=1<<18:break
    print("h done",record,flush=True)
