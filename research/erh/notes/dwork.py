from fractions import Fraction as Q

def valuation(n,p):
    assert n
    e=0
    while n % p == 0:
        e += 1
        n //= p
    return e

def bad_indices(p,sign,B):
    a=[Q(1)]
    for k in range(1,B+1):
        a.append((a[-1]+(sign*a[k-p] if k>=p else 0))/k)
    return [k for k,v in enumerate(a) if v and
            valuation(v.numerator,p)-valuation(v.denominator,p)+Q(k,p-1)
            < Q(k*(p-1),p*p)]

for p in (2,3,5,7,11):
    assert not bad_indices(p,1,200)
    if p>2:
        assert bad_indices(p,-1,p) == [p]
print('1005 coefficients checked, four sign errors detected')
