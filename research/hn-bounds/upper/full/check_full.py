"""Exact interface checks for the full Hadwiger--Nelson article.

Run with no flags for standard library arithmetic and source checks.
--pdf additionally inspects the typeset PDF with pypdf and pypdfium2.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse
import re

root = Path(__file__).resolve().parent
expected = '3366e46a1882245946c34bae7038e41bad229f3dd65b808847f1a18495ad953f'
if not __debug__:
    raise SystemExit('Please enable assertions')
parser = argparse.ArgumentParser()
parser.add_argument('--pdf', action='store_true')
parser.add_argument('--article',type=Path,default=root/'double.tex')
options = parser.parse_args()
article = options.article.read_text(encoding='utf-8-sig')
assert sha256(article.encode()).hexdigest() == expected
assert len(re.findall(r'84\\le n_6<2\^\{2\^\{2\^\{63\}\}\}',article)) == 2
assert article.count(r'2^{2^{2^{92}}}') == 1
assert article.count(r'2^{2^{2^{63}}}') == 5
assert r'2^{2^{2^{64}}}' in article and r'2^{2^{2^{93}}}' not in article
assert 'public-v1.44.0/releases/v1.44.0/lower.pdf' in article
assert '6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.40.0/double.pdf' in article
assert not any(p in article for p in ('peano-private','personal-research','file://','C:/'))
print("The source digest, both statements and source links match.")

# Positive sign of the two reflection and projection margins.
eps, n, omega = F(197,1000), 2**15, F(1,2**16)
assert 2*(eps**2/8-F(1,2*n))**2 - F(1,n) > omega
assert eps+F(1,2**13)<F('0.1972')
assert F(500,99)+38*(F(300,2**39)+F(1024,2**64))<F('5.051')
assert F('0.999')-F('5.051')*F('0.1972')>F('.002')
assert F('.002')/(49*38) > F(1,2**20)
# The sparse subgraph. At most 5^|W| tests. Use ln(2) < 3/4
# from exp(3/4)>2, giving 32 ln(2)-32 < -8.
assert 1+F(3,4)+F(3,4)**2/2>2
assert F(5,2**8)<F(1,4)
assert 2**27 * F(1,2**21)==64 and 8*2**27==2**30
assert F(31,4*2**27)>F(1,2**25)
# For dropping high-degree edges use e^2 < 8 so 2K exp(2K)2^-8K
# is at most 2K 2^-5K, decreasing from 1/16 at K=1.
assert F(11,4)**2 < 8 and F(2,2**5)<F(1,4)
for s in [r'K_0=2^{e+27}',r'2^{-21}\epsilon',r'2^{e+30}',r'2^{-e-25}']:
    assert s in article
print("Reflection, projection and deletion inequalities passed.")

# Planar dimensions. For z=3e+1184, m <= 512z, h <= z.
# 2^z >= 512z follows at z=1184 and is preserved by adding one.
assert 512*1184 >= 2**19 and 512*1184 < 2**1184
assert 2**62 + 2**43 + 1400*512 + 4 < 2**72
e = 258999+26
m = max(2**19,3*e+1184)
h = (m-1).bit_length()
J = 2**62 + 2**43*h
A = J+1400*m+4
assert (e,m,h)==(259025,778259,20)
assert A<2**63 and 2*A+2<2**64
assert 4*(32).bit_length() < 32
print('At e =', e, 'the parameters are m =', m, 'h =', h, 'J =', J)
print('J+1400m+4 =', A, 'and 2J+2800m+10 =', 2*A+2)

# Energy comparison at t >= 1024 nu^2.
assert F(1,8)**2+F(5,4)*F(49,64)**2==F(12261,16384)
assert F(12261,16384)*F(512,511)<F(3,4)
assert F(49,18)**2*30<15**2 and F(15,16)<1
assert 16**2>8*16+9 and 1+16//2-3*16 < -2*16-5
assert 27+16 < 16**2
print("The finite Bessel comparison and initial uniform inequalities passed.")

K=[24,54,110,180,357,756,1501,2819,5616,13123,24547,44827,86558,
   180289,340061,696407,1485502,3042087,5790982,10515016]
cutoff=[32,64,304,32,56,432,928,512,472,968,704,672,1120,424,96,248,1416,624,392,112]
src='DCTCDCTCDCCCDCDCDCCD'
listed = {}
for row in article.splitlines():
    if re.match(r'^\d+&',row):
        x = row.replace(r'\,','').strip().rstrip('\\').split('&')
        for a,b,c,d in [x[:4],x[4:]]:
            listed[int(a)] = (int(b),c,int(d))
assert listed==dict(enumerate(zip(K,src,cutoff,strict=True),5))
assert sum(cutoff)==9608 and max(K)<2**24
assert F(1,7)-F(7,50)==F(13,4550)
assert F("12.69759383943")<13 and 1024*4550<2**32 and 32*14==448
assert F(13,16)/9-F(1,20)-F(1,25)==F(1,3600)
assert F(7,5)*3600==5040<2**13
assert 96*2**14*2**13*(16+13)<2**39
r=F(19,14)
for d,ans in zip(range(2,7),[6,8,10,12,14],strict=True):
    assert (ans+2)**2<81*r**(d-2)<=(ans+3)**2
assert 81*r**4*r>(2+9*r**2)**2
assert F(6,100)*9*r**2<1 and F(5,100)**2*81*r**5<1
assert 81*r**3<2**8 and r**2<2
assert F(1,20)>F(23,16)*F(26,1000)+F(52,5000)
print("Table 1 has all twenty exact targets and cutoffs. Section 10.7 scalar checks passed.")

if options.pdf:
    import pypdf
    import pypdfium2
    path = options.article.with_suffix('.pdf')
    reader = pypdf.PdfReader(path)
    pages = len(reader.pages)
    assert pages==39
    dests = reader.named_destinations
    links, external = 0, set()
    for p in reader.pages:
        t = p.extract_text()
        assert len(t)>500 and '??' not in t and '\ufffd' not in t
        for obj in p.get('/Annots', []):
            a=obj.get_object()['/A']
            if a['/S']=='/GoTo':
                assert a['/D'] in dests
                assert reader.get_destination_page_number(dests[a['/D']]) in range(pages)
                links+=1
            else:
                assert a['/S']=='/URI' and a['/URI'].startswith('https://')
                external.add(a['/URI'])
    assert set(re.findall(r'\\href\{(https://[^}]+)\}',article))==external
    for n,p in [(1,2),(2,2),(14,22),(15,22),(16,23),(17,25),(18,26),(25,33)]:
        assert reader.get_destination_page_number(dests['theorem.'+str(n)])==p-1
    print(pages,'nonempty pages,',links,'internal links,',len(external),'distinct external links.')
    with pypdfium2.PdfDocument(path) as doc:
        for i in range(len(doc)):
            page = doc[i]
            pixels=page.render(scale=1).to_pil().convert("L")
            rect=pixels.point(lambda n: 255-n).getbbox()
            assert rect and rect[0]>40 and rect[1]>35
            assert rect[2]<pixels.width-40 and rect[3]<pixels.height-25, (i,rect)
    print('All rendered pages passed margin checks.')
    print('PDF SHA-256',sha256(path.read_bytes()).hexdigest())
