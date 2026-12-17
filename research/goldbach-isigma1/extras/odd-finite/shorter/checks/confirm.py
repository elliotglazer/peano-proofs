"""Independent 2^26 check. No sieve, prime products or binary masks."""
from functools import lru_cache


def check(condition):
    if not condition:
        raise RuntimeError("Control failed")


@lru_cache(None)
def prime(n):
    if n<2:
        return False
    d=2
    while d*d<=n:
        if n%d==0:
            return False
        d+=1
    return True


W, H = 7560, 120120
B, X = 120960, 67108863
low = [a for a in range(1,464,2) if a%3 and a%5 and a%7]
high = [a for a in low if a<=103 and a%11 and a%13]
check(len(low)==107 and len(high)==22)

odds = [n for n in range(3,8192) if prime(n)]
check(len(odds)==1027 and sum(n<=347 for n in odds)==68)
targets = range(6,W+1,2)
first = [t for t in targets if all(not prime(t-p) for p in odds[:38])]
check(first and all(prime(t-odds[38]) for t in first))
check(odds[38]==173 and prime(2))
print("after only 38 base shifts", *first)

trials = used = 0
missing = []
for i in range(1,16):
    largest = 0
    for t in range(i*W+2,(i+1)*W+1,2):
        for ix,a in enumerate(low,1):
            q=i*W-a
            if prime(q) and prime(t-q):
                check(3<=t-q<=8191)
                largest=max(largest,ix)
                if a==463:
                    missing.append(t)
                break
        else:
            raise ValueError(t)
    trials+=largest
    used+=sum(prime(i*W-a) for a in low[:largest])
check(trials==1321 and used==526 and missing)
print("low trials, retained", trials, used)
print("lost without offset 463", *missing)

rows = [3]
trials = 0
missed = []
for i in range(1,559):
    for a in high:
        trials+=1
        if prime(i*H+a):
            if a==103:
                missed.append(i)
            rows.append(i*H+a)
            break
    else:
        raise ValueError(i)
check(trials==1831 and missed)
print("high trials", trials)
print("lost rows without offset 103", *missed)
d,x,y=max((y-x,x,y) for x,y in zip(rows,rows[1:]))
check(4<=X-rows[-1]<=B and rows[1]==120121 and rows[-1]==67026961 and d<=B-2)
print("largest gap", d, x, y)
check(x+d+2==y+2<y+4)
print("lost at bound equal to gap", y+2)
check(rows[1]+4>7 and rows[-2]+B<X)
print("first and last", rows[0], rows[-1], X-rows[-1])
