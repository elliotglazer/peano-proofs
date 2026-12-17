"""Apply the two shift directions at 2^28 and recheck by direct divisions."""
from math import gcd,prod,isqrt


def check(value):
    if not value:
        raise ArithmeticError("Failed comparison")


X,W,B,H = (1 << 28)-1,15120,241920,240240
check(16*W==B and X==1117*H+87375 and isqrt(X)==16383 and isqrt(B)==491)

P = (1 << 8192)-2
for d in range(3,128,2):
    for k in range(d*d//2,8192,d):
        P &= ~(1 << k)
primes = [2*j+1 for j in range(8192) if P & (1 << j)]
small = [p for p in primes if p <= 491]
check(len(primes)==1899 and len(small)==93)
A,M=prod(small),prod(primes)
low = [a for a in range(1,594) if gcd(a,W)==1]
high = [a for a in range(1,104) if gcd(a,H)==1]
check(len(low)==136 and len(high)==22)
word = (1 << 7560)-4
for i,p in enumerate(primes,1):
    word &= ~(P << (p//2))
    if word==0:
        break
check(i==39 and p==173 and word==0)
ends,low_used,low_tried = [],0,0
for i in range(1,16):
    word=(1 << 7560)-1
    for a in low:
        low_tried+=1
        if gcd(i*W-a,A)==1:
            low_used+=1
            word &= ~(P >> ((a+1)//2))
            if word==0:
                break
    check(word==0)
    ends.append(a)
check((low_tried,low_used,max(ends))==(1660,628,593))
print("base and extending",39,low_tried,low_used)
print("last offsets",*ends)
rows = [3]
high_tried=0
for i in range(1,1118):
    for a in high:
        high_tried+=1
        if gcd(i*H+a,M)==1:
            rows.append(i*H+a)
            break
    check(i+1==len(rows))
check(high_tried==3992 and max(p-i*H for i,p in enumerate(rows))==103)
print("rows",len(rows)-1,high_tried,rows[1],rows[-1],X-rows[-1])

# Direct check without the sieve or products. Test every even complement.
def prime(n):
    if n<2:
        return False
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            return False
    return True


def independent():
    ps={q for q in range(3,16384,2) if prime(q)}
    small=sorted(ps)[:39]
    before=[s for s in range(6,15121,2) if not any(s-q in ps for q in small[:-1])]
    check(before and all(s-173 in ps for s in before))
    print("after only 38",*before)
    missing=[]
    sums,words=0,0
    for i in range(1,16):
        qs=[i*15120-a for a in range(1,594,2) if a%3 and a%5 and a%7]
        hits=[(k,q) for k,q in enumerate(qs,1) if prime(q)]
        take=0
        for n in range(i*15120+2,(i+1)*15120+1,2):
            k,q=next((k,q) for k,q in hits if n-q in ps)
            if q==i*15120-593:
                missing.append(n)
            take=max(k,take)
        sums+=take
        words+=sum(k<=take for k,q in hits)
        check(i*15120-qs[take-1]==ends[i-1])
    check(sums==1660 and words==628 and missing)
    print("without offset 593",*missing)
    last=3
    missing=[]
    maxgap=(0,0,0)
    trials=0
    for i in range(1,1118):
        for a in range(1,104,2):
            if a%3 and a%5 and a%7 and a%11 and a%13:
                trials+=1
                q=i*240240+a
                if prime(q):
                    if a==103:
                        missing.append(i)
                    check(q==rows[i])
                    maxgap=max(maxgap,(q-last,last,q))
                    last=q
                    break
        else:
            raise ArithmeticError(i)
    check(missing and trials==3992 and 4<=X-last<=B and maxgap[0]<=B-2)
    print("without offset 103",*missing)
    print("max gap, from, to",*maxgap)


independent()
