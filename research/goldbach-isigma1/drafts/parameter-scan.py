from time import perf_counter
from math import isqrt
T=perf_counter()
def log(*x):
    print(round(perf_counter()-T,3),*x,flush=True)
def table(h,L):
    v=1+L*h
    # primes up to sqrt(v) or all small residue representatives
    M=max(isqrt(v)+1,h*160)
    s=bytearray(b'\1')*(M+1)
    s[:2]=b'\0\0'
    for d in range(2,isqrt(M)+1):
        if s[d]:
            s[d*d::d]=bytes((M-d*d)//d+1)
    odds=[s[a::h].index(1) for a in range(1,h,2)]
    k=max(odds)
    A=bytearray(b'\1')*(L+1)
    A[0]=0
    for d in range(3,isqrt(v)+1,2):
        if not s[d]: continue
        lo=(d*d+h-2)//h
        i=lo+(-pow(h,-1,d)-lo)%d
        if i<=L: A[i::d]=bytes((L-i)//d+1)
    n=sum(A)
    mask=int(''.join(map(str,A[::-1])),2)
    return k,n,mask
for d,w in [(18,20),(19,20),(20,19),(17,19),(16,19),(12,15),(10,14),(8,12),(6,12),(4,10),(1,8)]:
    h=2**d;W=2**w
    k,n,S=table(h,W+16384)
    target=(1<<W)-1
    B=0
    t=0
    for i in range(1,16000):
        if (S>>i)&1:
            B|=S<<i
            t+=1
            if W-(B&target).bit_count()<2000: 
                if ((target&~B)>>2048)==0: break
    bad=(target&~B)
    log(d,w,k,n,bad.bit_length(),i,t,bad.bit_count(),(k+1+bad.bit_length())*h, 'maxrem',(bad & (-bad)).bit_length())

