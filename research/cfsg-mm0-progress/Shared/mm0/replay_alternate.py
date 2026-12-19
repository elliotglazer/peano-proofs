"""Rebuild the root with the alternating verifier and audit every dependency."""
from hashlib import sha256
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
from inventory import ROOT, b, statements
from alt_index import audit
from alt_boundary import check

if not __debug__: raise RuntimeError("enable assertions")
parser=ArgumentParser()
parser.add_argument("--ccheck",type=Path)
parser.add_argument("--js",type=Path)
parser.add_argument("--mutations",action="store_true")
args=parser.parse_args()
if args.mutations and not args.ccheck:
    parser.error("the negative tests require the C verifier")
spec,proof,index=audit()
assert (ROOT/"alternate_inventory.json").read_bytes()==index
assert spec.startswith((ROOT/"local.mm0").read_bytes())
assert len(b.proofs)==149
assert len(b.rules["altLocalInputs"][1])==13
for data,expected in [(spec,"ccb9773af5c1d9d94d4ef06def4bdbb9f4dbfae0a3fcae3ad29df9e21d5c8abd"),
                      (proof,"5d1cbcde4a0c4e9e5cca56e1c7cbac7be2d4b81f60b3f44cc6db531c6b87707a"),
                      (index,"1bd8a4af150a6bba09abfc504217586fc0ce406cbb249a6491ab311f09308232")]:
    assert sha256(data).hexdigest()==expected
    print(len(data),expected)
check(spec.decode("ascii"))
if args.js:
    subprocess.run(["node","--experimental-transform-types",str(ROOT/"verify.mjs"),
                    str(args.js.resolve()),"alternate.mmb"],cwd=ROOT,check=True,timeout=180)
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
    run("alternate",spec,proof,True)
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
            (b"(lt zero s)",b"(lt s zero)"),
            (b"(add n n)",b"(mul n n)"),
            (b"(mul g (succ x))",b"(mul g x)"),
            (b"(eq u v)",b"(eq v v)"),
            (b"(lt g d)",b"(lt d g)"),
            (b"(lt d g)",b"(lt g d)"),
            (b"(ball u v",b"(bex u v"),
            (b"(add h h)",b"(mul h h)"),
            (b"(mul d a)",b"(mul g a)"),
            (b"(ball a u",b"(bex a u"),
            (b"(lt (succ (succ (succ (succ (succ zero))))) (succ a))",b"(lt zero (succ a))"),
            (b"(lt a (succ n))",b"(lt n (succ a))")]
        for src,dst in alterations:
            pos=spec.index(b"theorem altLocalInputs ")
            start=spec.rindex(src,pos,spec.index(b";",pos))
            edited=spec[:start]+dst+spec[start+len(src):]
            assert edited!=spec
            run("edit "+src.decode(),edited,proof)
        print(len(b.proofs)+len(alterations),"negative checks passed.")
