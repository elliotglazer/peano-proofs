"""Optional read-only archive checks. Use --pdf with pypdf, --ps with a local PS TeX."""
from hashlib import sha256
from pathlib import Path
from argparse import ArgumentParser
import re
import platform
import subprocess
import sys

here = Path(__file__).resolve().parents[1]
ps_hash = "a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1"
editions = {"coefficients": ("04", 7), "tower": ("et04", 13)}
ps_uri = ("https://github.com/elliotglazer/peano-proofs/blob/"
          "61c65a27139ab76a55582056ee75f876c21ca669/releases/v1.23.0/schanuel.tex")


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def ps(path):
    need(digest(path) == ps_hash, "PS edition mismatch")
    section = sub = 0
    subs = {}
    for line in path.read_text().splitlines():
        if line.startswith(r"\section{"):
            section, sub = section + 1, 0
        elif line.startswith(r"\subsection{"):
            sub += 1
            subs[(section, sub)] = line
    refs = set()
    for name in editions:
        text = (here / (name + ".tex")).read_text()
        for match in re.findall(r"\\S(?:\\S)?(\d+)\.(\d+)", text):
            key = tuple(map(int, match))
            if key[0] >= 9:
                need(key in subs, key)
                refs.add(key)
    print("PS", ps_hash, "named subsection starts", len(refs))


def pdf(name, count):
    import pypdf
    path = here / (name + ".pdf")
    reader = pypdf.PdfReader(path)
    need(len(reader.pages) == count, name)
    internal = 0
    urls = []
    for page in reader.pages:
        need(bool(page.get_contents().get_data()), "empty page")
        for ann in page.get("/Annots", []):
            annotation = ann.get_object()
            action = annotation.get("/A")
            if action is None:
                continue
            act = action.get_object()
            if "/URI" in act:
                urls.append(str(act["/URI"]))
            elif "/D" in act:
                key = str(act["/D"])
                need(key in reader.named_destinations, key)
                internal += 1
    need(urls and set(urls) == {ps_uri}, urls)
    need(internal > 0, internal)
    print(name, digest(path), len(reader.pages), "pages,", internal, "internal links,",
          "pypdf", pypdf.__version__)


def source(name, snapshot):
    source = here / (name + ".tex")
    for ext in ("tex", "pdf"):
        path = here / f"{name}.{ext}"
        need(path.read_bytes() == (here / "drafts" / snapshot / path.name).read_bytes(),
             f"snapshot mismatch {path.name}")
    tex = source.read_text()
    labels = re.findall(r"\\label\{([^}]+)\}", tex)
    refs = re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", tex)
    need(len(labels) == len(set(labels)), "duplicate label")
    need(set(refs) <= set(labels), set(refs) - set(labels))
    bib = re.findall(r"\\bibitem\[[^]]*\]\{([^}]+)\}", tex)
    cites = set(sum((x.split(",") for x in re.findall(r"\\cite\{([^}]+)\}", tex)), []))
    need(cites == set(bib), "citation mismatch")
    need(ps_uri in tex, "missing pinned PS text")
    log = (here / "drafts" / snapshot / (name + ".log")).read_text()
    for flag in ("Undefined control sequence", "undefined on input line", "Missing character",
                 "Overfull", "Underfull", "multiply defined", "LaTeX Error"):
        need(flag not in log, flag)
    print(name, digest(source), len(labels), "labels,", len(refs), "references")


def agreement():
    ledger = (here / "checks/ledger.md").read_text()
    inputs = [
        "coefficients.tex", "tower.tex", "../proof/oddzeta.tex",
        "../proof/drafts/oz5/oddzeta.tex", "../bounds/checks/ledger.md",
        "../proof/checks/ledger.md", "../proof/checks/uniformity.md",
        "../bounds/SHA256SUMS"
    ]
    for path in inputs:
        need(digest(here / path) in ledger, path)
    need(ps_hash in ledger, "PS name")
    need(digest(here / "coefficients.tex") in (here / "tower.tex").read_text(),
         "ET cites wrong CG")
    print("ledger hash references", len(inputs), "and PS")
    files = sorted(here.rglob("*.md"))
    links = 0
    for path in files:
        for dst in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if dst.startswith("https://"):
                continue
            need((path.parent / dst.split("#",1)[0]).exists(), (path.name, dst))
            links += 1
    print("relative links", links, "in", len(files), "Markdown files")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--ps", type=Path)
    parser.add_argument("--pdf", action="store_true")
    opts = parser.parse_args()
    print("Python", platform.python_version())
    if opts.ps is not None:
        ps(opts.ps)
    for name, (version, count) in editions.items():
        source(name, version)
        if opts.pdf:
            pdf(name, count)
    data = subprocess.check_output([sys.executable, str(here / "checks/subset.py")])
    old = (here / "checks/subset.txt").read_bytes()
    need(data.splitlines()[1:] == old.splitlines()[1:], "subset diagnostics")
    print("subset replay agrees")
    agreement()

