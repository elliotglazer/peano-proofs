"""TG-T11. Exact finite tests of the selected average and the two signs.

For a character at modulus q, tabulate its values as exponents modulo
phi(q). For a prime power build the unit logarithm table by searching
for a direct product decomposition into cyclic groups. All equalities
of ordinary sums of roots are tested by reduction modulo Phi_{phi(q)}.
This is diagnostic only. No assumption about general cyclicity enters
the proof. The bounded examples validate the proposed tests locally.
"""
from functools import lru_cache
from itertools import product
from math import gcd
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


@lru_cache(None)
def units(q):
    return tuple(a for a in range(q) if gcd(a,q)==1)


@lru_cache(None)
def factors(q):
    return tuple(p for p in range(2,q+1) if q%p==0 and all(p%j for j in range(2,p)))


def divide(a,b):
    a=list(a)
    assert b[-1]==1 and len(a)>=len(b)
    out=[0]*(len(a)-len(b)+1)
    for i in reversed(range(len(out))):
        c=out[i]=a[i+len(b)-1]
        for j,f in enumerate(b):
            a[i+j]-=c*f
    return out,a


@lru_cache(None)
def cyclo(n):
    y=[-1]+[0]*(n-1)+[1]
    for k in range(1,n):
        if n%k==0:
            y,res=divide(y,cyclo(k))
            assert not any(res)
    assert len(y)==len(units(n))+1
    return tuple(y)


def root_sum(v,total):
    n=len(v)
    a=v[:]
    a[0]-=total
    if not any(a):
        return True
    if len(cyclo(n))>len(a):
        return False
    return not any(divide(a,cyclo(n))[1])


def basis(q):
    # Search a decomposition of this particular q, without assuming
    # which primes or exponents occur.
    def extend(table,orders):
        if len(table)==len(units(q)):
            return table,orders
        for g in units(q):
            if g in table:
                continue
            powers=[1]
            m=g
            while m!=1:
                powers.append(m)
                m=m*g%q
            if any(x in table for x in powers[1:]):
                continue
            bigger={u*h%q:t+(j,) for u,t in table.items() for j,h in enumerate(powers)}
            if len(bigger)!=len(table)*len(powers):
                continue
            ans=extend(bigger,orders+(len(powers),))
            if ans:
                return ans
    b,w=extend({1:()},())
    for a,c in product(units(q),repeat=2):
        assert b[a*c%q]==tuple((x+y)%m for x,y,m in zip(b[a],b[c],w))
    return b,w


def primitive_value(q,psi):
    for d in range(1,q+1):
        if q%d:
            continue
        ch={a%d:psi[a] for a in units(q)}
        if all(ch[a%d]==psi[a] for a in units(q)):
            assert set(ch)==set(units(d))
            return d,ch


def character_test(q):
    h=1+q//2
    assert h*h%q==1
    n=len(units(q))
    base,orders=basis(q)
    active=[]
    seen=set()
    for exponents in product(*(range(w) for w in orders)):
        psi={a:sum(e*x*(n//m) for e,x,m in zip(exponents,base[a],orders))%n
                  for a in units(q)}
        seen.add(tuple(psi.values()))
        d,ch=primitive_value(q,psi)
        if psi[h]:
            assert psi[h]==n//2 and d%2==0
            active.append((d,ch))
        else:
            for a in units(q):
                # Modulus lcm replaced by q*n. This pairs every unit with
                # its translate by h at frequency one, proving cancellation.
                b=a*h%q
                assert ((a-b)*n-(psi[a]-psi[b])*q)%(q*n)==q*n//2
    assert len(seen)==n and len(active)*2==n
    for b in units(q):
        for a in units(q):
            assert (b*a*(h-1))%q==q//2
    return active


def cases():
    n_q,n_pow,pos,neg,zero,ram_neg=0,0,0,0,0,0
    controls=[]
    for q in range(4,161,4):
        n_q+=1
        active=character_test(q)
        for p in sorted(set(factors(q)).union((2,3,5,7,11,13,17,19,23,29,31,37,41,43))):
            for j in range(1,6):
                n_pow+=1
                y=p**j
                hist=[0]*len(units(q))
                for d,ch in active:
                    if y%d in ch:
                        hist[ch[y%d]]+=1
                m=q
                while m%p==0:
                    m//=p
                if p==2:
                    target=0
                else:
                    assert m%4==0
                    target=len(units(m))//2*((y%m==1)-(y%m==1+m//2))
                assert root_sum(hist,target)
                if target>0:
                    pos+=1
                elif target==0:
                    zero+=1
                else:
                    neg+=1
                    ram_neg+=int(q%p==0)
                    # The fictitious all-nonpositive Euler bound fails here.
                    assert not root_sum(hist,0)
                    if (q,p,j) in [(4,3,1),(12,3,1)]:
                        controls.append((q,p,j,m,F(target,len(active))))
    assert len(controls)==2
    print("T11 q, prime powers, positive, negative, zero, ramified negative",
          n_q,n_pow,pos,neg,zero,ram_neg)
    print("T11 negative controls (q,p,j,m,mean)",controls)
    assert controls==[(4,3,1,4,-1),(12,3,1,4,F(-1,2))]


if __name__=="__main__":
    cases()

