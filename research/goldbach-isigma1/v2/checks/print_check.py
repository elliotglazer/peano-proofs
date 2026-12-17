"""Optional print check. Requires pypdf, pypdfium2 and Pillow.

Run on one typeset PDF and its source. An optional second PDF must render
to identical pixels. This does not participate in the mathematical proof.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re

from PIL import ImageChops, ImageOps
from pypdf import PdfReader
import pypdfium2 as pdfium


def demand(test, message):
    if not test:
        raise ValueError(message)


def links(doc, source):
    dest = doc.named_destinations
    invalid = {name for name, item in dest.items()
               if doc.get_destination_page_number(item) not in range(len(doc.pages))}
    demand(not invalid, ("bad destination page", sorted(invalid)))
    seen = Counter()
    urls = set()
    for page in doc.pages:
        for link in page.get("/Annots", []):
            obj = link.get_object()
            demand(obj["/Subtype"] == "/Link", "unexpected annotation")
            action = obj["/A"]
            if action["/S"] == "/URI":
                urls.add(str(action["/URI"]))
            else:
                demand(action["/S"] == "/GoTo", "unexpected action")
                seen[str(action["/D"])] += 1
    names = set(seen) - set(dest)
    demand(not names, ("missing targets", [(name, seen[name]) for name in sorted(names)]))
    required = set(re.findall(r"\\href\{(https://[^}]+)\}", source))
    demand(urls == required and len(urls) == 5, "URL inventory")
    demand(all("section." + str(k) in dest for k in range(1, 9)), "section targets")
    print("Destinations", len(dest), "internal links", sum(seen.values()),
          "distinct external URLs", len(urls))


def locations(doc, source, aux, expected):
    found = {}
    pattern = (r"\\newlabel\{([^{}]+)\}\{\{([^{}]*)\}\{(\d+)\}"
               r"\{.*\}\{([^{}]+)\}\{\}\}")
    for row in aux.read_text("utf8").splitlines():
        m = re.fullmatch(pattern, row)
        if not m:
            continue
        key, number, page, target = m.groups()
        demand(key not in found, key)
        found[key] = [number, page, target]
    lines = ["label\tprint_number\tpage\ttarget\tarticle_line\tmodule\tmodule_line"]
    names = doc.named_destinations
    for i, row in enumerate(source.splitlines(), 1):
        if row.startswith("% ---- "):
            mod, base = row.split()[2], i + 1 - int(row.split()[4])
        for key in re.findall(r"\\label\{([^}]+)\}", row):
            number, page, target = found.pop(key)
            demand(doc.get_destination_page_number(names[target]) + 1 == int(page),
                   ("anchor page", key))
            lines.append("\t".join((key, number, page, target, str(i), mod, str(i - base))))
    demand(not found and len(lines) == 68, "label count")
    table = ("\n".join(lines) + "\n").encode("utf8")
    if expected is None:
        print(table.decode("utf8"), end="")
    else:
        demand(table == expected.read_bytes(), "locations table")
        print(len(lines) - 1, "labels and pages in source order verified")


def render(doc, i):
    return doc[i].render(scale=1.5).to_pil().convert("RGB")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("tex", type=Path)
    parser.add_argument("--compare", type=Path)
    parser.add_argument("--aux", type=Path, help="TeX auxiliary file to compare with PDF pages")
    parser.add_argument("--index", type=Path, help="recorded table of labels to compare")
    args = parser.parse_args()
    reader = PdfReader(args.pdf)
    a = pdfium.PdfDocument(args.pdf)
    count = len(a)
    demand(count == len(reader.pages), "page count")
    source = args.tex.read_text("utf8")
    if args.aux is not None:
        locations(reader, source, args.aux, args.index)
        if args.index is None:
            return
    else:
        demand(args.index is None, "--index requires --aux")
    links(reader, source)
    if args.compare is not None:
        b = pdfium.PdfDocument(args.compare)
        demand(len(b) == count, "second page count")
    margins = []
    rgb = sha256()
    for i in range(count):
        page = a[i]
        text = page.get_textpage().get_text_bounded()
        demand(text.strip() and "??" not in text and "Working manuscript" not in text,
               ("inspect page text", i + 1))
        image = render(a, i)
        if args.compare is not None:
            second = render(b, i)
            demand(second.size == image.size and
                   ImageChops.difference(second, image).getbbox() is None,
                   ("rendering differs", i + 1))
        rgb.update(image.tobytes())
        rect = ImageOps.invert(image.convert("L")).getbbox()
        demand(rect, ("blank page", i + 1))
        x, y, right, bottom = rect
        margins.append((x, y, image.width - right, image.height - bottom))
    print("Pages", count)
    print("Margins", list(map(min, zip(*margins))), "RGB", rgb.hexdigest())
    print("PDF", sha256(args.pdf.read_bytes()).hexdigest())
    if args.compare is not None:
        print("Matching rendering", sha256(args.compare.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()

