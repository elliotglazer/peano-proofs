"""Audit every program block and trace dependency of the numerical package."""
from inventory import ROOT, generate, b, sha256
from data import construct, library, read_programs
import json,sys

def generate_index():
    spec,proof,raw=generate(construct,"data","countStrict")
    root=json.loads(raw)
    assert spec.startswith((ROOT/"abelian.mm0").read_bytes())
    deps={}
    expected={"selectAtStride":5,"boundedSelection":5,"boundedMask":3,
              "boundedCount":3,"boundedCountUnique":1}
    names=set()
    for rule in root["rules"]:
        name=rule["name"]
        assert name not in names
        names.add(name)
        deps[name]=set(rule["immediate"])
        for parent in rule["immediate"]: deps[name].update(deps[parent])
        if name in b.proofs:
            assert rule["premises"]==expected.get(name,0)
            assert all(p[0] in ("bd","sf") for p in b.rules[name][1])
    assert set(expected)<=names
    assert {"appendAny","induct","residueTotal","cellUnique"}<=deps["maskCountTotal"]
    assert {"boundedSelection","maskCountTotal","countBound"}<=deps["boundedCount"]
    assert {"countPrefixes","leCases"}<=deps["boundedCountUnique"]
    assert {"countOneMore","countComparison","induct"}<=deps["countStrict"]
    root["programsDigest"]=sha256(library.read_bytes()).hexdigest()
    for p in read_programs(library):
        assert p.name+"Total" in names and p.name+"Unique" in names
        if p.op=="rec":
            assert {"induct","appendAny"}<=deps[p.name+"Total"]
            assert {"induct","cellUnique"}<=deps[p.name+"Unique"]
        if p.op=="comp":
            for q in p.parts:
                assert q.name+"Total" in deps[p.name+"Total"]
                assert q.name+"Unique" in deps[p.name+"Unique"]
    index=(json.dumps(root,indent=2)+"\n").encode("ascii")
    return spec,proof,index

if __name__=="__main__":
    spec,proof,index=generate_index()
    path=ROOT/"data_inventory.json"
    if "--write" in sys.argv: path.write_bytes(index)
    else: assert path.read_bytes()==index
    for obj in (spec,proof,index): print(len(obj),sha256(obj).hexdigest())
