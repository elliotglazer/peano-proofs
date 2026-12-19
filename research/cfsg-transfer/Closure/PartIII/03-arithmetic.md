# Part III · Arithmetic cross-check for the exceptional Sylow group

This optional check accompanies [the mathematical reading](03.md) of [Chapter 3](../../RankTwo/03-exception.tex). The proof uses the integer equalities and rational inequalities in the paper. No classification case is accepted on the basis of an enumeration. This additional check recomputes the 19 pairs of endpoints, the list of distinguished $X$-values by the sum and square bounds, 35 rational margins and a remainder modulo 103. The formulas for the margins were entered by the author in the order used in 3.7 and 3.8. The script does not check that those formulas constitute the required upper bounds. The proof and reading address that implication. Repeated inequalities are tested once.

The $L$ and $X$ entries in the table are the oriented coordinates in the [change of coordinates](../../RankTwo/03-exception.tex#L354) and the subsequent degree calculation. In each row one can test the two nearest signed degrees by solving the three inequalities on $m_0,m,h$ simultaneously. In the list output below the first two columns are the multiplicity of the leading distinguished entry and $t_0$. The margin list reports the minimum and those no greater than $1/200$, with positions numbered from zero. For instance the last of these small differences is
\[
  \frac78-\left(\frac{32}{76}-\frac{2}{127}+\frac{36}{77}\right)
     =\frac{3215}{1486408}.
\]
The last test multiplies the possible denominators other than 103. It uses a nonzero remainder to check that none is divisible by 103.

## Reproduction

Use Python 3.12.14 without optimization, with LF files at the edition tag. From the root save the complete code block as `check03.py` and run `python check03.py`. No downloaded modules are required. Run `python check03.py --bad-row` to test an altered endpoint in memory. This must give an assertion failure at the row with $r=1,L=0,X=-2$, changing 202 to 201. Both results were observed. The chapter SHA-256 is in the script and the manifest binds this document.

~~~python
from fractions import Fraction as f
from math import ceil,floor,prod
from itertools import combinations_with_replacement as cwr
from pathlib import Path
import hashlib, sys
# Arithmetic check by the same author of rational subtractions and printed table
p=Path("research/cfsg-transfer/RankTwo/03-exception.tex")
lines=p.read_text("utf8").splitlines()
if '--bad-row' in sys.argv:
 lines[499]=lines[499].replace('202','201')
cnt=0
for line in lines[499:509]:
 for s in [line.split('&')[:6],line.split('&')[6:]]:
  s=[x.strip().strip('\\') for x in s]
  if not s[0]:continue
  r,L,X,a,D,E=map(f,s)
  b=X-L; u=X+r+L
  def d(m):return 16*m+b+12*(4*m-u)
  assert [a,D,E]==[5*X+4*r+3*L,d(max(1,1-b,1+ceil(u/4))),d(min(-1,-1-b,-1+floor(u/4)))],s
  cnt+=1
assert cnt==19
print(cnt,'pairs of endpoints')
for k in [1,2]:
 for t in range(-2,3):
  sets=[z for z in cwr(range(-2,3),4-k) if sum(z)==-1-k*t and sum(v*v for v in z)<=7-k*t*t-f(4*t*t,2+2*k)]
  if sets:print(k,t,sets)
A=[f(200,154),f(144,202),f(32,116),f(81,105),f(50,139)]
B=[A[0],f(6,127),A[3]]
res=[2-(2*(f(2,127)+f(16,116))+f(76,64)),2-(2*(f(36,202)+f(32,116))+f(26,64)),1-f(25,229)-f(48,116),1-f(75,229)-f(1,127)-max(f(4,127),f(18,115)+f(50,139)),1-f(100,154)-f(1,127)-f(32,116)]
res.extend(3-sum(A)+A[i] for i in (0,1,3))
res.extend([3-A[0]-A[1]-f(81,169)-A[4],3-A[0]-A[1]-A[3]-A[4]/2,3-f(22,25)-sum(B),f(22,25)-2*(f(32,76)+f(2,127)),f(22,25)-f(100,139)])
for i in [0,2]:
 res.extend([3-sum(B)+B[i]*64/([154,127,105][i]+64)-f(200,214),3-sum(B)+B[i]-f(128,88)-f(8,190)])
res.extend([f(22,25)-f(128,168)-f(8,190),1-f(8,178)-f(16,116)-f(81,105),f(11,25)-max(f(32,76)+f(2,127),f(50,139))])
res.extend([3-f(196,167)-max(f(144,202),f(81,105))-f(11,25),3-f(196,103)-max(f(144,266),f(81,169))-f(11,25)])
for u,v in [(202,-407),(-310,105)]:res.append(3-f(196,103)-f(144,u)-f(81,v)-f(11,25))
res.extend([1-f(98,167)-f(1,127)-f(16,116),1-f(98,103)-f(1,127),2-f(98,103)-f(32,116)-f(77,100)])
for u,v in [(140,77),(76,141)]:res.append(f(77,100)-f(32,u)-f(2,65)-f(36,v))
res.extend([f(7,8)-f(32,76)+f(2,127)-f(36,77),f(77,100)-f(72,154)-f(18,77),f(77,100)-f(128,344),f(77,100)-f(242,357),f(7,8)-f(242,293)+f(8,190),2-f(98,103)-f(32,244)-f(7,8)])
print('margins',len(res),min(res),[(i,str(x)) for i,x in enumerate(res) if x<=f(1,200)])
assert min(res)>0
assert len(res)==35
assert prod([116,180,321,385,76,127,77,293,190])%103==76
print('product modulo 103',76)
assert hashlib.sha256(p.read_bytes()).hexdigest()=='88ee9ee956de31ff0e8776410a7ac822e832d18ce993737b4ee9ec6c157f78b8'
~~~

### Output

~~~text
19 pairs of endpoints
1 -1 [(-1, 0, 1), (0, 0, 0)]
1 0 [(-2, 0, 1), (-1, -1, 1), (-1, 0, 0)]
1 1 [(-2, 0, 0), (-1, -1, 0)]
2 -1 [(0, 1)]
2 0 [(-2, 1), (-1, 0)]
margins 35 3215/1486408 [(10, '642/244475'), (19, '193/60325'), (26, '801/298700'), (29, '3215/1486408')]
product modulo 103 76
~~~

The deliberate alteration produced the following last line.

~~~text
AssertionError: ['1', '0', '-2', '-6', '201', '-118']
~~~
