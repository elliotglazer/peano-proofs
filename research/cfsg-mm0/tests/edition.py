"""Check the numerical tables and compare all PDF action targets with the TeX."""
from pathlib import Path
import json
import re

here = Path(__file__).resolve().parents[1]
paper = here.parents[1] / "releases" / "cfsg-v2.0.0"


def check_tables(text):
    rows = (here / "catalogue/verify.txt").read_text().splitlines()[3:29]
    full = json.loads((here / "catalogue/words.json").read_bytes())["rows"]
    names = [r["name"] for r in full]
    shown = (r"$M_{11}$ $M_{12}$ $M_{22}$ $M_{23}$ $M_{24}$ $J_1$ $J_2$ $J_3$ $J_4$ "
             r"HS McL He Ru Suz O'N $\mathrm{Co}_1$ $\mathrm{Co}_2$ $\mathrm{Co}_3$ "
             r"$\mathrm{Fi}_{22}$ $\mathrm{Fi}_{23}$ $\mathrm{Fi}_{24}'$ HN Ly Th B M").split()

    def half(i):
        j, name, d, s, size, _, k, _, path = rows[i].split()
        assert (int(j), name, path) == (i, names[i], full[i]["source"])
        return " & ".join([shown[i], d, s, size, k])

    for i in range(13):
        assert half(i) + " & " + half(13+i) + r"\\" in text
    for row in (here / "tests/branches.txt").read_text().splitlines()[2:11]:
        j, name, start, union, exclusive, cert = row.split()
        key = r"\aline{" + name.replace(".", "/") + "}{" + start + "-L"
        line = text.split(j + " & " + key, 1)[1].split(r"\\", 1)[0]
        suffix = " & ".join(f"{int(k):,}" for k in [union, exclusive, cert])
        assert line.endswith(" & " + suffix), line
    for f, key in [("size.txt", "first"), ("rank-size.txt", "second")]:
        s = (here / "proof" / f).read_text().splitlines()
        entries = [j for j, x in enumerate(s) if x.startswith("Proof sharing ")]
        assert len(entries) == 3
        for j in entries:
            count = int(s[j].split()[-1])
            stack, heap = [int(s[l].split()[2]) for l in (j+1, j+2)]
            match = f"{count:,}" if key == "second" else f"{count:,} & {stack} & {heap}"
            assert match in text
    counts = (here / "proof/rank.txt").read_text().splitlines()
    step = next(j for j, x in enumerate(counts) if x.startswith("simpleMask "))
    assert counts[step].split()[1:5] == ["2891", "tree", "applications,", "1379"]
    uses = sum(int(t.split("=")[1]) for t in counts[step+1].split()
               if t.startswith(("fixed", "selfN", "subst")))
    assert uses == 617 and "617 build substitution" in text
    for file, expected in [("replay.txt", 9), ("rank.txt", 12)]:
        lines = (here / "proof" / file).read_text().splitlines()
        assert sum(" rejected " in s for s in lines) == expected
        for s in lines[:2]:
            assert f"{int(s.split()[1]):,}" in text
    print("Paper numbers matched 26 presentation rows, 9 import rows and both MM0 cost tests.")


def link_set(text):
    preamble, body = text.split(r"\begin{document}", 1)
    prefixes = dict(re.findall(r"\\newcommand\{\\(\w+)\}\[\d\]\{\\href\{([^{}]+)\}", preamble))
    assert set(prefixes) == {"record", "source", "catalogue", "paper", "mmref", "aline"}
    links = set(re.findall(r"\\href\{([^}]+)\}", body))
    for macro, template in prefixes.items():
        pattern = r"\\" + macro + r"\{([^}]+)\}"
        if macro == "aline":
            for path, line in re.findall(pattern + r"\{([^}]+)\}", body):
                links.add(template.replace("#1", path).replace("#2", line))
        else:
            for path in re.findall(pattern, body):
                links.add(template.replace("#1", path))
    return {url.replace(r"\#", "#") for url in links}


def compare_pdf(links):
    from pypdf import PdfReader
    actions = {str(a["/URI"]) for page in PdfReader(paper / "cfsg.pdf", strict=True).pages
               for item in page.get("/Annots", []) for a in [item.get_object()["/A"]]
               if a["/S"] == "/URI"}
    assert actions == links, sorted(actions ^ links)
    print("Every TeX external destination also in the PDF and conversely,", len(links), "unique targets.")


if __name__ == "__main__":
    assert __debug__
    text = (paper / "cfsg.tex").read_text()
    check_tables(text)
    compare_pdf(link_set(text))
