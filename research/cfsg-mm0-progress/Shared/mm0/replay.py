"""Rebuild, verify and test the abelian extension. No downloads or network calls."""
from pathlib import Path
import argparse, tempfile, subprocess, re, sys, os
from hashlib import sha256
from dataclasses import replace
from link import build, ALLOWED
from cyclic_proof import b, pr, imp, D, ex, bounded_answer
from boundary import run

if not __debug__:
    raise RuntimeError("enable assertions")
root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument("--ccheck",type=Path)
args.add_argument("--js",type=Path)
args.add_argument("--mutations",action="store_true")
opt=args.parse_args()
if opt.mutations and not opt.ccheck:
    args.error("mutation checks need the reference C verifier")
expected={
    "mm0":"5bebbce9d08450f1cb5dc89096a5dcdf3f01354b0842eae1de6a418602361232",
    "mmb":"f2d25096d041b34b00bad39370cff649d602ab59910ea21a990a1333ca028982",
}
build()
spec=b.header()
proof=b.binary()
for ext,data in (("mm0",spec),("mmb",proof)):
    file=root/("abelian."+ext)
    assert data==file.read_bytes(),file
    digest=sha256(data).hexdigest()
    assert digest==expected[ext],digest
    print(file.name,len(data),digest)
assert len(b.proofs)==90
assert set(b.rules)-set(b.proofs)==set(ALLOWED)
print(len(b.proofs),"theorems and",len(ALLOWED),"primitive rules")
assert {"betaPigeonhole","betaWindow"} <= set(b.proofs)
assert b.rules["abelianTagZero"][1:]==((),pr(imp(D,ex("answer",bounded_answer("answer")))))
assert all(not b.rules[key][1] for key in b.proofs)

def dependencies(name):
    reached=set()
    def visit(p):
        if p in reached: return
        reached.add(p)
        if p.name in b.proofs:
            visit(b.proofs[p.name])
        for child in p.proofs: visit(child)
    visit(b.proofs[name])
    return {p.name for p in reached}|{name}

used=dependencies("abelianTagZero")
print("Transitive theorem dependencies including final theorem:",sorted(set(b.proofs)&used))
print("Rules and arithmetic imports used by final theorem:",sorted(used-set(b.proofs)))
print("Inductions in final dependency set:",end=" ")
def contains_induction(p,seen):
    if p in seen: return False
    seen.add(p)
    return p.name=="induct" or any(contains_induction(child,seen) for child in p.proofs)
print([k for k,v in b.proofs.items() if k in used and contains_induction(v,set())])
run()
print("Reproduction and statement comparisons passed.")
if opt.js:
    subprocess.run(["node","--experimental-transform-types",str(root/"verify.mjs"),
                    str(opt.js.resolve()),"abelian.mmb"],cwd=root,check=True,timeout=120)
if not opt.ccheck:
    print("Reference C verification skipped.")
    sys.exit(0)

with tempfile.TemporaryDirectory() as td:
    path=Path(td)/"case.mmb"
    def check(name,header,binary,expected=False):
        path.write_bytes(binary)
        proc=subprocess.run([str(opt.ccheck.resolve()),str(path)],input=header,
                            stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=90)
        if expected:
            assert proc.returncode==0,(name,proc.returncode)
            print("C verified",name)
        else:
            assert proc.returncode in (255,4294967295),(name,proc.returncode)
            print("C rejected",name)
    check("original",spec,proof,True)
    if opt.mutations:
        # Each statement has a local heap. Substitute the corresponding
        # unproved statement, keeping all other bytes untouched.
        from struct import unpack_from
        class Every:
            def __eq__(self,name): return True
        def statements(data):
            off=unpack_from("<I",data,24)[0]
            yield data[:off]
            while off<len(data)-5:
                length=unpack_from("<I",data,off+1)[0]
                assert length>=5
                yield data[off:off+length]
                off+=length
            assert data[off:]==bytes(5)
            yield data[off:]
        original=list(statements(proof))
        bare=list(statements(b.binary(damage=Every())))
        start=1+len(b.sorts)+len(b.terms)
        assert len(original)==len(bare)==start+len(b.rules)+1
        for pos,th in enumerate(b.rules,start):
            if th not in b.proofs:
                assert original[pos]==bare[pos]
                continue
            sample=b"".join(original[:pos]+[bare[pos]]+original[pos+1:])
            if th=="abelianTagZero": assert sample==b.binary(damage=th)
            check("missing-proof-"+th,spec,sample)
        root_proof=b.proofs["cancelRight"]
        assert root_proof.proofs[0].name=="sigmaZero"
        b.proofs["cancelRight"]=replace(root_proof,proofs=(
            root_proof.proofs[0].proofs[0],*root_proof.proofs[1:]))
        check("missing-induction-formation",spec,b.binary())
        b.proofs["cancelRight"]=replace(root_proof,args=("i","i",root_proof.args[2]))
        check("capture-step-parameter",spec,b.binary())
        b.proofs["cancelRight"]=root_proof
        prefix,suffix=spec.split(b"theorem abelianTagZero ")
        for label,src,dst in [
            ("reverse-rank",b"(lt s r)",b"(lt r s)"),
            ("wrong-answer-quantifier",b"(ex answer",b"(al answer"),
            ("drop-prime-threshold",b"(lt (succ zero) divisor)",b"(lt zero divisor)"),
            ("wrong-list-step",b"(lt zero vecC)",b"(lt vecC zero)")]:
            new=prefix+b"theorem abelianTagZero "+suffix.replace(src,dst,1)
            assert new!=spec and new.split(b"theorem tagZeroBounded")[0]!=spec.split(b"theorem tagZeroBounded")[0]
            check(label,new,proof)
        check("change-final-result-to-axiom",spec.replace(
            b"theorem abelianTagZero ",b"axiom abelianTagZero "),proof)
        assert b.header()==spec and b.binary()==proof
        print(len(b.proofs)+7,"negative checks passed.")
