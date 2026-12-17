"""Challenge the exact extension and compare its profile with Uyar's verifier."""
import runpy
import sys
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from fractions import Fraction as Q
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from copy import deepcopy
from math import factorial

BASE=Path(__file__).resolve().parent
EXT=runpy.run_path(str(BASE/'check_nine.py'))
check=EXT['check']
UPIN='1e430eaecf5802c9ab729d3695bad84ad5e2e1db02b56ab66305005cefd5ed39'

def fail(label,func,*args):
    try:
        with redirect_stdout(StringIO()):
            func(*args)
    except (ArithmeticError,ValueError):
        print('rejected',label)
    else:
        raise ArithmeticError('invalid case passed '+label)

def controls(path,U,s):
    with TemporaryDirectory() as temp:
        alt=Path(temp)/'record.json'
        alt.write_bytes(path.read_bytes()+b'\n')
        fail('altered file',EXT['load'],alt)
    for key,idx,value in [('lam',(),0),('background',(1,0,19),10**12),('deriv',(70,14),10**12),('tailV',(1,2,18),10**14)]:
        z=deepcopy(s)
        dest=z
        seq=(key,)+idx
        for pos in seq[:-1]:
            dest=dest[pos]
        dest[seq[-1]]=value
        fail(key+' '+repr(idx),EXT['interactions'],z)
    for key,i,j,value in [('cuts',0,0,2),('linear',0,0,3),('V',0,0,123456)]:
        z=deepcopy(s)
        if key=='V':z[key][i][j][0]=value
        else:z[key][i][j]=value
        fail(key+' profile',EXT['profile'],z)
    fail('singular pivot',U['ldl'],[[4,2],[2,1]],2)
    fail('indefinite matrix',U['bounded_ldl'],[[4,2],[2,0]],2)
    fail('infeasible equal-length rays',U['four_term'],1,[10]*3,[19]*3,1,Counter(),Counter())
    fail('angle outside range',U['dyadic_legendre'],Q(101,100),16384)
    fail('negative interior polynomial',U['positive_power'],[1,0,-9,0,9])
    fail('invalid derivative precision',U['slope_wave'],1<<34,1,134)
    print('all challenge cases rejected')

def compare(U,s,path):
    K,C,R,M,D,deriv,gamma=U['read'](path,Q(1241,10000))
    with redirect_stdout(StringIO()):
        C0,K0=EXT['profile'](s)
    check(K0==K and C=={d:v for d,v in C0.items() if v},'scalar profile match')
    check(R==s['radii']+[1000] and D==s['den'] and deriv==s['deriv'] and gamma==s['cosine'],'parameters')
    check(len(M)==135 and all(V==[[a-b for a,b in zip(row,tail)] for row,tail in zip(s['V'][l],s['tailV'][l%2])] for l,V in enumerate(M)),'matrix profile match')
    print('identical scalar, derivative and matrix profiles',len(C),'nonzero sinc terms')

def samples(U):
    A,S=U['lagrange'](16)
    pts=list(range(-31,32,2))
    for n in range(32):
        coeff=[sum(a*x**n for a,x in zip(row,pts)) for row in A]
        check(coeff==[S*int(i==n) for i in range(32)],'basis inverse')
    print('32 cardinal identities checked')
    # Exact scalar series with an alternating-tail bound, applied to wave and slope.
    for t in [Q(0),Q(1,3000),Q(1,3),Q(1),Q(7,2),Q(13)]:
        y=U['wave'](t.numerator,t.denominator,134)
        z=U['slope_wave'](t.numerator,t.denominator,134)
        tol=Q(2,U['FIX'])
        for l in [0,1,2,3,8,70,134]:
            term=t**l*2**l*factorial(l)/factorial(2*l+1)
            v,w=Q(0),Q(0)
            for k in range(80):
                v+=term
                w+=(l+2*k)*term
                term*=-(t*t)/(2*(k+1)*(2*l+2*k+3))
            # Successive absolute ratios beyond 80 are <= 169/(162*163),
            # and the derivative adds a ratio at most 162/160.
            check(abs(v-Q(y[l],U['FIX']))+abs(term)<tol,'wave rational series')
            check(abs(w-Q(z[l],U['FIX']))+abs(term)*(l+160)<tol,'slope rational series')
    print('42 pairs of Bessel and derivative checks passed')

if __name__=='__main__':
    if len(sys.argv) not in (2,3) or (len(sys.argv)==3 and sys.argv[2]!='--compare'):
        raise SystemExit('usage: python3 -B -E -I controls.py PATH_TO_SOURCE_DIRECTORY [--compare]')
    root=Path(sys.argv[1]).resolve()
    path=root/'record.json'
    s=EXT['load'](path)
    src=root/'independent.py'
    check(sha256(src.read_bytes()).hexdigest()==UPIN,'source checker pin')
    U=runpy.run_path(str(src))
    controls(path,U,s)
    samples(U)
    if len(sys.argv)==3:
        compare(U,s,path)
