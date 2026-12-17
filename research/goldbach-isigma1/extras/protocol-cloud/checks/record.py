"""Generate TG-PC01 from the fixed integer parameters, writing canonical JSON."""
from math import prod, gcd
import json


def need(x):
    if not x:
        raise ArithmeticError("cover generation")


P = (1 << 4096)-2
for d in range(3,90,2):
    start=(d*d-1)//2
    count=(4095-start)//d+1
    P &= ~((((1<<(d*count))-1)//((1<<d)-1))<<start)
ps=[n for n in range(3,8192,2) if (P>>(n//2))&1]
A=prod(p for p in ps if p<=347)
M=prod(ps)
X,W,B,H=67108863,7560,120960,120120
mask=(1<<3780)-4
initial=[]
for p in ps:
    initial.append(p)
    mask &= ~(P<<(p//2))
    if not mask:
        break
need(mask==0)
low=[a for a in range(1,464) if gcd(a,W)==1]
auxiliary=[]
attempts=0
for i in range(1,16):
    successful=[]
    mask=(1<<3780)-1
    for a in low:
        attempts+=1
        if gcd(i*W-a,A)==1:
            successful.append(a)
            mask &= ~(P>>((a+1)//2))
            if not mask:
                break
    need(not mask)
    auxiliary.append(successful)
high=[a for a in range(1,104) if gcd(a,H)==1]
rows=[]
trials=0
for i in range(1,559):
    for a in high:
        trials+=1
        if gcd(i*H+a,M)==1:
            rows.append(a)
            break
    need(len(rows)==i)
record={
    "format":"TG-PC01",
    "parameters":[X,W,B,H],
    "sieve":format(P,"01024x"),
    "initial":initial,
    "auxiliary":auxiliary,
    "rows":rows,
    "trials":[attempts,trials],
}
print(json.dumps(record,sort_keys=True,separators=(",",":")))
