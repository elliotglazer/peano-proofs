#!/usr/bin/env python3
"""Replay preserved PL4 draft assemblies. Python 3.9+, no network or packages.

Output is a tab-separated source map of the self-contained TeX drafts.
The active release is assembled separately by combine.py.
"""

from hashlib import sha256
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DRAFTS = ROOT / "drafts"
MARKER = re.compile(r"^% ===== ([a-z0-9-]+\.tex) =====\n", re.M)
LAYOUT = re.compile(r"(?:[ag][0-9]+|review-01)")
NAME = re.compile(r"[A-Za-z0-9_-]+\.(?:py|tex|md)")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def reject(reason, call):
    try:
        call()
    except ValueError as err:
        require(str(err) == reason, ("unexpected failure", str(err)))
    else:
        raise ValueError("bad control accepted")


def digest(data):
    return sha256(data).hexdigest()


def verify(path, expected):
    data = path.read_bytes()
    require(digest(data) == expected, "digest for " + str(path))
    return data


def record(line, folder):
    m = re.fullmatch(r"([0-9a-f]{64})  drafts/([^/]+)/([^/]+)", line)
    require(m is not None, "malformed manifest")
    expected, prefix, name = m.groups()
    require(prefix == folder and NAME.fullmatch(name), "path mismatch")
    path = DRAFTS / folder / name
    require(DRAFTS in path.resolve().parents, "outside drafts")
    return path, expected


def manifests():
    seen = set()
    for file in sorted(HERE.glob("*-manifest.txt")):
        key = file.name[:-len("-manifest.txt")]
        if not LAYOUT.fullmatch(key):
            continue
        rows = file.read_text(encoding="utf8").splitlines()
        require(rows, "empty manifest")
        for row in rows:
            path, expected = record(row, key)
            require(path not in seen, "duplicate entry")
            seen.add(path)
            verify(path, expected)
    return seen


def snapshot_index(paths):
    order = {}
    for p in paths:
        folder = p.parent.name
        if folder == "review-01" and p.suffix == ".tex":
            order[p] = (p.name, 100, str(p))
        if folder.startswith("g") and p.suffix == ".tex":
            order[p] = (p.name, int(folder[1:]), str(p))
    for p in (DRAFTS / "cloud").glob("[0-9][0-9]-cloud-*.tex"):
        require(DRAFTS in p.resolve().parents, "cloud path")
        order[p] = (p.name[3:], int(p.name[:2]), str(p))
    result = {}
    for path, (name, _, _) in sorted(order.items(), key=lambda i: i[1]):
        data = path.read_bytes()
        normalized = data.decode("utf8").rstrip() + "\n"
        result.setdefault((name, normalized), (path, digest(data)))
    return result


def parse(text):
    marks = list(MARKER.finditer(text))
    require(marks and marks[0].start() == 0, "first marker")
    names = [m[1] for m in marks]
    require(len(names) == len(set(names)), "duplicate module")
    require(names[0] == "preamble.tex" and names[-1] == "references.tex",
            "bookends")
    rows = []
    for i, m in enumerate(marks):
        name = m[1]
        end = len(text) if i + 1 == len(marks) else marks[i + 1].start()
        body = text[m.end():end]
        suffix = "\n"
        if name == "preamble.tex":
            suffix = "\n\\begin{document}\n\n"
        elif name == "references.tex":
            suffix = "\n\\end{document}\n"
        require(body.endswith(suffix), "document assembly")
        source = body[:-len(suffix)]
        first = text.count("\n", 0, m.end()) + 1
        last = first + source.count("\n") - 1
        rows.append((name, first, last, source, suffix))
    return rows


def replay(path, candidates):
    data = path.read_bytes()
    rows = parse(data.decode("utf8"))
    payload, output = [], []
    for name, first, last, source, suffix in rows:
        pair = candidates.get((name, source))
        require(pair is not None, "missing module for " + str(path) + " " + name)
        file, expected = pair
        item = verify(file, expected).decode("utf8").rstrip() + "\n"
        payload.extend(("% ===== " + name + " =====\n", item, suffix))
        output.append((path.parent.name, digest(data), str(first), str(last),
                       name, str(file.relative_to(ROOT).as_posix()), expected))
    require("".join(payload).encode("utf8") == data, "assembly mismatch")
    return output


def main():
    known = manifests()
    candidates = snapshot_index(known)
    drafts = sorted(DRAFTS.glob("a[0-9]*/pl4.tex"),
                    key=lambda p: int(p.parent.name[1:]))
    require(drafts and all(p in known for p in drafts), "assembly inventory")
    reject("malformed manifest", lambda: record("0" * 64 + "  drafts/g0/../x", "g0"))
    reject("path mismatch", lambda: record("0" * 64 + "  drafts/g0/front.tex", "g1"))
    sample = drafts[0].read_text(encoding="utf8")
    reject("duplicate module", lambda: parse(sample + "% ===== front.tex =====\n"))
    reject("document assembly", lambda: parse(sample[:-2]))
    output = []
    for item in drafts:
        output.extend(replay(item, candidates))
    print("assembly\tassembly_sha256\tfirst\tlast\tmodule\tsnapshot\tsnapshot_sha256")
    for row in output:
        print("\t".join(row))


if __name__ == "__main__":
    main()

