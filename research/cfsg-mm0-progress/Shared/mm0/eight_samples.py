"""Evaluate the expanded local and proper-quotient formulas on small groups."""
from eight_boundary import *
from catalogue import direct, cyclic_table as cyc, permutation_table as sym
from sections import Lattice
from route import facts, strong as usual_strong
from test_sections import dihedral
from cyclic import beta, table
from math import lcm,prod

def no_neg(t):
    if isinstance(t,str): return t
    if t[0]=="neg": return arrow(no_neg(t[1]),false)
    return t[0],*(no_neg(x) for x in t[1:])
def body(t,fields):
    for name in fields.split():
        assert t[:2]==("ex",name)
        t=t[2]
    return no_neg(t)
def codes(T): return encode(v for row in T for v in row)
def pattern(k,n): return encode(int(bool((1<<i)&k)) for i in range(n))

def tables():
    cases=[cyc(i) for i in range(1,9)]
    cases+=[sym(3,False),direct(cyc(2),cyc(2)),direct(cyc(2),cyc(4)),
            direct(cyc(2),direct(cyc(2),cyc(2))),dihedral(4),dihedral(5),sym(4)]
    count=rejected=subgroups=0
    image=body(image_of_subgroup(),"a h r s d")
    se=body(strong(),"a h")
    high=no_neg(rank_three())
    for T in cases:
        n=len(T)
        b,c=codes(T)
        env=dict(n=n,b=b,c=c)
        G0=Lattice(T)
        assert eval_at(high,env)==(facts(G0)["r2"]>=3)
        for H in G0.generators:
            B,C=pattern(H,n)
            assert eval_at(se,dict(env,a=B,h=C))==usual_strong(G0,H)
            subgroups+=1
        if n>8: continue
        for H,L in G0.slots:
            if H==G0.full: continue
            quotient=G0.check_table((H,L))
            h,j=pattern(H,n)
            d=next(i for i in range(n) if not ((1<<i)&H))
            a,f=encode(quotient.projection.get(i,0) for i in range(n))
            y=quotient.table
            m=len(y)
            p,q=codes(y)
            record=dict(env,a=h,h=j,d=d,r=a,s=f,imageN=m,imageB=p,imageC=q)
            assert eval_at(image,record) and 2*m<=n
            count+=1
            assert not eval_at(image,dict(record,d=0))
            rejected+=1
            if m>1:
                assert not eval_at(image,dict(record,r=0))
                assert not eval_at(image,dict(record,imageB=0))
                rejected+=2
    print("Group tables",len(cases),"subgroups",subgroups,
          "proper images",count,"corruptions rejected",rejected)

def resize(entries,C):
    result=0
    period=1
    for j,value in enumerate(entries,1):
        m=1+j*C
        result+=period*((value-result)*pow(period,-1,m)%m)
        period*=m
    return result,period

def rectangles():
    copies=0
    # Use the full sufficient period at N=2. For larger examples compute
    # just the product of the moduli that are actually read.
    for n in (2,3,5,7):
        C=lcm(*range(1,2*n*n+1))
        assert C>n
        T=cyc(n)
        for start in (0,1,n+1,37):
            R=make_ranks(T,tuple(start+i for i in range(n)))
            X=pack_input(T,R)
            assert guard(*X)
            values=[beta(X[1],X[2],i) for i in range(2*n*n)]
            values=[v if v<n else 0 for v in values]
            compressed,actual=resize(values,C)
            period=lcm(*range(1,2*n*n*C+2)) if n==2 else actual
            assert period%actual==0 and period>C
            wide=compressed+actual*(start+period)
            reduced=wide%period
            assert reduced<period and guard(n,reduced,C)
            assert table(n,reduced,C)==T
            for i in range(2*n*n):
                assert beta(reduced,C,i)==values[i]
            copies+=1
    count=0
    for W in range(1,9):
        base=W+1
        ids=[base*base*i+base*j+k for i,j,k in product(range(base),repeat=3)]
        assert ids==list(range(base**3))
        count+=len(ids)
    print("Passing re-encodings",copies,"distinct ordered addresses",count)

def verify():
    tables()
    rectangles()
if __name__=="__main__": verify()
