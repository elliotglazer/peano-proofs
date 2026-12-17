#!/usr/bin/env python3
"""PC-X06. Compare the four scoped modules with immutable assembly 01."""
from hashlib import sha256
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT.parent.parent
SNAP = BUNDLE/"phase-root/log/drafts/01/scales"
SOURCE = SNAP/"scales.tex"


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def run():
    snapshots = {
        SOURCE:"6e52352b43176108d6c14a55980df66f7cf6f5c85e835dc84caed3d13e5a9d1d",
        SNAP/"INPUTS.sha256":"210d0236e69a8964eccbbb9226158582f69a118d5dbfa95f2d28564b1407e38c",
        SNAP/"lines.tsv":"62c1468fc24089eed5cd48807f88f0621fe79db096256488edb92c56f52d86df",
        SNAP/"readings.tsv":"da39283f990b4b8dcd1a1b7ea11039612c7e551b6415bbc552f0a3f39021caf2",
        BUNDLE/"phase-root/drafts/04/pairs.tex":
        "214c9b0568b16bc0a68da5f63b4ccbfa7e0215159e272ab9c03b97b8e7575b7f",
    }
    for path,expect in snapshots.items():
        check(digest(path)==expect, str(path))
        print(path.name,expect)
    expected_inputs = {p:h for h,p in (row.split() for row in
                                        (SNAP/"INPUTS.sha256").read_text().splitlines())}
    citations = {}
    for line in (SNAP/"readings.tsv").read_text().splitlines()[1:]:
        n,label,printed,page,name = line.split("\t")
        if name.startswith("phase-review/log/"):
            citations[label] = printed
    body = SOURCE.read_text().splitlines()
    seen,substitutions = 0,0
    prefix = "phase-review/log/"
    for line in (SNAP/"lines.tsv").read_text().splitlines()[1:]:
        lo,hi,path = line.split("\t")
        if not path.startswith(prefix):
            continue
        frag = ROOT/path[len(prefix):]
        check(digest(frag)==expected_inputs[path],path+" fragment")
        text = frag.read_text().rstrip()
        for label,n in citations.items():
            substitutions += text.count(label)
            text = text.replace(label,n)
        check(text=="\n".join(body[int(lo)-1:int(hi)]),path+" insertion")
        print(path,lo,hi)
        seen += 1
    labels = re.findall(r"\\label\{(pc:[^{}]+)\}", "\n".join(body))
    check(seen==4 and len(labels)==len(set(labels)), "module or label count")
    print("PASS  modules", seen, "R38 substitutions", substitutions, "pc labels", len(labels))


if __name__ == "__main__":
    run()
