"""Independent verification of the two progression tables up to 2**32-1.

Python 3.8 or later. A primorial gcd tests candidates above the trial
limit. For each even integer a direct pair search records the earliest
successful smaller addend. No sieve formulas or shift words are used.
"""
from math import gcd, isqrt, prod


def insist(cond, description):
    if not cond:
        raise ValueError(description)


H=30030
B=10**6
X=2**32-1


def prime_by_trial(n):
    if n % 2 == 0:
        return n == 2
    return n >= 3 and all(n%d for d in range(3,isqrt(n)+1,2))


small=[n for n in range(2,isqrt(X)+1) if prime_by_trial(n)]
insist(len(small)==6542 and small[-1]==65521,"trial-prime list")
largeprod=prod(small)
tinyprod=prod(p for p in small if p<=isqrt(B))


def tabulate(jump, limit, primorial):
    t=isqrt(limit)
    return [n for n in range(1,limit+1,jump)
            if (prime_by_trial(n) if n<=t else gcd(n,primorial)==1)]


odd=tabulate(2,B,tinyprod)
insist(len(odd)==78497 and odd[0]==3 and odd[-1]==999983,"odd primes")
use=set(odd)
# Replay binary coverage with the even integer as the outer index.
# For every target this code tests all smaller possible witnesses through
# the first positive one. The least prime in any valid decomposition is
# never larger than that prime's partner.
largest=0
hits=[]
checked=0
for m in range(6,B+1,2):
    for p in odd:
        if p>m//2:
            raise ValueError(("binary failure",m))
        if m-p in use:
            if p>largest:
                hits=[]
                largest=p
            if p==largest:
                hits.append(m)
            checked+=1
            break
    else:
        raise ValueError(("missing target",m))
insist(checked==B//2-2 and largest==523 and odd[97]==523,"binary coverage")
print("odd table",B//2,len(odd),odd[0],odd[-1])
print("even targets",checked,"greatest least prime",largest,
      "odd-prime position",odd.index(largest)+1)
print("exact targets needing final prime",*hits)
# Dropping one shift cannot suffice for this fixed schedule.
insist(all(all(m-p not in use for p in odd[:97]) for m in hits)
        and hits and largest<=hits[0]//2,"witness for final shift")

# Distinct odd prime summands in the long progression. The first call
# tested all odd integers up to one million, so cross-check the overlap.
insist(isqrt(X-4)==isqrt(X),"trial range")
tail=tabulate(H,X-4,largeprod)
insist([p for p in odd if (p-1)%H==0]==[p for p in tail if p<=B],
        "overlap")
chain=[3]+tail
insist(len(tail)==35252 and tail[0]==120121 and tail[-1]==4294950661,
        "progression primes")
print("progression table",1+(X-5)//H,len(tail),tail[0],tail[-1])
right=5
maxgap=0
pairs=[]
for j,p in enumerate(chain):
    left=p+4
    insist(left<=right+2 and left%2 and left<=X,("gap before",p))
    right=p+B
    if j:
        gap=p-chain[j-1]
        if gap>maxgap:
            maxgap=gap
            pairs=[]
        if gap==maxgap:
            pairs.append((chain[j-1],p))
insist(right>=X and X-chain[-1]==16634 and maxgap==990990,"last and gaps")
print("last remainder",X-chain[-1],"maximum gap",maxgap)
print("pairs at maximum gap",*pairs)
print("covered odd range",chain[0]+4,X,"count",(X-5)//2)
# Reject gap-versus-length without the two-unit correction and reject
# omission of the extra starting prime.
a,b=pairs[0]
hole=b+2
insist(a+maxgap<hole<b+4 and 7<tail[0]+4 and
        hole<=a+maxgap+2 and hole<=X and
        all(hole-p<4 or hole-p>maxgap for p in chain),
        "gap counterexample")
print("without the two-unit gap correction first exhibited hole",hole)
# A coverage word with one less upper bit reaches B-2 instead of B.
insist(2+2*(B//2-1)==B and 2+2*(B//2-2)<B,"upper bit")
print("all direct checks passed")

