"""Review the PG156 manifest and run the standard-library checks from a checkout.

Usage: python -I -B scripts/prime-gaps-156/verify156.py --hashes
       python -I -B scripts/prime-gaps-156/verify156.py --offline
       python -I -B scripts/prime-gaps-156/verify156.py path/to/archive.zip
The second uses the stored parameters and enclosures. The third command reads the archive as data. It does not run the third-party
software, regenerate interval enclosures or verify a formal derivation.
"""
import argparse
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
AREA = ROOT / "research" / "prime-gaps-156"
RELEASE = ROOT / "releases" / "pg156-v1.0.0"
BASE = "prime-gaps-156-pa"
MANIFEST = AREA / "SHA256SUMS"
FILES = "README.md PROJECT.md RESEARCH.md SOURCES.md CHECKS.md REVIEW.md COMPUTATIONS.md"
NOTES = "first-assembly.tex draft55.diff draft57.diff calculations.md distribution.md curves.md quadrature.md frequencies.md integers.md"
DATA = "shells.tsv receipt.json paired256.txt gauss.tsv masks.json bands.json contraction.json radial.json numbers.json"
PROGRAMS = """radial contraction residues sites bands coefficients masks nodes torsors
              local powers history lower replay check edges diagonal negative cells""".split()


def require(value, message):
    if not value:
        raise ValueError(message)


def records(text, wanted):
    found = {}
    for line in text.splitlines():
        h, p = line.split("  ", 1)
        require(re.fullmatch("[0-9a-f]{64}", h) and p in wanted and p not in found, "bad row")
        found[p] = h
    require(set(found) == wanted, "missing row")
    return found


def hashes():
    files = {HERE / (s + "156.py") for s in PROGRAMS + ["verify", "numbers", "offline"]}
    files.update(AREA / p for p in FILES.split() + ["arithmetic-output.txt", "enclosure-output.txt", "offline-output.txt", ".gitattributes"])
    files.update(AREA / "notes" / p for p in NOTES.split())
    files.update(AREA / "data" / p for p in DATA.split())
    for suffix in (".tex", ".pdf"):
        source, release = (d / (BASE + suffix) for d in (AREA, RELEASE))
        files.add(source)
        if release.exists():
            require(source.read_bytes() == release.read_bytes(), "release copy " + suffix)
            files.add(release)
    require((RELEASE / (BASE + ".tex")).exists() == (RELEASE / (BASE + ".pdf")).exists(),
            "incomplete edition")
    wanted = {p.relative_to(ROOT).as_posix() for p in files}
    lines = MANIFEST.read_text(encoding="ascii")
    listing = records(lines, wanted)
    for p, h in listing.items():
        f = ROOT / p
        require(f.resolve() == f and f.is_file(), "not a regular project file " + p)
        require(sha256(f.read_bytes()).hexdigest() == h, "hash mismatch " + p)
    for wrong in (lines + lines.splitlines(keepends=True)[0], lines.split("\n", 1)[1]):
        try:
            records(wrong, wanted)
        except ValueError:
            continue
        raise ValueError("accepted altered inventory")
    return len(listing)


def verify(archive):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(HERE))
    import check156
    if archive is None:
        import offline156
        out = StringIO()
        with redirect_stdout(out):
            offline156.verify()
        require(out.getvalue() == (AREA / "offline-output.txt").read_text(encoding="utf8"),
                "different offline output")
        return sha256(out.getvalue().encode("utf8")).hexdigest()
    require(sha256(archive.read_bytes()).hexdigest() == check156.ARCHIVE, "archive digest")
    import numbers156
    numbers156.main(archive, None)
    plain = {"nodes", "torsors", "local", "powers", "history", "lower", "edges", "diagonal"}
    out = StringIO()
    argv = sys.argv
    try:
        for name in PROGRAMS:
            script = str(HERE / (name + "156.py"))
            args = [] if name in plain else [str(archive)]
            calls = [args]
            if name == "check":
                calls.append(args + ["--fresh", str(AREA / "data" / "paired256.txt")])
            for extra in calls:
                sys.argv = [script, *extra]
                with redirect_stdout(out):
                    runpy.run_path(script, run_name="__main__")
    finally:
        sys.argv = argv
    stored = (AREA / "arithmetic-output.txt").read_text(encoding="utf8")
    require(out.getvalue() == stored, "different arithmetic output")
    return sha256(out.getvalue().encode("utf8")).hexdigest()


if __name__ == "__main__":
    if not __debug__ or sys.version_info < (3, 11):
        raise SystemExit("Use Python 3.11 or later with assertions enabled.")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--hashes", action="store_true")
    cli.add_argument("--offline", action="store_true")
    cli.add_argument("archive", type=Path, nargs="?")
    args = cli.parse_args()
    if args.hashes + args.offline + bool(args.archive) != 1:
        cli.error("Supply --hashes, --offline or the verification ZIP filename.")
    count = hashes()
    print("PG156", count, "project file hashes passed, duplicate and missing rows rejected", flush=True)
    if not args.hashes:
        result = verify(args.archive.resolve() if args.archive else None)
        require(count == hashes(), "file inventory changed during tests")
        if args.archive:
            print(len(PROGRAMS), "programs matched, normalized output SHA-256", result)
        else:
            print("Offline arithmetic matched, output SHA-256", result)
        print("For the separate enclosure checks see research/prime-gaps-156/COMPUTATIONS.md.")
