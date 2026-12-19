"""Emit the reading-copy inventory and check the few textual equivalences used."""

import argparse
import csv
from hashlib import sha256
from pathlib import Path

PEANO = (
    "releases/v1.25.0/abc.tex",
    "releases/v1.28.0/abc4.tex",
    "releases/v1.24.0/erh.tex",
    "releases/v1.23.0/schanuel.tex",
    "releases/v1.28.0/schanuel.tex",
    "verification/public/README.md",
    "verification/public/gaps.md",
    "verification/public/article-texts.tsv",
    "verification/abc.md",
    "verification/four-level.md",
    "verification/erh.md",
    "verification/erh/sources.md",
    "verification/maxwell.md",
    "verification/schanuel/record-price.md",
    "verification/schanuel/final-price.md",
    "research/abc/checks/inputs.md",
    "research/abc/checks/reader02.md",
    "research/abc/checks/wt-obstruction.md",
    "research/erh/continuation/checks/author-prices.md",
    "research/erh/continuation/checks/plane-height.md",
)

OPENAI = (
    "preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex",
)

ALPOGE = tuple("projects/06-vojta/src/" + suffix for suffix in (
    "Statements/VojtaConjecture.lean",
    "Statements/VojtaConjectureDefinitions.lean",
    "Statements/VojtaConjectureProved.lean",
    "P/AbcPolynomialMethod/SubspaceAuxiliaryPolynomial/RulesDep.lean",
    "P/AbcPolynomialMethod/TowerConstants/UniformPrimeVanishingOfLiftingInputs.lean",
    "P/EffectiveVojtaInequality/RestrictionOfScalars/NumberFieldPolynomialCondition.lean",
    "P/AbcPolynomialMethod/AbcOverRationals/RationalAbcTheorem.lean",
))


def require(condition, description):
    if not condition:
        raise ValueError(description)


def sections(root, index):
    source = (root / PEANO[index]).read_bytes()
    return source.split(br"\begin{thebibliography}", 1)[0].split(br"\section{")


def compare_articles(root):
    abc, abc4 = sections(root, 0), sections(root, 1)
    for i in (2, 3, 7, 8):
        require(abc[i] == abc4[i], "expected common abc section %d" % i)
    for i in (4, 5, 6, 9):
        require(abc[i] != abc4[i], "expected different abc section %d" % i)
    old = br"M_{\rm thr}^{20} X e^{-369X}h"
    new = br"e^{8R_{\rm thr}} X e^{-369X}h"
    require(abc[6].count(old) == 1 and abc[6].replace(old, new) == abc4[6],
            "abc section 6 helper allowance")
    sch, sch28 = sections(root, 3), sections(root, 4)
    for i in (4, 21):
        require(sch[i] == sch28[i], "expected common Schanuel section %d" % i)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("peano", "openai", "alpoge"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    compare_articles(args.peano)
    with (args.peano / "verification/public/article-texts.tsv").open(
            newline="", encoding="utf-8") as table:
        editions = {row["path"]: row for row in csv.DictReader(table, delimiter="\t")}

    print("tree\tpath\tsha256_of_reading_copy\tearlier_source_sha256")
    for key, root, entries in (("P", args.peano, PEANO),
                               ("V", args.openai, OPENAI),
                               ("L", args.alpoge, ALPOGE)):
        for path in entries:
            digest = sha256((root / path).read_bytes()).hexdigest()
            prior = "-"
            if key == "P" and path.endswith(".tex"):
                row = editions[path]
                require(row["edition_sha256"] == digest, "public edition " + path)
                prior = row["source_sha256"]
            print("\t".join((key, path, digest, prior)))


if __name__ == "__main__":
    main()
