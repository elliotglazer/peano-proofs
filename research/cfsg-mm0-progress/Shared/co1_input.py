"""Compare B8's exact input, matrix convention and the omission in its order check."""
import json,subprocess,sys
from pathlib import Path
from functools import reduce
from presented import catalogue

if not __debug__: raise RuntimeError("enable assertions")
ROOT=Path(__file__).resolve().parent.parent/"B8"
unit=tuple(1<<i for i in range(24))
def vec(a,x):
    y=0
    while x:
        k=x.bit_length()-1
        x^=1<<k
        y^=a[k]
    return y
def mul(a,b): return tuple(vec(a,c) for c in b)
def inv(a):
    basis={}
    for x,y in zip(a,unit,strict=True):
        while x:
            i=x.bit_length()-1
            if i not in basis:
                basis[i]=(x,y)
                break
            z,w=basis[i]
            x^=z
            y^=w
        assert x
    def preimage(x):
        y=0
        while x:
            z,w=basis[x.bit_length()-1]
            x^=z
            y^=w
        return y
    b=tuple(map(preimage,unit))
    assert mul(a,b)==mul(b,a)==unit
    return b
def prod(v): return reduce(mul,v,unit)
def matrices():
    data=json.loads((ROOT/"co1.json").read_bytes())
    seeds=tuple(map(tuple,data["mat"]))
    def signed(k):
        assert k
        return seeds[k-1] if k>0 else inv(seeds[-1-k])
    slots={i:prod(map(signed,data["w"+str(i)])) for i in range(2)}
    for entry in data["ops"]:
        if len(entry)==2: slots[entry[1]]=inv(slots[entry[0]])
        else:
            k,j,t=entry
            slots[t]=mul(slots[k],slots[j])
    mapped=tuple(v for j in [0,1,*range(5,20,2)] for v in (slots[j],inv(slots[j])))
    gs=tuple(prod(mapped[i] for i in w) for w in data["images"])
    assert tuple(prod(gs[i-1] for i in w) for w in data["surj"])==seeds
    return gs
def unsigned_path(P,w):
    path=[w]
    for i,x in enumerate(w):
        if x%2==0: continue
        p=path[-1]
        g=x-1
        assert (g,g) in P.relators
        path+=[p[:i+1]+(g,g)+p[i+1:],p[:i]+(g,)+p[i+1:]]
    assert P.derives(tuple(path),w,tuple(x&~1 for x in w))
    return path
def check():
    P=catalogue()[15]
    assert P.generators==8
    gs=matrices()
    assert len(gs)==8 and all(g!=unit and g==inv(g) for g in gs)
    symbols=tuple(x for g in gs for x in (g,inv(g)))
    paths=[unsigned_path(P,w) for w in P.relators]
    for p in paths:
        assert all(prod(symbols[j] for j in w)==unit for w in p)
    derived=["".join(chr(97+x//2) for x in p[-1]) for p in paths]
    assert len(derived)==45 and sum(map(len,derived))==611
    assert sum(len(p)-1 for p in paths)==10
    # Load exactly the list on which both published B8 programs operate.
    run="import {allWords,G} from './co1_checks.mjs';"
    if "--frames" in sys.argv: run+="import './frame_checks.mjs';"
    run+="console.log(JSON.stringify([allWords,G]));"
    lines=subprocess.check_output(["node","--input-type=module","-e",run],cwd=ROOT).splitlines()
    words,computed=json.loads(lines[-1])
    for line in lines[:-1]: print(line.decode("utf8"))
    assert list(map(list,gs))==computed
    assert sorted(derived)==sorted(words)
    assert words[-1]=="adefcefgh"*39 and words[-1] not in words[:-1]
    assert prod(gs[ord(i)-97] for i in "adefcefgh"*38)!=unit
    print("Co1 index 15, 8 matrices, 45 signed relators, 611 letters and 10 elementary moves agree.")
    print("All 44 shorter identities and the omitted power match the B8 list.")
if __name__=="__main__": check()
