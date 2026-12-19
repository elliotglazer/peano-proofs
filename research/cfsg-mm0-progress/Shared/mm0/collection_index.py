"""Audit conditional and internalized collection against their own foundations."""
from inventory import ROOT, generate, digest, b
from finite_answers import package
from induction_test import permitted, approved, compare
import json,sys

def stem(full): return "collection" if full else "conditional"

def audit(full):
    compare()
    spec,proof,index=generate(lambda:package(full),stem(full),"finiteWitnesses",context=full)
    assert permitted(spec)==full and approved(spec)!=full
    info=json.loads(index)
    rows=info["rules"]
    ancestors={}
    for row in rows:
        k=row["name"]
        ancestors[k]=set(row["immediate"])
        for p in row["immediate"]: ancestors[k].update(ancestors[p])
    for key in ("finiteCollection","finiteAnswers","finiteWitnesses"):
        hyps=b.rules[key][1]
        assert [item[0] for item in hyps]==["bd"]+["sf"]*4+([] if full else ["pr"])
        assert {"maximumUsingInstance","maximumFreezesAnswers","countComparison","boundedCount",
                "boundedMask","induct","appendAny","attainableAtZero"}<=ancestors[key]
    assert "boundedSelection" in ancestors["finiteWitnesses"]
    if full:
        assert {"inductionFormula","maximumAttained"}<=ancestors["finiteWitnesses"]
        assert b.rules["inductionFormula"][1]==(("sg","p"),)
        assert "induct" in b.proofs
    else:
        assert "induct" not in b.proofs and "inductionFormula" not in b.rules
    assert len(b.proofs)==(132 if full else 130)
    for blob in (spec,proof,index): print(len(blob),digest(blob))
    return spec,proof,index

if __name__=="__main__":
    full="--legacy" not in sys.argv
    out=ROOT/(stem(full)+"_inventory.json")
    spec,proof,index=audit(full)
    if "--write" in sys.argv: out.write_bytes(index)
    else: assert out.read_bytes()==index
