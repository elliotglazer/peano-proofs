"""Mixed-class test for a normal alternating subgroup. See Normal.md."""
from math import factorial
from pathlib import Path
import sys
from sporadic_balance import NAMES, inputs, parse, require, validate
from sporadic_nine import EXTENDED, outer


def mixed(c, power, t, p):
    result = []
    for j in range(2,len(c)):
        if j!=t and power[p][j]==t:
            v,r=divmod(c[t],c[j])
            require(r==0 and v>0,'mixed class index')
            result.append(v)
    return sorted(result)


def allowed(s,p):
    size = factorial(s)//(p*factorial(s-p))
    if p==3 and s==6:
        return {size,2*size}
    if p==5 and s in (5,6):
        return {size,size//2}
    return {size}


def candidates(files):
    for name in NAMES:
        c,power = parse(files,name)
        inner = [(t,c[t]) for t in validate(c,power)]
        for t,v in inner:
            yield name,t,v,c,power,True
        if name in EXTENDED:
            e,maps = parse(files,name+'.2')
            require(e[1]==2*c[1],'extension order')
            for t,v in outer(inner,[(i,e[i]) for i in validate(e,maps)]):
                yield name+'.2',t,v,e,maps,False


def main(path):
    files=inputs(Path(path).read_bytes())
    tested, remain, total = 0, [], 0
    for name,t,v,c,power,inner in candidates(files):
        tested+=1
        require(factorial(128)//2>v,'degree bound')
        for s in range(5,128):
            if factorial(s)//2>v:
                break
            if v % (factorial(s) if inner else factorial(s)//2)==0:
                total+=1
                five = mixed(c,power,t,5)
                if s==8 and ((inner and v==161280) or
                            (not inner and v%20160==0 and v//20160%8==4)):
                    print('extra',name,t,'C',v,'five',*five)
                if allowed(s,5).intersection(five):
                    three=mixed(c,power,t,3)
                    if allowed(s,3).intersection(three):
                        remain.append((name,t,s))
                        print('kept',name,t,'C',v,'s',s,'three',*three,'five',*five)
    require(tested==67,'candidate count')
    require(sorted(remain)==sorted([
        ('M12',2,5),('M12.2',13,5),('J1',2,5),('J2',3,5),('HS',3,6),
        ('HS.2',22,8),('McL',2,8),('HN.2',45,10),('Ly',2,11)]),'unexpected list')
    require(allowed(6,3)=={40,80} and allowed(5,5)=={12,24},'merged classes')
    require(allowed(8,5)=={1344} and allowed(7,3)=={70},'single classes')
    print('PASS',tested,'involution rows',total,'divisibility hits',len(remain),'kept')


if __name__=='__main__':
    sys.stdout.reconfigure(newline='\n')
    main(sys.argv[1])
