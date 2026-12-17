"""Elementary controls on projective separation and sign averaging."""
from itertools import product, combinations
from fractions import Fraction as Q

def require(test):
    if not test:
        raise ValueError("comparison")

def vectors(r, k):
    b = 5**r
    cols = list(product(range(5), repeat=r))
    require(len(cols)==b and b<=k<5*b)
    pts = cols*(k//b)+[(0,)*r]*(k%b)
    rows = []
    for u in cols:
        if next((x for x in u if x),0)!=1:
            continue
        z = tuple(sum(a*b for a,b in zip(u,p))%5 for p in pts)
        rows.append(z)
    require(4*len(rows)==b-1)
    return rows

def double(z):
    return tuple(2*j%5 for j in z)

def classes(z):
    return min(z,tuple(-j%5 for j in z))

def pair(z,y):
    return min(sum((a-c*b)%5!=0 for a,b in zip(z,y)) for c in range(1,5))

def verify(r,k):
    rows=vectors(r,k)
    both=[v for z in rows for v in [z,double(z)]]
    require(len(set(map(classes,both)))==2*len(rows))
    require(all(10*z.count(j)>=k for z in both for j in range(5)))
    require(all(pair(z,double(z))==0 for z in rows))
    # Scaling a row by 2 conjugates each wave. Check all one-bit contributions.
    require(all((a*b+(2*a%5)*(2*b%5))%5==0 for a,b in product(range(5),repeat=2)))
    for z,y in combinations(rows,2):
        require(5*pair(z,y)>=2*k)
    return len(rows)

def signs():
    total=0
    for r in range(1,9):
        # Y_i=y_i/sqrt(2r), real with |y_i|<=2. Clear the common factor.
        for shift in range(13):
            y=[(i*i+3*i+shift)%5-2 for i in range(r)]
            t=sum(sum(a*b for a,b in zip(s,y))**4 for s in product((-1,1),repeat=r))
            u,v=sum(a*a for a in y),sum(a**4 for a in y)
            require(t==(1<<r)*(3*u*u-2*v))
            require(Q(v,4*r*r)<=Q(4,r))
            total+=1
    return total

if __name__=='__main__':
    sizes=[(r,5**r*h+a) for r in (1,2,3) for h in range(1,5) for a in (0,5**r-1)]
    data=[verify(*x) for x in sizes]
    print('sizes',len(data),'projective rows',sum(data),'paired labels',2*sum(data))
    print('sign averages',signs())
    # At k=4b+1, zero padding after just one copy would fail.
    z=vectors(2,25)[1]+(0,)*76
    require(10*z.count(1)<len(z))
    # Multiplying by -1 instead of 2 duplicates a class.
    require(classes(z)==classes(tuple(-j%5 for j in z)))
    print('rejected single copy at 101 and duplicate representative')
