"""Exploratory search only. Choose a progression to add to a short binary interval."""
from math import isqrt,gcd
W=1<<32
sieve=bytearray([1])*(65536)
sieve[:2]=b'\0\0'
for i in range(2,256):
    if sieve[i]:
        sieve[i*i::i]=bytes(1+(65535-i*i)//i)
primes=[i for i in range(3,len(sieve),2) if sieve[i]]
top=(10**9,)*6
for h in (15015*2,2310*6,2310*5,2310*4,2310*7,2730*4,3570*3,3990*3,4290*3,4830*2,30030,6930,9240,10010,12012,13230,10920,13860,2310*8):
    L=W//h+2
    pairs=[(p,pow(h,-1,p)) for p in primes if h%p]
    for a in range(1,2500,2):
        if gcd(h,a)>1:continue
        s=bytearray([1])*L
        if a==1:s[0]=0
        for p,u in pairs:
            offset=max(0,(p*p-a+h-1)//h)
            j=offset+(-a*u-offset)%p
            if j<L:s[j::p]=bytes(1+(L-1-j)//p)
        t=s.rfind(b'\1',0,(W-7-a)//h+1)
        w=s[:t+1]
        gap=max(map(len,w.split(b'\1')))+1
        begin=a+h*w.find(b'\1')
        end=W-1-(a+t*h)
        b=max(h*gap+2, end, begin)
        score=max(b//2,L)
        rec=(score,h,a,gap,b,L)
        if rec < top:
            top=rec
            print(top, 'start',begin,'end',end, 'total',b//2+L, flush=True)
