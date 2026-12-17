"""Small exact controls for ff:tail. No check is a proof premise."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'finite-field'/'checks'))
from matrices import Field, require, g, null, bs


def params(Q,b,T):
    r=max(1,(T-1).bit_length())
    l=b+r
    return l,F(1,16*Q**((l+b+2)**2))


def linked():
    examined=0;tested=0;parities=0
    for q,kind in [(2,'s'),(2,'a'),(3,'s'),(3,'a'),(4,'h'),(9,'h')]:
        f=Field(q)
        for m in range(3 if q<9 else 2):
            planes=f.planes(m,kind)
            lg={q**j:j for j in range(m+1)}
            for dim in range(m+1):
                b=m-dim
                for basis in f.subspaces(2*m,dim):
                    if not f.compatible(basis,kind):continue
                    S={tuple(f.dot(coeffs,col) for col in zip(*basis))
                       for coeffs in product(f.elts,repeat=dim)} if dim else {(0,)*(2*m)}
                    xp={x[:m] for x in S}
                    ann=[v for v in product(f.elts,repeat=m)
                         if not any(f.dot(x,v,kind=='h') for x in xp)]
                    Splus=frozenset(x[:m]+tuple(f.add[p][z] for p,z in zip(x[m:],y))
                                    for x in S for y in ann)
                    require(S<=Splus and Splus in planes,'extension')
                    examined+=1
                    for L,t in planes.items():
                        k=len(S&L); h=len(Splus&L)
                        require(h<=q**b*k,'projection loss')
                        require(k>0,'linear slot must contain zero')
                        tested+=1
                        if kind=='a':
                            for size in range(2):
                                j=(size-t)%2
                                require((j+lg[h]-size-m-planes[Splus])%2==0,'parity shift')
                                parities+=1
                for T in [1,2,3,4,9,17]:
                    for Q in [q,11]:
                        for threshold in [T,Q**b*T+1]:
                            l,lower=params(Q,b,threshold)
                            for j in (l,l+1):
                                require(q**(j-b)>=threshold,'level')
                                if threshold>T:
                                    require(F(q**(j-b),q**b)>T,'normalized strict level')
                                # Lower bound in place of C_eta for every allowed level.
                                require(F(1,8*bs(q,kind,j))/g(q,j)>=lower,'linked mass')
    print('linked extensions',examined,'intersections',tested,'alternating parity cases',parities)


def rectangular():
    checked=0
    for q,b,T in product([2,3,4,5,9],range(5),[1,2,3,8,17]):
        for threshold in [T,9**b*T+1]:
            l,lower=params(9,b,threshold)
            for target,c in product(range(l+b,l+b+3),range(-b,b+1)):
                n=target-c
                require(n>=l and l+c>=0,'unavailable level')
                require(null(q,'r',c,n,l)>=lower,'rectangular mass')
                require(q**l>=threshold,'rectangular value')
                checked+=1
    print('rectangular defect and threshold tests',checked)


def controls():
    # In alternating type over the binary field no positive incidence
    # can occur at this nonzero translate of the zero subspace.
    f=Field(2)
    require(not any((1,1) in L for L in f.planes(1,'a')),'affine counterexample')
    require(all(len(L & {(0,0)})==1 for L in f.planes(1,'a')),'linear base case')
    tiny=list(f.matrices(1,'r',0))
    require(len(tiny)==2 and max(2**(1-f.rank(A)) for A in tiny)==2,
            'T=3 cannot be met in a square one-dimensional map')
    # Horizontal and vertical in a split quadratic plane exchange parity.
    require({s for s in f.planes(1,'a').values()}=={0,1},'parity negative control')
    print('affine, small target and parity negative controls passed')


if __name__=='__main__':
    linked()
    rectangular()
    controls()
