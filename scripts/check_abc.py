"""Check the R29 records. Proof of the mathematical statements is in the paper.

Use Python 3.11+, standard library. The default check needs only the release.
The three optional flags also compare working copies of the indicated sources.
No network access, external program or external source execution is needed.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path, PurePosixPath
from urllib.parse import unquote
from tempfile import TemporaryDirectory
import argparse
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "research/abc"
V = ROOT / "verification/abc"
REL = ROOT / "releases/v1.25.0"
VERSION = "v1.25.0"
OLD = "v1.24.0"
TEXT = "7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0"
PRINT = "afaea2500ae4b1de4a2be8878da5406d4056c9b74cc5d84deb212f21de504ade"
OLDTEXT = "0d0ad414b13e555a3e5210a1dddb6f8a849648580e016fee42f76dbfbf2ed4c2"
MIXED = "29d62be5b3454f10f3bdc17813258a9c0dae9e390ba2a33ad3e4e5216381119b"
REVISIONS = dict(a="91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14",
                 m="d8a83e95f2784780115951f4e26343f0de305676",
                 t="ed51f74964c5fcddeb6ce0c517c1c1c4937b332a")
NAMES = {"AndrewVSutherland/alpoge-anon-claude": "a", "openai/math": "m",
         "elliotglazer/protocols": "t"}
PROJECT = "projects/11-abc-roth-subspace-class-groups/src"
PARTS = ("preamble front arithmetic witt obs polar transport tensor test thresholds "
         "vanishing gluing application end bibliog").split()
REVISED = {"polar", "gluing", "tensor", "thresholds"}
PY = [sys.executable, "-E", "-B", "-X", "utf8"]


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
    m = json.loads((V.parent / 'abc-files.json').read_bytes())
    check(m["version"] == VERSION, "edition")
    files = m["files"]
    expected = {name(f) for d in (R, V, REL) for f in d.rglob("*") if f.is_file()}
    expected.update(["verification/abc.md", "scripts/check_abc.py",
                     "scripts/check_previous_erh.py", "verification/evidence/v1.24.0.json"])
    check(set(files) == expected, "inventory")
    for f, h in files.items():
        checked(safe(ROOT, f).read_bytes(), h)
    for f in ("PROJECT.md", "FINDINGS.md", "VERIFICATION.md", "RESEARCH.md",
              "checks/final.md", "checks/reader02.md", "checks/inputs.md", "checks/wt-pa.md",
              "checks/abc-author.md", "checks/wt-author.md", "checks/wt-obstruction.md",
              "checks/review-upstream.md", "checks/diagnostics.md"):
        check(name(R / f) in files, "missing " + f)
    check({p.name for p in REL.iterdir()} == {"abc.pdf", "abc.tex"}, "paper pair")
    print("R29 article inventory:", len(files), "digests verified")
    return files


def assemble(parts):
    check(set(parts) == set(PARTS), "set of modules")
    blocks = []
    for part in PARTS:
        blocks.append(("% ===== " + part + ".tex =====\n").encode() +
                      parts[part].rstrip() + b"\n")
        if part == "preamble":
            blocks.append(b"\\begin{document}\n")
    return b"\n".join(blocks + [b"\\end{document}\n"])


def compare(d, parts, h):
    b = checked((d / 'abc.tex').read_bytes(), h)
    rows = (d / "SHA256SUMS").read_text("utf8").splitlines()
    wanted = {p + ".tex": digest(x) for p, x in parts.items()}
    wanted["abc.tex"] = h
    check(sorted(rows) == sorted(hh + "  " + p for p, hh in wanted.items()), "module hashes")
    check(assemble(parts) == b, "assembly")
    return b


def article():
    drafts = R / 'drafts'
    d = drafts / 'assembled-01'
    new = {p.stem: p.read_bytes() for p in (R / 'modules').glob("*.tex")}
    old = dict(new)
    for k in REVISED:
        path = drafts / 'wt-gluing-01.tex' if k == 'gluing' else d / (k + '.tex')
        old[k] = path.read_bytes()
        check(old[k] != new[k], "revision")
    earlier = compare(d, old, OLDTEXT)
    final = compare(drafts / 'assembled-02', new, TEXT)
    mixed = checked((drafts / 'gluing-check.tex').read_bytes(), MIXED)
    check(assemble(dict(old, gluing=new['gluing'])) == mixed, "gluing change")
    check(checked((REL / 'abc.tex').read_bytes(), TEXT) == final, 'released TeX')
    checked((REL / 'abc.pdf').read_bytes(), PRINT)
    prefix = (drafts / 'wt-author-01.md').read_bytes()
    check((R / 'checks/wt-author.md').read_bytes().startswith(prefix), "prior assessment")
    check(digest(prefix) == 'de2ba5f12f84d0d6c8d5509f168c03f3cde7ea68b77848beff9ace0453e2fa6c',
          'prior assessment bytes')
    check(not re.search(rb'\\(?:input|include|includegraphics)\s*\{', final), "external TeX input")
    check(final.count(b"\\section{") == 13, "section count")
    for label in ("thm:main", "thm:obs", "thm:real", "main:optimal", "main:fermat"):
        check(final.count(("\\label{" + label + "}").encode()) == 1, label)
    reject(checked, earlier, TEXT)
    reject(checked, mixed, OLDTEXT)
    reject(assemble, {k: v for k, v in new.items() if k != "tensor"})
    reject(compare, d, new, OLDTEXT)
    with TemporaryDirectory() as tmp:
        bad = Path(tmp) / 'altered.tex'
        bad.write_bytes(final + b"% changed\n")
        proc = subprocess.run(PY + ["research/abc/combine.py", "--verify", str(bad)],
                              cwd=ROOT, capture_output=True)
        check(proc.returncode > 0 and b"Assembly differs" in proc.stderr, "assembler rejection")
    out = subprocess.check_output(PY + ["research/abc/checks/test_transport.py"], cwd=ROOT)
    check(out.replace(b"\r\n", b"\n") == (R / "checks/transport-output.txt").read_bytes(),
          "example output")
    print("Two assemblies, one intermediate text, 15 modules, 4 changed. Examples matched.")
    print("Rejected 5 wrong articles, module sets or input versions.")


def local_links():
    n = 0
    documents = [*R.rglob("*.md"), V.with_suffix(".md"), V / 'reproduction.md']
    for p in documents:
        for t in re.findall(r'\]\(([^)\s]+)\)', p.read_text("utf8")):
            if t.startswith(("https://", "http://", "#")):
                continue
            rel, _, fragment = t.partition('#')
            if not ('.' in rel or '/' in rel or rel == 'SHA256SUMS'):
                continue
            f = (p.parent / unquote(rel)).resolve()
            check(ROOT in f.parents, "outside release")
            if f == ROOT / 'verification/evidence/v1.25.0.json':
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
    match = re.fullmatch(r'https://github\.com/([^/]+/[^/]+)/(blob|tree)/([^/]+)/(.+)', u)
    check(match, "source URL")
    repo, kind, rev, path = match.groups()
    if repo == "elliotglazer/peano-proofs":
        check(rev in ("v1.23.0", OLD), "Peano revision")
        key = rev
    else:
        check(repo in NAMES and rev == REVISIONS[NAMES[repo]], "source revision")
        key = NAMES[repo]
    path = unquote(path)
    safe(ROOT, path)
    return key + "/" + path, kind, fragment


def sources(args, files):
    idx = json.loads((V / 'sources.json').read_bytes())
    check(idx['revisions'] == REVISIONS, "revisions")
    objects = idx["objects"]
    blobs = {}
    used = Counter()
    modules = {}
    for key, record in objects.items():
        prefix, rest = key.split("/", 1)
        check(prefix in (*REVISIONS, "v1.23.0", OLD), "repository")
        if prefix == 't':
            check(rest == "Protocol_A.md", "protocol path")
            path = args.protocol
        else:
            root = {'m': args.math, 'a': args.alpoge}.get(prefix, ROOT)
            path = None if root is None else safe(root, rest)
        if 'tree' in record:
            check(re.fullmatch("[0-9a-f]{40}", record["tree"]), "tree id")
            if path is not None:
                check(path.is_dir(), "missing cited directory")
            continue
        if "module" in record:
            mod = record["module"]
            check(prefix == "a" and mod not in modules and
                  rest == PROJECT + "/" + mod.replace(".", "/") + ".lean", "module path")
            modules[mod] = record["sha256"]
        if path is None:
            continue
        b = checked(path.read_bytes(), record["sha256"])
        check(len(b.splitlines()) == record["lines"], "source length")
        blobs[key] = b
        used[prefix] += 1
    summary = (R / "checks/source-output.txt").read_bytes()
    rows = "".join(h + "  " + m + "\n" for m, h in sorted(modules.items())).encode()
    check(len(modules) == 783 and digest(rows) == summary.decode().split()[-1], 'module summary')
    if args.alpoge:
        out = subprocess.check_output(PY + ['research/abc/checks/source_map.py',
                                            str(args.alpoge.resolve() / PROJECT), '--all'],
                                      cwd=ROOT)
        check(out.replace(b'\r\n', b'\n') == summary + rows, "external module scan")
    corrected = ranges = verified = 0
    seen = set()
    for item in idx['citations']:
        url = item["url"]
        check(url not in seen and item['used'], "duplicate or orphan citation")
        seen.add(url)
        obj, kind, frag = locate(url)
        check(obj in objects and (kind == 'tree') == ('tree' in objects[obj]), "cited object")
        for doc in item['used']:
            check(doc in files, "unbound source document")
            text = safe(ROOT, doc).read_text("utf8")
            if doc.endswith("/bibliog.tex") and obj.startswith("m/preprints/"):
                check("\\OpenAIPaper{" + obj.split("/")[-1] + "}" in text, "paper macro")
            else:
                check(url in text, "citation in " + doc)
        if "correction" in item:
            check(frag == "L22-L40" and obj.endswith("/AllDegreesAbc/DerivativeConstant.lean")
                  and item['used'] == ['research/abc/drafts/alpoge-criterion.md']
                  and item["correction"] == "L22-L38" and objects[obj]["lines"] == 38,
                  "original locator")
            frag = item["correction"]
            check(url.split("#")[0] + "#" + frag in
                  (R / "notes/alpoge-criterion.md").read_text("utf8"), "revised locator")
            corrected += 1
        check(bool(frag) == ("range_sha256" in item), "range field")
        if frag:
            ranges += 1
            if obj in blobs:
                check(passage(blobs[obj], frag) == item['range_sha256'], "line range " + url)
                verified += 1
    check(corrected == 1, "locator record")
    if args.math and args.alpoge and args.protocol:
        check(ranges == verified, "source range coverage")
    actual = set()
    for p in [*R.rglob("*.md"), R / 'modules/bibliog.tex']:
        text = p.read_text("utf8")
        for url in re.findall(r'(?:\]\(|\\href\{)(https://github\.com/[^})\s]+)', text):
            if url == "https://github.com/elliotglazer/peano-proofs":
                continue
            if "/elliotglazer/peano-proofs/" in url and "/v1.25.0/" in url.split("proofs/")[1]:
                continue
            actual.add(url)
        for paper in re.findall(r'\\OpenAIPaper\{([^}]+)\}', text):
            actual.add("https://github.com/openai/math/tree/" +
                       REVISIONS['m'] + "/preprints/" + paper)
    check(actual == seen, "external citation coverage")
    known = set(files.values()) | {digest(rows)}
    known.update(o['sha256'] for o in objects.values() if 'sha256' in o)
    previous = json.loads((V.parent / 'evidence/v1.24.0.json').read_bytes())['files']
    known.update(previous.values())
    digests = {h for p in R.rglob("*.md")
               for h in re.findall(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", p.read_text("utf8"))}
    check(digests <= known, "unlocated research hashes " + str(sorted(digests - known)))
    print("Sources:", len(objects), "objects,", len(seen), "citations,", ranges, "ranges.")
    print("Compared", len(blobs), "files and", verified, "ranges including supplied checkouts.")
    print("Indexed", len(modules), "Lean modules and located", len(digests), "research hashes.")
    print("One superseded locator checked at its recorded correction.")
    reject(locate, "https://github.com/openai/math/blob/main/README.md")
    reject(locate, "https://github.com/openai/math/blob/" + REVISIONS["m"] + "/%2e%2e/README.md")
    reject(passage, b"x\ny\n", "L2-L1")
    reject(passage, b"x\ny\n", "L1-L3")
    print("Rejected a moving revision, an unsafe path and 2 invalid line ranges.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--math", type=Path, help="OpenAI math directory at the recorded revision")
    parser.add_argument("--alpoge", type=Path, help="Alpoge readable repository at the recorded revision")
    parser.add_argument("--protocol", type=Path, help="Protocol_A.md at the recorded revision")
    args = parser.parse_args()
    check(sys.version_info >= (3, 11) and __debug__, "Python 3.11+ and assertions required")
    files = manifest()
    article()
    local_links()
    sources(args, files)
    print("Article checks passed. Mathematical validity requires the proof.")


if __name__ == "__main__":
    main()
