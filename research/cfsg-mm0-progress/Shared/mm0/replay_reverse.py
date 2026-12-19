"""Rebuild the two-array adequacy theorem and audit every dependency."""
from hashlib import sha256
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
from inventory import ROOT, b, generate, statements
from reverse_boundary import verify
from adequacy import construct

if not __debug__: raise RuntimeError("enable assertions")
parser=ArgumentParser()
parser.add_argument("--ccheck",type=Path)
parser.add_argument("--js",type=Path)
parser.add_argument("--mutations",action="store_true")
args=parser.parse_args()
if args.mutations and not args.ccheck:
    parser.error("the negative tests require the C verifier")
spec,proof,index=generate(construct,"reverse","maskRankEquivalence")
assert (ROOT/"reverse_inventory.json").read_bytes()==index
assert spec.startswith((ROOT/"abelian.mm0").read_bytes())
assert len(b.proofs)==145
assert all(not b.rules[key][1] for key in b.proofs)
for data,expected in [(spec,"a19300d29e69c9170cc6ed2250209ee9306a3d26ff1c6ad002068edcdb30559d"),
                      (proof,"0d9c1a71daf517a816938b02d33a8e448e0a9bf066861a6f73e82e3d1d26e47d"),
                      (index,"ff57a94b78143220aff632ef0f1267e8f97f38a4e29c46a7a31587d757d0a667")]:
    assert sha256(data).hexdigest()==expected
    print(len(data),expected)
verify(spec.decode("ascii"))
if args.js:
    subprocess.run(["node","--experimental-transform-types",str(ROOT/"verify.mjs"),
                    str(args.js.resolve()),"reverse.mmb"],cwd=ROOT,check=True,timeout=180)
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
    run("reverse",spec,proof,True)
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
        final=spec.index(b"theorem maskRankEquivalence ")
        alterations=[
            (b"(lt (succ zero) n)",b"(lt zero n)"),
            (b"(lt zero badC)",b"(lt badC zero)"),
            (b"(bex n outside",b"(ball n outside"),
            (b"(ex badB",b"(al badB"),
            (b"(ex witnessC",b"(al witnessC"),
            (b"(lt zero witnessC)",b"(lt witnessC zero)"),
            (b"(lt s r)",b"(lt r s)"),
            (b"(lt zero a)",b"(lt a zero)"),
            (b"(ball n prod",b"(bex n prod"),
            (b"(bex (succ witnessB)",b"(bex witnessB"),
            (b"(add (mul n x) y)",b"(add (mul n y) x)"),
            (b"(lt zero zero)",b"(eq zero zero)")]
        for src,dst in alterations:
            pos=spec.rindex(src,final)
            altered=spec[:pos]+dst+spec[pos+len(src):]
            assert altered!=spec
            run("target-edit "+src.decode(),altered,proof)
        print(len(b.proofs)+len(alterations),"negative checks passed.")
