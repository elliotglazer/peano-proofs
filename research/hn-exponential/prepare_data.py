"""Read numerical data only. No code from an upstream archive is executed."""
if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')
import hashlib, io, json, re, sys, tarfile, zipfile
from pathlib import Path
from fractions import Fraction as F
from math import prod

root=Path(__file__).resolve().parent
def checked(name,digest):
    b=(root/'inputs'/name).read_bytes()
    if len(digest)==40:
        got=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    else:
        got=hashlib.sha256(b).hexdigest()
    assert got==digest,(name,got)
    return b

def data():
    dav=checked("davies-2610.12301v1.tar.gz",'2d513cecb684be422bc36891c9d714ae5efc1e5382ffd6a8e62a26fc11e05ece')
    cr=checked('crocker-23452776.zip','ac9015c2f388eebcbf0d1fdd72c8d382809fdf072abf5a6e4ef7abf6c7224165')
    with tarfile.open(fileobj=io.BytesIO(dav),mode='r:gz') as t:
        drows=json.load(t.extractfile('section9_derivative_certificates.json'))['certificates']
    z=zipfile.ZipFile(io.BytesIO(cr))
    rows={}
    for d in range(5,25):
        tag=f'release_davm/certificates/cert_R{d}.json'
        if d in (7,11):
            rows[d]=planar(d)
        elif tag in z.namelist():
            a=json.loads(z.read(tag))
            assert a['d']==d and not a['cons'] and not a['nonneg']
            cuts=[[t['b'],a['Q'],t['pts'],str(2*F(t['y']))] for t in a['hyp']]
            rows[d]=dict(origin='C',bound=a['claimed_bound'],basis='h',coef=[a['z1']]+a['w'],cuts=cuts)
            assert F(a['z0'])==F(a['claimed_bound'])-sum((sum(x*x-x for x in b)*F(w)/2) for b,den,p,w in cuts)
        else:
            a=drows[str(d)]
            B=F(a['B'])
            rows[d]=dict(origin='D',bound=str(B/(1+B)),basis='h',coef=[str(F(v)/(1+B)) for v in a['c']],cuts=[])
            assert F((1+B)/B).__ceil__()==a['chi_lower']
    return rows

def planar(d):
    b=checked(f'Dim{d}.lean',{7:'a72dc6199b760fb9b9ee79471f5d5a4aa9f6bb62',11:'363014ec2ffdac7ccb0c8a8ac52a92eb475e8c59'}[d])
    s=b.decode()
    def numbers(t):
        return [int(n)*(-1 if neg=='true' else 1) for neg,n in re.findall(r'⟨(true|false),\s*(\d+)⟩',t)]
    den=10**12
    bound=F(int(re.search(r'bBoundNum := (\d+)',s)[1]),den)
    coef=[str(F(numbers(re.search(r'\bc%d := ([^\n]+)'%i,s)[1])[0],den)) for i in range(d,2,-2)]
    cuts=[]
    for m in re.finditer(r'arity := (\d+),?\s+coordDen := (\d+),?\s+pts := (\[.*?\]),?\s+bs := (\[.*?\]),?\s+weightNum := (\d+)',s,re.S):
        n,q,p,bs,w=m.groups()
        coords=numbers(p)
        b=numbers(bs)
        assert len(coords)==2*int(n)==2*len(b)
        cuts.append([b,int(q),[coords[i:i+2] for i in range(0,len(coords),2)],str(F(int(w),den))])
    assert len(cuts)=={7:4,11:6}[d]
    return dict(origin='T',bound=str(bound),basis='phi',coef=coef,cuts=cuts)
if __name__=='__main__':
    assert __debug__
    rows=data()
    dest=root/'notes'/'coefficients.json'
    out=(json.dumps(rows,indent=1,ensure_ascii=False)+'\n').encode()
    if '--make' in sys.argv:
        dest.write_bytes(out)
    assert out==dest.read_bytes()
    print(len(rows),'exact coefficient records',hashlib.sha256(out).hexdigest())
    for d,r in rows.items():
        B=F(r['bound'])
        q=(1/B).__ceil__()
        e=sum(F(w)*(sum(b)**2-sum(b))/2 for b,den,coords,w in r['cuts'])
        zero=B+(F(r['coef'][0]) if r['basis']=='h' else sum(map(F,r['coef'])))-e
        print(d,r['origin'],q,'excess at zero',zero-1)
        assert zero>=1
