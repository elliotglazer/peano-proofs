"""Check the research snapshot and optionally run the external MM0 verifiers."""
from pathlib import Path
from argparse import ArgumentParser
from hashlib import sha256
import subprocess,sys,re,json
from urllib.parse import unquote

ROOT=Path(__file__).resolve().parent
MM=ROOT/"Shared"/"mm0"
def checksum(p): return sha256(p.read_bytes()).hexdigest()
def inventory():
    lines=(ROOT/"SHA256SUMS").read_text(encoding="utf8").splitlines()
    records={}
    for line in lines:
        h,f=line.split("  ",1)
        p=(ROOT/f).resolve()
        assert p.is_relative_to(ROOT) and f not in records and p.is_file(),f
        assert checksum(p)==h,f
        records[f]=p
    print("Snapshot files",len(records))
    for f,p in records.items():
        if p.suffix==".md":
            for target in re.findall(r"\]\(([^()\s]+)\)",p.read_text(encoding="utf-8")):
                if target.startswith(("https:","http:","mailto:","#")): continue
                path=unquote(target.split("#")[0])
                # Exclude algebraic products such as [H',H](H') in TeX.
                if not ("." in path or "/" in path or path in ("LICENSE","SHA256SUMS")): continue
                assert (p.parent/path).exists(),(f,target)
        if p.suffix==".py": compile(p.read_bytes(),f,"exec")
        if p.suffix in (".json",".jsonl"):
            if p.suffix==".json": json.loads(p.read_bytes())
            else:
                for record in p.read_bytes().splitlines(): json.loads(record)
    paths=[p for p in records.values() if p.suffix==".mmb"]
    assert paths and all(p.with_suffix(".mm0").is_file() for p in paths)
    print("Local links, Python syntax, JSON and",len(paths),"MM0 pairs checked.")
    return paths
def check(paths,ccheck,js):
    if ccheck:
        for p in paths:
            subprocess.run([str(ccheck.resolve()),str(p)],input=p.with_suffix(".mm0").read_bytes(),
                           check=True,timeout=300)
            print("C accepted",p.relative_to(ROOT),flush=True)
    if js:
        subprocess.run(["node","--experimental-transform-types","Shared/mm0/verify.mjs",
                        str(js.resolve()),*(str(p.relative_to(ROOT)) for p in paths)],
                        check=True,cwd=ROOT,timeout=600)
    if not ccheck or not js:
        print("Only explicitly selected external checkers were run.")
if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    a=ArgumentParser()
    a.add_argument("--ccheck",type=Path)
    a.add_argument("--js",type=Path)
    options=a.parse_args()
    check(inventory(),options.ccheck,options.js)
