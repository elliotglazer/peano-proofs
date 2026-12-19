"""Rebuild the local arithmetic theorem and audit every dependency."""
from hashlib import sha256
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
from inventory import ROOT, b, statements
from local_boundary import extract
from local_index import audit
from local_samples import check

if not __debug__: raise RuntimeError("enable assertions")
parser=ArgumentParser()
parser.add_argument("--ccheck",type=Path)
parser.add_argument("--js",type=Path)
parser.add_argument("--mutations",action="store_true")
args=parser.parse_args()
if args.mutations and not args.ccheck:
    parser.error("the negative tests require the C verifier")
spec,proof,index=audit()
assert (ROOT/"local_inventory.json").read_bytes()==index
assert spec.startswith((ROOT/"abelian.mm0").read_bytes())
assert len(b.proofs)==138
assert len(b.rules["localInputs"][1])==13
for data,expected in [(spec,"799ca3d8005b8a8c05bdc000d3bcdbf87690a099d5ef8717f55feb36ff586ba0"),
                      (proof,"042c9cd0726db2c05362000ecba1f09f6b280924ec6cea610a6b6016d7f3cadc"),
                      (index,"84cf45a9fcf9ca9af239cfd9223160fb2816de30b484a4d036ff89173738e4d4")]:
    assert sha256(data).hexdigest()==expected
    print(len(data),expected)
check(extract())
if args.js:
    subprocess.run(["node","--experimental-transform-types",str(ROOT/"verify.mjs"),
                    str(args.js.resolve()),"local.mmb"],cwd=ROOT,check=True,timeout=180)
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
    run("local",spec,proof,True)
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
            ("localInputs",b"(sf orderSlot n restStored restN)",b"(sf orderSlot n restStored restStored)"),
            ("localInputs",b"(lt zero h)",b"(lt h zero)"),
            ("localInputs",b"(al imageB",b"(ex imageB"),
            ("localInputs",b"(ball imageN u",b"(bex imageN u"),
            ("localInputs",b"(mul factor (succ (succ zero)))",b"(mul factor (succ zero))"),
            ("localInputs",b"(al I (al J",b"(ex I (ex J"),
            ("localInputs",b"(ex H (ex L",b"(al H (al L"),
            ("localInputs",b"(bex n bpred",b"(ball n bpred"),
            ("localInputs",b"(lt (succ (succ zero)) d)",b"(lt (succ zero) d)"),
            ("localInputs",b"(mul (mul (mul d d) d) d)",b"(mul (mul d d) d)"),
            ("localInputs",b"(mul (mul d d) d)",b"(mul d d)"),
            ("localInputs",b"(ball d z",b"(bex d z"),
            ("localInputs",b"(bex (succ n) imageN",b"(ball (succ n) imageN"),
            ("localInputs",b"(lt (succ zero) n)",b"(lt zero n)"),
            ("localInputs",b"(al c",b"(ex c"),
            ("localInputs",b"(ex answer",b"(al answer"),
            ("localInputs",b"(lt s r)",b"(lt r s)"),
            ("localInputs",b"(add (mul n x) y)",b"(add (mul n y) x)"),
            ("localInputs",b"restInput))",b"(neg restInput)))")]
        for key,src,dst in alterations:
            pos=spec.index(("theorem "+key+" ").encode("ascii"))
            start=spec.rindex(src,pos,spec.index(b";",pos))
            edited=spec[:start]+dst+spec[start+len(src):]
            assert edited!=spec
            run("target-edit "+key,edited,proof)
        print(len(b.proofs)+len(alterations),"negative checks passed.")
