"""Dependencies of the eight-branch arithmetic implication."""
from inventory import ROOT,b,generate,digest
from root_eight import construct,obligations
import json,sys

def audit():
    spec,proof,index=generate(construct,"eight","eightInputs")
    assert spec.startswith((ROOT/"abelian.mm0").read_bytes())
    assert b.rules["eightInputs"][1]==tuple(obligations)
    assert len(b.proofs)==138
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
              "classifiedRectangle","completeRectangle","copiedInput","reduceCode",
              "appendResidue","cellUnique","induct"}
    assert critical<=prior("eightInputs")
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
    path=ROOT/"eight_inventory.json"
    if "--write" in sys.argv: path.write_bytes(index)
    else: assert path.read_bytes()==index
