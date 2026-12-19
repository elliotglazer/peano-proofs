"""Rebuild the eight-input theorem and audit every dependency."""
from hashlib import sha256
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
from inventory import ROOT, b, statements
from eight_boundary import parse, logic
from eight_index import audit
from eight_samples import verify

if not __debug__: raise RuntimeError("enable assertions")
parser=ArgumentParser()
parser.add_argument("--ccheck",type=Path)
parser.add_argument("--js",type=Path)
parser.add_argument("--mutations",action="store_true")
args=parser.parse_args()
if args.mutations and not args.ccheck:
    parser.error("the negative tests require the C verifier")
spec,proof,index=audit()
assert (ROOT/"eight_inventory.json").read_bytes()==index
assert spec.startswith((ROOT/"abelian.mm0").read_bytes())
assert len(b.proofs)==138
assert len(b.rules["eightInputs"][1])==13
for data,expected in [(spec,"02ccb786f072f7899356794787990178f6cc60e5650ec94608d8666fa4a10043"),
                      (proof,"6cb762e274b4228d8b45c56e1ec4bdca4dc55446141f5bdf5cb45bc2e54bc166"),
                      (index,"98cad49b6bdcbf0d21748d378f1c23b034ff5b991a4e6afce7453b1a47f31d5b")]:
    assert sha256(data).hexdigest()==expected
    print(len(data),expected)
parse(spec.decode("ascii"))
logic()
verify()
if args.js:
    subprocess.run(["node","--experimental-transform-types",str(ROOT/"verify.mjs"),
                    str(args.js.resolve()),"eight.mmb"],cwd=ROOT,check=True,timeout=180)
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
    run("eight",spec,proof,True)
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
        alterations=[
            ("properHalf",b"(add imageN imageN)",b"(mul imageN imageN)"),
            ("properHalf",b"(lt d n)",b"(lt n d)"),
            ("uniformInput",b"(bex (succ maxDividend) shortB",b"(ball (succ maxDividend) shortB"),
            ("rangeForRoot",b"(ex largeC",b"(al largeC"),
            ("earlierOrder",b"(lt smallN bigN)",b"(lt bigN smallN)"),
            ("tableAtIndex",b"(eq leftB rightB)",b"(eq leftB rightC)"),
            ("earlierHit",b"(eq orderSlot imageN)",b"(lt orderSlot imageN)"),
            ("properSectionsFromPrefix",b"(al imageN",b"(ex imageN"),
            ("eightInputs",b"(sf orderSlot n restStored restN)",b"(sf orderSlot n restStored restStored)"),
            ("eightInputs",b"(lt zero h)",b"(lt h zero)"),
            ("eightInputs",b"(al imageB",b"(ex imageB"),
            ("eightInputs",b"(ball imageN u",b"(bex imageN u"),
            ("eightInputs",b"(mul factor (succ (succ zero)))",b"(mul factor (succ zero))"),
            ("eightInputs",b"(neg component)",b"component"),
            ("eightInputs",b"(neg exactlyThree)",b"exactlyThree"),
            ("eightInputs",b"(lt (succ zero) n)",b"(lt zero n)"),
            ("eightInputs",b"(al c",b"(ex c"),
            ("eightInputs",b"(ex answer",b"(al answer"),
            ("eightInputs",b"(lt s r)",b"(lt r s)"),
            ("eightInputs",b"(add (mul n x) y)",b"(add (mul n y) x)"),
            ("eightInputs",b"restInput))",b"(neg restInput)))")]
        for key,src,dst in alterations:
            pos=spec.index(("theorem "+key+" ").encode("ascii"))
            start=spec.rindex(src,pos,spec.index(b";",pos))
            edited=spec[:start]+dst+spec[start+len(src):]
            assert edited!=spec
            run("target-edit "+key,edited,proof)
        print(len(b.proofs)+len(alterations),"negative checks passed.")
