"""Check each linked Lean source range against its pinned Git object."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys

pin = "8da081f38942c3b2b4930ac863f772106d6ef9d8"
home = Path(__file__).resolve().parent
repo = Path(sys.argv[1]) if len(sys.argv)>1 else home/"../../tauceti"
def git(*args):
    return subprocess.check_output(["git","-C",str(repo),*args],text=True).strip()

if git("rev-parse","HEAD")!=pin:
    raise ValueError("different revision")
pattern = r"https://github.com/TauCetiProject/TauCeti/blob/([a-f0-9]{40})/(TauCeti/[^#)]+\.lean)#L(\d+)-L(\d+)"
text = (home/"README.md").read_text()
matches = re.findall(pattern,text)
if not matches or len(matches)!=text.count("https://github.com/TauCetiProject/TauCeti/blob/"):
    raise ValueError("missed a source link")
paths = {}
for revision,path,first,last in matches:
    if revision!=pin:
        raise ValueError("revision mismatch in link")
    paths.setdefault(path,set()).add((int(first),int(last)))

objects = {}
for line in git("ls-tree","-r",pin,"--",*sorted(paths)).splitlines():
    meta,name = line.split("\t")
    objects[name]=meta.split()[-1]
print("path\tgit_blob\tsha256\tline_ranges")
for path,intervals in sorted(paths.items()):
    data = (repo/path).read_bytes()
    sha1 = hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    if objects[path]!=sha1:
        raise ValueError(f"working copy mismatch in {path}")
    count = len(data.splitlines())
    if not all(1<=a<=b<=count for a,b in intervals):
        raise ValueError(f"line range outside {path} of {count} lines")
    label=",".join(f"{a}-{b}" for a,b in sorted(intervals))
    print(path,sha1,hashlib.sha256(data).hexdigest(),label,sep="\t")
