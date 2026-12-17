"""Check the R31 records. Proof of the mathematical statements is in the papers.

Use Python 3.11+, standard library. The default check needs only the release.
The three optional flags also compare working copies of the indicated sources.
No network access, external program or external source execution is needed.
"""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path, PurePosixPath
from urllib.parse import unquote
from tempfile import TemporaryDirectory
import argparse
import csv
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
V = ROOT / "verification/pl4"
VERSION = "v1.27.0"
OLD = "v1.26.0"
REL = ROOT / "releases" / VERSION
R = ROOT / "research"
D = R / "pl4"
PROJECTS = [D]
PAPERS = ("pl4",)
TEX = "8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0"
PDF = "d2739618e124c3753101ac45b14ae8464bd3bfa9240680e36f5ae04911008bdc"
LAST_LABEL_PAGE = 220
REVISIONS = dict(a="91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14",
                 m="d8a83e95f2784780115951f4e26343f0de305676",
                 p="bd42e48ef8c78a8aea8e9dcbf97ba487e816ebf1",
                 t="ed51f74964c5fcddeb6ce0c517c1c1c4937b332a")
NAMES = {"AndrewVSutherland/alpoge-anon-claude": "a", "openai/math": "m",
         "elliotglazer/protocols": "t", "elliotglazer/peano-proofs": "p"}
PY = [sys.executable, "-I", "-B", "-X", "utf8"]


def check(x, msg):
    if not x:
        raise ValueError(msg)


def reject(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError("invalid input accepted")


def digest(b):
    return sha256(b).hexdigest()


def checked(data, h):
    check(digest(data) == h, "digest")
    return data


def safe(root, name):
    p = PurePosixPath(name)
    check(not p.is_absolute() and name and '..' not in p.parts
          and not re.search(r'[:\\\x00-\x1f]', name), "unsafe path")
    target = root / p
    check(root.resolve() in target.resolve().parents, "outside folder")
    return target


def name(p):
    return p.relative_to(ROOT).as_posix()



def manifest():
    m = json.loads((V.parent / 'pl4-files.json').read_bytes())
    check(m["version"] == VERSION, "edition")
    files = m["files"]
    expected = {name(f) for d in (*PROJECTS, V, REL) for f in d.rglob("*") if f.is_file()}
    expected.update(["verification/pl4.md", "scripts/check_pl4.py",
                     "scripts/check_previous_height.py", "verification/evidence/v1.26.0.json"])
    check(set(files) == expected, "inventory")
    for f, h in files.items():
        checked(safe(ROOT, f).read_bytes(), h)
    for d in PROJECTS:
        for doc in ("PROJECT.md", "FINDINGS.md", "VERIFICATION.md", "RESEARCH.md", "combine.py"):
            check(name(d / doc) in files, "missing " + doc)
    check({p.name for p in REL.iterdir()} == {p + ext for p in PAPERS for ext in ('.tex', '.pdf')},
          "one paper pair")
    print("R31 article inventory:", len(files), "digests verified")
    return files


def assemble(ordered, parts):
    check(len(ordered) == len(parts) and set(ordered) == set(parts), "module set")
    b = []
    for k in ordered:
        b.append(b"% ===== " + k.encode() + b".tex =====\n" + parts[k].rstrip() + b"\n")
        if k == "preamble":
            b.append(b"\\begin{document}\n")
    return b"\n".join(b + [b"\\end{document}\n"])


def ledger(f, directory):
    result = {}
    for row in f.read_text("utf8").splitlines():
        h, path = row.split("  ")
        check(path not in result, "duplicate hash")
        result[path] = checked(safe(directory, path).read_bytes(), h)
    return result


HEAD = "preamble front numbers linear chains motions geometry pins".split()
TOPICS = ("calc disk top grid lifts cap bare weight sweep width regular planar "
          "reconstruct annulus flag arcs graphs").split()
CORE = ["cloud-" + m for m in TOPICS] + "handles relative charge cable page polygon sew".split()
END = ["assembly", "end", "references"]
ORDER = HEAD + CORE + END


def ordering(root, selected):
    path = root / "cloud.tex"
    names = [line.partition("%")[0].strip() for line in path.read_text("utf8").splitlines()]
    check([line for line in names if line] == ["\\input{" + m + "}" for m in selected],
          "section order")


def locations(tex):
    table = list(csv.reader((V / "locations.tsv").read_text("utf8").splitlines(), delimiter="\t"))
    check(table[0] == "label print_number page target article_line module module_line".split(),
          "label table")
    positions = []
    parts = {}
    for index, row in enumerate(tex.decode("utf8").splitlines(), 1):
        if row.startswith("% ===== "):
            mod, base = row.split()[2], index
            parts[mod] = (D / mod).read_text("utf8").splitlines()
        for key in re.findall(r"\\label\{([^}]+)\}", row):
            check(parts[mod][index - base - 1] == row, "label in source " + key)
            positions.append((key, index, mod, index - base))
    check(len(positions) == len(set(p[0] for p in positions)) == len(table) - 1 == 306,
          "label count")
    for (key, number, page, target, row, part, local), actual in zip(table[1:], positions):
        check((key, int(row), part, int(local)) == actual, "line location " + key)
        check(1 <= int(page) <= LAST_LABEL_PAGE and number and target, "page location " + key)
    print(len(positions), "labels located in article and modules.")


def article():
    tex = checked((REL / "pl4.tex").read_bytes(), TEX)
    checked((REL / "pl4.pdf").read_bytes(), PDF)
    ordering(D, CORE)
    locations(tex)
    parts = {p.stem: p.read_bytes() for p in D.glob("*.tex") if p.stem != "cloud"}
    check(len(parts) == 35 and assemble(ORDER, parts) == tex, "standalone article")
    check(not re.search(rb'\\(?:input|include|includegraphics)\s*\{|P4-DRAFT', tex),
          "external TeX or working version")
    check(tex.count(b'\\section{') == 33, "sections")
    for label in ("main:formula", "main:target", "geo:closed", "pl:comparison", "pl:hole",
                  "cl:finite", "cl:width", "cl:detect", "sw:signs", "main:conclusion"):
        check(tex.count(b"\\label{" + label.encode() + b"}") == 1, "label " + label)
    reject(assemble, ORDER[:-1], parts)
    reject(checked, tex + b"\n", TEX)
    reject(checked, tex, PDF)
    reject(safe, D, "../outside.tex")
    with TemporaryDirectory() as tmp:
        bad = Path(tmp) / "altered.tex"
        bad.write_bytes(tex + b"% altered\n")
        result = subprocess.run(PY + [str(D / "combine.py"), "--verify", str(bad)],
                                cwd=ROOT, capture_output=True)
        check(result.returncode > 0 and b"differs" in result.stderr, "assembler rejection")
    print("Standalone TeX reassembled from", len(parts), "modules. PDF digest matched.")
    print("Rejected omissions, altered bytes, interchanged files and unsafe path.")


def history():
    for n in ("01", "02", "03"):
        path = D / "assemble/versions" / n
        inputs = ledger(path / "sources.sha256", path)
        check(set(inputs) == {m + ".tex" for m in ORDER + ["cloud"]}, "historical modules")
        selected = CORE[:16] if n == "01" else CORE
        ordering(path, selected)
        used = [m for m in ORDER if n != "01" or m != "cloud-graphs"]
        parts = {m: inputs[m + ".tex"] for m in used}
        tex = (path / "pl4.tex").read_bytes()
        check(assemble(used, parts) == tex, "integration assembly " + n)
        if n == "02":
            check(tex == (D / "drafts/a0/pl4.tex").read_bytes(), "first complete assembly")
        # The draft tests run the same known assembler from each fixed directory.
        check((path / "combine.py").read_bytes() == (D / "combine.py").read_bytes(),
              "assembler revision")
        res = subprocess.run(PY + ["combine.py", "--draft", "--verify", "pl4.tex"],
                             cwd=path, capture_output=True)
        check(res.returncode == 0 and digest(tex).encode() in res.stdout, "draft assembly")
    print("Rebuilt three integration assemblies. The first lacked the graph section.")
    logic = D / "review/logic"
    local = ledger(logic / "local-record.sha256", logic)
    check(set(local) == {p.name for p in logic.iterdir()
                         if p.name != "local-record.sha256" and p.is_file()},
          "logic review inventory")
    inputs = ledger(logic / "sources.sha256", D / "drafts")
    selected = []
    cols = "assembly assembly_sha256 first last module snapshot snapshot_sha256".split()
    modules = {"numbers.tex", "assembly.tex", "end.tex"}
    modules.update("cloud-" + n + ".tex" for n in "calc disk top grid cap weight".split())
    replacements = {"front.tex": "g25", "motions.tex": "g26", "page.tex": "g26"}
    needed = set()
    for a in ("a6", "a7"):
        tex, table = a + "/pl4.tex", a + "/check_history.tsv"
        needed.update((tex, table))
        lines = inputs[tex].splitlines(keepends=True)
        rows = csv.DictReader(inputs[table].decode("utf8").splitlines(), delimiter="\t")
        check(rows.fieldnames == cols, "assembly columns")
        sequence = []
        for row in rows:
            if row["assembly"] != a:
                continue
            mod = row["module"]
            sequence.append(mod)
            stem = row["snapshot"]
            check(re.fullmatch(r"drafts/(?:g[0-9]+/|cloud/[0-9]+-)" + re.escape(mod), stem),
                  "snapshot path")
            raw = checked(safe(D, stem).read_bytes(), row["snapshot_sha256"])
            check(row["assembly_sha256"] == digest(inputs[tex]), "assembly identity")
            i, j = int(row["first"]), int(row["last"])
            check(2 <= i <= j <= len(lines), "assembly interval")
            check(lines[i - 2] == b"% ===== " + mod.encode() + b" =====\n", "module marker")
            check(b"".join(lines[i - 1:j]).rstrip() == raw.rstrip(), "assembled module")
            if mod in modules:
                selected.append([row[key] for key in cols])
                needed.add(stem[len("drafts/"):])
            if a == "a7":
                if mod in replacements:
                    new = D / "drafts" / replacements[mod] / mod
                    check(raw != new.read_bytes(), "replacement unchanged")
                    raw = new.read_bytes()
                check((D / mod).read_bytes().rstrip() == raw.rstrip(), "release module " + mod)
        check(sequence == [m + ".tex" for m in ORDER], "reviewed module order")
    actual = list(csv.reader(local["sources.tsv"].decode("utf8").splitlines(), delimiter="\t"))
    check(set(inputs) == needed and actual == [cols] + selected and len(selected) == 18,
          "logic review sources")
    print("Verified A6 and A7, 70 module ranges and 18 logic review references.")
    print("Release from A7 with the g25 opening and g26 motions and page.")


def covers(index):
    count = 0
    bank = D / "review/covers"
    local = ledger(bank / "local-record.sha256", bank)
    check(set(local) == {p.name for p in bank.iterdir() if p.name != "local-record.sha256"
                         and p.is_file()}, "disk review inventory")
    transfer = D / "review/transfer"
    readings = ledger(transfer / "local-record.sha256", transfer)
    check(set(readings) == {p.name for p in transfer.iterdir()
                            if p.name != "local-record.sha256" and p.is_file()},
          "transfer review inventory")
    for entry in sorted(transfer.glob("source-*.sha256")):
        if entry.name in ("source-lean.sha256", "source-exotic.sha256"):
            rows = entry.read_text("utf8").splitlines()
            for line in rows:
                h, leaf = line.split("  ")
                safe(D, leaf)
                check(any(loc.startswith("source:m/") and loc.endswith("/" + leaf)
                          for loc in index[h]["locations"]), "transfer source " + leaf)
        else:
            rows = ledger(entry, D / "drafts")
        check(rows, "transfer entries")
        count += len(rows)
    print("Verified", len(local), "disk and", len(readings), "transfer review files.")
    print("Located", count, "transfer review source entries.")
    count = 0
    for f in sorted((D / "review/covers").glob("source-*.sha256")):
        for row in f.read_text("utf8").splitlines():
            h, leaf = row.split("  ")
            safe(D, leaf)
            if "/" in leaf:
                checked(safe(D / "drafts", leaf).read_bytes(), h)
            entries = index[h]["locations"]
            check(any(loc.endswith("/" + leaf) for loc in entries), "unlocated " + leaf)
            if f.name == "source-a0.sha256":
                checked((D / "assemble/versions/02" / leaf).read_bytes(), h)
            count += 1
    check(count >= 37, "review receipts")
    print("Located", count, "disk and family review entries.")


def replay_table():
    templates = []
    for prefix, base, names in (
            ("T", "check_", "geometry page tracks sources jets history transfer turns"),
            ("C", "cloud-", "bar disk arcs flags forest modules")):
        for n, stem in enumerate(names.split(), 1):
            file = "checks/" + base + stem
            ext = {"sources": "_offline.txt", "history": ".tsv"}.get(stem, ".txt")
            templates.append((file + ".py", file + ext, f"P4-{prefix}{n:02}"))
    return templates


def validate(rows):
    check(rows[0] == ["file", "cwd", "command", "expected", "id"], "header")
    expected = [[src, ".", "python3 -I -B " + src, out, code]
                for src, out, code in replay_table()]
    check(rows[1:] == expected, "replay table")


def examples():
    table = "checks/replay.tsv"
    rows = list(csv.reader((D / table).read_text("utf8").splitlines(), delimiter="\t"))
    validate(rows)
    reject(validate, rows[:-1])
    reject(validate, [rows[0], [*rows[1][:2], "python3 unexpected.py", *rows[1][3:]],
                      *rows[2:]])
    listed = ledger(D / "checks/replay-manifest.txt", D)
    fixed = replay_table()
    check(set(listed) == {table} | {s for src, out, _ in fixed for s in (src, out)},
          "replay manifest")
    auxiliary = [("assemble/certificate.py", "assemble/certificate.out", "certificate"),
                 ("assemble/stellar.py", "assemble/stellar.out", "stellar"),
                 ("assemble/annular.py", "assemble/annular.out", "annular"),
                 ("assemble/tubes.py", "assemble/tubes.out", "tubes"),
                 ("review/price/check_positive.py", "review/price/check_positive.txt", "seams"),
                 ("review/price/check_laurent.py", "review/price/check_laurent.txt", "Laurent"),
                 ("review/price/check_page_order.py", "review/price/check_page_order.txt",
                  "page orders"),
                 ("review/energy/check_predicates.py", "review/energy/check_predicates.txt",
                  "comparison")]
    stellar = (D / "review/arrays/stellar.md").read_text("utf8")
    for kind, ext in [("python", "py"), ("text", "out")]:
        extracts = re.findall("\x60\x60\x60" + kind + "\n(.*?)\x60\x60\x60", stellar, re.S)
        check(extracts == [(D / ("assemble/stellar." + ext)).read_text("utf8")], "extract")
    programs = {p.relative_to(D).as_posix() for p in D.rglob("*.py")
                if p.name != "combine.py"}
    check(programs == {src for src, _, _ in fixed + auxiliary}, "diagnostic set")
    # No executable, argument or destination comes from any data file.
    for src, out, key in fixed + auxiliary:
        args = ["assemble/certificate.py"] if key == "comparison" else []
        res = subprocess.run([sys.executable, "-I", "-B", src, *args], cwd=D, capture_output=True)
        check(res.returncode == 0 and res.stdout.strip() and not res.stderr, key)
        actual = res.stdout.replace(b"\r\n", b"\n")
        check(actual == (D / out).read_bytes(), key + " output")
        print(key, digest(actual))
    print(len(fixed), "listed and", len(auxiliary), "additional outputs matched.")
    print("Rejected table omission and executable change. Examples do not prove the theorem.")



def local_links():
    n = 0
    documents = [p for d in PROJECTS for p in d.rglob("*.md")] + [V.with_suffix(".md"), V / "reproduction.md"]
    for p in documents:
        for t in re.findall(r'\]\(([^()\s]+)\)', p.read_text("utf8")):
            if t.startswith(("https://", "http://", "#")):
                continue
            rel, _, fragment = t.partition('#')
            f = (p.parent / unquote(rel)).resolve()
            check(ROOT in f.parents, "outside release")
            if f == ROOT / 'verification/evidence/v1.27.0.json':
                continue  # This is generated only after recording the output.
            check(f.exists(), str(p) + " -> " + t)
            if re.fullmatch(r'L\d+(?:-L\d+)?', fragment):
                passage(f.read_bytes(), fragment)
            n += 1
    print("Local paths and numerical line links:", n, "checked. Prose anchors excluded.")


def passage(b, tag):
    check(re.fullmatch(r'L[1-9]\d*(?:-L[1-9]\d*)?', tag), "line fragment")
    numbers = [int(x) for x in re.findall(r'\d+', tag)]
    lo, hi = numbers[0], numbers[-1]
    lines = b.splitlines()
    check(1 <= lo <= hi <= len(lines), "line range")
    return digest(b'\n'.join(lines[lo-1:hi]) + b'\n')


def locate(url):
    u, _, fragment = url.partition('#')
    match = re.fullmatch(r'https://github\.com/([^/]+/[^/]+)/(blob|tree)/([^/]+)(?:/(.*))?', u)
    check(match, "source URL")
    repo, kind, rev, path = match.groups()
    check(repo in NAMES, "repository")
    key = NAMES[repo]
    check(rev == REVISIONS[key] or (key == "p" and rev == "v1.24.0"), "source revision")
    path = unquote(path or "")
    if path:
        safe(ROOT, path)
    else:
        check(kind == "tree", "no blob path")
    return key + "/" + path, kind, fragment



def references(documents):
    links = defaultdict(set)
    for p in documents:
        text = p.read_text("utf8")
        for url in re.findall(r'(?:\]\(|\\href\{)(https://github\.com/[^})\s]+)', text):
            links[url].add(name(p))
    return links


def inventory(idx, objects, blobs):
    mapped = {}
    ranges = verified = 0
    for row in csv.DictReader((D / "source-map.tsv").read_text("utf8").splitlines(),
                              delimiter="\t"):
        k = {"math": "m", "alpoge": "a", "peano": "p"}[row["repository"]]
        obj, ident = k + "/" + row["path"], row["id"]
        check(row["revision"] == REVISIONS[k] and ident not in mapped, "source revision or id")
        check(objects[obj] == {"sha256": row["sha256"], "lines": int(row["lines"])},
              "mapped file")
        locations = [] if row["locations"] == "file" else row["locations"].split(",")
        info = idx["map"][ident]
        check(info["object"] == obj and set(locations) == set(info["ranges"]), "locations")
        mapped[ident] = obj
        for tag in locations:
            h = info["ranges"][tag]
            check(re.fullmatch(r"[0-9a-f]{64}", h), "line hash")
            ranges += 1
            if obj in blobs:
                check(passage(blobs[obj], "L" + tag.replace("-", "-L")) == h, "mapped lines")
                verified += 1
    check(set(mapped) == set(idx["map"]) and (len(mapped), ranges) == (57, 35), "map size")
    lean = {}
    doc = (D / "review/energy/lean.md").read_text("utf8")
    pattern = r"^\| \x60([a-zA-Z0-9./]+\.lean)\x60 \| \x60([a-f0-9]{64})\x60 \|$"
    for fn, h in re.findall(pattern, doc, re.M):
        path = "ExoticSphere.lean" if fn == "../ExoticSphere.lean" else "ExoticSphere/" + fn
        obj = "m/lean/OAI/Geometry/" + path
        check(fn not in lean and objects[obj]["sha256"] == h, "geometry file")
        lean[fn] = obj
    check(len(lean) == 19 and lean == idx["lean"], "geometry inventory")
    print("Source map", len(mapped), "files,", ranges, "ranges,", verified, "compared.")
    print("Geometry review", len(lean), "Lean files, including overlaps.")
    transfer = {}
    for row in (D / "review/transfer/source-lean.sha256").read_text("utf8").splitlines():
        h, fn = row.split("  ")
        obj = "m/lean/OAI/Geometry/ExoticSphere/" + fn
        check(fn not in transfer and objects[obj]["sha256"] == h, "transfer source")
        transfer[fn] = obj
    check(len(transfer) == 6 and transfer == idx["transfer"], "transfer inventory")
    print("Transfer review", len(transfer), "Lean files.")
    return set(mapped.values()) | set(lean.values()) | set(transfer.values())


def sources(args, files):
    idx = json.loads((V / 'sources.json').read_bytes())
    check(idx['revisions'] == REVISIONS, "revisions")
    objects = idx["objects"]
    docs = [*D.rglob("*.md"), *D.rglob("references.tex")]
    blobs, hashes = {}, {}
    for key, record in objects.items():
        prefix, rest = key.split("/", 1)
        check(prefix in REVISIONS, "repository")
        if prefix == 't':
            check(rest == "Protocol_A.md", "protocol")
            path = args.protocol
        else:
            root = {'m': args.math, 'a': args.alpoge}.get(prefix, ROOT)
            path = None if root is None else safe(root, rest) if rest else root
        if 'tree' in record:
            check(re.fullmatch("[0-9a-f]{40}", record["tree"]), "tree id")
            if path is not None:
                check(path.is_dir(), "missing cited directory")
            continue
        hashes["source:" + key] = record["sha256"]
        if path is None:
            continue
        b = checked(path.read_bytes(), record["sha256"])
        check(len(b.splitlines()) == record["lines"], "source length")
        blobs[key] = b
    seen = {}
    ranges = verified = 0
    for item in idx["citations"]:
        url = item["url"]
        check(url not in seen and item["used"] and set(item["used"]) <= set(files),
              "citation record")
        seen[url] = set(item["used"])
        obj, kind, frag = locate(url)
        check(obj in objects and (kind == "tree") == ("tree" in objects[obj]), "cited object")
        check(bool(frag) == ("range_sha256" in item), "range field")
        if frag:
            ranges += 1
            hashes["range:" + url] = item["range_sha256"]
            bounds = [int(x) for x in re.findall(r'\d+', frag)]
            check(re.fullmatch(r'L[1-9]\d*(?:-L[1-9]\d*)?', frag) and
                  1 <= bounds[0] <= bounds[-1] <= objects[obj]["lines"], "range boundaries")
            if obj in blobs:
                check(passage(blobs[obj], frag) == item["range_sha256"], "line range " + url)
                verified += 1
    check(seen == references(docs), "external citation coverage")
    linked = {locate(u)[0] for u in seen} | inventory(idx, objects, blobs)
    check(linked == set(objects), "orphan object")
    if args.math and args.alpoge and args.protocol:
        check(ranges == verified, "source range coverage")
    for k, record in idx["papers"].items():
        for field in ("pdf", "index"):
            if field in record:
                hashes["paper:" + k + "/" + field] = record[field]
    cited = defaultdict(set)
    for p in [*docs, *D.rglob("*.sha256")]:
        for h in re.findall(r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])', p.read_text("utf8")):
            cited[h].add(name(p))
    concordance = json.loads((V / 'digests.json').read_bytes())
    check(set(concordance) == set(cited), "digest coverage")
    for h, item in concordance.items():
        check(item["locations"] and sorted(cited[h]) == item["cited_by"], "digest citations")
        for location in item["locations"]:
            if ":" in location:
                check(hashes.get(location) == h, "source concordance")
            else:
                checked(safe(ROOT, location).read_bytes(), h)
    covers(concordance)
    print("Sources:", len(objects), "objects,", len(seen), "citations,", ranges, "line ranges.")
    print("Compared", len(blobs), "source files and", verified, "ranges with available text.")
    print("Located", len(cited), "cited digests. External PDF hashes are references only.")
    reject(locate, "https://github.com/openai/math/blob/main/README.md")
    reject(locate, "https://github.com/openai/math/blob/" + REVISIONS["m"] + "/%2e%2e/README.md")
    reject(passage, b"x\ny\n", "L2-L1")
    reject(passage, b"x\ny\n", "L1-L3")
    print("Rejected moving revision, unsafe path, reversed and excessive line ranges.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--math", type=Path, help="OpenAI math directory at the recorded revision")
    parser.add_argument("--alpoge", type=Path, help="Alpoge readable repository at the recorded revision")
    parser.add_argument("--protocol", type=Path, help="Protocol_A.md at the recorded revision")
    args = parser.parse_args()
    check(sys.version_info >= (3, 11) and __debug__, "Python 3.11+ and assertions required")
    files = manifest()
    article()
    history()
    examples()
    local_links()
    sources(args, files)


if __name__ == "__main__":
    main()
