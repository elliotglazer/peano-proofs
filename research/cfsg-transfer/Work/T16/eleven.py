"""Local checks for the involution centralizer on literal row 0."""
import signed as s
from signed import (require, inv, closure, power, order, load, root, DIGESTS)


def check():
    files=('B5/eights.json','B6/rank-data.json','Shared/catalogue_data/words.json')
    s.setup(0,[load(root/f,d) for f,d in zip(files,DIGESTS)])
    C=s.entry[0][2]
    t=s.entry[0][0][0]
    D=s.cgens[0][0][1]
    mul=s.mul
    derived=closure(mul(inv(mul(x,y)),mul(y,x)) for x in sorted(C) for y in sorted(C))[1]
    require(derived==D and len(D)==24,'derived group')
    require({x for x in D if order(x)==2}=={t},'derived involutions')
    r=next(x for x in sorted(C) if order(x)==8 and power(x,4)==t)
    v=next(x for x in sorted(C) if order(x)==2 and mul(x,r)==mul(power(r,3),x))
    R=closure([r,v])[1]
    Q=R&D
    require(len(R)==16 and len(Q)==8 and all(order(x)<=4 for x in Q),'Sylow type')
    require({x for x in R if all(mul(x,q)==mul(q,x) for q in Q)}=={s.one,t},'centralizer')
    print('  derived',len(D),'semidihedral',len(R),'quaternion',len(Q))
    I=[s.one,t]
    print('  fourth roots',[sum(power(x,4)==h for x in sorted(R)) for h in I])
    s.si.odd_check(s.entry[0][1],C)
    print('  odd core trivial')


if __name__=='__main__':
    s.sys.stdout.reconfigure(newline='\n')
    check()
