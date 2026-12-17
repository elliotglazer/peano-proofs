"""Inspect the named, immutable Git objects, without editing a repository.

Supply one or more local repositories via --ps, --research, --math, --astra,
--levent. The two Peano roots may be the same clone. A full run uses all five
options. The optional --emit prints a manifest instead of comparing to it.
No theorem or claim about the truth of a source is tested by this program.
"""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
PE = "elliotglazer/peano-proofs"
PS = "61c65a27139ab76a55582056ee75f876c21ca669"
WEAK = "9646e970c8aab02bbf7bea8500fd9596e1eccab8"
PATCH = "07b8c6320987c7177ced9192a34a5e4f55a52592"
MATH = "d8a83e95f2784780115951f4e26343f0de305676"
ASTRA = "f85acaa66a368c350b9083ea1793fdc5fc294115"
LEVENT = "91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14"
REPOS = {
    "ps": PE, "research": PE, "math": "openai/math",
    "astra": "elliotglazer/astra-6-3-math",
    "levent": "AndrewVSutherland/alpoge-anon-claude",
}
ENV = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="",
           GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
HEADER = "\t".join(("group", "role", "repository", "commit", "type",
                    "object", "sha256", "bytes", "lines", "path"))


def inventory():
    yield "ps", "argument", PS, "releases/v1.23.0/schanuel.tex"
    yield "ps", "records", PS, "verification/schanuel/"
    for name in ("components.json", "locations.md", "reproduction.md",
                 "examples.txt"):
        yield "ps", "records", PS, "verification/schanuel/" + name
    for name in ("arrays", "cloud", "covers", "energy", "field", "grid",
                 "logic", "numerical", "price", "rank", "words"):
        yield "ps", "records", PS, "verification/schanuel/record-" + name + ".md"
    for name in ("arrays", "cloud", "covers", "energy", "grid", "price", "rank"):
        yield "ps", "records", PS, "verification/schanuel/final-" + name + ".md"
    for name in ("REVIEW.md", "schanuel-isigma1.tex"):
        yield "research", "context", WEAK, "research/isigma1/" + name
    for name in ("README.md", "schanuel-math.patch"):
        yield "research", "provenance", PATCH, (
            "research/isigma1-review/schanuel/amend/" + name)
    yield "math", "search", MATH, "./"
    for title in ("Algebraic-independence-of-odd-zeta-values",
                  "Monodromy-and-algebraic-relations-among-periods",
                  "Adelic-comparison-for-tensors-and-Hodge-filtrations"):
        prefix = "preprints/" + title + "-December-11-2026/"
        yield "math", "context", MATH, prefix
        yield "math", "context", MATH, prefix + "build/main.tex"
    base = "lean/OAI/NumberTheory/Transcendence/"
    for name in ("", "MixedTate/", "PeriodBounds/"):
        yield "math", "search", MATH, base + name
    for name in ("HoffmanBasis", "Hoffman/Defs", "Hoffman/Independence",
                 "Dirichlet/TrivialIndex", "MZVPaths", "PeriodTheorem",
                 "Joint/Kummer", "Interpolation/Spec"):
        yield "math", "context", MATH, base + "MixedTate/" + name + ".lean"
    for name in ("FiniteOrbits", "ActionTransport", "FixedLevels", "WeakOrbit"):
        yield "math", "context", MATH, (
            base + "PeriodBounds/ArithmeticOrbits/" + name + ".lean")
    yield "astra", "context", ASTRA, "exponential-graph/manuscript/exponential-graph.tex"
    for name in ("./", "statements/", "projects/"):
        yield "levent", "search", LEVENT, name


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], env=ENV)


def index_line(root, group, role, commit, path):
    spec = commit + ":" + path.rstrip("/")
    if path == "./":
        spec = commit + "^{tree}"
    kind = "tree" if path.endswith("/") else "blob"
    oid = git(root, "rev-parse", "--verify", spec).decode().strip()
    data = git(root, "cat-file", kind, oid)
    raw = ("%s %d\0" % (kind, len(data))).encode() + data
    if hashlib.sha1(raw).hexdigest() != oid:
        raise ValueError("Git object mismatch for " + path)
    digest = hashlib.sha256(data).hexdigest()
    lines = str(len(data.splitlines())) if kind == "blob" else "-"
    return "\t".join((group, role, REPOS[group], commit, kind, oid,
                      digest, str(len(data)), lines, path))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key, repo in REPOS.items():
        p.add_argument("--" + key, type=Path, help="local Git root of " + repo)
    p.add_argument("--emit", action="store_true", help="write a TSV to stdout")
    args = vars(p.parse_args())
    roots = {k: args[k] for k in REPOS if args[k] is not None}
    if not roots:
        p.error("supply at least one local Git root")
    rows = []
    for key, role, commit, path in inventory():
        if key in roots:
            rows.append(index_line(roots[key], key, role, commit, path))
    if args["emit"]:
        print(HEADER, *rows, sep="\n")
        return
    saved = (HERE / "sources.tsv").read_text(encoding="utf-8").splitlines()
    if not saved or saved[0] != HEADER:
        raise ValueError("manifest header changed")
    expected = [x for x in saved[1:] if x.split("\t", 1)[0] in roots]
    if len(expected) != len(rows):
        raise ValueError("entry count mismatch")
    for line, match in zip(rows, expected):
        if line != match:
            raise ValueError("manifest mismatch for " + line.split("\t")[-1])
    for key, repo in REPOS.items():
        if key in roots:
            print(key, repo, sum(x.startswith(key + "\t") for x in rows),
                  "objects matched")
        else:
            print(key, repo, "not requested")
    print("Total", len(rows), "objects matched")
    if len(roots) != len(REPOS):
        print("Subset check only")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))

