"""Rebuild the program and counting library and audit every dependency."""
from hashlib import sha256
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
from inventory import ROOT, b, statements
from data_boundary import verify
from data_index import generate_index

if not __debug__: raise RuntimeError("enable assertions")
parser=ArgumentParser()
parser.add_argument("--ccheck",type=Path)
parser.add_argument("--js",type=Path)
parser.add_argument("--mutations",action="store_true")
args=parser.parse_args()
if args.mutations and not args.ccheck:
    parser.error("the negative tests require the C verifier")
spec,proof,index=generate_index()
assert (ROOT/"data_inventory.json").read_bytes()==index
assert spec.startswith((ROOT/"abelian.mm0").read_bytes())
assert len(b.proofs)==243
assert sum(not b.rules[key][1] for key in b.proofs)==238
for data,expected in [(spec,"bf5c21ff02219930274fa12ef484a502791aac506e115eef5915d29b9b3c09c8"),
                      (proof,"7c9d9cf4ef397bcf6bad70f67a3cc2a464140e72143e0d57cbb8c527964b86b5"),
                      (index,"6db3d98a389203d82082f6743a993848fa745c9570c5e590e770a54eddd6d9b8")]:
    assert sha256(data).hexdigest()==expected
    print(len(data),expected)
verify(spec.decode("ascii"))
if args.js:
    subprocess.run(["node","--experimental-transform-types",str(ROOT/"verify.mjs"),
                    str(args.js.resolve()),"data.mmb"],cwd=ROOT,check=True,timeout=180)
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
    run("data",spec,proof,True)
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
            ("pairUnique",b"(eq inY inV)",b"(eq inY inU)"),
            ("residueTotal",b"(succ dividend)",b"dividend"),
            ("appendAny",b"(lt zero resultC)",b"(lt resultC zero)"),
            ("numPairTotal",b"(add argIn0 argIn1)",b"(mul argIn0 argIn1)"),
            ("numFirstField",b"(eq valueX givenX)",b"(eq valueX givenY)"),
            ("numSecondTotal",b"(eq computed fieldY)",b"(eq computed fieldX)"),
            ("predInitialSound",b"(eq valueX zero)",b"(eq valueX (succ zero))"),
            ("addRecTotal",b"(ball argIn1 rowI2",b"(bex argIn1 rowI2"),
            ("mulRecTotal",b"(succ certified)",b"certified"),
            ("powerRecUnique",b"(eq valueX valueY)",b"(lt valueX valueY)"),
            ("factorialStepComplete",b"(ex previous",b"(al previous"),
            ("maskCountTotal",b"(eq rowY1 (succ rowX1))",b"(eq rowY1 rowX1)"),
            ("countStrict",b"(lt valueX valueY)",b"(lt valueY valueX)"),
            ("boundedSelection",b"(ex choiceC",b"(al choiceC"),
            ("boundedMask",b"(lt zero maskStride)",b"(lt maskStride zero)"),
            ("boundedCount",b"(lt cardinality (succ listSize))",b"(lt cardinality listSize)"),
            ("boundedCountUnique",b"(eq countX countY)",b"(lt countX countY)")]
        for key,src,dst in alterations:
            pos=spec.index(("theorem "+key+" ").encode("ascii"))
            start=spec.index(src,pos,spec.index(b";",pos))
            edited=spec[:start]+dst+spec[start+len(src):]
            assert edited!=spec
            run("target-edit "+key,edited,proof)
        print(len(b.proofs)+len(alterations),"negative checks passed.")
