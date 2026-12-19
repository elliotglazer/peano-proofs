"""Check the signed rows, their modular consequences and the linked root."""
from inventory import ROOT,b,generate,digest
from word_sums import build_catalogue
import json,sys
def audit():
    spec,proof,index=generate(build_catalogue,"word_sums","allCyclicImages")
    graph=json.loads(index)
    assert len(b.proofs)==326 and not any(b.rules[name][1] for name in b.proofs)
    rules={q["name"]:q for q in graph["rules"]}
    assert graph["summary"]["rootPremises"]==0
    prior=set()
    todo=["allCyclicImages"]
    while todo:
        name=todo.pop()
        if name in prior: continue
        prior.add(name)
        todo.extend(rules[name]["immediate"])
    assert {"residueSum","residueScale","residueExtract","cancelRight","crossPairs","induct"}<=prior
    for prefix,count in (("wordIdentity",124),("residueRow",124),("cyclicImages",26)):
        assert len([n for n in prior if n.startswith(prefix)])==count
    for k in prior:
        if k.startswith("residueRow"):
            assert k.replace("residueRow","wordIdentity") in rules[k]["immediate"]
    for blob in (spec,proof,index): print(len(blob),digest(blob))
    return spec,proof,index
if __name__=="__main__":
    _,_,index=audit()
    path=ROOT/"word_inventory.json"
    if "--write" in sys.argv: path.write_bytes(index)
    else: assert path.read_bytes()==index
