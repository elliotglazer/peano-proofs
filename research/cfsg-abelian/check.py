"""Part VI. Compare the two sources, the evidence and optional finite tests.

Run from a release checkout with LF line endings. No writing is required.
--full needs NumPy and Node.js. --pdf needs pypdf, pypdfium2 and Pillow.
"""
from argparse import ArgumentParser
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = HERE.parent / "cfsg-transfer"
OLD = BASE / "Abelian"
RELEASE = ROOT / "releases/abelian-sylow-v1.0.0"
PDF = RELEASE / "abelian-sylow.pdf"
TEX = RELEASE / "abelian-sylow.tex"


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(data):
    return sha256(data).hexdigest()


def rows(name):
    with (HERE / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def verify(folder):
    seen = set()
    for line in (folder / "SHA256SUMS").read_text("utf8").splitlines():
        h, name = line.split("  ", 1)
        p = (folder / name).resolve()
        need(p.is_relative_to(ROOT) and p not in seen, name)
        need(p.is_file() and digest(p.read_bytes()) == h, name)
        seen.add(p)
    for p in folder.rglob("*"):
        if p.is_file() and "__pycache__" not in p.parts and p != folder / "SHA256SUMS":
            need(p in seen, p.name + " outside inventory")
    return seen


def compare(actual, expected, title):
    need(expected and actual.replace(b"\r\n", b"\n") == expected.replace(b"\r\n", b"\n"), title)


def main():
    records = verify(HERE)
    need(HERE / "SHA256SUMS" in verify(RELEASE), "research inventory")
    verify(HERE / "history")
    source = rows("sources.tsv")
    need(len(source) == len({r["input"] for r in source}) == 34, "source count")
    names = []
    updated = []
    for row in source:
        before = ROOT / row["input"]
        after = HERE / row["chapter"]
        need(before in records and after in records, row["chapter"])
        need(digest(before.read_bytes()) == row["before_sha256"], row["input"])
        need(digest(after.read_bytes()) == row["edition_sha256"], row["chapter"])
        names.append(row["chapter"])
        if row["before_sha256"] != row["edition_sha256"]:
            updated.append(after.name.split("-")[0])
    need(updated == "opening.tex 01 08 09 10 12 13 16 21 23 25 26 27 28 31".split(), "changes")
    src = (HERE / "volume.tex").read_text("utf8")
    pattern = r"\\input\{(chapters/[^{}]+)\}%\n"
    need([s + ".tex" for s in re.findall(pattern, src)] == names, "volume order")
    text = re.sub(pattern, lambda m: (HERE / (m[1] + ".tex")).read_text("utf8"), src)
    need(r"\input{" not in text and text.encode() == TEX.read_bytes(), "one-file edition")
    register = (HERE / "RESULTS.md").read_text("utf8")
    index = re.findall(r"^\| \[([A-Za-z]+) (\d+\.\d+)\]\((chapters/[\w-]+\.tex)#L(\d+)\) \| .*? \| (\d+) \| `([^`]+)` \|$", register, re.M)
    need(len(index) == len({r[1] for r in index}) == len({r[-1] for r in index}) == 112, "results")
    need(len(re.findall(r"\\begin\{(?:theorem|corollary|lemma|proposition|definition)\}", text)) == len(index), "statement count")
    last_page = 0
    for kind, number, chapter, line, page, label in index:
        n = int(number.split(".")[0])
        need(1 <= n <= 31 and names[n + 1] == chapter, chapter)
        lines = (HERE / chapter).read_text("utf8").splitlines()
        mark = r"\label{" + label + "}"
        need(mark in lines[int(line)-1] and text.count(mark) == 1, label)
        need(last_page <= int(page) <= 120, page)
        last_page = int(page)
    need([r[1] for r in index[:3]] == ["1.1", "1.2", "1.3"] and index[-1][1] == "31.1", "bookends")
    for entry in [f"{i:02}.md" for i in range(1, 31)] + [f"{i}-final.md" for i in ["01", "16", "23", "31"]]:
        need(HERE / "Review" / entry in records and "Review/" + entry in (HERE / "REVIEW.md").read_text("utf8"), entry)
    need(len(rows("pages.tsv")) == 126, "page list")
    outputs = (HERE / "runs/full.txt").read_text("utf8").splitlines()
    need(len(outputs) == 9, "finite runs")
    for row in outputs:
        name, h = row.split()
        group, script = name.split("/")
        outfile = script[:-3] + ".txt"
        answer = (OLD / "outputs" / (group + "-" + outfile) if name in {
            "T02/check.py", "T02/planes.py", "T02/review.py", "T03/check_model.py"
        } else BASE / "Work" / group / outfile)
        need(answer in records and digest(answer.read_bytes().replace(b"\r\n", b"\n")) == h, name)
    logs = (BASE / "HighRank/transfer/cosets.txt").read_bytes().splitlines()
    need((HERE / "runs/cosets.txt").read_bytes().splitlines() == logs[:2] + [line for line in logs if line.startswith(b"5 ")], "signed row")
    data = (HERE / "runs/full.txt").read_bytes()
    try:
        compare(data + b"*", data, "changed output")
    except ValueError:
        pass
    else:
        raise ValueError("negative control")
    print("Part VI. 31 chapters, 112 headings, 30 reports and four closing readings.")
    print("Single source matched. Nine recorded outputs and the signed row matched. Altered output rejected.")


def full():
    def run(folder, args):
        return subprocess.run(args, cwd=folder, stdout=subprocess.PIPE, check=True).stdout

    py = [sys.executable, "-B", "-X", "utf8"]
    compare(run(OLD, py + ["replay.py"]), (HERE / "runs/full.txt").read_bytes(), "nine runs")
    compare(run(BASE / "HighRank/transfer", ["node", "cosets.mjs", "../../Shared/catalogue_data/words.json", "5"]),
            (HERE / "runs/cosets.txt").read_bytes(), "row five")
    trial = run(HERE / "Review", [sys.executable, "-I", "-B", "-X", "utf8", "review17.py",
                                   str(BASE / "HighRank/projective/ree")])
    ref = (HERE / "Review/review17.txt").read_bytes()
    need(trial.startswith(b"CPython ") and ref.startswith(b"CPython "), "interpreter line")
    compare(trial.split(b"\n", 1)[1], ref.split(b"\n", 1)[1], "exponent")
    print("Reproduced all nine runs, the Janko coset calculation and the additional exponent calculation.")


def pages():
    import pypdf
    import pypdfium2 as pm
    reader = pypdf.PdfReader(PDF)
    ledger = rows("pages.tsv")
    need(len(reader.pages) == len(ledger) == 126 and len(reader.named_destinations) == 538, "PDF counts")
    web, links = [], 0
    raw = sha256()
    with pm.PdfDocument(PDF) as doc:
        need(len(doc) == len(ledger), "renderer")
        for i, (page, row) in enumerate(zip(reader.pages, ledger), 1):
            need(str(i) == row["page"] and digest(page.get_contents().get_data()) == row["stream_sha256"], i)
            pg = doc[i-1]
            bmp = pg.render(scale=1.5)
            with bmp.to_pil().convert("RGB") as im:
                pixels = im.tobytes()
                raw.update(pixels)
                need(digest(pixels) == row["rgb_sha256"], i)
            bmp.close()
            pg.close()
            for a in page.get("/Annots", []):
                obj = a.get_object()
                need(obj.get("/Subtype") == "/Link", i)
                links += 1
                action = obj.get("/A", {})
                if "/URI" in action:
                    web.append((str(i), str(action["/URI"])))
                else:
                    ref = obj.get("/Dest", action.get("/D"))
                    if isinstance(ref, str):
                        need(ref in reader.named_destinations, ref)
                    else:
                        need(isinstance(ref, list) and ref[0].idnum in page_ids(reader), i)
    need((links, len(web)) == (991, 19), "link counts")
    need(web == [(r["page"], r["target"]) for r in rows("web.tsv")], "web destinations")
    print("126 pages, 538 destinations and 991 links matched. RGB SHA-256", raw.hexdigest())


def page_ids(reader):
    return {p.indirect_reference.idnum for p in reader.pages}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--pdf", action="store_true")
    args = parser.parse_args()
    main()
    if args.full:
        full()
    if args.pdf:
        pages()
