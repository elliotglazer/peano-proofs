"""Audit the declaration graph in the linked MM0 specification and proof.

This is a format-specific dependency and provenance check. MM0 verifiers still
check validity. Each statement slice and typed dependency refers to the named package.
"""
from pathlib import Path
from hashlib import sha256
from struct import unpack_from
from collections import Counter
import json, re, sys
from kernel_test import approved, ALLOWED, CORE
from bridges import b, construct, end_hyps
from base_arithmetic import replacements
from emit import varlist

ROOT=Path(__file__).resolve().parent
def digest(data):
    return sha256(data).hexdigest()

def trace_build(builder=construct):
    origins={}
    old=b.rule
    ignored={"rule","ax","record","declare","prove_as","schema","prove_eq"}
    def log(name,decl,hyps,concl,proof=None,comment=""):
        old(name,decl,hyps,concl,proof,comment)
        if proof is None: return
        f=sys._getframe(1)
        while f and f.f_code.co_name in ignored:
            f=f.f_back
        source=Path(f.f_code.co_filename)
        if source.name=="link.py": return
        assert source.resolve().parent==ROOT
        origins[name]=(source.name,f.f_code.co_name,f.f_lineno)
    b.rule=log
    try: builder()
    finally: b.rule=old
    for name,key in replacements.items():
        origins[name]=origins.pop(key)
    assert set(origins)==set(b.proofs),set(origins)^set(b.proofs)
    return origins

def statements(data):
    assert data[:4]==b"MM0B"
    i=unpack_from("<I",data,24)[0]
    while i<len(data)-5:
        length=unpack_from("<I",data,i+1)[0]
        assert length>=5 and i+length<=len(data)-5 and data[i]>>6==3
        yield data[i]&63,i,data[i:i+length]
        i+=length
    assert data[i:]==bytes(5)

def actions(stmt):
    cursor=5
    while cursor<len(stmt)-1:
        byte=stmt[cursor]
        count=(0,1,2,4)[byte>>6]
        cursor+=1
        op=byte&63
        assert op in (0x11,0x12,0x14,0x15,0x16)
        n=int.from_bytes(stmt[cursor:cursor+count],"little")
        cursor+=count
        yield op,n
    assert cursor==len(stmt)-1 and stmt[-1]==0

def proof_refs(proof):
    seen=set()
    def visit(p):
        if p in seen: return
        seen.add(p)
        for q in p.proofs: visit(q)
    visit(proof)
    return {p.name for p in seen}

def inspect(spec,proof,origins,focus="conditionalRoot",*,context=False):
    if context:
        from induction_test import permitted, NAMES_I, CORE_I, compare
        compare()
        assert permitted(spec)
        names0,core,source_name=NAMES_I,CORE_I,"foundation_i.mm0"
    else:
        assert approved(spec)
        names0,core,source_name=ALLOWED,CORE,"foundation.mm0"
    names=list(b.rules)
    assert names[:len(names0)]==names0
    raw=list(statements(proof))
    header=len(b.sorts)+len(b.terms)
    assert [k for k,_,_ in raw[:header]]==[4]*len(b.sorts)+[5]*len(b.terms)
    assert len(raw)==header+len(names)
    pattern=rb"^(axiom|theorem) (\w+) [^;]*;"
    statements_text=list(re.finditer(pattern,spec,flags=re.M))
    # Some nullary axioms have the colon immediately following the name.
    if len(statements_text)!=len(names):
        pattern=rb"^(axiom|theorem) (\w+)(?=[ :])[^;]*;"
        statements_text=list(re.finditer(pattern,spec,flags=re.M))
    assert [m[2].decode("ascii") for m in statements_text]==names
    index=[]
    keys={}
    depth={}
    under={}
    for pos,(name,source) in enumerate(zip(names,statements_text)):
        decl,hyps,concl=b.rules[name]
        is_th=name in b.proofs
        kind,offset,blob=raw[header+pos]
        assert kind==(6 if is_th else 2)
        assert is_th==(source[1]==b"theorem")
        uses=Counter()
        declared=0
        for op,i in actions(blob):
            if op in (0x14,0x15):
                assert i<pos,("forward dependency",name,i)
                uses[names[i]]+=1
            elif op==0x16:
                declared+=1
        assert declared==len(hyps),(name,declared,len(hyps))
        prerequisites=sorted(uses,key=names.index)
        if is_th:
            expected=proof_refs(b.proofs[name])
            assert expected==set(uses)|{"#"+str(k) for k in range(len(hyps))},(name,expected)
            file,fn,line=origins[name]
            src={"file":file,"function":fn,"line":line}
        else:
            assert not uses and name in names0
            src={"file":source_name,"line":spec[:source.start()].count(b"\n")+1}
        depth[name]=max([depth[k]+1 for k in prerequisites] or [0])
        under[name]=set(prerequisites).union(*(under[x] for x in prerequisites))
        key_data=[core,name,digest(source[0]),digest(blob),[[k,keys[k]] for k in prerequisites]]
        key=digest(json.dumps(key_data,ensure_ascii=True,separators=(",",":")).encode())
        keys[name]=key
        index.append(dict(name=name,number=pos,kind=source[1].decode(),origin=src,
                          declaration=decl,premises=len(hyps),judgement=concl[0],
                          specLine=spec[:source.start()].count(b"\n")+1,
                          specBytes=[source.start(),source.end()],binaryBytes=[offset,offset+len(blob)],
                          statementHash=key_data[2],blockHash=key_data[3],key=key,
                          depth=depth[name],immediate=prerequisites))
    if focus=="conditionalRoot":
        assert set(under[focus])>={"abelianTagZero","abelianAccepts","boundedPrefixes",
                                   "codedEntries","classifiedArchive","induct"}
        assert b.rules[focus][1]==tuple(end_hyps)
    if focus=="maskRankEquivalence":
        assert under[focus]>={"simpleMask","betaPigeonhole","combinedTable","fullSearch",
                              "stalledSearch","searchUntil","rankOrNormalMask","noBadCopy","induct"}
        assert not b.rules[focus][1]
    summary=dict(theorems=len(b.proofs),primitives=len(names0),name=focus,
                 rootDepth=depth[focus],rootPremises=len(b.rules[focus][1]),
                 priorTheorems=len(under[focus]&set(b.proofs)),
                 priorPrimitives=len(under[focus]&set(names0)),
                 outside=sorted(set(names)-under[focus]-{focus}))
    return dict(schema=1,foundation=core,specification=digest(spec),proof=digest(proof),
                summary=summary,rules=index)

def generate(builder=construct,stem="schedule",focus="conditionalRoot",*,context=False):
    origins=trace_build(builder)
    spec=b.header()
    proof=b.binary()
    assert (ROOT/(stem+".mm0")).read_bytes()==spec
    assert (ROOT/(stem+".mmb")).read_bytes()==proof
    index=inspect(spec,proof,origins,focus,context=context)
    content=(json.dumps(index,indent=2)+"\n").encode("ascii")
    print("Dependency graph",index["summary"])
    print("Inventory SHA-256",digest(content))
    return spec,proof,content

if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    path=ROOT/"inventory.json"
    if "--reverse" in sys.argv:
        from adequacy import construct as reverse
        _,_,data=generate(reverse,"reverse","maskRankEquivalence")
        path=ROOT/"reverse_inventory.json"
    else:
        _,_,data=generate()
    if "--write" in sys.argv:
        path.write_bytes(data)
    else:
        assert path.read_bytes()==data
