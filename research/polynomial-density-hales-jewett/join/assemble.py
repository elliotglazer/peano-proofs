"""Assemble the ordered-square paper from the preserved research parts."""
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
PIECES = []
MANIFEST = []
REVISIONS = []


def read(name):
    raw = (ROOT / name).read_bytes()
    MANIFEST.append((name, sha256(raw).hexdigest()))
    return raw.decode("utf8")


def once(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new)


def part(name, body=None):
    if body is None:
        body = read(name)
    body = "\n".join(line.rstrip() for line in body.strip().splitlines())
    PIECES.append((name, body))


def assemble():
    p = read("price/integrated.tex")
    macro = read("arrays/bernoulli.tex")
    m = macro[macro.index(r"\newcommand{\arE}"):macro.index(r"\setlength")]
    pre = p[:p.index(r"\title")].replace(
        r"\documentclass[11pt]{amsart}",
        r"\documentclass[11pt,letterpaper,oneside,reqno]{amsart}"
    ).replace(
        r"\usepackage[margin=1.1in]{geometry}",
        r"\usepackage[letterpaper,textwidth=6.31in,textheight=8.94in,headheight=23pt,headsep=15pt,footskip=30pt,centering]{geometry}"
    ).replace("hidelinks", "colorlinks=true,allcolors=blue")
    part("preamble", pre + m)
    part("join/open.tex")
    base = p[p.index(r"\begin{theorem}\label{th:main}"):p.index(r"\input{cubes.tex}")]
    base = base[:base.index(r"\noindent" + "\nSections 8--9")] + base[base.index("The complex two-point method"):]
    base = base[:base.index("The density estimate does not establish")].rstrip() + "\n\n" + base[base.index("For a finite probability space $V$"):]
    part("price/integrated.tex (first estimates)", base)
    assert read("root/cubes.tex") == read("price/cubes.tex")
    part("root/cubes.tex")
    part("price/switches.tex")
    part("arithmetic/probability.tex")
    hierarchy = read("price/hierarchy.tex")
    hierarchy = once(hierarchy, r"""We do not here prove recurrence
for this new system. In particular this reduction alone does
not prove the assertion for all positive densities.""", r"""The extremal argument of
\S\ref{ph:extremesection} will specialize this reduction to a
system with additional properties.""")
    hierarchy = once(hierarchy, r"""Passing to arbitrary additive edits or
proving recurrence in the binary system remains a separate task.""",
                     r"""We work directly with the binary edits in
\S\ref{bx:sep}.""")
    hierarchy = once(hierarchy, r"""of number formulas for this reduction
when a subsequent contradiction yields an arithmetic conclusion.
They do not assert a PA proof of an additional unproved
recurrence statement.""", r"""of number formulas for this reduction
in the subsequent contradiction.""")
    part("price/hierarchy.tex", hierarchy)
    part("price/extreme.tex")
    part("root/plateau.tex")
    for title in ("waves", "statement", "law", "frequency", "invariance",
                  "ray", "mixture", "arithmetic"):
        name = "arrays/b-" + title + ".tex"
        t = read(name)
        if title == "waves":
            t = once(t, r"""The argument uses the statistic of HJ-O, Appendix G.2, equation
(G.4), and the inverse method of HJ-H, Sections 50.1--2.
The source keys are in the accompanying research inventory.""",
                     r"""The argument uses the statistic of \cite[Appendix G.2, (G.4)]{Al}
and the inverse method of \cite[\S\S50.1--2]{Reduction}.""")
        if title == "law":
            t = once(t, r"HJ-H, \S17.2", r"\cite[\S17.2]{Reduction}")
            t = once(t, r"\tag{1}\label{arb:box}", r"\tag{R1}\label{arb:box}")
            t = once(t, "probability in (1)", r"probability in \eqref{arb:box}")
        if title == "arithmetic":
            t = once(t, " In (1)\n", " In \\eqref{arb:box}\n")
        part(name, t)
    part("rank-recurrence/binary.tex")
    part("bridge/short.tex")
    part("moments/binary.tex")
    part("join/finish.tex")
    part("join/consequences.tex")
    bib = p[p.index(r"\begin{thebibliography}"):]
    bib = once(bib, "{version 1},\nLemma~1.3.", "{version 1}.")
    part("bibliography", bib)


def write_assembly(folder):
    folder.mkdir(parents=True, exist_ok=True)
    text = ""
    table = ["Source part\tFirst line\tLast line\tSHA-256 of section with final newline"]
    for title, body in PIECES:
        first = text.count("\n") + 1
        text += body + "\n"
        digest = sha256((body + "\n").encode()).hexdigest()
        table.append("\t".join([title, str(first), str(text.count("\n")), digest]))
        text += "\n"
    (folder / "ordered-squares.tex").write_text(text.rstrip() + "\n")
    (folder / "ordered-squares.tsv").write_text("\n".join(table) + "\n")
    (folder / "inputs.txt").write_text("".join(
        h + "  " + path + "\n" for path, h in sorted(set(MANIFEST))))


if __name__ == "__main__":
    assemble()
    write_assembly(Path(sys.argv[1]))

