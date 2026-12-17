"""Check fixed alternative prime-addend schedules for the first table.

These are experiments, independent of the proof's 98-shift schedule.
They do not alter the interval [4,10**6] or the progression prime chain.
Run python3 -I -B alternate_rows.py from this directory.
"""
from math import isqrt
B=10**6
# Ordinary sieve directly on integer indices.
a=bytearray([1])*(B+1)
a[0:2]=bytes(2)
for d in range(2,isqrt(B)+1):
    if a[d]:
        for i in range(d*d,B+1,d):
            a[i]=0
primes=[i for i in range(3,B,2) if a[i]]
schedules=[
    (50,[4561,1951,21179,457,14771,15497,2503,2707,12539,13009,8543,3061,263]),
    (66,[1579,7841,523,367,557]),
    (72,[13049,151579]),
    (76,[13879]),
    (77,[829]),
    (97,[523]),
]
# For each target find its least possible prime in the first 97 odd primes.
# Only 236 targets will still need attention after the first 50.
uncovered={k:[] for k,v in schedules}
for n in range(6,B+1,2):
    first=1
    for p in primes[:97]:
        if p<n and a[n-p]:
            break
        first+=1
    if first>50:
        for k,holes in uncovered.items():
            if first>k:
                holes.append(n)
for k,extra in schedules:
    holes=uncovered[k]
    count=len(holes)
    credits=[]
    if len(set(extra))!=len(extra):
        raise ValueError("repeated extra")
    for p in extra:
        if p<=primes[k-1] or not a[p] or p%2==0:
            raise ValueError("bad addend")
        left=[m for m in holes if not (m>p and a[m-p])]
        credits.append(len(holes)-len(left))
        holes=left
    if holes or min(credits)<1:
        raise ValueError(("schedule failed",k,holes,credits))
    print("odd primes",k,"through",primes[k-1],"then",len(extra),
          "extras, total",k+len(extra),"positions left",count,"credits",*credits)

