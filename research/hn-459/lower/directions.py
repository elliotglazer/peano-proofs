"""Research control for the old direction set. Independent of the two numerical results.
E,F are the integer rows in regions.py. The array and extra entries are from
Flexible five-colourings of planar unit-distance graphs by reduction modulo
eleven, Theorem 1. Input hashes are in the accompanying inventory.
"""
from itertools import product
E=((-1,2,0,0),(-2,1,0,0),(-1,-1,0,0),
   (0,0,1,-2),(0,0,2,-1),(0,0,1,1),
   (3,0,3,0),(0,3,0,3),(-3,3,-3,3),
   (3,0,2,0),(0,3,0,2),(-3,3,-2,2),
   (2,0,3,0),(0,2,0,3),(-2,2,-3,3))
F=((2,-1,-1,-1,1,1,-2,1),(1,1,1,-2,-1,2,-1,-1),
   (2,-1,-1,2,1,-2,-2,1),(0,0,2,-4,0,0,2,-4),
   (-2,4,0,0,-2,4,0,0),(6,0,6,0,6,0,6,0),
   (0,6,0,6,0,6,0,6),(-6,6,-6,6,-6,6,-6,6),
   (-1,2,2,-1,-2,1,1,-2),(1,-2,1,1,-1,-1,-1,2),
   (0,0,4,-2,0,0,4,-2),(-4,2,0,0,-4,2,0,0),
   (-1,-1,2,-1,-2,1,1,1),(0,0,2,2,0,0,2,2),
   (-2,-2,0,0,-2,-2,0,0))
rows=['01202031202', '13120303420', '01204012041', '40313120313', '24031204034', '43412343123', '34124031240', '13240312424', '20434120341', '42013202012', '20130340121']


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def check(b):
    if not b:raise ArithmeticError('failed residue test')

X=[x for x in product(range(5),repeat=4) if all(dot(x,d)%5 for d in E)]
P=[x+y for x in X for y in X if all(dot(x+y,d)%5 for d in F)]
check(len(X)==len(P)==48 and all(v[:4]==v[4:] for v in P))
print('Axial vectors, paired vectors',len(X),len(P))

# Ring map sqrt(3)->5, sqrt(5)->4, sqrt(11)->0.
# Images of the eight generators in basis96, with common denominator 96.
base=((16,0),(8,8*5),(16,0),(8,8*5),(-14,-2*4*5),
     (-7+3*4,-7*5-4*5),(-14,-2*4*5),(-7+3*4,-7*5-4*5))
S=tuple(v+(0,)*4 for v in E)+tuple((0,)*4+v for v in E)+F
residue=[tuple((pow(96,-1,11)*dot(v,k))%11 for k in zip(*base))for v in S]
check(len(S)==45 and all((x*x+y*y)%11==1 for x,y in residue))

L=[{int(v)}for v in ''.join(rows)]
for c,I in [(2,(22,34)),(3,(0,25,84,108)),(4,(0,2,14,21,35,111))]:
    for i in I:L[i].add(c)
D=[(u,v)for u,v in product(range(11),repeat=2)if (u*u+v*v)%11==1]
def conflicts():
    return sum(len(L[x+11*y]&L[(x+u)%11+11*((y+v)%11)])
               for u,v in D for x,y in product(range(11),repeat=2))
check(len(D)==12 and len(L)==121 and sum(len(t)>1 for t in L)==11 and conflicts()==0)
print('All 90 signed steps map to norm-one steps. Nonsingletons',11,'of',121)
L[0].add(next(iter(L[1])))
check(conflicts()>0)
print('Detected planted collision.')
