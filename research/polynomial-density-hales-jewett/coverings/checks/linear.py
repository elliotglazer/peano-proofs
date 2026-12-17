"""Linear parity diagnostics, dense F_2 pivots. No proof by testing."""
import itertools
def run(n):
    edges=list(itertools.combinations(range(n),2))
    c=1<<len(edges)
    a=1<<n
    basis={}
    def reduce_(v,add=False):
        while v:
            j=v.bit_length()-1
            if j in basis:
                v ^= basis[j]
            elif add:
                basis[j]=v
                break
            else:
                break
        return v
    def ind(g,z):return 1<<(g*a+z)
    def cube(g,z,u):
        return sum(ind(g,z+s) for s in range(u+1) if (s&u)==s)
    for g in range(c):
        for u in range(1,a):
            es=sum(1<<k for k,(i,j) in enumerate(edges) if u&(1<<i) and u&(1<<j))
            if not es or g&es: continue
            for z in range(a):
                if z&u:continue
                reduce_(cube(g,z,u)^ind(g+es,z)^ind(g+es,z+u), True)
    print('n',n,'rank',len(basis),'free',a*c-len(basis))
    counts=[0]*(n+1)
    for g in range(c):
        for u in range(a):
            for z in range(a):
                if z&u: continue
                if not reduce_(cube(g,z,u)):
                    counts[bin(u).count('1')]+=1
                    if sum(counts)<=4: print('forced zero',g,u,z)
    print(counts)
if __name__=='__main__':
    for n in range(1,5):run(n)
