"""Small searches for the power-of-two finite cover. No input files."""
from math import isqrt

def flags(h,n):
    a=bytearray([1])*n
    a[0]=0
    for d in range(3,isqrt(1+h*(n-1))+1,2):
        lo=(d*d+h-2)//h
        i=lo+(-pow(h,-1,d)-lo)%d
        if i<n:
            a[i::d]=bytes((n-1-i)//d+1)
    return a

def scan(h,stop=10000):
    size=min(1<<19,8*h+stop)
    a=flags(2,64*h)
    try: K=max(a[i::h//2].index(1) for i in range(h//2))
    except ValueError: K=128
    d=flags(h,size)
    T=int(d[::-1].translate(bytes.maketrans(b'\0\1',b'01')),2)
    U=0
    for i in range(stop):
        if d[i]:
            U|=T<<i
    holes=((1<<size)-1)&~U
    t=holes.bit_length()
    return t,K,h*(t+K)+3,bin(holes).count('1')

if __name__=='__main__':
    for j in range(1,19):
        h=1<<j
        print(j,h,*scan(h),flush=True)
