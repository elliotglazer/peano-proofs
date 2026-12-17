"""Check one joint order of R39 inputs for the threshold and chart arguments."""
from pathlib import Path
import csv
import hashlib
import re
import sys


def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def inventory():
    return [(h, p) for h, p in (t.split("  ", 1) for t in
            Path("checks/inputs.sha256").read_text().splitlines())]


def files():
    rank="../../phase-symmetric/log/drafts/04/"
    support="../../phase-symmetric/log/support/drafts/02/"
    return [
        "../../phase-root/log/drafts/02-intervals.tex",
        "../../phase-audit/log/drafts/01/sign.tex",
        "../../phase-review/log/drafts/04-measurement.tex",
        "dyadic.tex", rank+"measurement.tex", "phase.tex",
        rank+"coding.tex", rank+"logarithm.tex", "dictionary.tex",
        rank+"predict.tex", rank+"lossless.tex", "support/dictionary.tex",
        "../../phase-review/log/support/drafts/01-lower.tex",
        support+"predict.tex", support+"lossless.tex", "support/physical.tex",
        "../../phase-review/log/support/optimal/drafts/01-optimal.tex"
    ]


def main():
    manifest=inventory()
    for expected, path in manifest:
        assert digest(path)==expected, path
    print("PL-F1 inputs",len(manifest))
    for path in files():
        if path.startswith("../"):
            assert (digest(path),path) in manifest
            continue
        p=Path(path)
        archive=p.parent/"drafts"/("04" if p.parent==Path(".") else "03")/p.name
        assert p.read_bytes()==archive.read_bytes()
        print(path,digest(path))
    old=Path("../../phase-audit/log/drafts/01/round.tex").read_text()
    new=Path("phase.tex").read_text()
    assert old.replace("pal:round","pt:round") in new
    print("PL-F2 rational rounding lemma matches archived source after relabeling")
    labels={}
    refs=[]
    for index, path in enumerate(files()):
        for i,line in enumerate(Path(path).read_text().splitlines(),1):
            for key in re.findall(r"\\label\{([^}]+)\}",line):
                assert key not in labels, key
                labels[key]=(index,i)
            for key in re.findall(r"\\(?:eq)?ref\{([^}]+)\}",line):
                refs.append((index,i,key))
    for index,i,key in refs:
        assert key in labels,key
        if index!=labels[key][0]:
            assert labels[key][0]<index,(files()[index],i,key)
    print("PL-F3 modules",len(files()),"labels",len(labels),"references",len(refs))
    for key,(ix,li) in sorted(labels.items()):
        if not (key.startswith("pt:") or key.startswith("sp:")):
            continue
        uses=" ".join(str(index+1)+"."+str(i) for index,i,k in refs if k==key)
        print(key,"at",str(ix+1)+"."+str(li),"uses",uses or "-")
    with Path("../../phase-root/log/pairs.tsv").open() as f:
        table={i["label"]:i for i in csv.DictReader(f,delimiter="\t")}
    for key in ("pr:net","pt:truncate","pt:weighted","pt:inverse","pt:locked",
                "ps:uniform","pa:variance","pa:negative","pa:sign"):
        i=table[key]
        print(key,"R38",i["print_number"],"page",i["page"])


def harness():
    print(r"\input{../../arity/preamble}")
    print(r"\begin{document}")
    for path in files():
        print(r"\input{"+path+"}")
    print(r"\begin{thebibliography}{1}")
    print(r"\bibitem{R38} The minimum-correlation article, local test label.")
    print(r"\end{thebibliography}")
    print(r"\end{document}")


if __name__=="__main__":
    if sys.argv[1:]==["--tex"]:
        harness()
    else:
        main()
