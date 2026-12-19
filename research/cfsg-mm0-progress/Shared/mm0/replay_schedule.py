"""Rebuild the extended conditional theorem and audit every dependency."""
from hashlib import sha256
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
from inventory import ROOT, b, generate, statements
from schedule_boundary import verify

if not __debug__: raise RuntimeError("enable assertions")
parser=ArgumentParser()
parser.add_argument("--ccheck",type=Path)
parser.add_argument("--js",type=Path)
parser.add_argument("--mutations",action="store_true")
args=parser.parse_args()
if args.mutations and not args.ccheck:
    parser.error("the negative tests require the C verifier")
spec,proof,index=generate()
assert (ROOT/"inventory.json").read_bytes()==index
assert spec.startswith((ROOT/"assembly.mm0").read_bytes())
assert len(b.proofs)==97
for data,expected in [(spec,"9ef6064627244616e90839103058f9deb5658298cef3b3dfbca9b6d38deb7b33"),
                      (proof,"88b1c566b15dce1d53c6499bbfe539fd48c303693d10be810bd0dfb6949a213a"),
                      (index,"ad8dfa078ace6b463da42358f432788f98f9e7ca19a439c2c5bfdd5481081daf")]:
    assert sha256(data).hexdigest()==expected
    print(len(data),expected)
verify(spec.decode("ascii"))
if args.js:
    subprocess.run(["node","--experimental-transform-types",str(ROOT/"verify.mjs"),
                    str(args.js.resolve()),"schedule.mmb"],cwd=ROOT,check=True,timeout=180)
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
    run("schedule",spec,proof,True)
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
        final=spec.index(b"theorem conditionalRoot ")
        alterations=[
            (b"(bd valid)",b"(sg valid)"),
            (b"(bd restStored)",b"(sg restStored)"),
            (b"(sf strideSlot c restNB restInput)",b"(sf strideSlot b restNB restInput)"),
            (b"(lt position length)",b"(lt length position)"),
            (b"(lt zero increment)",b"(lt increment zero)"),
            (b"(ex slotNumber",b"(al slotNumber"),
            (b"(neg lowRank)",b"lowRank"),
            (b"(neg component)",b"component"),
            (b"(neg atMostTwo)",b"atMostTwo"),
            (b"(lt s r)",b"(lt r s)"),
            (b"(ex answer",b"(al answer"),
            (b" restInput))))",b" even))))")]
        for src,dst in alterations:
            pos=spec.rindex(src,final)
            altered=spec[:pos]+dst+spec[pos+len(src):]
            assert altered!=spec
            run("target-edit "+src.decode(),altered,proof)
        print(len(b.proofs)+len(alterations),"negative checks passed.")
