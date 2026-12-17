"""TG-RF10. Check TG-S11-13 with the fourth-paper appendix.
Run python3 -I -B harmonic.py ../../v4/drafts/first/goldbach-isigma1.tex \
    ../odd-finite/smaller/drafts/02-appendix.tex ../odd-finite/smaller/twelve.md
"""
from pathlib import Path
import runpy,sys
from hashlib import sha256
from fractions import Fraction as R

if not __debug__: raise RuntimeError('Assertions required')
tools=runpy.run_path(str(Path(__file__).with_name('appendix.py')))
(display,lo,hi,power,pow09,T,H,c,e)=(
    tools[s] for s in "display lo hi power pow09 T H c e".split())
supp=Path(sys.argv[3]).read_bytes()
key=sha256(supp).hexdigest()
assert key=='775dc01f858e1b2d1a7c3660878c403467114ddc336087ef9ef8b98d1f698c87'
print('Harmonic note',key)
rows=[]
for line in supp.decode().splitlines():
    if line.startswith('| $18.'):
        rows.append([R(x.strip().strip('$')) for x in line.split('|')[1:-1]])
assert len(rows)==2 and all(len(row)==6 for row in rows)

assert R(8,3)-hi(4)-R(1,96)>R('1.26')
assert 2-lo(2)<R('1.31')
assert 3*hi(R(3,2))<R('1.3')
assert lo(3)>R('1.098') and lo(5)>R('1.609')
# Independently expand the two finite-prime additions. Term signs
# of J(x/h) determine which of (1) to use in the lower bound.
coeff={1:R(1),3:R(1,6),9:-R(1,6)}
terms={}
for h,y in coeff.items():
    for k,w in [(1,R(1)),(5,R(1,20)),(25,-R(1,20))]:
        terms[h*k]=w*y
assert sum(terms.values())==1
a=b=R(0)
for k,w in terms.items():
    if w>0:
        a+=w*(R('1.26')-hi(k))
        b+=w*k*R('1.3')
    else:
        a+=w*(R('1.31')-lo(k))
        b-=w*k
assert a>R('1.51') and b==R('8.625')
print('RF10 harmonic',display(a),display(b))

z,w=R('1.65'),R('5.19')
assert 2*24*T<60000**2 and w<H
assert (2*hi(4)+35)*w/4<35*z
assert (R('1.7')*19/18+R('3.5')+R(23,18)+35*z/18)/H<R('.0012')
assert H*z>13500 and R('2.2')*(9*hi(13500)+45)/13500<R('.022')
assert hi(z)<R('.51') and hi(w)<R('1.648')
def primitive(x,j,LN):
    return 2*x*LN(R(x,j))-R('.49')*x+R('8.7')*j*j/x
def gain(D,j):
    return ((D-R('.84'))*(2*lo(R(64,j))+R('1.51')-R('8.7')*j*j/64**2)
            +R('.02')*(2*j+primitive(14,j,lo)-primitive(2*j,j,hi))
            +R('.48')/37*(primitive(64,j,lo)-primitive(27,j,hi)))
expect=[R(71951,36400000),R(5029397,2340000000)]
for i,(u,A,D,C,G1,G2) in enumerate(rows):
    def mid(x):
        return R('1.5')*u/pow09(H*x)+(c*(R('.5')-R('1.66')/u)+R('.0012'))*power(A*x)+R('.007')
    even=(c/2*(R('.5')-R('.50')/u)+R('.0006'))*power(w*A)+R('.00004')
    costs=(mid(R('.2')),mid(z),even)
    assert max(costs)<D
    energy=(R('1.0018')*(u+R('.347'))-R('.99')*R('1.469'))/(2*u)
    assert energy<C
    gains=(gain(D,1),gain(D,2))
    assert gains[0]>G1 and gains[1]>G2
    score=R('.3569')-R('.0044')-R('.007')-D*C+(R('.315')*G1+R('.124')*G2)/u
    assert score==expect[i] and score>R('.0019')
    print('RF10 row',i+1,*(display(x) for x in costs),display(energy),*(display(y) for y in gains),score)
assert 100*e*e*R('.0019')>4*R('.7')**3
print('RF10 comparisons passed.')

