"""Rebuild and check either version of the finite collection proofs."""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import subprocess, sys
from collection_index import audit, stem, ROOT, b
from collection_boundary import validate_both
from inventory import statements

published={
    "collection":("394e4c7ceaa4ddc72a44048cb81e18f6f45101c87b84523f262e9212b42e96fd",
                  "b6158f5e353d06a57c7a623488fc63c2d7143ce8861c8558a2245fa6a75cbfa9",
                  "5e420ba3ba02dd64573b326df77ca4159deb3aabf233114f3203ba543cc63023"),
    "conditional":("f0da771ce522bd040a3184cdf8db63ec462c7b27c7743dd92ae09f80280f19b5",
                  "16fa8e77c5fbbd99b8292789830e27034966c68738ed80b79a2c6f99359b9912",
                  "aa2534cdb25071ab133314203966ae492d49c86d9e2e0c3960f8c2a8e31264d2")}

def run_checks(checker,key,spec,proof,mutate):
    with TemporaryDirectory() as folder:
        target=Path(folder)/"trial.mmb"
        def run(label,header,binary,accept=False):
            target.write_bytes(binary)
            proc=subprocess.run([str(checker.resolve()),str(target)],input=header,
                                stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=180)
            assert proc.returncode in ((0,) if accept else (255,4294967295)),(label,proc.returncode)
            print("C accepted" if accept else "C rejected",label)
        run(key,spec,proof,True)
        if not mutate: return
        class All:
            def __eq__(self,name): return True
        full=list(statements(proof))
        empty=list(statements(b.binary(damage=All())))
        assert len(full)==len(empty)
        for i,name in enumerate(b.rules,len(b.sorts)+len(b.terms)):
            if name not in b.proofs: continue
            k,j,body=full[i]
            k0,_,damaged=empty[i]
            assert k==k0==6 and damaged!=body
            run("missing-"+name,spec,proof[:j]+damaged+proof[j+len(body):])
        changes=[
          ("finiteCollection",b"(ex enoughTime",b"(al enoughTime"),
          ("finiteCollection",b"(bex enoughTime cert slot)",b"(ball enoughTime cert slot)"),
          ("finiteAnswers",b"(lt zero marksD)",b"(lt marksD zero)"),
          ("finiteWitnesses",b"(lt zero valuesC)",b"(lt valuesC zero)"),
          ("finiteWitnesses",b"(ball listSize row",b"(bex listSize row"),
          ("finiteWitnesses",b"(ex cert slot)",b"(al cert slot)"),
          ("finiteWitnesses",b"(bex width0 cert",b"(ball width0 cert"),
          ("finiteWitnesses",b"(mul (succ row) valuesC)",b"(mul row valuesC)"),
          ("finiteWitnesses",b"(add (mul witnessQuot",b"(mul (mul witnessQuot"),
          ("finiteWitnesses",b"(bex (succ valuesB)",b"(bex valuesB"),
          ("maximumUsingInstance",b"(lt score larger)",b"(lt larger score)")]
        for name,old,new in changes:
            pos=spec.index(("theorem "+name+" ").encode("ascii"))
            i=spec.rindex(old,pos,spec.index(b";",pos))
            run("edit-"+name+" "+old.decode(),spec[:i]+new+spec[i+len(old):],proof)
        print(len(b.proofs)+len(changes),"negative checks passed.")

def main():
    p=ArgumentParser()
    p.add_argument("--legacy",action="store_true")
    p.add_argument("--ccheck",type=Path)
    p.add_argument("--js",type=Path)
    p.add_argument("--mutations",action="store_true")
    args=p.parse_args()
    if args.mutations and args.ccheck is None: p.error("mutations require --ccheck")
    key=stem(not args.legacy)
    spec,proof,index=audit(not args.legacy)
    assert (ROOT/(key+"_inventory.json")).read_bytes()==index
    assert tuple(sha256(x).hexdigest() for x in (spec,proof,index))==published[key]
    validate_both()
    if args.js:
        subprocess.run(["node","--experimental-transform-types",str(ROOT/"verify.mjs"),
                        str(args.js.resolve()),key+".mmb"],cwd=ROOT,check=True,timeout=180)
    if args.ccheck: run_checks(args.ccheck,key,spec,proof,args.mutations)
    else: print("Reference C verification skipped.")

if __name__=="__main__": main()
