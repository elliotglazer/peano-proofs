"""Proof dependencies after expanding all local predicates."""
from inventory import ROOT,b,generate,digest
from local_group import construct_local as construct, assumptions as obligations
import json,sys

def audit():
    spec,proof,index=generate(construct,"local","localInputs")
    assert spec.startswith((ROOT/"abelian.mm0").read_bytes())
    assert b.rules["localInputs"][1]==tuple(obligations)
    assert len(b.proofs)==138
    decl=b.rules["localInputs"][0]
    assert {v.split(":")[0] for v in decl.split() if ":form" in v}=={
        "restStored","restN","restNB","restInput","restAt"}
    entries=json.loads(index)
    by_name={r["name"]:r for r in entries["rules"]}
    def prior(key):
        result=set(by_name[key]["immediate"])
        todo=list(result)
        while todo:
            u=todo.pop()
            for dep in by_name[u]["immediate"]:
                if dep not in result: todo.append(dep)
                result.add(dep)
        return result
    critical={"rangeForRoot","tableAtIndex","uniformInput","earlierOrder","properSmaller",
              "properHalf","twoImageCopies","injectionSize","groupCancel","noCounterexample",
              "boundedPrefixes","properSectionsFromPrefix","earlierHit","abelianTagZero",
              "localRectangle","completeRectangle","copiedInput","reduceCode",
              "appendResidue","cellUnique","induct"}
    assert critical<=prior("localInputs")
    for claim in ("rangeForRoot","uniformInput","properHalf","tableAtIndex","earlierOrder"):
        assert not by_name[claim]["premises"]
        assert not any(by_name[d]["premises"] for d in prior(claim) if d in b.proofs)
    for claim in ("properSectionsFromPrefix","earlierHit"):
        assert [f[0] for f in b.rules[claim][1]]==["sf"]*4
    assert [f[0] for f in obligations]==["bd"]+["sf"]*4+["pr"]*8
    for blob in (spec,proof,index): print(len(blob),digest(blob))
    return spec,proof,index
if __name__=="__main__":
    _,_,index=audit()
    path=ROOT/"local_inventory.json"
    if "--write" in sys.argv: path.write_bytes(index)
    else: assert path.read_bytes()==index
