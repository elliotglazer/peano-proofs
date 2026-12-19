"""Check the exact change to the induction schema and try malformed uses."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from argparse import ArgumentParser
from subprocess import run, DEVNULL
from kernel_test import approved, PRIMITIVES
from induction_formula import b,build,switch,pr,sg,al,eq,z,ALLOWED
from emit import Proof

ROOT=Path(__file__).resolve().parent
CORE_I="fc51f019ee64556f97f3f53d9ef64defb871e92fc4df2f240040a3cc79d1ca0e"
BASE_I=(ROOT/"foundation_i.mm0").read_bytes()
assert sha256(BASE_I).hexdigest()==CORE_I
NAMES_I=["inductionFormula" if x=="induct" else x for x in ALLOWED]

def permitted(s):
    return s.startswith(BASE_I) and approved(PRIMITIVES+s[len(BASE_I):])

def compare():
    start=PRIMITIVES.index(b"-- The only induction rule.")
    stop=PRIMITIVES.index(b"\n\n",start)
    expected=b"""-- The induction axiom schema. Only the checked Sigma-1 predicate p is inducted on.
axiom inductionFormula {i: num} {j: num} (p: form i):
  $ (sg p) $ >
  $ (pr (imp (con (al i (imp (eq i zero) p)) (al j (imp (al i (imp (eq i j) p)) (al i (imp (eq i (succ j)) p))))) (al i p))) $;"""
    assert BASE_I==PRIMITIVES[:start]+expected+PRIMITIVES[stop:]
    assert not approved(BASE_I) and not permitted(PRIMITIVES)
    assert not permitted(BASE_I.replace(b"$ (sg p) $ >",b"",1))
    assert not permitted(BASE_I+b"axiom unrestricted: $ (pr (eq zero (succ zero))) $;\n")

def trials(checker):
    build(False)
    old=b.rules["induct"]
    switch()
    assert old==b.rules["induct"] and "induct" in b.proofs
    assert "inductionFormula" not in b.proofs
    assert permitted(b.header())
    for name in list(b.proofs):
        del b.rules[name]
        b.comments.pop(name,None)
    b.proofs.clear()
    assert b.header()==BASE_I and list(b.rules)==NAMES_I
    print("The single replacement matches the reviewed prefix",CORE_I)
    with TemporaryDirectory() as temp:
        target=Path(temp)/"trial.mmb"
        def test(label,p,formed,accept=False,j="j"):
            pf=b.use("inductionFormula","i",j,p,formed)
            b.rule("trial","i:!num j:!num k:!num",[],pf.conclusion,pf)
            spec=b.header()
            assert permitted(spec)
            target.write_bytes(b.binary())
            proc=run([str(checker.resolve()),str(target)],input=spec,
                     stdout=DEVNULL,stderr=DEVNULL,timeout=60)
            assert proc.returncode in ((0,) if accept else (255,4294967295)),(label,proc.returncode)
            print("C accepted" if accept else "C rejected",label)
            del b.rules["trial"],b.proofs["trial"]
        def valid(x): return b.use("sigmaZero",eq(x,x),b.use("bdEq",x,x))
        test("bounded predicate",eq("i","i"),valid("i"),True)
        existential=("ex","k",eq("i","i"))
        test("existential predicate",existential,b.use("sigmaEx","k",existential[2],valid("i")),True)
        test("identifying induction and step variables",eq("i","i"),valid("i"),j="i")
        test("step variable in induction predicate",eq("j","j"),valid("j"))
        p=al("k",eq("k","k"))
        wrong=Proof(sg(p),"sigmaZero",(p,),(b.use("bdEq",z,z),))
        test("unbounded universal matrix with forged formation proof",p,wrong)
    print("The original inference has become a theorem with exactly its former type.")

if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--ccheck",type=Path,required=True)
    args=parser.parse_args()
    compare()
    trials(args.ccheck)
