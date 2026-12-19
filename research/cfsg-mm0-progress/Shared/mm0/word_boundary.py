"""Parse the MM0 specification and read back every signed coefficient and letter.

No proof producer or external formula template is loaded here. Sums are
flattened to preserve order while ignoring bracketing.
"""
from pathlib import Path
from hashlib import sha256
import re,json
from schedule_boundary import expression

ROOT=Path(__file__).resolve().parent
def flatten(t,op="add"):
    if type(t) is tuple and t[0]==op:
        yield from flatten(t[1],op)
        yield from flatten(t[2],op)
    else: yield t
def split(t,op):
    assert type(t) is tuple and len(t)==3 and t[0]==op
    return t[1],t[2]
def letter(t):
    assert type(t) is str and re.fullmatch(r"v(0|[1-9]\d*)",t)
    return int(t[1:])
def terms(t):
    return [letter(x) for x in flatten(t)]
def weighted(t):
    num,body=split(t,"mul")
    v=0
    while num!="zero":
        assert num[0]=="succ" and len(num)==2
        v+=1
        num=num[1]
    assert v
    return v,body
def coefficient(t,power):
    m,l=weighted(t)
    assert m==abs(power)
    return l
def read_claim(t):
    left,right=split(t,"eq")
    u,r=split(left,"add")
    v,s=split(right,"add")
    a,x=split(r,"mul")
    b,y=split(s,"mul")
    assert x==y=="width"
    return u,v,a,b
def relator(r,w):
    u,v,a,b=read_claim(r)
    j=int(a[1:])
    assert a=="s"+str(j) and b=="t"+str(j)
    assert terms(u)==w[j] and terms(v)==[l^1 for l in w[j]]
    return j
def extracts(t):
    for s in flatten(t): yield weighted(s)
def check_row(f,g,w,coef,j):
    for side,q in enumerate(split(f,"eq")):
        t,target=split(q,"add")
        assert letter(target)==2*j+1-side
        for (idx,m),(m0,v) in zip(coef,extracts(t),strict=True):
            assert m0==abs(m)
            assert terms(v)==[l^side^int(m<0) for l in w[idx]]
    p,c=split(g,"imp")
    assert [relator(r,w) for r in flatten(p,"con")]==[idx for idx,m in coef]
    u,v,a,b=read_claim(c)
    assert letter(u)==2*j and letter(v)==2*j+1
    for side,q in enumerate((a,b)):
        for t,(idx,m) in zip(flatten(q),coef,strict=True):
            assert coefficient(t,m)=="st"[side^int(m<0)]+str(idx)
def truth(t,x):
    if t=="zero": return 0
    if type(t) is str: return x[int(t[1:])]
    if t[0]=="succ": return truth(t[1],x)+1
    a,b=map(lambda u:truth(u,x),t[1:])
    if t[0]=="add": return a+b
    if t[0]=="mul": return a*b
    assert t[0]=="eq"
    return a==b
def check(text=None):
    if text is None: text=(ROOT/"word_sums.mm0").read_text(encoding="ascii")
    raw=ROOT.parent/"catalogue_data"
    words=(raw/"words.json").read_bytes()
    coeffs=(raw/"inverses.jsonl").read_bytes()
    assert sha256(words).hexdigest()=="49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198"
    assert sha256(coeffs).hexdigest()=="4248efc9742a724e579a272bbe6d3a5094c666b4199a3171e1e294290c903311"
    rows=json.loads(words)["rows"]
    cs=[json.loads(q) for q in coeffs.splitlines()]
    def formulas():
        for name,f in re.findall(r"^theorem (\w+) [^;]*?: (\$[^;]+);",text,flags=re.M):
            if name.startswith(("wordIdentity","residueRow","cyclicImages","allCyclicImages")):
                assert f[0]==f[-1]=="$" and f.count("$")==2
                p=expression(f[1:-1])
                assert p[0]=="pr" and len(p)==2
                yield name,p[1]
    found=dict(formulas())
    linked=[]
    used=hits=checks=neg=0
    assert len(rows)==len(cs)==26
    for i,(r,(name,c)) in enumerate(zip(rows,cs)):
        assert name==r["name"] and len(c)==r["generators"]
        w=r["words"]
        d=2*len(c)
        used+=len({idx for row in c for idx,m in row})
        assert all(l in range(d) for a in w for l in a)
        results=[]
        for j,coef in enumerate(c):
            suffix=str(i)+"g"+str(j)
            f=found.pop("wordIdentity"+suffix)
            g=found.pop("residueRow"+suffix)
            check_row(f,g,w,coef,j)
            # Test the integer coefficients of both sides at every basis vector.
            for v in range(d):
                assert truth(f,[int(k==v) for k in range(d)])
                checks+=1
            for corrupt in ([(i,-m) for i,m in coef],[(i,m+(1 if m>0 else -1)) for i,m in coef]):
                try: check_row(f,g,w,corrupt,j)
                except AssertionError: neg+=1
                else: raise AssertionError("corrupt coefficient accepted")
            results.append(g)
            hits+=len(coef)
        combined=found.pop("cyclicImages"+str(i))
        assert list(flatten(combined,"con"))==results
        linked+=results
    assert list(flatten(found.pop("allCyclicImages"),"con"))==linked and not found
    assert len(linked)==124 and hits==836 and neg==248
    print(len(rows),"indices,",len(linked),"signed identities and implications,",hits,"coefficients")
    print(used,"of",sum(len(r["words"]) for r in rows),"distinct relator positions have a nonzero coefficient")
    print(checks,"independent unit-vector evaluations,",neg,"coefficient changes detected")
if __name__=="__main__": check()
