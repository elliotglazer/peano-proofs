"""Two rational bounds for the S rows. Full mesh without diagonal symmetry."""
from functools import cache
from fractions import Fraction as Q
from math import ceil
from check156 import S

def shell_vertices():
    x = (5*max(S)-2*10**6)
    assert x == 141155
    v = []
    for i, coef in enumerate((2, 4, 6, 3), 1):
        d = Q(x, 10**6*coef)
        a = (1-(5-i)*d)/5
        v.append(ceil(1/(a**i*(a+d)**(5-i))))
    assert v == [3315, 3186, 3151, 3190] and sum(v) < 4*3300
    print("Vertex bounds", *v)

def integrate(M=100):
    assert M%5 == 0
    @cache
    def val(i,j):
        a = i*20-2*M if 5*i >= -2*M else -25*i-20*M
        b = j*20-2*M if 5*j >= -2*M else -25*j-20*M
        return max(0, 48*M*M+a*(i+4*j)+b*(j+4*i))
    total = [0, 0]
    count = 0
    # delta in {0,33/2500}. Scale the full integral of each
    # square individually and round upwards, at precision 10^-16.
    k = 10**16
    for i in range(-4*M, ceil(Q(8*M, 3))):
        for j in range(-4*M, ceil(Q(8*M, 3))):
            if i+j >= 2*M or i+j+2 <= -3*M or 2*max(i,j)-min(i,j)-1 >= 6*M:
                continue
            count += 1
            s = val(i,j)+val(i+1,j)+val(i,j+1)+val(i+1,j+1)+50
            num = k*s*2500*(2500*M)**2
            for q, d in enumerate((0, 33)):
                den = 640*M**4*157*(500*M+d*i)*(500*M+d*j)
                assert den > 0
                total[q] += (num+den-1)//den
    print("Full squares", count, "ceilings in 1e-6", *(ceil(Q(t,k//10**6)) for t in total))
    assert count == 209084
    assert [ceil(Q(t, k//10**6)) for t in total] == [1225532342, 1198311455]
    assert total[0] <= 1230*k and total[1] <= 120096*k//100

if __name__ == "__main__":
    shell_vertices()
    integrate()
