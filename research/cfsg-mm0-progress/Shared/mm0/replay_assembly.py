"""Regenerate the conditional theorem. The 90 prior theorems are a fixed prefix."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess, tempfile, sys
from hashlib import sha256
from assembly import construct, hypotheses, formation, prefix, I, J, W, QJ, on_group, entry
from pilot import pr, al, ex
from kernel_test import approved, ALLOWED

if not __debug__:
    raise RuntimeError("run without -O")
root=Path(__file__).resolve().parent
parser=ArgumentParser()
parser.add_argument("--ccheck",type=Path)
parser.add_argument("--js",type=Path)
parser.add_argument("--mutations",action="store_true")
args=parser.parse_args()
if args.mutations and not args.ccheck:
    parser.error("need the reference C verifier for the negative checks")
expected={"mm0":"bac5bb6392abc57c760731177990411622774eb2552f40ae5ebf93181342f86f","mmb":"6ec2cb1c5a1ecfe090667caa921884cc23bb6e2e80c3ec26ab4bd3789090c492"}
b=construct()
spec,proof=b.header(),b.binary()
for ext,data in (("mm0",spec),("mmb",proof)):
    assert (root/("assembly."+ext)).read_bytes()==data
    digest=sha256(data).hexdigest()
    assert digest==expected[ext],digest
    print("assembly."+ext,len(data),digest)
assert approved(spec)
assert spec.startswith((root/"abelian.mm0").read_bytes())
assert set(b.rules)-set(b.proofs)==set(ALLOWED)
assert len(b.proofs)==93
targets=["boundedPrefixes","allSlots","classifiedSlots"]
assert list(b.proofs)[-3:]==targets
assert len(hypotheses)==15 and len(formation)==5
assert b.rules["boundedPrefixes"][2]==pr(al(I,prefix(I)))
assert b.rules["allSlots"][2]==pr(al(J,ex(W,QJ)))
assert b.rules["classifiedSlots"][1:]==(tuple(hypotheses),pr(al(J,on_group(entry))))
for name in targets:
    reached=set()
    def walk(p):
        if p in reached: return
        reached.add(p)
        for t in p.proofs: walk(t)
    walk(b.proofs[name])
    used={p.name for p in reached}
    assumptions={p for p in used if p.startswith("#")}
    assert assumptions=={"#"+str(k) for k in range(len(b.rules[name][1]))}
    if name=="boundedPrefixes":
        assert "induct" in used and "sigmaEx" in used
    if name=="classifiedSlots":
        assert {"boundedPrefixes","abelianTagZero"} <= used
    print(name,len(assumptions),"premises, direct uses of prior theorems",sorted(used.intersection(b.proofs)))
if args.js:
    subprocess.run(["node","--experimental-transform-types",str(root/"verify.mjs"),
                    str(args.js.resolve()),"assembly.mmb"],cwd=root,check=True,timeout=120)
if not args.ccheck:
    print("Reference C verification skipped.")
    sys.exit(0)
with tempfile.TemporaryDirectory() as td:
    path=Path(td)/"case.mmb"
    def check(name,header,binary,want=False):
        path.write_bytes(binary)
        proc=subprocess.run([str(args.ccheck.resolve()),str(path)],input=header,
                            stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120)
        assert proc.returncode in ((0,) if want else (255,4294967295)),(name,proc.returncode)
        print("C verified" if want else "C rejected",name)
    check("original",spec,proof,True)
    if args.mutations:
        for name in targets:
            check("missing-proof-"+name,spec,b.binary(damage=name))
        start=spec.index(b"theorem classifiedSlots ")
        for name,source,dest in (
            ("unbounded-slot",b"(bd slot)",b"(sg slot)"),
            ("swap-syntax-premise",b"(sf row position slot current)",b"(sf row position slot another)"),
            ("invert-connectivity-test",b"(neg preconnected)",b"preconnected"),
            ("drop-one-branch",b"(neg exactlyThree)",b"exactlyThree"),
            ("reverse-answer",b"(dis (ex answer",b"(con (ex answer")):
            i=spec.rindex(source,start)
            changed=spec[:i]+dest+spec[i+len(source):]
            assert changed!=spec
            check(name,changed,proof)
        print("8 assembly mutations rejected.")
