"""Data shape, sign and lifting controls for the fixed computations."""
import json
import re
from pathlib import Path
from hashlib import sha256
from tails import Lifts,relations
from sylow import Chain,ident,mul

HERE=Path(__file__).resolve().parent


def reject(f):
    try:
        f()
    except AssertionError:
        return
    raise AssertionError('negative control accepted')


def catalogue():
    raw=(HERE.parents[1]/'Shared/catalogue_data/words.json').read_bytes()
    assert sha256(raw).hexdigest()=='49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198'
    rows=json.loads(raw)['rows']
    paper=(HERE/'Catalogue.md').read_text(encoding='utf8')
    fields=re.findall(r'^\| (\d+) [^|]+ \| (\d+)/(\d+)/(\d+) \|',paper,re.M)
    assert len(fields)==len(rows)==26
    for i,(r,data) in enumerate(zip(rows,fields)):
        w=r['words']
        assert [i,r['generators'],len(w),sum(map(len,w))]==list(map(int,data))
        assert w==sorted(w) and all(0<=k<2*r['generators'] for t in w for k in t)
    w=rows[15]['words']
    def co1(w):
        assert [j for j,v in enumerate(w) if len(v)==351]==[4]
        assert ''.join('aAbBcCdDeEfFgGhH'[k] for k in w[4])=='adefcefgh'*39
        assert [(j,i,k) for j,v in enumerate(w) for i,k in enumerate(v) if k%2]==[
            (10,0,1),(19,0,3),(32,0,7),(33,0,7),(38,0,9)]
        assert all([k,k] in w for k in range(0,16,2))
    co1(w)
    t=[v[:] for v in w]
    t[10][0]^=1
    reject(lambda:co1(t))
    reject(lambda:co1(w[:-1]))
    print('catalogue counts 26, Co1 long word 4, 5 signed conversions, 2 rejections')


def small(p):
    # Elementary abelian plane. Its nontrivial central extensions preclude
    # automatic success from the power and interchange constraints alone.
    def add(a,b):
        return tuple((x+y)%p for x,y in zip(a,b))
    def write(a):
        return (0,)*a[0]+(1,)*a[1]
    def rules(w):
        return list(relations(p,2,w,add,[(1,0),(0,1)],(0,0)))
    good=rules(write)
    E=Lifts(p,2,good)
    assert E.counts()==(3,0,0) and not E.done()
    reject(lambda:rules(lambda a:()))
    reject(lambda:rules(lambda a:write(a)+(0,)*p))
    reject(lambda:Lifts(p,2,good[:-1]))
    reject(lambda:Lifts(p,2,[good[0],good[0],good[2]]))
    reject(lambda:E.difference((0,),(1,)))
    reject(lambda:E.fuse(good,[(0,),(1,)],[(1,)]))
    src=[(0,),(1,)]
    E.fuse(good,src,src)
    assert E.counts()==(3,0,0) and not E.done()
    if p>2:
        E.fuse(good,src,[(0,)*(p-1),(1,)])
        assert E.counts()==(3,0,2) and not E.done()
        E.fuse(good,src,[(0,),(1,)*(p-1)])
        assert E.counts()==(3,0,3) and E.done()
    else:
        E.fuse(good,src,[(1,),(0,1)])
        assert E.counts()==(3,0,2) and not E.done()
    print(p,'plane before 0 after',len(E.F),'split',E.done(),'6 rejections')


def pivots():
    a=(1,3,4)
    b=(1,2,6)
    c=Chain(3)
    c.close([a,b])
    assert len(c.basis())==3
    assert len(c.rules())==6
    assert c.sift(ident(3))==()
    reject(lambda:c.close([(3,2,4)]))
    reject(lambda:Chain(3).sift(mul(a,b)))
    print('binary pivots',len(c.basis()),'2 rejections')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    catalogue()
    for p in [2,3,5,7]:
        small(p)
    pivots()
