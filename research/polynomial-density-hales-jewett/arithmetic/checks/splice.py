"""Check embedded source hashes for additive drafts 04--06, no sibling sources needed."""
import csv
import hashlib
from pathlib import Path
import re

base = Path(__file__).resolve().parents[1]


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def audit(name):
    p = base / "drafts" / name
    rows = list(csv.DictReader((p / "paired.tsv").open(), delimiter="\t"))
    text = (p / "paired.tex").read_bytes()
    full = text.splitlines(keepends=True)
    check(len(rows) == 11 and rows[0]["part"] == "paired.tex", "input list")
    last = 0
    source = []
    parts = {}
    for row in rows[1:]:
        lo, hi = int(row["start"]) - 1, int(row["stop"])
        title = row["part"]
        check(last < lo < hi <= len(full), title)
        check(full[lo - 1] == ("% ===== " + title + " =====\n").encode(), title)
        body = b"".join(full[lo:hi])
        check(digest(body) == row["sha256"], title)
        check(title not in parts, title)
        parts[title] = body
        source.extend(full[last:lo-1])
        source.append(("\\input{" + title[:-4] + "}\n").encode())
        last = hi
    source.extend(full[last:])
    wrapper = b"".join(source)
    check(digest(wrapper) == rows[0]["sha256"], "wrapper")
    filename = base / ("paired.tex" if name == "06" else "notes/drivers/paired-05.tex")
    check(wrapper == filename.read_bytes(), "driver")
    labels = re.findall(rb"\\label\{([^}]+)\}", text)
    refs = re.findall(rb"\\(?:eqref|ref)\{([^}]+)\}", text)
    check(len(labels) == len(set(labels)) and set(refs) <= set(labels), "references")
    citations = set(re.findall(rb"\\cite\{([^}]+)\}", text))
    bib = set(re.findall(rb"\\bibitem\[[^]]+\]\{([^}]+)\}", text))
    check(citations == bib and len(bib) == (2 if name == "06" else 0), "bibliography")
    print(name, digest(text), len(parts), "parts", len(labels), "labels", len(refs), "references")
    return parts


old, middle, new = [audit(k) for k in ("04", "05", "06")]
check(new == middle, "05 to 06 content drift")
changed = sorted(k for k in new if old[k] != new[k])
check(changed == ["../arrays/application.tex", "../arrays/waves.tex"], "unexpected source changes")
print("04 to 05", ", ".join(changed))
print("05 to 06 wrapper only")

