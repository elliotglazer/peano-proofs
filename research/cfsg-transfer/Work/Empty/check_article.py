"""Check source references and a scratch build of empty.tex.

Run with the scratch directory as the only argument. Requires pypdf and
the public reading copies in this edition. The checks use no network.
"""

import hashlib
import os
from pathlib import Path
import re
import sys

import pypdf


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[3]
REVISION = "public-v1.41.0"
INPUTS_SHA256 = "27463427eca3cceaadcf24ad11cfd1434f2328d0453525ce7c8b91fb8deef88e"
SPEC_BLOB = "7d25048811c0aa79ea01f5c2bbb6818b59748e2d"
URL = "https://github.com/elliotglazer/peano-proofs/blob/"


def require(ok, text):
    if not ok:
        raise ValueError(text)


def reject(function, data, label):
    try:
        function(data)
    except ValueError:
        return
    raise ValueError("negative control survived: " + label)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def check_source(tex):
    labels = re.findall(r"\\label\{([^}]+)\}", tex)
    refs = re.findall(r"\\ref\{([^}]+)\}", tex)
    bib = re.findall(r"\\bibitem\{([^}]+)\}", tex)
    cites = re.findall(r"\\cite(?:\[[^\]]+\])?\{([^}]+)\}", tex)
    cites = [k for group in cites for k in group.split(",")]
    tags = re.findall(r"\\tag\{([^}]+)\}", tex)
    links = re.findall(r"\\href\{([^}]+)\}", tex)
    for description, group in [("label", labels), ("bibliography entry", bib),
                               ("display tag", tags), ("link", links)]:
        require(len(group) == len(set(group)), "repeated " + description)
    require(set(refs) <= set(labels), "unresolved reference")
    require(set(cites) == set(bib), "mismatch in bibliography")
    require(len(links) == len(bib) == 38, "incomplete bibliography")
    require(tex.count(r"\section{") == 18, "incomplete sections")
    require(tex.count(r"\begin{document}") == tex.count(r"\end{document}") == 1,
            "incomplete manuscript")
    require("](" not in tex and "??" not in tex, "unresolved markup")
    return links, len(labels), len(refs), len(cites), len(tags)


def parse_link(link):
    require(link.startswith(URL), "repository mismatch")
    revision, name = link[len(URL):].split("/", 1)
    require(re.fullmatch(r"[a-zA-Z0-9/_-]+\.(?:md|tex)", name) or
            name == "releases/cfsg-v2.0.0/cfsg.tex", "invalid file")
    require(revision == REVISION, "unexpected source revision")
    require(name == "releases/cfsg-v2.0.0/cfsg.tex" or
            name.startswith("research/cfsg-transfer/"), "unexpected file")
    return revision + ":" + name


def check_inputs(links):
    """Check the 38 public reading copies in citation order, with canonical LF."""
    manifest = []
    for link in links:
        key = parse_link(link)
        path = PROJECT
        for part in key.split(":", 1)[1].split("/"):
            require(part and part in os.listdir(path), "missing source " + key)
            path = path / part
            require(not path.is_symlink(), "symlink in " + key)
        require(path.is_file(), "missing source " + key)
        data = path.read_bytes().replace(b"\r\n", b"\n")
        require(data, "empty source " + key)
        oid = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        if key.endswith(":releases/cfsg-v2.0.0/cfsg.tex"):
            require(oid == SPEC_BLOB, "specification blob mismatch")
        manifest.append(key + " " + oid + " " + sha256(data) + "\n")
    value = sha256("".join(manifest).encode("ascii"))
    require(value == INPUTS_SHA256, "cited source manifest mismatch")
    return value


def check_log(log):
    for text in ("LaTeX Warning:", "undefined", "Overfull", "Underfull",
                 "Missing character:", "multiply defined", "LaTeX Error:"):
        require(text.casefold() not in log.casefold(), "log contains " + text)
    require("Output written on empty.xdv" in log, "incomplete log")


def check_pdf(path, links):
    reader = pypdf.PdfReader(path)
    require(reader.metadata.title == "Solvable local actions in quasithin groups",
            "PDF title")
    require(not reader.is_encrypted, "encrypted output")
    dests = reader.named_destinations
    fonts, found = set(), set()
    internal = 0
    for number, page in enumerate(reader.pages, 1):
        box = page.mediabox
        require(abs(float(box.width) - 595.28) < 0.1 and
                abs(float(box.height) - 841.89) < 0.1, "page size")
        content = page.extract_text()
        require(len(content.strip()) > 100, "empty page " + str(number))
        require("\ufffd" not in content and "??" not in content, "text extraction")
        for obj in page["/Resources"]["/Font"].values():
            font = obj.get_object()
            fonts.add(str(font["/BaseFont"]).split("+")[-1])
            require("/ToUnicode" in font, "missing font map")
            for child in font["/DescendantFonts"]:
                desc = child.get_object()["/FontDescriptor"]
                require(any(k in desc for k in ["/FontFile", "/FontFile2", "/FontFile3"]),
                        "unembedded font")
        for obj in page.get("/Annots", []):
            annot = obj.get_object()
            action = annot["/A"]
            if action["/S"] == "/URI":
                found.add(str(action["/URI"]))
            else:
                require(action["/S"] == "/GoTo" and action["/D"] in dests,
                        "PDF destination")
                internal += 1
    require(found == set(links), "PDF/source link mismatch")
    return len(reader.pages), len(fonts), len(found), internal


def main():
    require(len(sys.argv) == 2, "supply the scratch directory")
    scratch = Path(sys.argv[1])
    original = (HERE / "empty.tex").read_bytes()
    require((scratch / "empty.tex").read_bytes() == original, "scratch source mismatch")
    tex = original.decode("utf-8")
    links, labels, refs, cites, tags = check_source(tex)
    print(f"Source SHA-256 {sha256(original)}")
    print(f"Labels {labels}, references {refs}, citations {cites}, display tags {tags}")
    print(f"Pinned blobs {len(links)}, manifest SHA-256 {check_inputs(links)}")
    log = (scratch / "empty.log").read_text(encoding="utf-8")
    check_log(log)
    pages, fonts, urls, local = check_pdf(scratch / "empty.pdf", links)
    print(f"A4 pages {pages}, embedded fonts {fonts}, URLs {urls}, internal links {local}")
    reject(check_source, tex.replace(r"\ref{main}", r"\ref{missing}", 1), "reference")
    reject(check_source, tex + r"\tag{R1}", "duplicate display tag")
    reject(parse_link, links[0].replace(REVISION, "0" * 40), "revision")
    reject(check_log, log + "\nMissing character: x\n", "missing glyph")
    print("Negative controls rejected 4")


if __name__ == "__main__":
    main()
