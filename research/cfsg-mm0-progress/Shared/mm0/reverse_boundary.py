"""Parse and exercise the exact two directions of the input theorem."""
from itertools import product
from pathlib import Path
import boundary
from boundary import eval_at
from schedule_boundary import renamed, theorem, boxed, pr_imp, join
from cyclic import group, guard, conjugates, encode, pack_input, add_table, make_ranks

zero="zero"
one=("succ",zero)
false=("lt",zero,zero)
def both(p,q): return join(("imp",p,q),("imp",q,p))

def read(b,k,c,y):
    m=("succ",("mul",("succ",k),c))
    return join(("lt",y,m),("bex",("succ",b),"qrem",
                ("eq",b,("add",("mul","qrem",m),y))))

def cell(x,y,v,b="b",c="c"):
    return read(b,("add",("mul","n",x),y),c,v)
def membership(x):
    return read("badB",x,"badC",one)

def forall(vs,t):
    for x in reversed(vs.split()): t=("ball","n",x,t)
    return t

def expected_bad():
    M=membership
    prod=forall("x d h",("imp",join(M("x"),M("d"),cell("x","d","h")),M("h")))
    action=forall("a g d prod",("imp",join(M("a"),cell("g","d","prod"),
                  cell("a","g","prod")),M("d")))
    witness=("bex","n","a",join(("lt",zero,"a"),M("a")))
    omission=("bex","n","outside",("imp",M("outside"),false))
    return join(("lt",zero,"badC"),join(M(zero),prod,action),witness,omission)

def parse_target(spec):
    G=boundary.guard_expr[1]
    old=cell("x","y","z")
    new=cell("x","y","z","witnessB","witnessC")
    exact=forall("x y z",both(old,new))
    literal=renamed(boundary.guard_expr,dict(b="witnessB",c="witnessC"))
    success=join(literal,exact)
    good=boxed("ex","witnessB witnessC",success)
    obstruction=expected_bad()
    no_bad=("imp",boxed("ex","badB badC",obstruction),false)
    assert theorem(spec,"maskRankEquivalence")==[pr_imp(G,both(no_bad,good))]
    assert theorem(spec,"rankSoundness")==[pr_imp(good,no_bad)]
    assert theorem(spec,"rankCompleteness")==[pr_imp(join(G,no_bad),good)]
    assert theorem(spec,"inputHasNoBadMask")==[pr_imp(boundary.guard_expr,no_bad)]
    raw=("dis",renamed(obstruction,dict(badB="witnessB",badC="witnessC")),success)
    assert theorem(spec,"rankOrNormalMask")==[pr_imp(G,boxed("ex","witnessB witnessC",raw))]
    return G,obstruction,success

def ordinary_bad(T,values):
    S={x for x,v in enumerate(values) if v==1}
    if 0 not in S or len(S) in (1,len(T)): return False
    return (all(T[x][y] in S for x in S for y in S) and
            all({T[x][a] for x in S}=={T[a][x] for x in S} for a in range(len(T))))

def greedy(T):
    """Mirror the proof. When a row stalls, use the preserving elements."""
    n=len(T)
    assert n>1 and group(T)
    seq=[[0] for a in range(n)]
    steps=[sorted(conjugates(T,a)) for a in range(n)]
    for t in range(1,n):
        for a in range(1,n):
            seen=set(seq[a])
            assert len(seen)==t
            possible={T[x][d] for x in seen for d in steps[a]}-seen
            if not possible:
                M=[int(all(T[x][d] in seen for x in seen for d in steps[h])) for h in range(n)]
                assert ordinary_bad(T,M) and M[a] and set(i for i in range(n) if M[i])<=seen
                return "mask",encode(M)
            seq[a].append(max(possible))
    R=[tuple(range(n,2*n))]
    R.extend(tuple(seq[a].index(h) for h in range(n)) for a in range(1,n))
    _,m,c=pack_input(T,R)
    return "guard",(m,c)

def verify(spec):
    G,obstruction,success=parse_target(spec)
    tables=0
    actual=[]
    for n in (2,3):
        for entries in product(range(n+1),repeat=(n-1)**2):
            row=iter(entries)
            T=tuple(tuple(x+y if x*y==0 else next(row) for y in range(n)) for x in range(n))
            b,c=encode(y for r in T for y in r)
            assert bool(eval_at(G,dict(n=n,b=b,c=c)))==group(T)
            if group(T): actual.append(T)
            tables+=1
    # C4, V4, C5, C6, and a noncommutative group on six letters.
    actual.extend((add_table(4),tuple(tuple(x^y for y in range(4)) for x in range(4)),
                   add_table(5),add_table(6)))
    def mult(g,h):
        a,x=divmod(g,3)
        b,y=divmod(h,3)
        return 3*((a+b)%2)+(x+(-1)**a*y)%3
    actual.append(tuple(tuple(mult(x,y) for y in range(6)) for x in range(6)))
    mcount=passed=failed=0
    for T in actual:
        n=len(T)
        assert group(T)
        b,c=encode(y for row in T for y in row)
        env=dict(n=n,b=b,c=c)
        assert eval_at(G,env)
        possible=False
        for values in product(range(2),repeat=n):
            m,d=encode(values)
            result=ordinary_bad(T,values)
            assert bool(eval_at(obstruction,dict(env,badB=m,badC=d)))==result
            possible|=result
            mcount+=1
        case,(m,d)=greedy(T)
        assert (case=="mask")==possible
        if case=="mask":
            assert eval_at(obstruction,dict(env,badB=m,badC=d))
            failed+=1
        else:
            assert guard(n,m,d) and eval_at(success,dict(env,witnessB=m,witnessC=d))
            passed+=1
        # Check that the equivalence really asks for the *same labelled operation*.
        if n==5:
            f=(0,2,1,3,4)
            other=tuple(tuple(f[T[x][y]] for y in f) for x in f)
            X=pack_input(other,make_ranks(other))
            assert guard(*X)
            assert not eval_at(success,dict(env,witnessB=X[1],witnessC=X[2]))
    assert (tables,len(actual),mcount,passed,failed)==(259,7,204,3,4)
    print("Target and both directions matched. Input tests",tables,"mask tests",mcount)
    print("Greedy witnesses",passed,"accepted copies and",failed,"proper masks. Wrong relabelling rejected.")

if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    verify(Path(__file__).with_name("reverse.mm0").read_text(encoding="ascii"))
