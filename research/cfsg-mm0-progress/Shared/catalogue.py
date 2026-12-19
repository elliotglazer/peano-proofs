"""Tag 0 and tag 1 record operations on finite tables, with exact tuple codes.

No reliance on a classification or simplicity test in the answer checker.
All table labels start at zero and the identity must be the first label.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import permutations, product
from math import factorial

from cyclic import beta, encode, group, natural, prime, split3, triple


def finite_table(objects, multiply):
    number = {g: i for i, g in enumerate(objects)}
    if len(number) != len(objects):
        raise ValueError("duplicate object")
    return tuple(tuple(number[multiply(g, h)] for h in objects) for g in objects)


def even(p):
    return sum(a > b for i, a in enumerate(p) for b in p[i+1:]) % 2 == 0


@lru_cache(4)
def permutation_table(i, alternating=True):
    labels = [g for g in permutations(range(i)) if not alternating or even(g)]
    return finite_table(labels, lambda g, h: tuple(g[x] for x in h))


def cyclic_table(n):
    return tuple(tuple((a+b) % n for b in range(n)) for a in range(n))


def direct(A, B):
    labels = list(product(range(len(A)), range(len(B))))
    return finite_table(labels, lambda x, y: (A[x[0]][y[0]], B[x[1]][y[1]]))


def special_linear_2(p):
    if not prime(p):
        raise ValueError("this example uses a prime field")
    labels = [(a,b,c,d) for a,b,c,d in product(range(p), repeat=4) if (a*d-b*c) % p == 1]
    labels.sort(key=lambda x: x != (1,0,0,1))
    def multiply(g,h):
        a,b,c,d=g
        e,f,k,l=h
        return (a*e+b*k)%p,(a*f+b*l)%p,(c*e+d*k)%p,(c*f+d*l)%p
    return finite_table(labels, multiply)


def bijective_product(A, B, mapping):
    n=len(A)
    return (len(B)==len(mapping)==n and all(map(natural,mapping)) and
            set(mapping)==set(range(n)) and
            all(mapping[xy]==B[mapping[x]][mapping[y]]
                for x,row in enumerate(A) for y,xy in enumerate(row)))


def element_data(T):
    ans=[]
    for i,row in enumerate(T):
        x=i
        step=1
        while x!=0:
            step+=1
            if step>len(T):
                raise ValueError("element order exceeds table size")
            x=row[x]
        ans.append((step,sum(T[j][i]==ij for j,ij in enumerate(row))))
    return ans


def span(T,gens):
    reached={0}
    order=[0]
    tree=[]
    for x in order:
        for k,s in enumerate(gens):
            y=T[x][s]
            if y not in reached:
                order.append(y)
                reached.add(y)
                tree.append((x,k,y))
    return tree


def find_pair_map(A,B):
    """Small example producer. A two-generator search may return no answer."""
    if len(A)!=len(B): return None
    n=len(A)
    a,d=element_data(A),element_data(B)
    counts=Counter(a)
    if counts!=Counter(d): return None
    # We try rare order and centralizer-size classes first.
    order=sorted(range(1,n),key=lambda i:counts[a[i]])
    for g in order:
        for h in order:
            if A[g][h]==A[h][g]: continue
            tree=span(A,(g,h))
            if len(tree)!=n-1: continue
            for u in range(1,n):
                if a[g]!=d[u]: continue
                for v in range(1,n):
                    if a[h]!=d[v] or a[A[g][h]]!=d[B[u][v]]: continue
                    gens=(u,v)
                    f=[0]*n
                    for x,k,y in tree:
                        f[y]=B[f[x]][gens[k]]
                        if d[f[y]]!=a[y]: break
                    else:
                        if bijective_product(A,B,f):
                            return tuple(f)
            # Any isomorphism must send the very first generating pair
            # to one of the ordered pairs just tested.
            return None
    return None


@dataclass(frozen=True)
class Hit:
    tag: int
    index: int
    mapping: tuple

    def pack(self):
        return triple(self.tag, self.index, triple(len(self.mapping), *encode(self.mapping)))

    @classmethod
    def unpack(cls,n,answer):
        tag, index, payload=split3(answer)
        length,b,c=split3(payload)
        if length!=n or not c:
            raise ValueError("bad length or stride")
        return cls(tag,index,tuple(beta(b,c,j) for j in range(n)))

    def matches(self,T):
        n=len(T)
        if not all(map(natural,(self.tag,self.index))) or len(self.mapping)!=n:
            return False
        if self.tag==0:
            return self.index==n and prime(n) and bijective_product(T,cyclic_table(n),self.mapping)
        if self.tag==1:
            k=self.index
            return (5<=k<=n and factorial(k)==2*n and
                    bijective_product(T,permutation_table(k),self.mapping))
        return False

    def transport(self,source,target,phi):
        """Push a witness source -> model along an isomorphism source -> target."""
        if not self.matches(source) or not bijective_product(source,target,phi):
            raise ValueError("invalid source witness or transport isomorphism")
        result=[None]*len(target)
        for x,y in enumerate(phi):
            result[y]=self.mapping[x]
        hit=Hit(self.tag,self.index,tuple(result))
        if not hit.matches(target):
            raise ArithmeticError("transport failed")
        return hit


def hit01(T,answer):
    """For supplied finite groups, perform the entire tag-0 or tag-1 check."""
    if not natural(answer) or not group(T):
        return False
    try:
        return Hit.unpack(len(T),answer).matches(T)
    except ValueError:
        return False


def alternating_hit(T):
    n=len(T)
    k,twice=5,120
    while twice<2*n:
        k+=1
        twice*=k
    if twice==2*n:
        phi=find_pair_map(T,permutation_table(k))
        if phi is not None:
            return Hit(1,k,phi)
    return None
