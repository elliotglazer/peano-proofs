"""TG-PC08. Compare the pinned Palomar source table and every deposited rights file."""
from hashlib import sha256
from pathlib import Path
from argparse import ArgumentParser

parser = ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path, help="local tree of Palomar bfc85f92f9b4bb369dd488316342444b3da4a666")
src = parser.parse_args().source.resolve()
local = Path(__file__).resolve().parents[3]/"sources"
data = (local/"palomar.tsv").read_bytes()
rows = data.decode("utf-8").splitlines()
if rows.pop(0)!="sha256\tpath" or len(rows)!=33:
    raise ValueError("table shape")
seen = set()
for row in rows:
    code, name = row.split("\t")
    path = Path(name)
    if name in seen or path.is_absolute() or ".." in path.parts:
        raise ValueError(name)
    seen.add(name)
    if sha256((src/path).read_bytes()).hexdigest()!=code:
        raise ValueError(name)
print("Palomar table",sha256(data).hexdigest(),len(seen),"matches")
need = set(["LICENSE","NOTICE"]+["THIRD_PARTY/"+s for s in
    ("Reams-LICENSE","Reams-NOTICE","Hubbard-LICENSE","Hubbard-NOTICE",
     "OpenAI-LICENSE","Artin-MIT.txt")])
dest = local/"palomar"
if set(p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file())!=need:
    raise ValueError("rights file inventory")
for f in sorted(need):
    contents = (dest/f).read_bytes()
    if contents != (src/f).read_bytes():
        raise ValueError(f)
    print(sha256(contents).hexdigest(),f)
print("all source comparisons passed")
