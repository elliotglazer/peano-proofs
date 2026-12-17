"""Try deleting unnecessary shifts. The proof program need not run this search."""
from pathlib import Path
from sys import path
path.insert(0,str(Path(__file__).resolve().parents[1]/"checks"))
from cover import primes
a=primes(2,10**6)
S=int(a[::-1].translate(bytes.maketrans(b'\0\1',b'01')),2)
target=(1<<500000)-4
p=[j for j,b in enumerate(a[:512]) if b]
chosen=[]
while target:
    scores=[(target&(S<<j)).bit_count() for j in p]
    r=max(scores)
    if r==0:raise ValueError(r)
    m=p[scores.index(r)]
    chosen.append(m)
    target &= ~(S<<m)
    print(len(chosen),1+2*m,r,target.bit_count(),flush=True)
print([2*j+1 for j in sorted(chosen)])
