"""Read-only checks of the OZ5 package. Optional PDF check needs pypdf."""
import argparse
import csv
import hashlib
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
BOUNDS = ROOT.parent / "bounds"
OZ5 = "53ffa67103b5341fdd4283236723551f2eb6884b77a80d92a371863e3ae672a7"


def require(condition, message):
    if not condition:
        raise ValueError(str(message))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def assemblies():
    for k in range(2, 6):
        ed = ROOT / "drafts" / ("oz%d" % k)
        entries = [x.split() for x in (ed / "assembly.txt").read_text().splitlines()]
        require(len(entries) == 12 and entries[-1][1] == "oddzeta.tex", ed)
        parts = []
        for check, name in entries[:-1]:
            if name.startswith("../bounds/"):
                candidates = [BOUNDS / "drafts" / ("%02d" % k) / Path(name).name]
            else:
                candidates = [ROOT / "drafts" / ("oz%d" % i) / name
                              for i in range(k, 0, -1)] + [ROOT / name]
            if k == 5:
                require(digest((ROOT / name).read_bytes()) == check, name)
            for path in candidates:
                if path.is_file() and digest(path.read_bytes()) == check:
                    parts.append(path.read_bytes().rstrip() + b"\n")
                    break
            else:
                raise ValueError("module not found in retained versions " + name)
        assembled = b"\n".join(parts)
        require(digest(assembled) == entries[-1][0], ed)
        require(assembled == (ed / "oddzeta.tex").read_bytes(), ed)
        if k == 5:
            require(digest(assembled) == OZ5, "different OZ5")
            require(assembled == (ROOT / "oddzeta.tex").read_bytes(), "active TeX")
        tex = assembled.decode("utf-8")
        labels = re.findall(r"\\label\{([^}]+)\}", tex)
        refs = re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", tex)
        bib = re.findall(r"\\bibitem(?:\[[^]]*\])?\{([^}]+)\}", tex)
        cites = re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}", tex)
        keys = {k for group in cites for k in group.split(",")}
        require(set(refs) <= set(labels) and len(labels) == len(set(labels)), ed)
        require(keys == set(bib) and len(keys) == len(bib), ed)
        print("OZ%d" % k, digest(assembled), len(labels), "labels",
              len(refs), "references", len(keys), "bibliography keys")


def source_index():
    by_url = {}
    with (ROOT / "checks" / "sources.tsv").open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            path = row["path"].replace("./", "", 1).rstrip("/")
            url = "/".join(["https://github.com", row["repository"], row["type"],
                            row["commit"], path]).rstrip("/")
            by_url[url] = row
    return by_url


def anchor(fragment, lines, target):
    if fragment:
        m = re.fullmatch(r"L(\d+)(?:-L(\d+))?", fragment)
        require(m and 1 <= int(m[1]) <= int(m[2] or m[1]) <= int(lines), target)


def links(index):
    local = other = 0
    for directory in (ROOT, BOUNDS):
        for p in sorted(directory.rglob("*.md")):
            prose = re.sub(r"\x60[^\x60]*\x60", "", p.read_text(encoding="utf-8"))
            for link in re.findall(r"\]\(([^)]+)\)", prose):
                path, sharp, fragment = link.partition("#")
                if path.startswith("https://"):
                    require(path in index, link)
                    anchor(fragment, index[path]["lines"], link)
                    other += 1
                else:
                    file = (p.parent / path).resolve()
                    require(file.is_relative_to(ROOT.parent) and file.exists(), (p, link))
                    if fragment:
                        anchor(fragment, len(file.read_bytes().splitlines()), link)
                    local += 1
    print(local, "relative Markdown links,", other, "pinned Markdown links checked")


def pdf(index):
    import pypdf
    data = (ROOT / "oddzeta.pdf").read_bytes()
    reader = pypdf.PdfReader(ROOT / "oddzeta.pdf")
    dest = reader.named_destinations
    urls = set()
    count = 0
    for page in reader.pages:
        for obj in page.get("/Annots", []):
            entry = obj.get_object()
            require(entry["/Subtype"] == "/Link", "non-link annotation")
            action = entry["/A"]
            if action["/S"] == "/URI":
                url = action["/URI"]
                require(url in index, url)
                urls.add(url)
            elif action["/S"] == "/GoTo":
                require(action["/D"] in dest, "unresolved PDF destination")
                count += 1
            else:
                raise ValueError("unrecognized PDF action")
    require(len(reader.pages) == 23 and len(urls) == 6, "page or citation count")
    print("pypdf", pypdf.__version__, digest(data))
    print(len(reader.pages), "pages,", count, "internal links,",
          len(urls), "pinned bibliography URLs")


def main():
    opt = argparse.ArgumentParser(description=__doc__)
    opt.add_argument("--pdf", action="store_true")
    args = opt.parse_args()
    assemblies()
    index = source_index()
    links(index)
    if args.pdf:
        pdf(index)


if __name__ == "__main__":
    main()

