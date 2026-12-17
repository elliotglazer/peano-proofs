"""Read generated TeX/log/PDF triples. Optional diagnostics, pypdf 6.21.4."""
from hashlib import sha256
from pathlib import Path
import re
import sys

from pypdf import PdfReader


def inspect_triple(tex):
    pdf = tex.with_suffix(".pdf")
    log = tex.with_suffix(".log")
    text = tex.read_text()
    data = PdfReader(pdf)
    locations = data.named_destinations
    links = [x.get_object()["/A"] for page in data.pages
             for x in page.get("/Annots", []) if "/A" in x.get_object()]
    targets = [link["/D"] for link in links if link["/S"] == "/GoTo"]
    for target in targets:
        assert target in locations, target
        page = data.get_destination_page_number(locations[target])
        assert 0 <= page < len(data.pages), (target, page)
    names = re.findall(r"\\label\{([^}]+)\}", text)
    refs = re.findall(r"\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}", text)
    assert len(names) == len(set(names))
    assert not set(refs) - set(names)
    issues = re.findall(
        r"^.*(?:overfull|underfull|warning|unresolved|undefined|multiply defined).*$",
        log.read_text(errors="replace"), re.M | re.I)
    # Package metadata contains the descriptive phrase info/warning/error.
    issues = [line for line in issues if not line.startswith("Package: infwarerr ")]
    assert not issues, issues
    print(tex.name, len(data.pages), "pages", len(locations), "destinations",
          len(targets), "internal links", len(links)-len(targets), "other links")
    print(len(names), "labels", len(refs), "references", "no listed issues")
    print(tex.name, sha256(tex.read_bytes()).hexdigest())
    print(pdf.name, sha256(pdf.read_bytes()).hexdigest())


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("run without optimization")
    for name in sys.argv[1:]:
        inspect_triple(Path(name))
