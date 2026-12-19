"""Verify the CFSG reductions paper and its public research supplements.
Run this file from a clean copy of the release. No downloads are made.
See COMPUTATIONS.md for the optional source, verifier and PDF checks.
"""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256, sha1
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TAG = "cfsg-v2.0.0"
OLD = HERE.parent / "cfsg-isigma1"
PAPER = ROOT / "releases" / TAG
PY = [sys.executable, "-E", "-B", "-X", "utf8"]
A, T, L, M = "AxiomMath/CFSG", "TauCetiProject/TauCeti", "leanprover-community/mathlib4", "digama0/mm0"
PINS = {A: "a41915e0ff87cecea74bdae2913db9b498a39c90",
        T: "8da081f38942c3b2b4930ac863f772106d6ef9d8",
        L: "b19a33db3379b26e9dd8e640ee93c4f0548fca0a",
        M: "d2ba6e7d019bdd6134dd89b477becb7fc6e71e43"}
MM_TREE = "1854926bd4492927173182c4614e3961b9faa4a1"
PUBLIC = "elliotglazer/peano-proofs"
PUBLIC_TAG = "public-v1.41.0"
MANIFEST = HERE / "SHA256SUMS"


def require(cond, error):
    if not cond:
        raise ValueError(error)


def digest(data):
    return sha256(data).hexdigest()


def git(folder, *args):
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(folder), *args])


def same(a, b, name):
    require(a == b, (str(name), digest(a), digest(b)))


def manifest():
    entries = {}
    for line in MANIFEST.read_text().splitlines():
        code, item = line.split("  ", 1)
        p = (HERE / item).resolve()
        require((p.is_relative_to(HERE) or p.is_relative_to(PAPER)) and p not in entries, item)
        require(re.fullmatch("[0-9a-f]{64}", code) and digest(p.read_bytes()) == code, item)
        entries[p] = code
    files = set()
    for top in (HERE, PAPER):
        for p in top.rglob("*"):
            require(not p.is_symlink(), p)
            if p.is_file() and p != MANIFEST and "__pycache__" not in p.parts and p.name != ".DS_Store":
                files.add(p)
    require(files == set(entries), ("coverage", files ^ set(entries)))
    print("New edition SHA-256 manifest and file set matched", len(files), "files.")


def process(name, *args):
    path = HERE / name
    return subprocess.check_output([*PY, str(path), *map(str, args)], cwd=path.parent).replace(b"\r\n", b"\n")


def check(name, result, *args):
    same(process(name, *args), (HERE / result).read_bytes(), result)
    print("matched", result, flush=True)


def verify_path(path, folder, directory=False):
    require(path.is_relative_to(folder), path)
    require(path.is_dir() if directory else path.is_file(), path)
    # Also check spelling on a case-insensitive volume.
    for part in path.relative_to(folder).parts:
        require(part in os.listdir(folder), (folder, part))
        folder = folder / part


def edition_target(fields, url):
    """Resolve only the tagged public reading copy in the current checkout."""
    require(len(fields) >= 4 and fields[2] in ("blob", "tree") and fields[3] == PUBLIC_TAG, url)
    parts = fields[4:]
    require(all(s not in ("", ".", "..") and "\\" not in s and ":" not in s
                and "\0" not in s for s in parts), url)
    p = ROOT
    for part in parts:
        require(p.is_dir() and part in os.listdir(p), (url, part))
        p = p / part
        require(not p.is_symlink(), p)
    require(p.is_dir() if fields[2] == "tree" else p.is_file(), url)
    return p


def compare_sources(sources, links, history):
    totals = Counter()

    @lru_cache(None)
    def external(repo, subpath):
        raw = (sources[repo] / subpath).read_bytes()
        if repo == L:
            paths = (OLD / "editor/mathlib.tsv").read_text().splitlines()[1:]
            expected = dict(line.split("\t")[:2] for line in paths)[subpath]
        else:
            expected = git(sources[repo], "rev-parse", PINS[repo] + ":" + subpath).decode().strip()
        require(sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == expected, (repo, subpath))
        return len(raw.splitlines())

    def visit(url, source=None):
        u = urlsplit(url)
        path = unquote(u.path)
        if not u.netloc:
            require(source and not u.scheme and not path.startswith("/"), url)
            p = (source.parent / path).resolve()
            verify_path(p, ROOT, p.is_dir())
            totals["relative"] += 1
            return
        require(u.scheme == "https", url)
        if u.netloc != "github.com":
            totals["external context"] += 1
            return
        fields = path.strip("/").split("/")
        repo = "/".join(fields[:2])
        if repo != PUBLIC and (len(fields) == 2 or repo not in PINS):
            totals["external context"] += 1
            return
        kind, pin = fields[2:4]
        subpath = "/".join(fields[4:])
        require(kind in ("tree", "blob", "commit") and ".." not in fields, url)
        if repo == PUBLIC:
            q = edition_target(fields, url)
            if history:
                tag = "refs/tags/" + PUBLIC_TAG
                spec = tag + ":" + subpath if subpath else tag + "^{tree}"
                if kind == "tree":
                    require(git(ROOT, "cat-file", "-t", spec).strip() == b"tree", url)
                else:
                    same(git(ROOT, "cat-file", "blob", spec), q.read_bytes(), url)
            totals["edition"] += 1
            return
        require(pin == PINS[repo], url)
        totals[repo] += 1
        if repo not in sources:
            return
        if kind == "blob":
            n = external(repo, subpath)
            if u.fragment:
                m = re.fullmatch(r"L(\d+)(?:-L(\d+))?", u.fragment)
                require(m and 1 <= int(m[1]) <= int(m[2] or m[1]) <= n, url)
        elif kind == "tree":
            require((sources[repo] / subpath).is_dir(), url)

    for p in sorted(HERE.rglob("*.md")):
        for url in re.findall(r"\]\(([^)\s]+)\)", p.read_text()):
            visit(url, p)
    for url in sorted(links):
        visit(url)
    print("TeX and research links", dict(sorted(totals.items())))
    print("Pinned source files compared", external.cache_info().currsize,
          "with public tag links checked" if history else "without history lookup")


def paper(sources, pdf, history):
    data = process("assemble.py")
    same(data, (PAPER / "cfsg.tex").read_bytes(), "TeX")
    for k in range(2, 21):
        section, = (OLD / "editor/sections").glob(f"{k:02d}-*.tex")
        require(data.count(section.read_bytes()) == 1, section)
    print("Manuscript matches assembly including 19 complete earlier sections.")
    sys.path.insert(0, str(HERE / "tests"))
    import edition
    edition.check_tables(data.decode())
    prefix = "https://github.com/" + PUBLIC + "/blob/" + PUBLIC_TAG + "/research/"
    for name in ("cfsg-isigma1", "cfsg-mm0"):
        require(data.count((prefix + name + "/#1}").encode()) == 1, name)
    links = edition.link_set(data.decode())
    compare_sources(sources, links, history)
    if pdf:
        check("../cfsg-isigma1/editor/pdf-check.py", "tests/pdf.txt", PAPER / "cfsg.pdf")
        edition.compare_pdf(links)


def build_verifiers(folder, tmp):
    # Always compile the pinned blobs, even with modified files in the checkout.
    require(git(folder, "rev-parse", PINS[M] + ":mm0-c").decode().strip() == MM_TREE, "mm0-c tree")
    for line in git(folder, "ls-tree", MM_TREE).decode().splitlines():
        mode, kind, oid, name = line.split()
        if name.endswith(".c"):
            require(kind == "blob" and re.fullmatch("[a-z_0-9]+[.]c", name), name)
            (tmp / name).write_bytes(git(folder, "cat-file", "blob", oid))
    for name, args in [("mm0-c", []), ("mm0-water", ["-DHIGHWATER"])]:
        result = subprocess.run(["cc", "-O2", *args, "main.c", "-o", name], cwd=tmp,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(result.stdout.decode(errors="replace"))
        print("compiled", name, "from", MM_TREE, "diagnostic warning lines",
              result.stdout.count(b"warning:"))


def second_verifier(folder, tmp, samples):
    # The checker uses the binary terms and theorem statements. It does
    # not see the MM0 text. Require the pinned TypeScript sources as well.
    tree = "7206039db02f07eafee57cb9de9637b1e8c65246"
    require(git(folder, "rev-parse", PINS[M]+":mm0-js/src").decode().strip() == tree, "mm0-js tree")
    source = tmp / "second"
    source.mkdir()
    (source / "package.json").write_text('{"type":"module"}\n')
    for line in git(folder, "ls-tree", tree).decode().splitlines():
        mode, kind, oid, name = line.split()
        require(kind == "blob" and re.fullmatch("[a-z_0-9]+[.]ts", name), name)
        (source / name).write_bytes(git(folder, "cat-file", "blob", oid))
    for stem in ("finite", "rank"):
        same((samples / (stem + ".original.mmb")).read_bytes(),
             (HERE / "proof" / (stem + ".mmb")).read_bytes(), stem)
    return subprocess.check_output(["node", "--experimental-transform-types",
                                    HERE / "proof/second.mjs", source, samples], timeout=90)


def proofs(mm, second=False):
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        samples = tmp / "samples"
        if second:
            samples.mkdir()
        if mm:
            build_verifiers(mm, tmp)
        for script, outcome, mode in [("check", "replay", ()), ("check_rank", "rank", ()),
                                      ("size", "size", ()), ("size", "rank-size", ("--rank",))]:
            name, target = "proof/"+script+".py", "proof/"+outcome+".txt"
            if mm:
                extra = ("--samples", samples) if second and script.startswith("check") else ()
                check(name, target, *mode, tmp / ("mm0-water" if script == "size" else "mm0-c"), *extra)
            else:
                expected = (HERE / target).read_bytes().splitlines(True)
                actual = process(name, *mode).splitlines(True)
                if script == "size":
                    expected = [s for s in expected if b" highwater:" not in s]
                    actual = [s for s in actual if not s.startswith(b"No measurement ")]
                else:
                    expected = expected[:expected.index(b"original accepted 0\n")]
                    require(actual[-1].startswith(b"No external"), script)
                    actual = actual[:-1]
                same(b"".join(expected), b"".join(actual), target)
        if second:
            receipt = HERE / "proof/second.txt"
            same(second_verifier(mm, tmp, samples), receipt.read_bytes(), receipt.name)
            print("matched proof/second.txt using the second binary verifier")
        if not mm:
            print("Proof and specification bytes and counts matched. No verifier was requested.")


def main():
    require(__debug__, "Use Python with assertions on.")
    sys.dont_write_bytecode = True
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sources", nargs=3, type=Path, metavar=("CFSG", "TAUCETI", "MATHLIB"))
    ap.add_argument("--mm0", type=Path, help="MM0 Git checkout including pinned verifier objects")
    ap.add_argument("--js", action="store_true", help="also run mm0-js, requires --mm0 and Node.js")
    ap.add_argument("--survey", action="store_true", help="rerun all lexical scans, requires --sources")
    ap.add_argument("--pdf", action="store_true", help="check all pages, requires pinned renderer packages")
    ap.add_argument("--history", action="store_true", help="compare local edition links with the public-v1.41.0 Git tag")
    opt = ap.parse_args()
    if opt.survey and not opt.sources:
        ap.error("--survey requires --sources")
    if opt.js and not opt.mm0:
        ap.error("--js requires --mm0")
    sources = dict(zip([A, T, L], map(Path.resolve, opt.sources or [])))
    if opt.mm0:
        sources[M] = opt.mm0.resolve()
    manifest()
    paper(sources, opt.pdf, opt.history)
    proofs(sources.get(M), opt.js)
    for name in ["input", "contracts", "masks", "groups", "lifts", "layers"]:
        check("tests/"+name+".py", "tests/"+name+".txt")
    check("catalogue/verify.py", "catalogue/verify.txt")
    check("catalogue/find.py", "catalogue/inverses.jsonl")
    check("catalogue/trials/compare.py", "catalogue/trials/compare.txt")
    args = []
    if opt.sources:
        args += ["--sources", *map(str, (sources[A], sources[T], sources[L]))]
        check("catalogue/extract.py", "catalogue/words.json", sources[T])
        same(git(sources[T], "show", PINS[T]+":LICENSE"), (HERE/"catalogue/LICENSE").read_bytes(), "Tau license")
    if opt.survey:
        args.append("--survey")
        check("tests/branches.py", "tests/branches.txt", sources[A])
    if opt.pdf:
        args.append("--pdf")
    print("Checking the inherited mathematical and source receipts.", flush=True)
    subprocess.run([*PY, "-u", str(OLD / "replay.py"), *args], check=True)
    print("Paper checks passed. External sources", bool(opt.sources), "MM0 verifier", bool(opt.mm0),
          "second binary verifier", opt.js, "lexical survey", opt.survey, "PDF", opt.pdf, "public tag", opt.history)
    print("These checks concern the specified results. No CFSG proof is asserted.")


if __name__ == "__main__":
    main()
