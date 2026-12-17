"""Read-only comparison of C04 and A4 with joined draft 01. Python 3."""
from pathlib import Path
import csv
import difflib
import hashlib
import sys


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(data):
    return hashlib.sha256(data).hexdigest()


here = Path(__file__).resolve().parent
base = here.parent.parent
joined = base / "join/drafts/01"
old = {"core": base / "core/drafts/04", "low": base / "low/drafts/a4"}
pins = {
    joined: "b152c38188115f665ff4cf5a40b3fae2b1c65f93c04c2bf8454acfdd9ea98260",
    old["core"]: "a28bf8850a5f7bb0fa932fc3f906ec9a2ca1fe1b6ef0beddfc5d0a4367083bf8",
    old["low"]: "bd5fed2a278bfa388ea49267f629bdb0a2bedfdc848ef52577c8d3b7071d006a",
    here.parent: "2b64d9afe43f8387f23b77cac72319da4d678ecff11a3849b4efe4173774c63c",
}
for directory, pin in pins.items():
    index = (directory / "SHA256SUMS").read_bytes()
    check(digest(index) == pin, "manifest " + directory.name)
    for line in index.decode().splitlines():
        sha, name = line.split("  ", 1)
        check(digest((directory / name).read_bytes()) == sha, "source " + name)
paper = (joined / "pl-spheres.tex").read_bytes().splitlines(keepends=True)
rows = list(csv.DictReader((joined / "pl-spheres.tsv").read_text().splitlines(),
                           delimiter="\t"))
parts = [row["part"] for row in rows]
check(len(set(parts)) == len(parts), "duplicate part")
print("Manifest roots and contents OK. Verified joined ranges", len(parts))
target = set("coding evolution comparison estimates limits".split())
origins = []
changed = []
for row in rows:
    name = row["part"]
    group, file = name.split("/")
    a, b = int(row["start"]), int(row["stop"])
    check(2 <= a <= b <= len(paper), name)
    check(paper[a-2] == ("% ===== " + name + ".tex =====\n").encode(), name)
    body = b"".join(paper[a-1:b])
    check(digest(body) == row["edited"], "edited " + name)
    if group not in old:
        continue
    raw = (old[group] / (file + ".tex")).read_bytes()
    check(digest(raw) == row["original"], "origin " + name)
    origins.append(name)
    before = raw.decode().rstrip("\n").splitlines()
    after = body.decode().rstrip("\n").splitlines()
    diff = difflib.SequenceMatcher(None, before, after, autojunk=False)
    runs = [op for op in diff.get_opcodes() if op[0] != "equal"]
    if runs:
        changed.append(name)
    print(name, a, b, len(runs))
    for kind, u, v, s, t in runs:
        left = f"{u+1}-{v}" if v > u else f"before-{u+1}"
        right = f"{s+a}-{t+a-1}" if t > s else f"before-{s+a}"
        print(" ", kind, "old", left, "joined", right)
        if "--show" in sys.argv:
            print(*["- " + x for x in before[u:v]], sep="\n")
            print(*["+ " + x for x in after[s:t]], sep="\n")
check(all("core/" + file in origins for file in target), "core entries")
print("C04 and A4 originals checked", len(origins))
print("Text changes apart from terminal newline handling", *changed)

