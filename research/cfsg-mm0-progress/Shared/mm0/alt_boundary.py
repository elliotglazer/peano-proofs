"""Check every subtest of the alternating branch and all five views of its witness."""
from eight_boundary import root,rem,product_at,join,block,some,arrow,zero,one,s,eq,le,lt,renamed,theorem
from boundary import p,guard_expr
from local_boundary import free
import json

rest="restStored restN restNB restInput restAt".split()
actual="n b c answer".split()
slots="orderSlot tableSlot strideSlot answer".split()

def expected():
    n,b,c,t=actual
    i,B,C,D,R="a vecB vecC r s".split()
    u,v,w,x,y,z,a,d,h="u v w x y z g d h".split()
    def add(f,g): return "add",f,g
    def mul(f,g): return "mul",f,g
    def at(j,x): return rem(D,R,j,x)
    def at_index(x,j): return add(mul(x,i),j)
    def image(x,j,z): return at(at_index(x,j),z)
    def mapping(x,j): return rem(B,C,x,j)
    def all_i(vs,f): return block(vs,f,i)
    def any_i(vs,f): return some(vs,f,i)
    def both(f,g): return "dis",f,g
    def ternary(a,b,c): return p(a,p(b,c))
    # The three conjuncts defining the group come from the independently
    # parsed original arithmetic guard. Its last conjunct tests the ranks.
    _,q,reach=guard_expr
    _,q,assoc=q
    _,q,unit=q
    _,q,total=q
    height=mul(n,i)
    width=mul(i,i)
    rows=s(width)
    offset=add(height,mul(n,rows))
    size=add(offset,s(i))
    raw=ternary(one,i,ternary(n,B,C))
    rec=ternary(size,D,R)
    answer=eq(t,p(raw,rec))
    factorial=lambda j,h:at(add(offset,j),h)
    step=some(a,join(factorial(x,a),factorial(s(x),mul(a,s(x)))),s(add(n,n)))
    card=join(factorial(zero,one),all_i(x,step),factorial(i,add(n,n)))
    present=all_i(u,any_i(a,image(x,u,a)))
    distinct=all_i("u v g",arrow(join(image(x,u,a),image(x,v,a)),eq(u,v)))
    perms=block(x,join(present,distinct))
    prefix=block(v,any_i(a,join(image(x,v,a),image(y,v,a))),u)
    first=any_i("u g d",join(image(x,u,a),image(y,u,d),lt(a,d),prefix))
    lex=block("x y",arrow(lt(x,y),first))
    def count(j,k): return at(add(height,add(mul(x,rows),j)),k)
    j=at_index(u,v)
    inc=arrow(join(lt(u,v),lt(d,a)),count(s(j),s(h)))
    stay=arrow(both(le(v,u),le(a,d)),count(s(j),h))
    cnt=some(h,join(count(j,h),inc,stay),rows)
    step=all_i("u v",any_i("g d",join(image(x,u,a),image(x,v,d),cnt)))
    parity=block(x,join(count(zero,zero),step,some(h,count(width,add(h,h)),rows)))
    every=block("H",some("I",mapping("H","I")))
    inject=block("X Y I",arrow(join(mapping("X","I"),mapping("Y","I")),eq("X","Y")))
    onto=block("I",some("H",mapping("H","I")))
    given=join(product_at(x,y,z),mapping(x,a),mapping(y,d),mapping(z,h))
    compose=all_i(u,any_i("v w",join(image(d,u,v),image(a,v,w),image(h,u,w))))
    product=block("x y z g d h",arrow(given,compose))
    iso=join(lt(zero,C),every,inject,onto,product)
    q=join(answer,le(s(s(s(s(one)))),i),le(i,n),lt(zero,R),total,unit,assoc,card,perms,lex,parity,iso)
    return some("a vecB vecC r s",q,s(t))

def check(text=None):
    if text is None: text=(root/"alternate.mm0").read_text(encoding="ascii")
    old=(root/"local.mm0").read_text(encoding="ascii")
    tags={}
    f=expected()
    for k,name in enumerate(rest):
        vs=actual[:k]+slots[k:]
        if k==4: vs[-1]="newAnswer"
        tags[name]=renamed(f,dict(zip(actual,vs)))
        assert free(tags[name])==frozenset(vs)
    def extend(obj):
        if isinstance(obj,str):
            if obj in tags: return "dis",tags[obj],obj
            return obj
        return obj[0],*(extend(m) for m in obj[1:])
    assert theorem(text,"altSyntax0")==[("bd",tags[rest[0]])]
    for j,(u,v) in enumerate(zip(slots,actual[:3]+["newAnswer"])):
        goal="sf",u,v,tags[rest[j]],tags[rest[j+1]]
        assert theorem(text,"altSyntax"+str(j+1))==[goal]
    for key in ("abelianAccepts","completeRectangle","earlierHit","properSectionsFromPrefix",
                "localRectangle","localInputs"):
        new=theorem(text,"alt"+key[0].upper()+key[1:])
        before=theorem(old,key)
        assert len(new)==len(before)
        for u,v in zip(before,new):
            assert (extend(u) if u[0]=="pr" else u)==v,key
    print("Matched all five syntax conclusions and all six specialized deductions.")
if __name__=="__main__": check()
