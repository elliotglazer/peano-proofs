"""Test the approved primitive specification and induction boundary on short files."""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run, DEVNULL
from hashlib import sha256
from dataclasses import replace
from emit import Proof
from link import b, build, ALLOWED
from pilot import al, sg, pr, z, S, eq, at, imp
from rank import weaken
import re

ROOT = Path(__file__).resolve().parent
CORE = "fecad7c857461efee2b8d7295d828c6ee0f8bfdd2831fae431ff54f4688d9278"
PRIMITIVES = (ROOT/"foundation.mm0").read_bytes()
if not __debug__:
    raise RuntimeError("run without -O")
assert sha256(PRIMITIVES).hexdigest()==CORE

def approved(spec):
    """Require the exact vetted prefix and only generated theorems thereafter.

    This compares bytes in the fixed output language of emit.Builder.
    It is not intended as a parser for arbitrary third-party specifications.
    """
    if not spec.startswith(PRIMITIVES): return False
    rest=spec[len(PRIMITIVES):]
    if not re.fullmatch(rb'[\t\n\x20-\x7e]*',rest): return False
    lines=[x for x in rest.splitlines() if x.strip() and not x.startswith(b"-- ")]
    for line in lines:
        if not (line.startswith(b"theorem ") or line.startswith(b"  $ ")): return False
        if b";" in line[:-1] or b"--" in line: return False
    words=b" ".join(lines).split()
    return not set(words).intersection({b"axiom",b"sort",b"def",b"term",b"delimiter"})

def test_induction(universal):
    i,j,k="ijk"
    if universal:
        p=al(k,eq(k,k))
        direct=b.use("close",k,eq(k,k),b.use("reflexive",k))
    else:
        p=eq(z,z)
        direct=b.use("reflexive",z)
    # Unlike Builder.use, raw Proof allows an ill-typed application in the
    # negative test. The only error is using bd(0=0) for bd(forall k,k=k).
    formed=Proof(sg(p),"sigmaZero",(p,),(b.use("bdEq",z,z),))
    def exact(t):
        return b.use("close",i,imp(eq(i,t),p),weaken(eq(i,t),direct))
    return b.use("induct",i,j,p,formed,exact(z),weaken(at(i,j,p),exact(S(j))))

def run_tests(checker):
    build(False)
    # Reuse the actual axiom declarations. Strip the numerical lemmas.
    for name in list(b.proofs):
        del b.rules[name]
        b.comments.pop(name,None)
    b.proofs.clear()
    assert list(b.rules)==list(ALLOWED)
    assert b.header()==PRIMITIVES
    def check(label,want):
        signed=b.header()
        assert approved(signed)
        proc=run([str(checker),str(target)],input=signed,stdout=DEVNULL,stderr=DEVNULL,timeout=60)
        assert proc.returncode in ((0,) if want else (255,4294967295)),(label,proc.returncode)
        print("C accepted" if want else "C rejected",label)
    with TemporaryDirectory() as directory:
        target=Path(directory)/"short.mmb"
        for universal in (False,True):
            pf=test_induction(universal)
            name="inductionTrial"
            b.rule(name,"i:!num j:!num k:!num",[],pf.conclusion,pf)
            target.write_bytes(b.binary())
            check("unbounded universal matrix" if universal else "bounded equality matrix",not universal)
            if not universal:
                b.proofs[name]=replace(pf,args=("i","i",pf.args[2]))
                target.write_bytes(b.binary())
                check("captured step parameter",False)
            del b.rules[name],b.proofs[name]
        b.rule("unapproved","",[],pr(eq(z,S(z))))
        target.write_bytes(b.binary())
        extra=b.header()
        assert not approved(extra)
        proc=run([str(checker),str(target)],input=extra,stdout=DEVNULL,stderr=DEVNULL,timeout=60)
        assert proc.returncode==0
        print("C accepted the changed specification with its own proof. The prefix check rejected it.")
        assert not approved(PRIMITIVES.replace(b"(lt x y)",b"(lt y x)",1))
        print("Primitive rule change rejected by byte comparison.")

if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--ccheck",type=Path,required=True)
    opt=parser.parse_args()
    for file in ("abelian.mm0",):
        assert approved((ROOT/file).read_bytes()),file
        print(file,"matches",len(ALLOWED),"primitive rules",CORE)
    run_tests(opt.ccheck.resolve())
