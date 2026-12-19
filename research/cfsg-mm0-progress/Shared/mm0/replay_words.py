"""Rebuild the signed word identities and audit every dependency."""
from hashlib import sha256
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
from inventory import ROOT, b, statements
from word_boundary import check
from word_index import audit

if not __debug__: raise RuntimeError("enable assertions")
parser=ArgumentParser()
parser.add_argument("--ccheck",type=Path)
parser.add_argument("--js",type=Path)
parser.add_argument("--mutations",action="store_true")
args=parser.parse_args()
if args.mutations and not args.ccheck:
    parser.error("the negative tests require the C verifier")
spec,proof,index=audit()
assert (ROOT/"word_inventory.json").read_bytes()==index
assert len(b.proofs)==326
assert not b.rules["allCyclicImages"][1]
for data,expected in [(spec,"bc9631d3cdf6808d381a98d6004e1639556cb0f71fdfa9f5e474f4d4fd89711a"),
                      (proof,"75e8840751202c9b2ef740a0533505a5a13d81c9101e3856ffb0fc115bde8ee2"),
                      (index,"28c2e1a5732dd099233d47b0add6790b30e9d058ab70d51877a53108f05fba33")]:
    assert sha256(data).hexdigest()==expected
    print(len(data),expected)
check(spec.decode("ascii"))
if args.js:
    subprocess.run(["node","--experimental-transform-types",str(ROOT/"verify.mjs"),
                    str(args.js.resolve()),"word_sums.mmb"],cwd=ROOT,check=True,timeout=180)
if not args.ccheck:
    print("Reference C verification skipped.")
    sys.exit(0)
with TemporaryDirectory() as directory:
    target=Path(directory)/"test.mmb"
    def run(name,header,binary,good=False):
        target.write_bytes(binary)
        proc=subprocess.run([str(args.ccheck.resolve()),str(target)],input=header,
                            stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=180)
        assert proc.returncode in ((0,) if good else (255,4294967295)),(name,proc.returncode)
        print("C accepted" if good else "C rejected",name)
    run("word_sums",spec,proof,True)
    if args.mutations:
        class All:
            def __eq__(self,name): return True
        damaged=b.binary(damage=All())
        original=list(statements(proof))
        bare=list(statements(damaged))
        offset=len(b.sorts)+len(b.terms)
        assert offset+len(b.rules)==len(original)==len(bare)
        for i,name in enumerate(b.rules,offset):
            if name not in b.proofs: continue
            kind,start,old=original[i]
            k,pos,new=bare[i]
            assert kind==k==6 and old!=new
            run("missing-"+name,spec,proof[:start]+new+proof[start+len(old):])
        import re
        alterations=0
        for name in b.rules:
            if name.startswith("wordIdentity"):
                start=spec.index(("theorem "+name+" ").encode("ascii"))
                at=spec.index(b"$",start)
                end=spec.index(b";",at)
                pos=list(re.finditer(rb"\bv(\d+)\b",spec[at:end]))[-1]
                var=int(pos[1])
                assert var%2==0
                edited=spec[:at+pos.start()]+("v"+str(var+1)).encode()+spec[at+pos.end():]
            elif name=="allCyclicImages" or name.startswith("cyclicImages"):
                start=spec.index(("theorem "+name+" ").encode())
                at=spec.index(b"$",start)
                pos=spec.index(b"width",at,spec.index(b";",at))
                edited=spec[:pos]+b"zero"+spec[pos+5:]
            else: continue
            alterations+=1
            run("changed-"+name,edited,proof)
        assert alterations==151
        print(len(b.proofs)+alterations,"negative checks passed.")
