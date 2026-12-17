"""Verify a supplied hit word at 2^26 with a single product gcd."""
from math import gcd,prod
from pathlib import Path


def require(b,key):
    if not b:
        raise ValueError(key)


W,H,X = 7560,120120,(1<<26)-1
B=16*W
P=(1<<4096)-2
for d in range(3,90,2):
    u=d*d//2
    count=1+(4095-u)//d
    P &= ~((((1<<(d*count))-1)//((1<<d)-1))<<u)
primes=[2*j+1 for j in range(4096) if (P>>j)&1]
M=prod(primes)
D=(1<<3780)-4
for p in primes[:39]:
    D &= ~(P<<(p//2))
require(len(primes)==1027 and D==0 and primes[38]==173,"initial pairs")
low=[a for a in range(1,464,2) if a%3 and a%5 and a%7]
high=[a for a in low if a<=103 and a%11 and a%13]


def verify(word):
    require(word>0,"word")
    selected=[]
    for i in range(1,16):
        D=(1<<3780)-1
        for a in low:
            bit=word&1
            word>>=1
            if bit:
                q=i*W-a
                if i==1:
                    require((P>>(q//2))&1,"first row membership")
                else:
                    selected.append(q)
                D &= ~(P>>((a+1)//2))
                if not D:
                    break
        require(D==0,"extension")
    last=3
    for i in range(1,559):
        for a in high:
            bit=word&1
            word>>=1
            if bit:
                q=i*H+a
                selected.append(q)
                require(last<q<=last+B-2,"no gap")
                last=q
                break
        else:
            raise ValueError("row")
    require(word==0,"trailing bits")
    require(4<=X-last<=B,"endpoint")
    require(8191<min(selected)<=max(selected)<=X,"products")
    A=prod(selected)
    require(gcd(A,M)==1,"gcd")
    return (len(selected),A.bit_length(),M.bit_length(),last)


word=int(''.join((Path(__file__).resolve().parents[1]/"certificate.hex").read_text().split()),16)
if __name__=="__main__":
    require(word.bit_length()==3152,"length")
    print("factors, product bits, M bits, last prime",*verify(word))
    for variant,reason in [
        (word | ((word+1)&~word),"first row membership"),
        (word >> 1321 << 1321,"extension"),
        (word & ((1<<1321)-1),"row"),
        (word | (1<<3152),"trailing bits"),
        (word ^ (3<<1321),"gcd"),
    ]:
        try:
            verify(variant)
        except ValueError as e:
            require(str(e)==reason,("other rejection",str(e)))
            print("rejected",reason)
        else:
            raise ArithmeticError("unexpected success")
