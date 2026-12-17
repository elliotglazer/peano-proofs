"""Finite diagnostics for Reflection parity and the size of finite unit-distance graphs.

Run under Python 3.11+ with the standard library. The computations check
specific instances and negative controls. The paper proves the general bounds.
"""
from itertools import product
from collections import Counter
from math import factorial, isqrt
from fractions import Fraction as F

checks = 0
def ck(ok):
    global checks
    checks += 1
    if not ok:
        raise ValueError(checks)

def parameters(d,u):
    B=2**64*d*d*u**4
    b=(B-1).bit_length()
    n=B//2
    p=1 << (2**24*d*u*u-1).bit_length()
    T=isqrt(128**2*d*u*u-1)+1
    la=B**3*b
    J=2**40*B**4*b*b
    k=B//(2**20*b)
    H=B**3//(64*b)
    L1,L2=2**16*la,2**17*la
    q2=L2+6+2*b
    ck(B>=2**66 and max(p*p,p*T,d)<=B)
    ck(n>=2**11*1024**4*d*d*u**4)
    ck(2**12*B == B**2//(2**12*1024**4*d*d*u**4))
    ck(64*B*B*b*b<16*la)
    ck(B*(B+1)*L2<2**(32*b))
    ck(1+2*k*(b+3)<=B//256)
    ck(145*la+64*B*B*b*(1+B//256)+B*(7+b+B//256)<=256*la)
    sig=B//256+3+256*la
    ck(1+sig+b+B<=260*la)
    ck(4+B*(6+2*b)+2*sig<=520*la)
    ck(L1>20+4*b+520*la+260*la)
    ck(128*B**4<=B**5)
    ck(B+2*((B-1)*(1+3*b)+b)+1<=16*B*b)
    ck(4*(10*B*p*B**73+1)**4<2**(330*b))
    ck(B>330*b*128*(2048*u)**2)
    ck(32*B**73*(F(8,2*B**400)+4*p*F(1,B**600))+F(32,B)+F(2,8192*u)<F(1,1024*u))
    ck(k>=b and k*2**21*b>=B)
    ck(H*128*b>=B**3)
    ck(2*b*H*(1+512*b)<=17*la)
    ck(8*k*B**4*256<=H*(B-272)**2)
    ck((1+512*b)*2*B**12<4*B**256*b)
    ck(2*B**3*(B**244+1)*(1+512*b)<B**256*b)
    ck(256*p**4*B**8<=B**11 and 120<=B)
    ck(24*la+4*p*p*(56+8*B*B)*b<=160*la)
    ck(64*la+p*p*(1+8038*B)*b<=2**14*la)
    ck(L1+(2**14+160+35)*la<=L2)
    ck(160+5*260<=2**11)
    ck(L1>(2**11+64)*la+12+68*b)
    ck(32+6+8+2<2**24//8 and H>B**2)
    ck(5+4*(64*la+b+2)<=270*la)
    ck(270+4*260<=1400 and 2+(270+520)*la<=800*la)
    ck(4*(14+64*la+B*q2+b+1)+3*b<=2**21*B**4*b)
    ck((64+800)*la+20+b<=900*la)
    ck(4*(2801+900)*la+3*b<=2**14*la)
    ck(160**2<8*(64-5)**2)
    ck(2**(5*b)*k*4096>=8*B)
    ck(J*4096>=8*B*2**49*la)
    ck(J*k*4096>=4*B*2**29*B**4*b)
    ck(p*p*(2+11*b)+J*b<=B**8)
    s=2**52*u**4
    ck(s<=B and u*8<=s)
    ck(b+n*J*q2+64*p*p*la+4010*p*p*B*b+s*(4+2*b+4*B**8)<B**12)
    ck(J+p*p+2+b+1+B**12+b+8+b+1<B**13)
    ck(J+p*p+B**13+J*q2+p*p*b<B**14)
    ck(3+15*b+J+p*p<=2*J)
    ck(F(2*u,256*s)+F(1,512)+F(1,128)+F(1,64)+F(40,4096)<F(5,128))
    ck((p*T)**2+2<=F(21*12,250)*(p*T)**2)
    ck(8*p*T*isqrt(d*u)+8*p*T+1<=d*2*p*T*256*s)
    ck(4*u*u*4*256*u<=2*s)
    ck(4096*(256*u)**3*256**2*u==s)

cases=0
for d,u in product((2,3,4,17,100001),(1,2,3,17,2**20,2**96)):
    parameters(d,u)
    cases+=1
b=64+2+4*907153079000
ck(b==3628612316066 and b.bit_length()==42)
ck(41+4*b+2*b.bit_length()==14514449264389<2**44)
ck(41+4*b+2*(b.bit_length()-1)>2**43)
ck(sum(F(3**i,factorial(i)) for i in range(10))>20)
ck(sum(F(347,500)**i/factorial(i) for i in range(8))>2)
ck(F(19,20)*F(123,128)-F(1,256)-F(3,16)>F(347,500))

ck(F(210,250)*(F(2,4**2)+F(1,8**2))<F(3,25))
ck((1-F(6,25)-F(31,512))/2-F(1,64)>F(1,3))
for g,a,c in product(range(9),repeat=3):
    ck(2*a*c+(g-a)**2+(g-c)**2-g*g==(g-a-c)**2)
ck(2*1*1+F(9,10)*((2-1)**2+(2-1)**2)<2**2)

families=0
counter=None
for n in range(1,10):
    edges=[(s-l,s,s+l) for l in range(1,n) for s in range(l,n-l)]
    for mask in range(1<<len(edges)):
        family=[e for i,e in enumerate(edges) if mask>>i&1]
        centers={s for _,s,_ in family}
        C=set(centers)
        while True:
            add={2*s-j for a,s,b in family for j in C if a<j<b}
            if add<=C:
                break
            C.update(add)
        for a,s,b in family:
            ck(sum(a<j<b for j in C)%2==1)
            if (counter is None and a not in centers and b not in centers
                  and sum(a<j<b for j in centers)%2==0):
                counter=(n,family,a,b)
        families+=1
ck(counter is not None)

fibres=0
for q in (7,11,13,17,29,37):
    M=5
    for a,c in product(range(q),repeat=2):
        values=Counter((a*(M*M-j*j)+2*M*j*c)*pow(M*M+j*j,-1,q)%q
            for j in range(q) if (M*M+j*j)%q)
        ck((max(values.values())<=2) == bool(a or c))
        fibres+=1

signs=bad=0
for a,c in ((1,2),(2,3),(1,4),(2,5),(1,6),(4,5),(2,7)):
    q=a*a+c*c
    x,y=a*a-c*c,2*a*c
    for b,d in product(range(q),repeat=2):
        if b==d==0:
            continue
        def detects(t):
            return bool((b*x+d*y*t)%q or (d*x-b*y*t)%q)
        ck(detects(1) or detects(-1))
        bad+=int(not detects(1))
        signs+=1
ck(bad>0)
print("parameters",cases,"log bound",14514449264389)
print("families",families,"centres-only counterexample",counter)
print("fibre tests",fibres,"sign tests",signs,"one-sign failures",bad)
print("checks",checks)


# Separate calculations of the determinant, fibre bounds and smaller-box margins.
def test(value, desc):
    if not value:
        raise ArithmeticError(desc)

def det(rows):
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**j*a*det([r[:j]+r[j+1:] for r in rows[1:]])
               for j,a in enumerate(rows[0]))
def matrix(m,M):
    a=isqrt(m)
    if a*a==m:
        return [[(1+m)*M**2,2*a*M,1],[(1-m)*M**2,-2*a*M,-1],[2*a*M**2,2*M,0]]
    return [[(1+m)**2*M**4,0,2*(1-m)*M*M,0,1],
            [(1-m*m)*M**4,0,2*m*M*M,0,-1],[0,2*(1-m)*M**3,0,2*M,0],
            [0,-4*M**3,0,0,0],[2*(1+m)*M**4,0,-2*M*M,0,0]]
def column(m,M,j):
    C=M*M+j*j+m*M*M
    a=isqrt(m)
    if a*a==m:
        v=j+a*M
        return [M*M+v*v,M*M-v*v,2*M*v]
    D=2*j*M
    A=2*M*M-C
    return [C*C-m*D*D,A*C+m*D*D,D*C-2*m*M*M*D,-D*C-A*D,2*M*M*C-D*D]
count=0
for M in (1,4,8,64,257,2**68+13):
    for m in range(1,41):
        E=matrix(m,M)
        test(det(E)==(4*M**3 if len(E)==3 else 64*(1+m)*M**10), "det")
        for j in (-1,0,1,2,3,M-1,M):
            test(column(m,M,j)==[sum(a*j**i for i,a in enumerate(row)) for row in E],"cols")
            count+=1
print("directions",count)
B=8
primes=[521,523,541,547,557]
M1,M2=B**2,B**3
count=miss=0
for q in primes:
    for c in (0,1,2,13,q-1):
        V=Counter(((M2*M2-j*j+2*c*M2*j)*pow(M2*M2+j*j,-1,q))%q
                  for j in range(M2) if (M2*M2+j*j)%q)
        test(max(V.values())<=2 and M2-sum(V.values())<=2,"line fibres")
        count+=sum(V.values())
        miss+=M2-sum(V.values())
print("fibres",count,miss)
cases=0
for d,u in [(2,1),(3,1),(5,3),(7,13),(257,1025),(2**40-1,3),(11,2**65+11),(2**100,1)]:
    B=2**64*d**2*u**4
    b=(B-1).bit_length()
    J=2**40*B**4*b**2
    Z=2*J
    K=B//(2**20*b)
    N0=B**3//(64*b)
    n=B//2
    l=B**3*b
    p=1<<(2**24*d*u**2-1).bit_length()
    T=1+isqrt(128**2*d*u**2-1)
    s=2**52*u**4
    Hc=16*n**2*B**70
    test(b>=66 and b**8<B and p**2<=B and p*T<=B and Hc<=B**73 and s<=B,"size")
    test(n>=2**11*1024**4*d**2*u**4,"orbit")
    test(K>=b and K*2**21*b>=B and N0*128*b>=B**3 and N0>B**2,"rounding")
    test(8*F(K,N0) <= F(1,(32*B)**2) and F(17,B*B)+F(1,32*B)<F(1,16*B),"proper")
    test((1+2*K*(b+3))*256<=B,"rough")
    test(145*l+64*B*B*b*(1+F(B,256))+B*(7+b+F(B,256))<256*l,"K")
    test(2*(256*l+3+F(B,256))+4+B*(6+2*b)<520*l,"lambda")
    test(32*B**3*b+3*B**3*b<=35*l,"W")
    test(3*b+4*(900+2801)*l<2**14*l,"major")
    test(3*b+4*(2+b+64*l+2**18*B*l)<2**21*B**4*b,"minor")
    test(F(J*2**12,B*8)>=2**49*l and F(J*K*2**12,4*B)>=2**29*B**4*b,"grid")
    test(128*2048**2*u**2*(2+4*(4+75*b)) < B,"angles")
    test(17*l+(7+11)*l<64*l and 24*l+4*B*(56+8*B*B)*b<160*l,"UC")
    test(64*l+B*(1+8020*B+18*B)*b<2**14*l,"d0")
    test((2**16+2**14+160+35)*l<2**17*l,"L")
    test((2+11*b)*B+J*b<B**8,"list")
    logD=b+n*J*2**18*l+64*B*l+4010*B**2*b+s*(3+2*b+4*B**8)
    test(logD<B**12 and logD+J+B+3*b+15 < B**13,"box")
    test(J+B+B**13 + J*2**18*l+B*b < B**14,"height")
    test(3+15*b+J+B < Z,"order")
    test(F(2*u,256*s)+(1+4+8+5)*F(1,512)<F(5,128),"transfer")
    test(F(5,128)+F(1,64)<F(1,16),"rounding")
    test(F(32+6+2)+F(8,B**4)<2**21,"major contradiction")
    test(F(2*u*u,s) < F(1,1024*u) and F(4096*(256*u)**3,s)==F(1,256**2*u),"matching")
    cases+=1
test(sum(F(3**i,factorial(i)) for i in range(11))>20,"exponential")
test(F(19,20)*F(123,128)-F(1,256)-F(3,16)>F(694,1000),"tail")
test(2*(F(1,3)+F(1,81)+F(1,5*243)*F(9,8))<F(694,1000),"ln")
b=64+2+4*(907153078974+26)
test(b<2**42 and 41+4*b+2*42==14514449264389<2**44,"planar")
print("scales",cases,b,41+4*b+2*42)
pi=F(22,7)
test(F(21,250)*pi**2*(F(2,16)+F(1,64))<F(3,25),"support")
test(F(1,2)*(1-F(6,25)-F(31,512))-F(1,64)-F(1,3)==F(59,76800),"support gap")
for lam,ends,A,B,C,eta,margin in [
    (5,(3,4),F(3,2),F(3,2),F(57,5000),F(1,3),F(1133,2880000)),
    (16,(F(3,2),F(5,2)),2,1,F(31,400),F(1,64),F(1,5120))]:
    test(2*B*(pi*lam/256)**2*F(513,512)<C,"sine coefficient")
    M=max(F(1,x)+C*x*x for x in ends)
    test((1-M-F(1+13*A,512))/A-F(1,64)-eta==margin,"sine margin")
    print("alternative",lam,M,margin)


# The finite test uses real characters after averaging both orientations.
# Compute on the group Z/4 using exact Fourier coordinates (real, imaginary).
def torus_four():
    re = (1, 0, -1, 0)
    im = (0, 1, 0, -1)
    matrix = ((0, 3, -2), (-1, 1, 6), (2, 5, -1))
    count = wrong = 0
    for word in product(range(3), repeat=4):
        forms = []
        for j in range(4):
            # Four times the Fourier coefficient vector.
            x = [sum(re[-j*i % 4] for i in range(4) if word[i] == c) for c in range(3)]
            y = [sum(im[-j*i % 4] for i in range(4) if word[i] == c) for c in range(3)]
            test((sum(x), sum(y)) == ((4, 0) if j == 0 else (0, 0)), "Fourier normalization")
            forms.append(sum(matrix[a][b]*(x[a]*x[b]+y[a]*y[b])
                             for a in range(3) for b in range(3)))
        for k in range(4):
            score = sum(matrix[word[i]][word[(i+k)%4]] for i in range(4))
            reverse = sum(matrix[word[i]][word[(i-k)%4]] for i in range(4))
            symbol = sum(re[j*k % 4]*forms[j] for j in range(4))
            test(symbol == 2*(score + reverse), "signed expectation")
            wrong += (symbol != 4*score)
            count += 1
    test(wrong > 0, "negative control for one orientation")
    print("Fourier cases", count, "one-sign errors", wrong)


torus_four()
test((F(504-1-4-13, 512)-F(2, 256*2**52)) > F(121, 128), "matrix slack")
test(F(19, 20)*F(121, 128)-F(1, 256)-F(3, 16) > F(694, 1000), "new matching bound")
test(F(4, 1024)+F(1, 256)+F(3, 512)+F(1, 512) == F(1, 64), "diagonal allowance")
test(F(2**21, 8*512**2) == 1, "exponent for the simultaneous sample")
test(F(1, 4)-F(87, 400)-F(4, 5*2048) == F(411, 12800) > F(5, 156), "five labels")
test(F(5, 4) / F(5, 156) == 39, "three-space parameter")
print("certificate, table and matching margins verified")
