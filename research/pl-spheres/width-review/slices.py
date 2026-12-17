"""Locate the width and associated components in the archived J1 and J2."""
from pathlib import Path
from hashlib import sha256
from csv import DictReader
from difflib import SequenceMatcher


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def digest(data):
    return sha256(data).hexdigest()


def read_assembly(tag):
    j=Path("../join/drafts")/tag
    manuscript=(j/"pl-spheres.tex").read_bytes().splitlines(keepends=True)
    parts={}
    for row in DictReader((j/"pl-spheres.tsv").read_text().splitlines(),delimiter="\t"):
        part=row["part"]
        require(part not in parts,"duplicate assembly row")
        start,end=int(row["start"]),int(row["stop"])
        require(1<start<=end<=len(manuscript),"slice bounds")
        header=manuscript[start-2].decode().strip()
        require(header=="% ===== "+part+".tex =====","slice heading")
        raw=b"".join(manuscript[start-1:end])
        require(digest(raw)==row["edited"],"assembly slice "+part)
        parts[part]=raw
        d,name=part.split("/")
        if d not in ("core","low"):
            continue
        prefix={"core":Path("../core/drafts/04"),"low":Path("../low/drafts/a4")}[d]
        original=(prefix/(name+".tex")).read_bytes()
        require(digest(original)==row["original"],"mismatched source "+part)
        original=original.rstrip(b"\n")+b"\n"
        if original!=raw:
            require(part in {"core/evolution","core/comparison","core/estimates",
                             "core/limits","core/transfer","low/ancient",
                             "low/canonical","low/third"},"unexpected editing "+part)
        if part in ("low/sweep","low/tighten","low/regular","low/stress"):
            require(original==raw,"changed width")
            print(tag,part,start,end,digest(raw))
    for name in ("low/sweep","low/tighten","low/regular","low/stress",
                 "low/standard","low/cuts","low/third","low/persistence",
                 "low/canonical","core/evolution","core/comparison",
                 "core/limits","core/transfer"):
        require(name in parts and parts[name],"missing dependency "+name)
    require(b"through order seven" in parts["low/canonical"],"composition order")
    require(b"manifold has dimension two or three" in parts["core/evolution"],"dimension")
    print(tag,"parts",len(parts),digest(b"".join(manuscript)))
    return parts


if __name__=="__main__":
    a=read_assembly("01")
    b=read_assembly("02")
    require(set(a)==set(b),"part domains")
    changes=sorted(k for k in a if a[k]!=b[k])
    require(changes==["core/limits","join/front"],"unexpected new changes")
    for k in changes:
        x,y=a[k].splitlines(),b[k].splitlines()
        z=SequenceMatcher(None,x,y,autojunk=False)
        print(k,[(code,i+1,j,k0+1,l) for code,i,j,k0,l in z.get_opcodes()
                 if code!="equal"])
    require(b"product with the entire time-zero manifold" in b["core/limits"],"domain")
