"""Rational margins in pr:gain and pr:third without expanding the table sizes."""
from fractions import Fraction as F


def need(ok, tag):
    if not ok:
        raise ArithmeticError(tag)


def reject(tag, function, *args):
    try:
        function(*args)
    except ArithmeticError as err:
        need(str(err)==tag, 'wrong rejection')
        return
    raise ArithmeticError('accepted '+tag)


def first(d, c):
    k = 2*d
    w = 2**d
    while 2**k < 4096*w**3*k**d*c**2:
        k += 1
    return k


def verify(d, c, k):
    w = 2**d
    need(k >= 2*d and 2**k >= 4096*w**3*k**d*c**2, 'deficient dimension')
    need(k <= 64*(d+c)**2, 'search length')
    p = k**d
    e = F(1, 4096*w**4*p**3*c**2)
    r = 1024*k*w*w/e
    need(r.denominator==1, 'integer selection')
    r = int(r)
    R = 128*r
    J = R**(3*d+1)
    # Lower bound v >= k. The errors are decreasing with s >= p.
    need(F(1,100*r)+F(6*c,r*r) <= F(1,8*r), 'real comparison')
    need(F(1,8*r)+F(18,R) < F(1,2*r), 'retention')
    need(J//2 >= r**(3*d+1), 'number of scales')
    cost = F(4*k*k,J)+F(k,R*R)
    need(max(F(1,r), F(160*k*w*w,r))+cost <= e, 'union law')
    zeta = 2*w**3*p**2*e+F(2*w*w,2**k)
    loss = zeta+p*(w*w*e+6*zeta)
    need(loss<=15*w**3*p**3*e+F(14*p*w*w,2**k)<=F(1,64*w*c*c), 'resampling')
    # For s>=p>=1 one has (2^p+2)*2^(-4s) <= 1.
    need(F(1,r*r) <= F(1,100*w*c**3), 'entry error')
    need(F(1,100)+F(1,64)<F(1,16), 'strict contradiction')
    return r


def threshold(r, digits):
    upper = F(3,8)
    lower = F(1,3)-F(1,10**digits)
    need(lower+F(1,2**5)<=upper, 'rounding')
    need(lower*(1-lower) >= F(1,8) and 1-2*upper >= F(1,8), 'range')
    gain = (3*lower-1)/2+(1-upper)/(100*r)
    need(gain>0, 'positive count')
    return gain


def main():
    count=0
    for d in range(2,17):
        for c in (8,9,16,100,4096,10**6):
            k=first(d,c)
            verify(d,c,k)
            reject('deficient dimension',verify,d,c,k-1)
            count+=1
    print(count,'sets of rational margins checked. Rejected each preceding dimension.')
    k = first(2,8)
    r = verify(2,8,k)
    need((k,r)==(35,70_741_805_036_994_560_000_000),'printed choices')
    print('Square at kappa=1/8. k =',k,'r =',r)
    print('Guaranteed positive margin after division by b:',threshold(r,26))
    reject('positive count',threshold,r,25)
    print('Rejected the same estimate with exponent 25.')


if __name__=='__main__':
    main()
