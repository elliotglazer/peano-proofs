"""Check the private T12 handoff and its direct sources without running them."""
from hashlib import sha256
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MANIFEST = HERE / "SOURCES.sha256"
LINK = re.compile(r"\[([^\[\]\n]+)\]\(([^)\n]+)\)")
LINES = re.compile(r"L(\d+)(?:-L(\d+))?")


def file_id(path):
    return path.relative_to(ROOT).as_posix()


def source(path):
    return path.read_text(encoding="utf-8")


def inventory():
    local = {p for p in HERE.iterdir() if p.is_file() and
             p.suffix in {".md", ".py", ".tex", ".txt"}}
    paths = set(local)
    links = 0
    for p in sorted(local):
        if p.suffix != ".md":
            continue
        body = source(p)
        if body.count("$$") % 2 or body.count("$") % 2:
            raise ValueError(f"unpaired math delimiter in {file_id(p)}")
        for match in LINK.finditer(body):
            links += 1
            rel, _, anchor = match.group(2).partition("#")
            q = (p.parent / rel).resolve()
            file_id(q)  # Reject paths outside the project.
            if q.is_dir() and not anchor:
                continue
            if q != MANIFEST:
                if not q.is_file():
                    raise ValueError(f"missing target in {file_id(p)} at {rel}")
                paths.add(q)
            if anchor:
                lines = LINES.fullmatch(anchor)
                if not lines or not (1 <= int(lines[1]) <= int(lines[2] or lines[1])
                                     <= len(source(q).splitlines())):
                    raise ValueError(f"line range {anchor} in {file_id(q)}")
    out = {}
    for path in sorted(paths, key=file_id):
        data = path.read_bytes().replace(b"\r\n", b"\n")
        out[file_id(path)] = sha256(data).hexdigest()
    return out, len(local), links


def changes(a, b):
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def main():
    result, n, links = inventory()
    rows = [v + "  " + k + "\n" for k, v in result.items()]
    data = "".join(rows)
    if sys.argv[1:] == ["--record"]:
        MANIFEST.write_text(data, encoding="utf-8", newline="\n")
    elif sys.argv[1:]:
        raise ValueError("pass --record to save a new inventory")
    saved = source(MANIFEST)
    if data != saved:
        old = {k: v for v, k in (line.split("  ", 1) for line in saved.splitlines())}
        for key in changes(old, result):
            print("REVIEW", key)
        raise ValueError("the inventory changed")
    key = file_id(HERE / "15-Selection.md")
    if changes(result, {**result, key: "0" * 64}) != [key]:
        raise AssertionError("an altered record was not detected")
    print("PASS", n, "local files,", len(result) - n, "other inputs,",
          links, "links, one altered record rejected")
    print("SOURCES.sha256", sha256(data.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
