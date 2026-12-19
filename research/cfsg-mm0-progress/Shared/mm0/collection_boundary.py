"""Independent shapes of both collection interfaces and the single open instance."""
from data_boundary import (theorem, join, boxed, renamed, read, both, zero, one, eq, s, lt,
                           le, arrow, exists, bind, root, validate, product, encode, eval_at, json)
n,i,w="listSize","row","cert"
query=exists(w,"slot")
requirements=[("bd","slot"),("sf",i,"position","slot","current"),
              ("sf",i,"freshRow","slot","another"),("sf",w,"freshCert","current","obtained"),
              ("sf",w,"oldCert","another","earlier")]
def all_rows(f): return "ball",n,i,f
def short(t): return "bex",t,w,"slot"
def collected(t): return all_rows(arrow(query,short(t)))
def member(): return read("marksM",i,"marksD",one)
def signs(): return all_rows(both(query,member()))
def data():
    cell=renamed(read("valuesB",i,"valuesC",w),{"qrem":"witnessQuot"})
    supplied=all_rows(("bex","width0",w,join(arrow(member(),"slot"),cell)))
    return join(lt(zero,"marksD"),lt(zero,"valuesC"),signs(),supplied)

def literal_induction(matrix):
    t,B,C,p="trialLimit","firstMask","firstStep","proofLimit"
    a,h="score","traceA"
    exact=all_rows(both(short(t),read(B,i,C,one)))
    calc=matrix("maskCount",(B,C,n),a,p)
    available=bind(h,(t,B,C,p),join(lt(zero,C),exact,calc))
    v,j="floorIndex","floorStep"
    P=boxed("ex","score traceA",join(available,le(a,n),le(v,a)))
    def at(x): return "al",v,arrow(eq(v,x),P)
    return "pr",arrow(join(at(zero),("al",j,arrow(at(j),at(s(j))))),("al",v,P))

def validate_collection(spec,full):
    registry=json.loads((root/"programs.json").read_text(encoding="ascii"))[-3:]
    _,matrix,_,_=validate(spec,registry)
    prefix=requirements+([] if full else [literal_induction(matrix)])
    claims={
       "finiteCollection":exists("enoughTime",collected("enoughTime")),
       "finiteAnswers":boxed("ex","ceiling0 marksM marksD",
                       join(lt(zero,"marksD"),collected("ceiling0"),signs())),
       "finiteWitnesses":boxed("ex","width0 marksM marksD valuesB valuesC",data())}
    for name,q in claims.items():
        assert theorem(spec,name)==prefix+[("pr",q)],name
    return claims

def numeral(k):
    t=zero
    for _ in range(k): t=s(t)
    return t

def example(raw,points):
    # A concrete bounded formula with at most one witness for each question.
    def truth(with_cert):
        g=lt(zero,zero)
        for j,t in enumerate(points):
            if t is None: continue
            e=eq(i,numeral(j))
            if with_cert: e=join(e,eq(w,numeral(t)))
            g=("dis",g,e)
        return g
    def specialize(f):
        if f==query: return truth(False)
        if f=="slot": return truth(True)
        if isinstance(f,str): return "qrem" if f=="witnessQuot" else f
        return f[0],*(specialize(y) for y in f[1:])
    test=specialize(raw)
    bits=tuple(int(v is not None) for v in points)
    values=tuple(v or 0 for v in points)
    def ok(m,y,limit):
        b,c=encode(m)
        B,C=encode(y)
        return eval_at(test,dict(listSize=len(m),marksM=b,marksD=c,
                              valuesB=B,valuesC=C,width0=limit))
    limit=1+max(values,default=0)
    assert ok(bits,values,limit)
    if points:
        assert not ok((1-bits[0],*bits[1:]),values,limit)
        assert not ok(bits,values,0)
    if any(bits):
        j=bits.index(1)
        wrong=(*values[:j],values[j]+1,*values[j+1:])
        assert not ok(bits,wrong,max(limit,wrong[j]+1))
    return int(bool(points))*2+int(any(bits))

def validate_both():
    claims=[validate_collection((root/(stem+".mm0")).read_text(encoding="ascii"),full)
            for stem,full in (("collection",True),("conditional",False))]
    assert claims[0]==claims[1]
    expr=claims[0]["finiteWitnesses"]
    for j in range(5):
        assert expr[0]=="ex"
        expr=expr[-1]
    total=bad=0
    for width in range(5):
        for tests in product((None,0,1,3,7),repeat=width):
            bad+=example(expr,tests)
            total+=1
    print("Three identical conclusions with separately checked premises.")
    print("Families",total,"rejected alterations",bad)
if __name__=="__main__": validate_both()
