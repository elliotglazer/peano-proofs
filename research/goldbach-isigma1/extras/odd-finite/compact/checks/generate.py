"""Produce the finite certificate by trial division. No gcd or supplied prime list."""
from math import isqrt


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


W,H=7560,120120
P=[prime(2*j+1) for j in range(4096)]
bits=[]
for i in range(1,16):
    want=set(range(1,3781))
    for a in range(1,464,2):
        if not(a%3 and a%5 and a%7):
            continue
        hit=prime(i*W-a)
        bits.append(int(hit))
        if hit:
            want={k for k in want if not P[k+(a-1)//2]}
        if not want:
            break
    if want:
        raise ValueError(("low",i))
for i in range(1,559):
    for a in range(1,104,2):
        if not(a%3 and a%5 and a%7 and a%11 and a%13):
            continue
        hit=prime(i*H+a)
        bits.append(int(hit))
        if hit:
            break
    else:
        raise ValueError(("high",i))
word=sum(b<<j for j,b in enumerate(bits))
if len(bits)!=3152 or word.bit_length()!=3152:
    raise ValueError("unexpected length")
text=format(word,"x")
for start in range(0,len(text),64):
    print(text[start:start+64])
