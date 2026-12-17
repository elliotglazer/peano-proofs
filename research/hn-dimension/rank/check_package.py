"""Check the source retention, TeX numbering and PDF links of the 24-page local proposal.

Usage: python3 check_package.py [path_to_Astra_hadwiger-nelson] [path_to_double.pdf]
Requires pypdf, and reads .aux and .log next to the Tectonic .pdf.
"""
from collections import Counter
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
import re
import sys
from pypdf import PdfReader


def check(test, name):
    if not test:
        raise ValueError(name)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def source(root):
    baseline = root / "releases/v1.21.0/double.tex"
    check(digest(baseline) == "78e76bcd5abf9360fadc55a80f6eea899f4b11fc46824b24aed4689a7ab6918c", "baseline")
    old = baseline.read_text(encoding="utf-8")
    new = Path("double.tex").read_text(encoding="utf-8")
    patch = "".join(unified_diff(old.splitlines(True), new.splitlines(True), "a/double.tex", "b/double.tex"))
    check(patch == Path("cor18.patch").read_text(encoding="utf-8"), "patch")
    check(Path("cor18.tex").read_text(encoding="utf-8") in new, "insertion")
    check(new.splitlines()[:48] == old.splitlines()[:48], "title and abstract")
    check(new.splitlines()[49:923] == old.splitlines()[49:923], "Thm 1 through Cor 17")
    check(old.splitlines()[924:940] == new.splitlines()[1025:1041], "original bibliography")
    defs = re.findall(r"\\label\{([^}]+)\}", new)
    refs = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", new)
    check(len(defs) == len(set(defs)) and set(refs) <= set(defs), "cross references")
    items = re.findall(r"\\bibitem\{([^}]+)\}", new)
    cites = [key for names in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", new)
             for key in names.split(",")]
    check(len(items) == len(set(items)) == 10 and set(cites) == set(items), "bibliography")
    print("H18-P1  baseline, insertion and patch match. Lines 50-923 retained.")
    print("H18-P2  labels=%d  ref/eqref=%d  bibliography=%d  citations=%d" %
          (len(defs), len(refs), len(items), len(cites)))
    urls = re.findall(r"\\href\{([^}]+)\}", new)
    prefix = "https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/"
    for u in urls:
        if u.startswith(prefix):
            check((root / u[len(prefix):]).is_file(), "missing local target: " + u)
        else:
            check(u == "https://doi.org/10.4171/JEMS/236", "unexpected citation target")
    return set(urls)


def pdf(path, urls):
    log = path.with_suffix(".log").read_text(encoding="utf-8")
    for warning in ("undefined", "multiply defined", "Overfull", "Underfull", "Missing character"):
        check(warning not in log, "log: " + warning)
    aux = path.with_suffix(".aux").read_text(encoding="utf-8")
    number = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux))
    check({k: number[k] for k in ("five", "uniform", "dimension", "matrix", "all", "spherical", "seven")}
          == {"five": "2", "uniform": "17", "dimension": "18", "matrix": "26",
              "all": "10", "spherical": "10.2", "seven": "10.3"}, "aux counters")
    reader = PdfReader(path)
    dest = reader.named_destinations
    pages = {key: reader.get_destination_page_number(value)+1 for key, value in dest.items()}
    check(len(reader.pages) == 24 and all(1 <= v <= 24 for v in pages.values()), "pages")
    positions = {"theorem.2": 1, "equation.10.26": 21, "theorem.17": 22,
                 "theorem.18": 22, "subsection.10.2": 23, "subsection.10.3": 24,
                 "cite.HL": 24, "cite.OV": 24}
    for key, page in positions.items():
        check(pages[key] == page, "page of " + key)
    names = Counter()
    uris = Counter()
    for p in reader.pages:
        for item in p.get("/Annots", []):
            ann = item.get_object()
            check(ann["/Subtype"] == "/Link", "non-link annotation")
            action = ann["/A"]
            if action["/S"] == "/GoTo":
                check(action["/D"] in dest, "unresolved PDF destination")
                names[action["/D"]] += 1
            else:
                check(action["/S"] == "/URI", "unexpected action")
                uris[action["/URI"]] += 1
    check(set(uris) == urls and set(positions) <= set(names), "link targets")
    print("H18-P3  equations and counters verified. Pages=%d  destinations=%d" %
          (len(reader.pages), len(dest)))
    print("H18-P4  internal=%d  external=%d  distinct URLs=%d. All targets match." %
          (sum(names.values()), sum(uris.values()), len(uris)))


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv)>1 else Path("../../sources/astra/hadwiger-nelson")
    path = Path(sys.argv[2]) if len(sys.argv)>2 else Path("build/double.pdf")
    pdf(path, source(root))
