"""Check the R30 records. Proof of the mathematical statements is in the papers.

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
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
V = ROOT / "verification/height-articles"
VERSION = "v1.26.0"
OLD = "v1.25.0"
REL = ROOT / "releases" / VERSION
R = ROOT / "research"
PAPERS = ("height", "artin", "flt")
PROJECTS = [R / k for k in PAPERS]
FINAL = {
    "height": ("ef3625fb06c0ea7a155facb8ed6a5ef33142cd2e7a07e73de197ac70212ba0ab",
                "a7973dc474164b37e27978aaf1b1bf4c931f6f285fe52c97c5c10e298678de2c"),
    "artin": ("00c6e82859a3b9d735dad8ac810ad822da81516a4bfdc53693eadb7738a1592b",
               "08d0225cf1931deaa0acfbb96714822950a1ac4bbecae8ebe409d28e0b09ef0a"),
    "flt": ("3b58349c5ad5239e04e11c47e77d8f2379a377d7282be4aa22196c3391696de9",
             "328be7dc85d960c4516ecba1bb823873ccba85cefb8e1ddc4d348d1778e878be"),
}
REVISIONS = dict(a="91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14",
                 m="d8a83e95f2784780115951f4e26343f0de305676",
                 t="ed51f74964c5fcddeb6ce0c517c1c1c4937b332a")
NAMES = {"AndrewVSutherland/alpoge-anon-claude": "a", "openai/math": "m",
         "elliotglazer/protocols": "t"}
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
    m = json.loads((V.parent / 'height-articles-files.json').read_bytes())
    check(m["version"] == VERSION, "edition")
    files = m["files"]
    expected = {name(f) for d in (*PROJECTS, V, REL) for f in d.rglob("*") if f.is_file()}
    expected.update(["verification/height-articles.md", "scripts/check_height_articles.py",
                     "scripts/check_previous_abc.py", "verification/evidence/v1.25.0.json"])
    check(set(files) == expected, "inventory")
    for f, h in files.items():
        checked(safe(ROOT, f).read_bytes(), h)
    for d in PROJECTS:
        for doc in ("PROJECT.md", "FINDINGS.md", "VERIFICATION.md", "RESEARCH.md", "combine.py"):
            check(name(d / doc) in files, "missing " + doc)
    check({p.name for p in REL.iterdir()} == {p + ext for p in PAPERS for ext in ('.tex', '.pdf')},
          "three paper pairs")
    print("R30 article inventory:", len(files), "digests verified")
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


def verify(script, source):
    proc = subprocess.run(PY + [str(script), "--verify", str(source)], cwd=ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    check(proc.returncode == 0, "failed assembly " + name(script))


def articles():
    height, artin, flt = PROJECTS
    total = 0
    for d, modules, sections, anchor in zip(PROJECTS, (39, 10, 11), (32, 7, 9),
                                            ('hd:volume', 'ap:final', 'int:main'), strict=True):
        k = d.name
        source = REL / (k + ".tex")
        tex = checked(source.read_bytes(), FINAL[k][0])
        checked((REL / (k + ".pdf")).read_bytes(), FINAL[k][1])
        order = [x.decode() for x in re.findall(rb"(?m)^% ===== ([-a-z]+)\.tex =====$", tex)]
        parts = {p.stem: p.read_bytes() for p in (d / "modules").glob("*.tex")}
        check(len(order) == modules and assemble(order, parts) == tex, "article " + k)
        total += len(parts)
        check(tex.count(b'\\section{') == sections and
              tex.count(b'\\label{' + anchor.encode() + b'}') == 1, "statement " + k)
        check(not re.search(rb'\\(?:input|include|includegraphics)\s*\{', tex), "external TeX")
        reject(assemble, order[:-1], parts)
        reject(checked, tex + b"\n", FINAL[k][0])
        verify(d / 'combine.py', source)
        with TemporaryDirectory() as tmp:
            bad = Path(tmp) / 'altered.tex'
            bad.write_bytes(tex + b"% changed\n")
            proc = subprocess.run(PY + [str(d / "combine.py"), "--verify", str(bad)],
                                  cwd=ROOT, capture_output=True)
            check(proc.returncode > 0 and b"differs" in proc.stderr, "assembler rejection")
        if k == 'height':
            d2 = height / 'drafts/assembly-02'
            check(tex == (d2 / 'height.tex').read_bytes(), "height version")
            check(ledger(d2 / 'modules.sha256', d / 'modules') ==
                  {j + '.tex': p for j, p in parts.items()}, "height manifest")
            d1 = height / 'drafts/assembly-01'
            old = checked((d1 / 'height.tex').read_bytes(),
                          'c26c4261ac8efb0b6f1c1456f298932aa94e04a96688cd62ab0037535538b781')
            revised = {f.stem: f.read_bytes() for f in (d1 / 'extracted').glob('*.tex')}
            changes = {"windows": "queries/windows-02", "hc-diagonal": "hc/diagonal-3",
                       "hc-window": "hc/window-4", "calibration": "hc/calibration-4",
                       "hc-markers": "hc/markers-3", "hc-sweep": "hc/sweep-1",
                       "hc-polar": "hc/polar-1", "hc-graph": "hc/graph-2"}
            check(set(changes) == set(revised), "height changes")
            for mod, path in changes.items():
                x = revised[mod].rstrip()
                check(x != parts[mod].rstrip() and x == (d / 'drafts' / (path + '.tex')).read_bytes().rstrip(),
                      "prior height module " + mod)
            check(assemble(order, {**parts, **revised}) == old, "first assembly")
        if k == 'artin':
            check(tex == (d / 'drafts/assembly-01/artin.tex').read_bytes(), "Artin version")
            euler = checked((d / 'drafts/classical/artin-2.tex').read_bytes(),
                            '0b6ecb7e85b4f5bfb3e88e5710261e9c0a5ca0a4195aefe2d4413230e2758d2d')
            check(parts["artin"].startswith(euler) and b"\\label{al:differentiable}" in
                  parts["artin"][len(euler):], "added convention")
            reject(checked, (d / 'drafts/line/laplace-01.tex').read_bytes(), digest(parts["laplace"]))
            for script in ('classical_examples', 'line_examples'):
                example(d / 'checks' / (script + '.py'))
        if k == 'flt':
            check(tex == (d / 'history/c4/flt.tex').read_bytes(), "fourth assembly")
            for src, hist in (("c1", "pre-c1"), ("before-c2", "c1"),
                              ("c2", "c2"), ("c3", "c3"), ("c4", "c4")):
                before = d / 'drafts/flt' / src
                readings = ledger(before / 'SHA256SUMS', before)
                target = d / 'history' / hist / 'flt.tex'
                check(set(readings) == {p.name for p in before.glob('*.tex')} | {'combine.py'},
                      "history " + src)
                if "flt.tex" in readings:
                    check(readings["flt.tex"] == target.read_bytes(), "history text")
                verify(before / 'combine.py', target)
            checked((d / 'history/c3/rebuilt.pdf').read_bytes(),
                    '2bbcf45dd4e85657a7b86e6dcaa78d2c6a7a4df6404606f0edc21a3ed25bd255')
    example(height / "checks/joint_examples.py")
    print("Three standalone articles,", total, "modules. Height 01-02, Artin 01 and five Fermat texts.")
    print("Three example outputs matched. Rejected omissions, altered sources and obsolete sign text.")


def example(program):
    out = subprocess.check_output(PY + [str(program)], cwd=ROOT)
    check(out.replace(b'\r\n', b'\n') == program.with_suffix('.out').read_bytes(), "examples")


def local_links():
    n = 0
    documents = [p for d in PROJECTS for p in d.rglob("*.md")] + [V.with_suffix(".md"), V / "reproduction.md"]
    for p in documents:
        for t in re.findall(r'\]\(([^)\s]+)\)', p.read_text("utf8")):
            if t.startswith(("https://", "http://", "#")):
                continue
            rel, _, fragment = t.partition('#')
            if not ('.' in rel or '/' in rel or rel == 'SHA256SUMS'):
                continue
            f = (p.parent / unquote(rel)).resolve()
            check(ROOT in f.parents, "outside release")
            if f == ROOT / 'verification/evidence/v1.26.0.json':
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
    if repo == "elliotglazer/peano-proofs":
        check(rev in ("v1.23.0", "v1.24.0", OLD), "Peano revision")
        key = rev
    else:
        check(repo in NAMES and rev == REVISIONS[NAMES[repo]], "source revision")
        key = NAMES[repo]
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
        for paper in re.findall(r'\\OpenAIPaper\{([^}]+)\}', text):
            links["https://github.com/openai/math/tree/" + REVISIONS['m'] +
                  "/preprints/" + paper].add(name(p))
        for path in re.findall(r'\\AlpogePath\{([^}]+)\}', text):
            links["https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/" +
                  REVISIONS['a'] + "/" + path].add(name(p))
    return links


def sources(args, files):
    idx = json.loads((V / 'sources.json').read_bytes())
    check(idx['revisions'] == REVISIONS, "revisions")
    objects = idx["objects"]
    docs = [p for d in PROJECTS for p in [*d.rglob("*.md"), d / 'modules/bibliog.tex']]
    blobs, hashes = {}, {}
    for key, record in objects.items():
        prefix, rest = key.split("/", 1)
        check(prefix in (*REVISIONS, "v1.23.0", "v1.24.0", OLD), "repository")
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
    check({locate(u)[0] for u in seen} == set(objects), "orphan object")
    check((len(seen), len(objects), ranges) == (88, 59, 65), "source counts")
    if args.math and args.alpoge and args.protocol:
        check(ranges == verified, "source range coverage")
    for k, record in idx["papers"].items():
        for field in ("pdf", "index"):
            if field in record:
                hashes["paper:" + k + "/" + field] = record[field]
    cited = defaultdict(set)
    for p in docs:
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
    articles()
    local_links()
    sources(args, files)


if __name__ == "__main__":
    main()
