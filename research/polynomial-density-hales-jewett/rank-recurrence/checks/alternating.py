"""RR-T2. Cross-check the exact alternating density and its shift by marks."""
from collections import Counter
from itertools import product
from math import gcd, lcm, prod

def check(ok):
    if not ok:
        raise ArithmeticError("unexpected constraint count")

def image(moduli,n):
    e=lcm(*moduli)
    group=tuple(product(*(range(k) for k in moduli)))
    all_z=tuple(product(group,repeat=n))
    pairs=[(i,j,gcd(a,b)) for i,a in enumerate(moduli)
           for j,b in enumerate(moduli) if i<j]
    n_alt=prod(m for i,j,m in pairs)
    def combine(row,v):
        return tuple(sum(c*x[k] for c,x in zip(row,v))%a
                     for k,a in enumerate(moduli))
    shape=[(i,j) for i in range(n) for j in range(i,n)]
    all_x=[]
    for entries in product(range(e),repeat=len(shape)):
        mat=[[0]*n for _ in range(n)]
        for (i,j),a in zip(shape,entries):
            mat[i][j]=mat[j][i]=a
        all_x.append(mat)
    ng=omitted=wrong=0
    for v in all_z:
        linear={w:combine(w,v) for w in product(range(e),repeat=n)}
        if len(set(linear.values()))<len(group):
            continue
        ng+=1
        actual=Counter(tuple(linear[tuple(row)] for row in X) for X in all_x)
        for z in all_z:
            ok=all(sum(r[i]*s[j]-r[j]*s[i] for r,s in zip(v,z))%m==0
                   for i,j,m in pairs)
            check(actual[z]*len(all_z) == ok*n_alt*len(all_x))
            omitted+=not ok
            # Allowing an extra order-two diagonal form at the first
            # even factor imposes a spurious additional condition.
            for i,m in enumerate(moduli):
                if m%2==0:
                    wrong+=bool(ok and sum(r[i]*s[i] for r,s in zip(v,z))%2)
                    break
    check(ng>0 and (n_alt==1 or omitted>0) and (e%2 or wrong>0))
    print(moduli, "n",n,"generating",ng,"alternating",n_alt,
          "impossible",omitted,"spurious diagonal exclusions",wrong)

def marks():
    # E = Z/3, k=n=3, ell=1. The labels are the three basis rows.
    # The diagonal has quotient E^2 in E^3. Its alternating group is E.
    # Fix a nontrivial mark column s and a shift column u.
    s=(1,0,1)
    u=(1,0,0)
    def A(v,w):
        return sum(v[i]*(w[(i+1)%3]-w[(i-1)%3]) for i in range(3))%3
    rho=A(s,u)
    check(rho!=0)
    actual=Counter()
    for a,b,c,d,e,f,g,h,i in product(range(3),repeat=9):
        X=((a,d,e),(d,b,f),(e,f,c))
        y=(g,h,i)
        z=tuple((X[j][r]+y[j]+u[r]*s[j])%3 for r in range(3) for j in range(3))
        actual[z]+=1
    mismatch=[0,0]
    for z in product(range(3),repeat=9):
        arg=(z[3]-z[6]+z[7]-z[1]+z[2]-z[5])%3
        check(actual[z]==3*(arg==rho))
        mismatch[0]+=actual[z]!=3*(arg==0)
        mismatch[1]+=actual[z]!=3*((arg+rho)%3==0)
    check(all(mismatch))
    print("marked affine shift",rho, "of 3, support",len(actual),
          "missed or reversed sign",*mismatch)
    # A noncyclic two-slot obstruction: the diagonal quotient is E,
    # which itself has a nonzero alternating form. Averaging y gives
    # one extra constraint on z1-z2. Neither slot is small separately.
    data=Counter()
    for a,b,c in product(range(2),repeat=3):
        # Columns of r_1-r_2 are e_1,e_2 in F2^2.
        for y in product(range(2),repeat=4):
            w=tuple(t^z for t,z in zip((a,c,c,b),y))
            data[w,y]+=1
    check(len(data)==128 and set(data.values())=={1})
    check(all((w[1]^y[1])==(w[2]^y[2]) for w,y in data))
    print("noncyclic two-slot support",len(data),"of",16**2)

if __name__=="__main__":
    for moduli,n in [((4,),2), ((6,),2), ((2,2),2), ((3,3),2),
                     ((2,4),2), ((3,2),2), ((4,4),2), ((2,2,2),3)]:
        image(moduli,n)
    marks()
