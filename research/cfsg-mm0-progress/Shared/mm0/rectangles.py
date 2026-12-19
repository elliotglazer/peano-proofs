"""Compile a total square or two adjacent total squares into one beta list."""
from grid import *

def rect(H):
    return G("gx gy",E("gv",H("gx","gy","gv")))
def read_grid(B,C,i,H):
    return rect(lambda x,y,v:con(H(x,y,v),access(B,C,i,x,y,v)))
def assignment(helpers):
    return all_of(lt(z,n),*(rect(H) for H in helpers))
def recorded(helpers,B,C):
    return all_of(lt(z,C),*(read_grid(B,C,i,H) for i,H in enumerate(helpers)))
def output(helpers):
    return U("gridB gridC",recorded(helpers,"gridB","gridC"))

def address(block,t):
    return E("gx gy",eq(idx(block,"gx","gy"),t))
def assign_one(H,i,t,v):
    return G("gx gy",imp(eq(idx(i,"gx","gy"),t),H("gx","gy",v)))
def vector(helpers):
    return lambda t,v:all_of(*(assign_one(H,i,t,v) for i,H in enumerate(helpers)))

def fill_definition(helpers):
    """Totality of the flattened relation, using injectivity instead of division."""
    size=[None,n2,n22][len(helpers)]
    H=vector(helpers)
    k=Block(assignment(helpers))
    t="cellIndex"
    wanted=k.all(defined(size,n,H),t)
    def pass_bucket(h,i):
        def build(g):
            a,d,r="hitRow hitCol hitValue".split()
            g.take(address(i,t),a+" "+d)
            q=g.take(g.inst(rect(helpers[i]),a,d),r)
            def one_cell(j,F):
                u=g.subproof()
                x,y="testRow testCol".split()
                p=u.all(assign_one(F,j,t,r),x+" "+y)
                u.assume(p[1])
                e=trans(u.find(eq(idx(i,a,d),t)),sym(u.find(eq(idx(j,x,y),t))))
                if i==j:
                    same=u.infer(use(["squareUnique","secondUnique"][i],n,a,d,x,y),
                                 lt(d,n),lt(y,n),e)
                    v=change_to(u.lift(q),lambda l:F(l,d,r),left(same))
                    v=change_to(v,lambda l:F(x,l,r),right(same))
                else:
                    A,B,C,D,w=(a,d,x,y,e) if i==0 else (x,y,a,d,sym(e))
                    deny=u.infer(use("disjointSquares",n,A,B,C,D),lt(A,n),lt(B,n),w)
                    v=false_from(u,deny,p[2])
                return u.done(v)
            all_ok=join(*(one_cell(j,F) for j,F in enumerate(helpers)))
            return g.exists(wanted,[r],all_ok)
        def missing(g):
            if i+1<len(helpers): return pass_bucket(g,i+1)
            def default(j,F):
                u=g.subproof()
                x,y="testRow testCol".split()
                p=u.all(assign_one(F,j,t,z),x+" "+y)
                u.assume(p[1])
                bad=u.exists(address(j,t),[x,y],u.find(p[1]))
                return u.done(u.infer(mk("excluded",address(j,t),p[2]),bad,neg(address(j,t))))
            return g.exists(wanted,[z],join(*(default(j,F) for j,F in enumerate(helpers))))
        return conditional_scope(h,address(i,t),wanted,build,missing)
    return k.done(pass_bucket(k,0))

def compile_grid(label,params,*helpers):
    assert 1<=len(helpers)<=2
    size=[None,n2,n22][len(helpers)]
    F=vector(helpers)
    declare(label+"Linear",fill_definition(helpers),params)
    array_theorem(label+"List",params,size,n,F)
    k=Block(assignment(helpers))
    C,B="archiveC","archiveB"
    selected=chain(k.find(k.ctx),use(label+"Linear"),use(label+"List"))
    k.take(selected,C)
    k.take(ex("encodedB",trace(size,n,F,"encodedB",C)),B)
    def read_back(i,H):
        x,y,v="fetchA fetchB fetchV".split()
        g=k.subproof()
        requested=g.all(read_grid(B,C,i,H),x+" "+y)
        if size==n2:
            g.keep(chain(g.find(dims(x,y)),use("inSquare",n,x,y)))
        else:
            bounds=chain(g.find(dims(x,y)),use("inDoubleSquare",n,x,y))
            g.keep([left,right][i](bounds))
        cell=idx(i,x,y)
        g.take(g.inst(trace(size,n,F,B,C),cell),v)
        relation=assign_one(H,i,cell,v)
        guarantee=apply(g.inst(relation,x,y),g.fact("reflexive",cell))
        return g.done(g.exists(requested,[v],fork(guarantee,g.find(access(B,C,i,x,y,v)))))
    pair=join(k.find(lt(z,C)),*(read_back(i,H) for i,H in enumerate(helpers)))
    proof=k.done(k.exists(output(helpers),[B,C],pair))
    declare(label,proof,params,
            "Simultaneous square array selection by a single numerical pair.")

if __name__=="__main__":
    def test():
        compile_grid("copyGrid","n b c",T)
        compile_grid("doubleGrid","n b c",T,lambda a,i,v:eq(i,v))
    extend(arithmetic_grid,test)
    write("rectTest")
