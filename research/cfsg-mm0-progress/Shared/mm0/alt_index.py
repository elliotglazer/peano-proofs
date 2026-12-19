"""Audit the proof produced after including the alternating trace."""
from inventory import ROOT,b,generate,digest
from specialize import construct_alternate
import json,sys

def audit():
    spec,proof,index=generate(construct_alternate,"alternate","altLocalInputs")
    graph=json.loads(index)
    assert spec.startswith((ROOT/"local.mm0").read_bytes())
    assert len(b.proofs)==149
    rules={q["name"]:q for q in graph["rules"]}
    prior=set()
    todo=["altLocalInputs"]
    while todo:
        name=todo.pop()
        if name in prior: continue
        prior.add(name)
        todo.extend(rules[name]["immediate"])
    assert {"altSyntax"+str(j) for j in range(5)}<=prior
    assert {"altCompleteRectangle","altAbelianAccepts","altEarlierHit","altProperSectionsFromPrefix",
            "altLocalRectangle","abelianTagZero","properSmaller","rangeForRoot","boundedPrefixes"}<=prior
    assert not ({"localInputs","localRectangle","properSectionsFromPrefix"}&prior)
    assert [x[0] for x in b.rules["altLocalInputs"][1]]==["bd"]+["sf"]*4+["pr"]*8
    for blob in (spec,proof,index): print(len(blob),digest(blob))
    return spec,proof,index
if __name__=="__main__":
    _,_,index=audit()
    path=ROOT/"alternate_inventory.json"
    if "--write" in sys.argv: path.write_bytes(index)
    else: assert path.read_bytes()==index
