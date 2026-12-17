"""Examples for the permutation and carry identities of the proposed §15 replacement.
Python 3.8+. The finite loops below are diagnostic only."""
from itertools import permutations

def require(b):
    if not b:
        raise ValueError('identity failure')

def test_group(m):
    checked=0
    for pi in permutations(range(m)):
        delta=[(pi[x]-x)%m for x in range(m)]
        for w in range(m):
            # C is invertible at fixed first label.
            require(len({(j-delta[(w-j)%m])%m for j in range(m)})==m)
        for v in range(m):
            for z in range(m):
                j=(z+delta[v])%m
                w=(v+j)%m
                c=(j-delta[(w-j)%m])%m
                require((w,c)==((pi[v]+z)%m,z))
                checked+=1
    print(m,'labels, CLJ checked at',checked,'triples')

def test_carry(n,i):
    A,B,M=(1<<(n+i)),(1<<(n+2*i)),1<<(2*n)
    require(n>4*i>0)
    count=wrong=0
    first=None
    for x in range(M):
        d,r=divmod(x,A)
        for y in range(M):
            def low(t):
                return t-t%B+(t-r)%B
            u=(low(y)-A*d)%M
            z=(u+x-y)%M
            require(z==B*(y%B<r))
            count+=bool(z)
            if low((y-A*d)%M)!=u:
                if first is None:
                    first=(x,y)
                wrong+=1
    require(wrong>0 and count*2*B==(A-1)*M*M)
    print(n,i,M*M-count,'zero,',count,'carries,',wrong,
          'changes on reversal, first',first)

for m in (2,4,8):
    test_group(m)
test_carry(5,1)

