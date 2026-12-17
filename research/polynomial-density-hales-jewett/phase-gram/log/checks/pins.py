"""Check recorded snapshots and citation coordinates, locally and offline."""
from pathlib import Path
from hashlib import sha256
import csv
import re


def read(name):
    return Path(name).read_text()


def digest(name):
    return sha256(Path(name).read_bytes()).hexdigest()


def rows(name):
    with Path(name).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


source_files = read("checks/sources.sha256").splitlines()
for row in source_files:
    h, f = row.split("  ", 1)
    assert digest(f) == h, f
print("pinned antecedents and application snapshots", len(source_files))
r37 = read("../../higher-root/drafts/08/polynomial.tex")
r38 = read("../../phase-root/drafts/04/pairs.tex")
for paper, filenames in [
    (r37, ["../../higher-bias/phases.tex", "../../higher-root/tables.tex"]),
    (r38, ["../gram.tex", "../quadratic.tex", "../../phase-bias/bias.tex",
           "../../phase-walsh/density.tex", "../../phase-walsh/cut.tex"]),
]:
    for filename in filenames:
        source = read(filename)
        assert paper.count(source) == 1
        print("one exact inclusion", filename, paper[:paper.index(source)].count("\n")+1)
nums = {r["label"]: r for r in rows("../../phase-root/log/pairs.tsv")}
r38lines = r38.splitlines()
# Check the two contributions at their own assembly positions, allowing only
# conversion of R38 source labels to their printed numbers in \cite[...].
for book, version, filename in [("gaps", "01", "direct.tex"),
                                ("fifths", "02", "tail.tex")]:
    base = Path("../../phase-root/log/drafts") / version / book
    manuscript = base / (book + ".tex")
    key = "phase-gram/log/" + filename
    target = [r for r in rows(base / "lines.tsv") if r["path"] == key]
    assert len(target) == 1
    part = target[0]
    start, end = int(part["first"]), int(part["last"])
    source = read(filename).rstrip()
    assert source == read("drafts/04/"+filename).rstrip()
    citation_rows = []

    def convert(match):
        def code(m):
            label = m.group()
            r = nums[label]
            assert r["article"] == "pairs"
            assert "\\label{" + label + "}" in r38lines[int(r["line"])-1]
            citation_rows.append((label, r["print_number"], r["page"]))
            return r["print_number"]
        return re.sub(r"[a-z][a-z0-9]*:[a-z0-9-]+", code, match.group())

    transformed = re.sub(r"\\cite\[[^]]+\]\{R38\}", convert, source)
    assert transformed == "\n".join(read(manuscript).splitlines()[start-1:end])
    choices = [r for r in rows(base / "readings.tsv") if r["path"] == key]
    assert citation_rows == [(r["label"],r["number"],r["page"]) for r in choices]
    print(book, version, digest(manuscript), "lines", start, end,
          "R38 readings", len(choices))
    for label, number, page in citation_rows:
        print(label, number, page)

