"""Check references against a read-only local AxiomMath/CFSG checkout.

Run python3 -B verify-index.py [--source ../source] [--rescan]
Use --print-hashes to print the expected source-ranges.tsv to stdout.
The optional rescan needs ripgrep. It checks literal identifiers only.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import re
from subprocess import check_output

PIN = "a41915e0ff87cecea74bdae2913db9b498a39c90"
HERE = Path(__file__).resolve().parent
NAMES = """exists_entrywiseFrobGL_fixed_orderOf_eq_prime
exists_antitone_isPointClosed_stabilizes wellFounded_ssubset_isPointClosed
e7_rational_four_fixed_prime closure_eq_wordSet isConnectedAlgebraicSubgroup_rootSpan
isConnectedAlgebraicSubgroup_closure_cocharCurve isConnectedAlgebraicSubgroup_closure_iUnion
seminaire_exp3_algebraic_group_connectedness_generation seminaire_exp3_identityComponent
isConnected_iff_isIrreducible E7_supported_native_affine_realization_and_Lang
supported_native_affine_realization_and_Lang supported_realization finite_irreducibleComponents
NoetherianSpace exists_frobTwist_restriction ZariskiGL
exists_ne_one_entrywiseFrobGL_eq_self_of_unipotent exists_isPointClosed_subgroup_closure""".split()
PATTERN = r"\b(?:" + "|".join(NAMES) + r")\b"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def main():
    parse = argparse.ArgumentParser(description=__doc__)
    parse.add_argument("--source", type=Path, default=HERE.parent / "source")
    parse.add_argument("--rescan", action="store_true")
    parse.add_argument("--print-hashes", action="store_true")
    args = parse.parse_args()
    src = args.source.resolve()
    require(check_output(["git", "rev-parse", "HEAD"], cwd=src, text=True).strip() == PIN,
            "wrong checkout")

    @lru_cache(maxsize=None)
    def lines(name):
        return (src / name).read_text(encoding="utf8").splitlines(keepends=True)

    readme = (HERE / "README.md").read_text(encoding="utf8")
    refpat = re.compile(r'https://github\.com/AxiomMath/CFSG/blob/([0-9a-f]{40})/'
                        r'(CFSG/[\w/]+\.lean)#L(\d+)-L(\d+)\)')
    refs = sorted(set(refpat.findall(readme)))
    require(len(refs) == readme.count("github.com/AxiomMath/CFSG/blob/"),
            "unexpected or duplicate reference")
    rows = ["repository\tcommit\tpath\tfrom\tthrough\tsha256_utf8_lf"]
    for pin, name, first, last in refs:
        require(pin == PIN, name)
        a, b = int(first), int(last)
        data = lines(name)
        require(0 < a <= b <= len(data), (name, a, b, len(data)))
        checksum = sha256(''.join(data[a-1:b]).encode("utf8")).hexdigest()
        rows.append('\t'.join(("AxiomMath/CFSG", PIN, name, first, last, checksum)))
    hashes = '\n'.join(rows) + '\n'
    if args.print_hashes:
        print(hashes, end="")
        return
    require(hashes == (HERE / "source-ranges.tsv").read_text(encoding="utf8"),
            "source hashes differ")

    index = (HERE / "occurrence-index.txt").read_text(encoding="utf8").splitlines()
    for row in index:
        rel, num, literal = row.split(":")
        require(literal in NAMES and re.search(r"\b"+literal+r"\b",
                                               lines("CFSG/"+rel)[int(num)-1]), row)
    if args.rescan:
        hits = check_output(["rg", "--no-config", "-j", "2", "--only-matching", "-n",
                             "-g", "*.lean", PATTERN, "CFSG"], cwd=src, text=True)
        require(index == sorted(x[5:] for x in hits.splitlines()), "index differs")
    print("Verified", len(refs), "ranges and", len(index), "identifier occurrences.")
    if args.rescan:
        print("The full lexical rescan matched the index.")


if __name__ == "__main__":
    main()
