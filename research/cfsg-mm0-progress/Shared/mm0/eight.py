"""One-group deductions on the uniform rectangle, with exactly eight branch premises."""
from proper_prior import *

def involution(x): return con(lt(z,x),mathlib.T(x,x,z))

def commuting(x,y):
    return be(n,"prod",con(mathlib.T(x,y,"prod"),mathlib.T(y,x,"prod")))

def strong_embedding():
    B,C="a","h"
    def member(x): return mathlib.element(x,B,C)
    x,y,r,g="xyzg"
    subgroup=G("x y z",imp(all_of(member(x),member(y),mathlib.T(x,y,r)),member(r)))
    inv=G("x",imp(member(x),be(n,y,all_of(member(y),mathlib.T(x,y,z),mathlib.T(y,x,z)))))
    proper=be(n,x,neg(member(x)))
    even=be(n,x,con(member(x),involution(x)))
    overlap=all_of(member(x),involution(x),member(y),mathlib.T(g,x,r),mathlib.T(y,g,r))
    separation=G("g x y z",imp(overlap,member(g)))
    return deduce.U("a h",all_of(lt(z,C),member(z),subgroup,inv,proper,even,separation))
def independent_three():
    x,y,r="xyz"
    return mathlib.E("x y z",all_of(lt(x,y),lt(y,r),involution(x),involution(y),involution(r),
                        commuting(x,y),commuting(x,r),commuting(y,r),neg(mathlib.T(x,y,r))))

E=mathlib.Div(S(one),n)
SE=strong_embedding()
high=independent_three()
component,charTwo,thin,three=tests="component characteristicTwo atMostTwo exactlyThree".split()
nonabelian=all_of(A,neg(abel),K)
even=con(nonabelian,E)
remaining=con(even,neg(SE))
large=con(remaining,high)
noc=con(large,neg(component))
typed=con(noc,charTwo)
group_branches=[
    imp(nonabelian,E),
    imp(con(even,SE),accept),
    imp(con(remaining,neg(high)),accept),
    imp(noc,charTwo),
    imp(con(large,component),accept),
    imp(con(typed,thin),accept),
    imp(con(con(typed,neg(thin)),three),accept),
    imp(con(con(typed,neg(thin)),neg(three)),accept)]
obligations=syntax+list(map(pr,group_branches))
parameters0=formal_args(rest)+" "+" ".join(x+":form.n.b.c" for x in tests)

def at_group(facts):
    *syntactic,b1,b2,b3,b4,b5,b6,b7,b8=facts
    def use_here(k,pf):
        return chain(get(k,endpoints(pf)[0]),pf)
    def apply_at(pf):
        return lambda k:use_here(k,pf)
    def split_here(k,p,q,r):
        return mk("split",k,p,accept,q(con(k,p)),r(con(k,neg(p))))
    def with_fact(k,pf,then):
        h=use_here(k,pf)
        return chain(fork(mk("ident",k),h),then(con(k,val(h))))
    def at_type(k):
        return split_here(k,thin,apply_at(b6),lambda h:split_here(h,three,apply_at(b7),apply_at(b8)))
    def at_component(k):
        return split_here(k,component,apply_at(b5),lambda h:with_fact(h,b4,at_type))
    def at_rank(k):
        return split_here(k,high,at_component,apply_at(b3))
    def at_even(k):
        return split_here(k,SE,apply_at(b2),at_rank)
    def at_nonabelian(k):
        return with_fact(k,b1,at_even)
    preliminary=selfcall("properSectionsFromPrefix",*syntactic[1:])
    def use_nonabelian(k):
        return with_fact(k,preliminary,at_nonabelian)
    abelian=selfcall("abelianAccepts",syntactic[-1])
    answer0=split_here(con(before,selected),abel,apply_at(abelian),use_nonabelian)
    assert answer0.conclusion==pr(progress)
    return answer0

def classify_range():
    facts=b.assume(*obligations)
    cases=at_group(facts)
    final=selfcall("completeRectangle",*facts[:len(syntax)],cases)
    assert final.conclusion==pr(properties)
    free=nat(" ".join(box_names))+" "+parameters0
    table_name("classifiedRectangle",prefix_bound+N0+G0+[witness],[],free,facts,final,
               "The earlier-image deduction and the eight group-theoretic inputs suffice for every address.")

def rectangle():
    build_proper()
    classify_range()
    return b

if __name__=="__main__":
    rectangle()
    write("eightTest")
