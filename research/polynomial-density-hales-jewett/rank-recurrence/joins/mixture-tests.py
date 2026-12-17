"""HJ-JT02. Arithmetic examples for averaging sublists and mixtures.
This tests the transfer of any given small rule, not the cutoff claim.
"""
from itertools import combinations, permutations, product
from fractions import Fraction as F
from collections import Counter

def require(test):
    if not test:
        raise ArithmeticError("incorrect transfer")

def cells(n):
    return tuple((i,j) for i in range(n) for j in range(i,n))

def patch(w,J,n):
    return tuple(v for v,(i,j) in zip(w,cells(n)) if i in J and j in J)

def change(w,J,n):
    return tuple(v^(i in J and j in J) for v,(i,j) in zip(w,cells(n)))

def labels(c,i):
    return ((0,0,0,0),(1,0,1,0),(1,1,1,1))[c][i]

def small(w,c,I,r=2):
    # n0=3. Group sigma=F2, all q,A zero, activity is c!=2.
    # J=the first two physical vertices, I=(u,v,other)
    u,v,other=I
    if c==2 or labels(c,u)!=labels(c,v) or len(set(patch(w,(u,v),4)))>1:
        return 0
    # takes values 1,3 or 5; depends on order, witness outside and c.
    x=w[cells(4).index(tuple(sorted((u,other))))]
    return 1+2*x+2*c

def run():
    n=4
    law=(F(3,11),F(5,11),F(3,11))
    lists=tuple(combinations(range(n),2))
    cases=tuple(product((0,1),repeat=len(cells(n))))
    total=Counter()
    for c,p in enumerate(law):
        for w in cases:
            def lifted(state,J):
                return F(sum(small(state,c,(a,b,k)) for a,b in permutations(J)
                             for k in range(n) if k not in J),4)
            lifted_sum=0
            active=(c!=2)
            for J in lists:
                x=lifted(w,J)
                lifted_sum+=x
                if len(set(patch(w,J,4)))==1:
                    total["eligible_calls"]+=1
                    require(x==lifted(change(w,J,4),J))
                else:
                    require(x==0)
                if x>0:
                    require(active and labels(c,J[0])==labels(c,J[1]))
            y=lifted_sum/len(lists)
            marginals=tuple(F(sum(small(w,c,I) for I in permutations(K)),6)
                            for K in combinations(range(n),3))
            require(y==sum(marginals)/len(marginals))
            score=F((y-active)**2)
            loss=sum((m-active)**2 for m in marginals)/len(marginals)
            require(score<=loss)
            total["improved"]+=score<loss
            total["error_after"]+=p*score/len(cases)
            total["error_before"]+=p*loss/len(cases)
            # Wrong target penalizes the inactive components.
            total["wrong_target"]+=p*(y-1)**2/len(cases)
    require(total["error_after"]<total["error_before"])
    require(total["wrong_target"]==total["error_after"]+law[-1])
    print("n=4 over n0=3 mixtures",len(cases)*len(law),
          *[k+"="+str(total[k]) for k in sorted(total)])
    # For each pair of blocks check word fairness and eligibility multipliers.
    for m,r in ((1,1),(1,2),(2,1),(2,2)):
        blocks=[range(i*r,(i+1)*r) for i in range(m)]
        words=Counter()
        for w in cases:
            word=[]
            for i,j in cells(m):
                p=blocks[i];q=blocks[j]
                t={v for v,(l,k) in zip(w,cells(n)) if l in p and k in q}
                if len(t)>1:
                    break
                word.append(t.pop())
            else:
                words[tuple(word)]+=1
        gamma=F(sum(words.values()),len(cases))
        predicted=F(2**len(cells(m)),2**len(cells(m*r)))
        require(gamma==predicted)
        require(len(words)==2**len(cells(m)) and len(set(words.values()))==1)
        print("word law",m,r,len(words),"eligibility",gamma)
    # Eligibility events for (01) and (23) use disjoint physical bits.
    both=sum(len(set(patch(w,(0,1),n)))==len(set(patch(w,(2,3),n)))==1
             for w in cases)
    require(F(both,len(cases))==F(1,16))
    print("two disjoint lists",both,"of",len(cases))
run()
