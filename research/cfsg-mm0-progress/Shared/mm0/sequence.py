"""An ordered reachability search in every conjugacy row at once.

All labels are below n. Indices in a prefix of width t are below t. If
an unreached label remains, equal terms can only occur at equal indices.
After exhaustion, the only permitted repeated term is zero.
"""
from rectangles import *

B,C,t,a="seqB seqC extent anchor".split()
B2,C2="laterB laterC".split()
base_vars="n b c seqB seqC extent"
row_vars=base_vars+" anchor"
data_vars=base_vars+" laterB laterC"
def row(S0,S1,v):
    return lambda i,h:access(S0,S1,0,v,i,h)
def seen(R,t,h):
    return be(t,"seenAt",R("seenAt",h))
def missing(R,t):
    return be(n,"absent",contrary(seen(R,t,"absent")))
def mark(R,t,h):
    return dis(lt(z,h),missing(R,t))
def edge(a,x,h,d,g,p):
    return all_of(T(g,d,p),T(a,g,p),T(x,d,h))
def earlier(R,a,limit,h):
    i,x,d,g,p="oldIndex oldLabel edgeD edgeG edgeValue".split()
    return be(limit,i,E("oldLabel edgeD edgeG edgeValue",con(R(i,x),edge(a,x,h,d,g,p))))
def candidate(R,t,a,h):
    return con(earlier(R,a,t,h),contrary(seen(R,t,h)))
def frontier(R,t,a):
    return be(n,"nextLabel",candidate(R,t,a,"nextLabel"))
def stuck(B,C,t):
    v="deadAnchor"
    R=row(B,C,v)
    return be(n,v,all_of(lt(z,v),missing(R,t),contrary(frontier(R,t,v))))
def total_prefix(R,t):
    i,h="indexP","labelP"
    return ba(t,i,be(n,h,R(i,h)))
def justified(R,a,t):
    i,h="indexP","labelP"
    return ba(t,i,ba(n,h,imp(con(lt(z,h),R(i,h)),earlier(R,a,i,h))))
def unambiguous(R,t):
    i,j,h="indexP indexQ labelP".split()
    return ba(t,i,ba(t,j,ba(n,h,imp(all_of(R(i,h),R(j,h),mark(R,t,h)),eq(i,j)))))
def properties(R,t,a):
    return all_of(R(z,z),total_prefix(R,t),justified(R,a,t),unambiguous(R,t))
def rows(B,C,t):
    v="rowKey"
    return ba(n,v,imp(lt(z,v),properties(row(B,C,v),t,v)))
def choice(B,C,t):
    def H(a0,i,h):
        R=row(B,C,a0)
        return imp(lt(z,a0),con(imp(lt(i,t),R(i,h)),
                  imp(eq(i,t),imp(mark(R,t,h),candidate(R,t,a0,h)))))
    return H
def act(k,B,C,t,a):
    f=apply(k.inst(rows(B,C,t),a),k.find(lt(z,a)))
    return remember(k,f)
def remember(k,f):
    f=k.keep(k.lift(f))
    if val(f)[0]=="con":
        remember(k,left(f))
        remember(k,right(f))
    return f
def empty_from_equal(k,ltproof,equal,goal):
    lo,hi=val(ltproof)[1:]
    return k.infer(mk("contra",lo,hi,goal),ltproof,equal)

def choose_new(k,R,t,a,h):
    """Choose a candidate if some label is missing. Otherwise append zero."""
    target=be(n,"entryChoice",imp(mark(R,t,"entryChoice"),candidate(R,t,a,"entryChoice")))
    def need(g):
        def found(u):
            supplied=u.take(frontier(R,t,a),h)
            x=u.subproof()
            x.assume(mark(R,t,h))
            return u.exists(target,[h],x.done(supplied))
        def empty(u):
            bad=u.exists(stuck(B,C,t),[a],join(u.find(lt(z,a)),u.find(missing(R,t)),
                                               negative(u,frontier(R,t,a))))
            return contradiction_from(u,bad,u.find(contrary(stuck(B,C,t))),target)
        return conditional_scope(g,frontier(R,t,a),target,found,empty)
    def enough(g):
        u=g.subproof()
        f=u.assume(mark(R,t,z))
        goal=candidate(R,t,a,z)
        def impossible(m):
            return false_from(m,m.find(false),goal)
        def cancel(m):
            return m.infer(mk("excluded",missing(R,t),goal),missing(R,t),neg(missing(R,t)))
        return g.exists(target,[z],u.done(u.cases(f,impossible,cancel)))
    return conditional_scope(k,missing(R,t),target,need,enough)

def fill_next():
    H=choice(B,C,t)
    k=Block(all_of(lt(z,n),rows(B,C,t),contrary(stuck(B,C,t))))
    anchor,i,h="newRow newIndex newValue".split()
    wanted=k.all(rect(H),anchor+" "+i)
    R=row(B,C,anchor)
    def skip(u):
        g=u.subproof()
        g.assume(lt(z,anchor))
        f=empty_from_equal(g,g.find(lt(z,anchor)),sym(g.find(eq(anchor,z))),H(anchor,i,z)[2])
        return u.exists(wanted,[z],g.done(f))
    def positive(u):
        act(u,B,C,t,anchor)
        def data(g,v,prev=None,last=None):
            parts=H(anchor,i,v)[2]
            x=g.subproof()
            x.assume(lt(i,t))
            if prev is None:
                if last is not None:
                    old=empty_from_equal(x,x.find(lt(i,t)),x.find(eq(i,t)),parts[1][2])
                else:
                    upto(x,t,i)
                    old=absurd(x,i,t,parts[1][2])
            else: old=x.lift(prev)
            left_part=x.done(old)
            y=g.subproof()
            y.assume(eq(i,t))
            if last is not None: end=y.lift(last)
            elif prev is not None:
                end=empty_from_equal(y,y.find(lt(i,t)),y.find(eq(i,t)),parts[2][2])
            else:
                end=empty_from_equal(y,y.find(lt(t,i)),sym(y.find(eq(i,t))),parts[2][2])
            right_part=y.done(end)
            both=fork(left_part,right_part)
            q=g.subproof()
            q.assume(lt(z,anchor))
            return g.exists(wanted,[v],q.done(both))
        def new(g):
            f=choose_new(g,R,t,anchor,"tempValue")
            last=g.take(f,h)
            return data(g,h,last=last)
        def different(g):
            def before(x):
                y=x.take(x.inst(total_prefix(R,t),i),h)
                return data(x,h,prev=y)
            return g.cases(g.find(dis(lt(i,t),lt(t,i))),before,lambda x:data(x,z))
        return u.cases(u.fact("compare",i,t),new,different)
    result0=k.done(k.cases(k.fact("zeroCases",anchor),skip,positive))
    declare("nextEntries",result0,base_vars)
    compile_grid("extendRows",base_vars,H)

if __name__=="__main__":
    extend(arithmetic_grid,fill_next)
    write("reverse")
