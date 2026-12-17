"""Optional exact examples for AR3-X11 in Z and Z[sqrt(2)].
Usage: python3 unit-test.py. No imported numerical packages.
"""
from math import comb, factorial

def check_case(alpha, m, r, n):
    # The input alpha is a pair (a,b) representing a+b sqrt(2).
    M = m**n
    one, zero = (1,0), (0,0)
    def plus(x,y):
        return ((x[0]+y[0])%M,(x[1]+y[1])%M)
    def mul(x,y):
        return ((x[0]*y[0]+2*x[1]*y[1])%M,(x[1]*y[0]+x[0]*y[1])%M)
    def times(a,y):
        return ((a*y[0])%M,(a*y[1])%M)
    def mod(x,q):
        return (x[0]%q,x[1]%q)
    def shift(poly,apow):
        return [sum_ring(times(comb(i,j),mul(apow[i-j],poly[i]))
                         for i in range(j,len(poly))) for j in range(len(poly))]
    def sum_ring(gen):
        out = zero
        for x in gen:
            out=plus(out,x)
        return out

    a,b = alpha
    inv=times(pow(a*a-2*b*b,-1,M),(a,-b))
    assert mul(alpha,inv)==one
    apow = {0:one}
    for i in range(n+1):
        apow[i+1] = mul(apow[i],alpha)
        apow[-i-1] = mul(apow[-i],inv)
    order = next(i for i in range(1,n+1) if mod(apow[i],m**(2*r))==one)
    assert n>4*r and n%2==0 and n%(factorial(2*r)*m**(2*r)*order)==0
    S = [plus(times(-comb(n-r,j),apow[n-r-j]),
              times(-((-1)**j)*comb(r+j-1,j),apow[-r-j])) for j in range(n)]
    assert all(mod(S[j],m**(2*r))==zero for j in range(n-2*r+1,n))
    B = [zero]*(n+1)
    B[0]=B[n]=one
    B[r:n-r+1]=shift(S[:n-2*r+1], [times((-1)**j,apow[j]) for j in range(n+1)])

    def good(poly):
        return all(mod(w,m**(n-j))==zero for j,w in enumerate(shift(poly,apow)))
    assert good(B)

    for h in range(r,n//2):
        Q=m**min(n,2*h+2)
        newL, newR = mod(B[h],Q), mod(B[n-h],Q)
        dL, dR = plus(newL,times(-1,B[h])), plus(newR,times(-1,B[n-h]))
        B[h],B[n-h]=newL,newR
        q=n-2*h-1
        # The two changes inserted in Y^h and Y^(n-h) have to be
        # canceled after dividing by Y^(h+1).  Modulo (Y-alpha)^q,
        # Y^(-1)=(1-(1-Y/alpha)^q)/Y and Y^q=Y^q-(Y-alpha)^q.
        for i in range(q):
            left  = times(comb(q,i+1)*(-1)**(i+1),mul(dL,apow[-i-1]))
            right = times(comb(q,i)*(-1)**(q-i),mul(dR,apow[q-i]))
            B[h+1+i]=plus(B[h+1+i],plus(left,right))
        if n<60: assert good(B)
    assert good(B)
    assert B[0]==B[n]==one
    for i in range(1,n):
        h=min(i,n-i)
        assert B[i]==zero if h<r else max(B[i])<m**min(n,2*h+2)
    # Corrupt one middle coefficient. Invertibility of alpha forces a failure at Z^0.
    B[n//2]=plus(B[n//2],one)
    assert not good(B)
    print("alpha={} m={} r={} n={} order={} accepted; corruption rejected".format(
          alpha,m,r,n,order))

for args in [((3,0),2,1,16),((4,0),3,1,54),((0,1),3,1,216),((1,0),2,2,384)]:
    check_case(*args)
