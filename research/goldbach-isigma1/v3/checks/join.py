"""Independent checks of the third assembly, edges of the four intervals and arithmetic interfaces."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import re
import sys
from subprocess import check_output
from tempfile import TemporaryDirectory

base=Path(__file__).resolve().parents[1]
def require(claim):
    if not claim:
        raise ArithmeticError('check failed')

with TemporaryDirectory() as tmp:
    out=check_output([sys.executable,'-I','-B',str(base/'combine.py'),tmp])
    for name in ('goldbach-isigma1.tex','components.json'):
        require((Path(tmp)/name).read_bytes()==(base/name).read_bytes())
    print(out.decode().strip())
rec=json.loads((base/'components.json').read_text())
s=(base/'goldbach-isigma1.tex').read_text()
require(sha256(s.encode()).hexdigest()==rec['sha256'])
for path,digest in rec['sources'].items():
    require(sha256((base.parent/path).read_bytes()).hexdigest()==digest)
print(len(rec['sources']),'input digests and',len(rec['components']),'assembled sections')
labels=re.findall(r'\\label\{([^}]+)\}',s)
refs=re.findall(r'\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}',s)
require(set(refs)<=set(labels) and len(labels)==len(set(labels)))
print(len(labels),'labels and',len(refs),'reference commands')
require(s.count(r'\psi(u)')==2)
require(s.count(r'\psi_0(')==3)
require(s.count(r'\psi_0(')==s.split(r"Write $\psi_0=\Gamma'/\Gamma$.")[1].count(r'\psi_0('))
require(s.count(r'4d^2\le13n')==5)
require(s.count(r'4d^2\le13N')==2)
require(s.count(r'2^{32}')>=9 and r'2^{38}+1' not in s)
print('characters, gamma derivative and record bounds distinguished')

def row(line):
    return tuple(map(F,line.split()))
L=F('21.48')
root=46340
require((31*F('.6932'))**2 < root*F('.01'))
require((31*F('.6932'))**4 < root*F('4.61'))
require(2*(31*F('.6932'))**3 < root*F('.429'))
require(F('19.424')*F('.000465')<F('.0091'))
require(4*F('2.7')/root+F('2.2')*F('.000465')<F('.0013'))
require(2*F('.867')+F('3.5')/20+F(23,400)<F('2.2'))
require(F('1.5')*(F(1,2)+F(1,20))*(1+F(1,20))<F('.867'))
require(F('1.02')+20*F('3.1416')*F('1.005')/L<4)
require(F('.158')*F('.429')+F('.0091')+F('.0001')<F('.078'))
require(3*F('.501')*2*F('1.415')*F('.000465')<F('.002'))
require(F('2.5')*F('.078')**3*F('4.2')<F('.005'))
require(F('2.60')/F('2.71829')**2-F('.0012')>F('.3506'))
require(F('1.02')/864+64*F('1.02')*(22/F(2**31))**2<F('.0012'))
require(F('.998')**2*F('.319')>F('.3177'))
require(F('.995')**2*F('.129')>F('.1277'))
require(F('.013')**4 * 100**3 * 25**2>16)
print('scale, pole, energy, periodic and proper power comparisons passed')
table=re.search(r'\\label\{cf:rows\}(.+?)\\bottomrule',s,re.S)[1]
printed=[a.split('&')[1:] for a in table.splitlines() if a.startswith(('2^{32}',r'N\ge'))]
require(len(printed)==4)
for i,(source,target) in enumerate(zip(printed,(
    '21.7 .493 .94 .037 .646 7.94 6.92',
    '22.5 .493 .91 .0399 .6612 7.61 6.62',
    '26 .494 .82 .047 .665 6.65 5.70',
    '0 .501 .56 .06 .694 0 0'))):
    u,c,d,a,v,g1,g2=row(target)
    if i<3:
        require(F(source[0])==u)
        require(F('1.001')*(1-F('.35')/u)/2<c)
    require((F(source[1]),F(source[2]))==(c,d))
    require(tuple(map(F,source[3].strip('()\\').split(',')))==(a,v))
    require(d>=F('4.5')*F('.078'))
    minScore=F('.3506')-d*c-F('.007')
    if i<3:
        minScore+=(F('.3177')*g1+F('.1277')*g2)/u
    require(minScore>a and a*F('2.71828')**2>v**3)
    print('row',i+1,'lower bound', minScore,'count margin',a*F('2.71828')**2-v**3)
require((F('21.7')+F('.6932')-F('1.09'))/33<F('.646'))
require(F('22.5')+F('.6932')<34*F('.693'))
require(F('.6932')-F('1.09')/34<F('.6612'))
require(F('.6932')-F('1.09')/38<F('.665'))
# The deliberately too large row-2 floor would exceed the rounded score.
require(F(112487,2812500)<F('.04'))
print('log ratios and row 2 negative control passed')

