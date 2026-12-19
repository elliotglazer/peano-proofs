"""Reproduce the arithmetic and source checks for the public CFSG audit.
Use a fresh checkout. No downloads, Lean evaluation or changes to the checkout.
The optional survey rereads every tracked Lean file in the Axiom source.
"""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote,urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ED = HERE/"editor"
PUBLIC = "elliotglazer/peano-proofs"
PUBLIC_TAG = "public-v1.41.0"
TAG = "cfsg-audit-v1.0.0"
PAPER = ROOT/"releases"/TAG
A, T, M = "AxiomMath/CFSG", "TauCetiProject/TauCeti", "leanprover-community/mathlib4"
PINS = {A:"a41915e0ff87cecea74bdae2913db9b498a39c90",
        T:"8da081f38942c3b2b4930ac863f772106d6ef9d8",
        M:"b19a33db3379b26e9dd8e640ee93c4f0548fca0a"}
PY = [sys.executable, "-E", "-B", "-X", "utf8"]

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def blob(data):
    return hashlib.sha1(b"blob %d\0"%len(data)+data).hexdigest()

def same(actual, expected, label):
    require(actual==expected, (label, digest(actual), digest(expected)))

def hashes():
    main = HERE/"SHA256SUMS"
    included = set()
    for manifest in [main, HERE/"local/SHA256SUMS", HERE/"local/classical/SHA256SUMS"]:
        seen = set()
        for row in manifest.read_text().splitlines():
            code, name = row.split("  ",1)
            p = (manifest.parent/name).resolve()
            require(p.is_relative_to(HERE) or p.is_relative_to(PAPER),p)
            require(p not in seen and digest(p.read_bytes())==code, (manifest,name))
            seen.add(p)
        if manifest == main:
            included = seen
    actual = set()
    for top in (HERE,PAPER):
        for p in top.rglob("*"):
            require(not p.is_symlink(), p)
            if p.is_file() and p!=main and "__pycache__" not in p.parts and p.name!=".DS_Store":
                actual.add(p)
    require(actual==included, ("file set", actual^included))
    print("SHA-256 files",len(included),"plus two nested manifests")
    hits=(ED/"first-hits.tsv").read_bytes()
    old=b"".join(row for row in hits.splitlines(True)
                 if row.split(b"\t")[3]!=b"isCompact")
    for data,name in [(hits,"survey.txt"),(old,"survey-earlier.txt")]:
        line="TSV rows %d sha256 %s"%(len(data.splitlines()),digest(data))
        require(line in (ED/name).read_text().splitlines(),name)
    print("matched both first-hit table digests")

def process(name,*args):
    return subprocess.check_output(PY+[str(HERE/name),*map(str,args)], cwd=(HERE/name).parent).replace(b"\r\n", b"\n")

def check(name,out,*args,skip_first=0,skip_last=0):
    expected=(HERE/out).read_bytes().splitlines(True)
    expected=expected[skip_first:len(expected)-skip_last]
    same(process(name,*args),b"".join(expected),(name,out))
    print("matched",out,flush=True)

def calculations(sources):
    fixed = ["editor/diagnostics","editor/exceptional-order","editor/e7-second",
             "lie/root-check","lie/half/replay","lie/half/order","local/classical/charts"]
    for name in fixed:
        check(name+".py",name+".txt")
    check("local/check.py","local/checks.txt")
    check("editor/e7-build.py","editor/e7.json")
    check("editor/e7-check.py","editor/e7-check.txt",
          *(["--source",sources[A]] if sources else []))
    tau_args=["--tau",sources[T]] if sources else []
    check("editor/exceptional.py","editor/exceptional.txt",*tau_args,skip_last=int(not sources))
    check("editor/f4-quotient.py","editor/f4-quotient.txt",*tau_args,skip_first=int(not sources))
    same((ED/"f4-quotient.txt").read_bytes(),(HERE/"lie/domain/original-check.txt").read_bytes(),
         "second F4 reading")
    if sources:
        for out,args in [("half.txt",[]),("half-certificate.json",["--emit"])]:
            check("lie/half/half.py","lie/half/"+out,"--source",sources[T],*args)
        check("lie/domain/f4-audit.py","lie/domain/audit.txt","--source",sources[T])
        check("local/check.py","editor/local-current.tsv",sources[A])
        # The earlier local manifest predates the closed orbit and E7 readings.
        with tempfile.TemporaryDirectory() as td:
            dest = Path(td)
            for line in (HERE/"local/SHA256SUMS").read_text().splitlines():
                rel = line.split("  ",1)[1]
                if rel.endswith((".md",".py")):
                    (dest/rel).write_bytes((HERE/"local"/rel).read_bytes())
            past = subprocess.check_output(PY+["check.py",sources[A]],cwd=dest)
            same(past,(HERE/"local/sources.tsv").read_bytes(),"local original reference set")
        print("matched local/sources.tsv in its original scope")
        check("local/classical/sources.py","local/classical/sources.tsv",sources[T])
        for name,repo in [("lie/verify-index.py",A),("lie/half/sources.py",T)]:
            print(process(name,"--source",sources[repo]).decode().strip())

def verify_ranges(sources):
    for name in ["structure/source-ranges.tsv","lie/source-ranges.tsv","lie/half/source-ranges.tsv"]:
        rows=(HERE/name).read_text().splitlines()[1:]
        for row in rows:
            repo,pin,path,start,end,sha=row.split("\t")
            require(pin==PINS[repo],row)
            lines=(sources[repo]/path).read_bytes().splitlines()
            a,b=int(start),int(end)
            require(1<=a<=b<=len(lines),row)
            require(digest(b"\n".join(lines[a-1:b])+b"\n")==sha,row)
        print("matched",len(rows),"line ranges in",name)
    for row in (ED/"mathlib.tsv").read_text().splitlines()[1:]:
        name,oid,sha=row.split("\t")
        raw=(sources[M]/name).read_bytes()
        require((blob(raw),digest(raw))==(oid,sha),name)
    print("matched five mathlib source files")

def verify_survey(sources):
    print(process("lie/verify-index.py","--source",sources[A],"--rescan").decode().strip())
    with tempfile.TemporaryDirectory() as where:
        table = Path(where)/"tokens.tsv"
        check("editor/survey.py","editor/survey.txt",sources[A],"--paths",table)
        same(table.read_bytes(),(ED/"first-hits.tsv").read_bytes(),"first hit table")
        matched=0
        for row in table.read_text().splitlines():
            key,mod,n,word,_,inside=row.split("\t")
            if (key,word,inside)!=("valuations","Henselian","1"):
                continue
            src=(sources[A]/(mod.replace(".","/")+".lean")).read_text().splitlines()[int(n)-1]
            require(re.match(r"\s*(?:public\s+)?(?:meta\s+)?import\s+",src),row)
            matched+=1
        require(matched==377,matched)
        print("matched 377 first Henselian hits on imports")

def edition_target(fields, url):
    """Resolve only the tagged public reading copy in the current checkout."""
    require(len(fields) >= 4 and fields[2] in ("blob", "tree") and fields[3] == PUBLIC_TAG, url)
    parts = fields[4:]
    require(all(s not in ("", ".", "..") and "\\" not in s and ":" not in s
                and "\0" not in s for s in parts), url)
    p = ROOT
    for part in parts:
        require(p.is_dir() and part in os.listdir(p), (url, part))
        p = p / part
        require(not p.is_symlink(), p)
    require(p.is_dir() if fields[2] == "tree" else p.is_file(), url)
    return p


def references(sources):
    # Every cited Lean file is checked against the named revision, including
    # section links. Do not mistake paths into this edition for external data.
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def expected(repo):
        if repo==M:
            return {line.split("\t")[0]:line.split("\t")[1]
                    for line in (ED/"mathlib.tsv").read_text().splitlines()[1:]}
        raw=subprocess.check_output(["git","ls-tree","-r","-z",PINS[repo]],cwd=sources[repo])
        return {row.split(b"\t",1)[1].decode():row.split(b"\t",1)[0].split()[2].decode()
                for row in raw.split(b"\x00") if row}
    @lru_cache(maxsize=None)
    def file(repo,path):
        raw=(sources[repo]/path).read_bytes()
        require(blob(raw)==expected(repo)[path],(repo,path))
        return len(raw.splitlines())
    md=local=external=0
    for p in HERE.rglob("*.md"):
        for link in re.findall(r"\]\(([^)\s]+)\)",p.read_text()):
            u=urlsplit(link)
            name=unquote(u.path)
            if not u.netloc:
                target=(p.parent/name).resolve()
                require(target.is_relative_to(ROOT) and target.exists(),(p,link))
                local+=1
            elif u.netloc=="github.com":
                parts=name.strip("/").split("/")
                repo="/".join(parts[:2])
                if repo == PUBLIC:
                    require(u.scheme == "https", link)
                    edition_target(parts, link)
                    local += 1
                    md += 1
                    continue
                if repo not in PINS:
                    continue
                require(parts[3]==PINS[repo],(p,link))
                if sources:
                    path="/".join(parts[4:])
                    if parts[2]=="tree":
                        require((sources[repo]/path).is_dir(),path)
                    else:
                        require(parts[2]=="blob",link)
                        n=file(repo,path)
                        if u.fragment:
                            a,*b=u.fragment.lstrip("L").split("-L")
                            require(1<=int(a)<=int((b or [a])[0])<=n,link)
                external+=1
            else:
                require(u.scheme=="https",link)
            md+=1
    paper=process("editor/assemble.py")
    same(paper,(PAPER/"cfsg.tex").read_bytes(),"paper assembly")
    text=paper.decode()
    base="https://github.com/"+PUBLIC+"/blob/"+PUBLIC_TAG+"/research/cfsg-isigma1/"
    require(text.count(base+"#1}") == 1, PUBLIC_TAG)
    for name,token in [(A,"CFSG/#1.lean"),(T,"TauCeti/GroupTheory/SpecificGroups/CFSG/#1.lean")]:
        require(name+"/blob/"+PINS[name]+"/"+token in text,token)
    links=re.findall(r"\\(record|source|catalogue)\{([^}]+)\}", text)
    for group,s in links:
        if group=="record":
            edition_target(urlsplit(base+s).path.strip("/").split("/"), base+s)
        elif sources:
            if group=="source":
                file(A,"CFSG/"+s+".lean")
            else:
                file(T,"TauCeti/GroupTheory/SpecificGroups/CFSG/"+s+".lean")
    print("Markdown destinations",md,"local",local,"pinned source links",external)
    print("TeX assembly matched,",len(links),"paper link occurrences")
    if sources:
        print("checked cited source files",file.cache_info().currsize)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources",nargs=3,type=Path,metavar=("CFSG","TAUCETI","MATHLIB"),
                        help="read-only roots for both repositories and the five mathlib files")
    parser.add_argument("--survey",action="store_true",help="full lexical rescan, needs --sources and rg")
    parser.add_argument("--pdf",action="store_true",help="render with pypdfium2 and check PDF links")
    args=parser.parse_args()
    if args.survey and not args.sources:
        parser.error("--survey requires --sources")
    sources=dict(zip(PINS,map(Path.resolve,args.sources))) if args.sources else {}
    hashes()
    references(sources)
    calculations(sources)
    if sources:
        verify_ranges(sources)
    if args.survey:
        verify_survey(sources)
    if args.pdf:
        check("editor/pdf-check.py","editor/pdf-check.txt",PAPER/"cfsg.pdf")
    print("passed", "with sources" if sources else "local data only",
          "and lexical scan" if args.survey else "without lexical scan")
    print("No Lean or binary-certificate verification.")

if __name__=="__main__":
    main()
