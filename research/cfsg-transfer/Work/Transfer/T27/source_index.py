"""Discovery tool for a local clone of AxiomMath/CFSG at REV.

For example, with Python 3.12 and Git supporting --no-lazy-fetch, run
python source_index.py --repo /path/to/CFSG names Aschbacher1976Statement
or use the arguments uses 'native_decide|of_decide' 'RankThree/GF2n/Tim81/'.
The clone, bare or ordinary, should contain the named revision and blobs.
A hit only locates text to inspect. This program never imports, compiles
or executes Lean, downloads objects or verifies a proof.
"""
import argparse
import collections
import os
import re
import subprocess
import sys

REV = "a41915e0ff87cecea74bdae2913db9b498a39c90"
ENV = {**os.environ, "GIT_NO_LAZY_FETCH":"1","GIT_OPTIONAL_LOCKS":"0","GIT_NO_REPLACE_OBJECTS":"1"}
ROOTS = r"^(?:RankThree/GF2n/|GF2Type/|OddTranspositions/|LargeExtraspecial/|Yardstones/(?:Mf4cdcdf2e013|M3aba7dc4b8a8)/)"
DECL = re.compile(r"^(?:@\[[^\n]*?\]\s*)?(?:(?:private|public|noncomputable|protected|unsafe|nonrec|opaque|nonlocal)\s+)*(?:theorem|lemma|def|abbrev|class|structure|instance|inductive|axiom)\s+([^\s:{()]+)")

def entries(git, paths):
    tree=subprocess.check_output(git+["ls-tree","-rz","--full-tree",REV,"--",":(top)CFSG/"],env=ENV)
    for row in tree.split(b"\0"):
        meta,sep,name=row.partition(b"\t")
        if not (sep and name.startswith(b"CFSG/") and name.endswith(b".lean")):
            continue
        name=name[5:-5].decode("utf-8")
        if paths.search(name):
            yield name,meta.split()[-1].decode("ascii")

def lines(git,paths):
    # Stream one object at a time from the already available pack.
    # Only paths, declaration names, counts or small excerpts are returned.
    missing=[]
    with subprocess.Popen(git+["cat-file","--batch"],env=ENV,stdin=subprocess.PIPE,stdout=subprocess.PIPE) as proc:
        for path,oid in entries(git,paths):
            proc.stdin.write((oid+"\n").encode("ascii"))
            proc.stdin.flush()
            info=proc.stdout.readline().split()
            if info[-1]==b"missing":
                missing.append(path)
                continue
            assert info[0].decode()==oid and info[1]==b"blob"
            data=proc.stdout.read(int(info[2]))
            assert proc.stdout.read(1)==b"\n"
            yield path,data.decode("utf-8-sig").splitlines()
        proc.stdin.close()
        if proc.wait():
            raise ValueError("local batch read failed")
    if missing:
        print("Unavailable",len(missing),missing[:4],file=sys.stderr)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",default=".",help="path to clone containing "+REV)
    parser.add_argument("mode",choices=["names","uses","files","count"])
    parser.add_argument("pattern",default=".",nargs="?")
    parser.add_argument("paths",default=ROOTS,nargs="?",help="regular expression on paths within CFSG, minus .lean")
    args=parser.parse_args()
    git=["git","--no-lazy-fetch","-C",args.repo]
    mode=args.mode
    pat=re.compile(args.pattern)
    paths=re.compile(args.paths)
    groups=collections.Counter()
    for path,ls in lines(git,paths):
        if mode=="count":
            groups[path.split("/")[0]+("/"+path.split("/")[2] if path.startswith("RankThree/") else "")]+=1
            continue
        d=""
        for i,l in enumerate(ls,1):
            x=DECL.match(l) if l and l[0].isalpha() or l.startswith("@[") else None
            if x:
                d=x[1]
            if mode=="names" and x and pat.search(d):
                print(path,i,d)
            if mode in ("uses","files") and not re.match(r"^(?:(?:public|meta|private)\s+)*import\b",l) and pat.search(l):
                if mode=="files":
                    groups[path]+=1
                else:
                    print(path,i,d,l.strip()[:130])
    for k,v in groups.items():print(v,k)

if __name__=="__main__":
    main()
