"""FR-T4. Exact enumeration of affine rays before and after edge transport."""
from itertools import product
from collections import Counter
from fractions import Fraction


def check(cond,where):
    if not cond:
        raise ArithmeticError(where)


def run(e,n):
    E=tuple(product(range(e),repeat=n))
    G=tuple(r+z for r,z in product(E,repeat=2))
    N=len(E)
    zero=(0,)*n
    def add(x,y):return tuple((i+j)%e for i,j in zip(x,y))
    def sub(x,y):return tuple((i-j)%e for i,j in zip(x,y))
    def times(i,x):return tuple(i*v%e for v in x)
    plus={(x,y):add(x,y) for x,y in product(G,repeat=2)}
    dot={(x,y):sum(i*j for i,j in zip(x,y))%e for x,y in product(E,repeat=2)}
    def cosets(H,univ):
        left=set(univ)
        while left:
            x=min(left)
            K={plus[x,y] for y in H}
            left-=K
            yield K
    def subgroups():
        seen={frozenset([zero+zero])}
        if e==4 and n==2:
            # Explicit cases including a U whose first projection is
            # (Z/2)^2 with no order-two lift of any nonzero point.
            for x,y in [((2,0,1,0),(0,2,0,1)),((0,1,2,0),(2,2,2,1)),
                        ((1,0,0,1),(0,1,1,0)),((2,2,0,2),(2,2,1,2))]:
                seen.add(frozenset(plus[times(i,x),times(j,y)]
                                   for i,j in product(range(e),repeat=2)))
        else:
            todo=list(seen)
            while todo:
                H=todo.pop()
                for x in G:
                    if x in H:continue
                    K=frozenset(plus[v,times(i,x)] for v in H for i in range(e))
                    if K not in seen:
                        seen.add(K)
                        todo.append(K)
        return seen
    def squared(seq):
        h=Counter((x-y)%e for x,y in product(seq,repeat=2))
        if e==2:return h[0]-h[1]
        if e==3:
            check(h[1]==h[2],'nonreal 3')
            return h[0]-h[1]
        check(h[1]==h[3],'nonreal 4')
        return h[0]-h[2]
    def pure(tbl):
        x=min(tbl)
        S={sub(y,x) for y in tbl}
        q={sub(y,x):(v-tbl[x])%e for y,v in tbl.items()}
        check(all(plus[a,b] in S for a,b in product(S,repeat=2)),'nonaffine support')
        # Compute generator differences and check linearity on all x by their recursions.
        H={zero+zero}
        gens=[]
        for a in sorted(S):
            if a not in H:
                gens.append(a)
                H={plus[b,times(i,a)] for b in H for i in range(e)}
        for a,b in product(gens,repeat=2):
            c=plus[a,b]
            expected=(q[c]-q[a]-q[b])%e
            check(all((q[plus[z,c]]-q[plus[z,a]]-q[plus[z,b]]+q[z])%e==expected
                      for z in S),'phase has nonconstant second difference')
    Hs=subgroups()
    angular=coset_count=tests=wrong=0
    for U in Hs:
        for L in cosets(U,G):
            coset_count+=1
            for flag in range(2 if n==2 else 1):
                act={r:(r[::-1] if flag else zero) for r in E}
                D=sum(v[n:]==act[v[:n]] for v in U)
                V={y: [r for r in E if r+add(y,act[r]) in L] for y in E}
                check(all(len(W) in (0,D) for W in V.values()),'varying nonempty fibers')
                check(sum(map(len,V.values()))==len(U),'wrong number of hits')
                dct={}
                for y,t in product(E,repeat=2):
                    roots=[dot[r,t] for r in V[y]]
                    if not roots: continue
                    sq=squared(roots)
                    check(sq==D**2 if len(set(roots))==1 else sq==0,'wrong norm')
                    if sq:dct[y+t]=roots[0]
                check(len(dct)*D**2==N*len(U),'annihilator probability')
                pure(dct)
                # A deterministic high-mass subset. Test the score with the
                # exact constants tau=1, eta=#selected/N and K=|U|/N.
                selected={v for j,v in enumerate(sorted(L)) if j%2==0}
                score={y:sum(r+add(y,act[r]) in selected for r in W) for y,W in V.items()}
                for k in [1,2,3]:
                    kap=Fraction(1,3)
                    lhs=sum(score[z[:n]]-kap for z in dct if D>=k)/N**2
                    rhs=Fraction(int(D>=k),D)*(Fraction(len(selected),N)-kap*Fraction(len(U),N*D))
                    check(lhs==rhs,'lost a factor in score')
                    tests+=1
                # Removing some terms before building the scalar can destroy purity.
                values={squared([dot[r,t] for r in V[y] if r+add(y,act[r]) in selected])
                        for y,t in product(E,repeat=2) if V[y]}
                wrong+=int(len(values-{0})>1)
                angular+=1
    print('FR-T4',e,n,'subgroups',len(Hs),'cosets',coset_count,'tables',angular,
          'scores',tests,'nonpure truncated controls',wrong)
    return wrong


if __name__=='__main__':
    failures=sum(run(e,n) for e,n in [(2,2),(3,2),(4,1),(4,2)])
    check(failures>0,'no negative controls rejected')
