"""Rebuild the pilot byte for byte and challenge the external verifier.

If no verifier is provided, only the reproducibility and rule-usage checks run.
"""
import argparse
from collections import Counter
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile
import pilot

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("verifier", nargs="?", type=Path)
parser.add_argument("--samples", type=Path, help="save binary cases for another checker")
opts = parser.parse_args()
assert __debug__
b = pilot.build()
header = b.header()
binary = b.binary()
for suffix, data in [("mm0", header), ("mmb", binary)]:
    path = root / ("finite." + suffix)
    assert data == path.read_bytes(), path
    print(path.name, len(data), sha256(data).hexdigest())

print(len(b.sorts), "sorts,", len(b.terms), "terms,", len(b.rules) - len(b.proofs),
      "axioms/rules,", len(b.proofs), "theorems")
for name, tree in b.proofs.items():
    used = set()

    def visit(proof):
        if proof not in used:
            used.add(proof)
            for q in proof.proofs:
                visit(q)

    visit(tree)
    costs = Counter(p.name for p in used)
    hyps = len(b.rules[name][1])
    assert all(costs["#" + str(i)] == 1 for i in range(hyps))
    assert costs["induct"] == int(name != "inputBounded")
    print(name, len(used) - hyps, "shared applications,", hyps, "hypotheses,",
          costs["induct"], "induction uses")
    print(" ".join(f"{key}={val}" for key, val in sorted(costs.items())
                   if not key.startswith("#")))

if not opts.verifier:
    print("No external verifier run.")
    raise SystemExit(0)


def check(name, mm0, mmb, accept=False):
    with tempfile.TemporaryDirectory() as directory:
        f = Path(directory) / "proof.mmb"
        f.write_bytes(mmb)
        r = subprocess.run([str(opts.verifier.resolve()), str(f)], input=mm0,
                           capture_output=True, timeout=25)
    if (r.returncode == 0) != accept or r.returncode < 0:
        raise ValueError((name, r.returncode, r.stderr[:500]))
    if opts.samples is not None and mm0 == header:
        assert (mmb == binary) == accept
        with (opts.samples / ("finite." + name + ".mmb")).open("xb") as out:
            out.write(mmb)
    print(name, "accepted" if accept else "rejected", r.returncode)


check("original", header, binary, True)
for theorem in b.proofs:
    check("unproved-" + theorem, header, b.binary(damage=theorem))
# Remove the induction permission, but leave the same formula.
tree = b.proofs["cancelRight"]
shape = tree.proofs[0]
assert shape.name == "sigmaZero"
b.proofs["cancelRight"] = replace(tree, proofs=(shape.proofs[0], *tree.proofs[1:]))
check("bd-in-sg-slot", header, b.binary())
# A bound index cannot double as the fresh step parameter.
b.proofs["cancelRight"] = replace(tree, args=("i", "i", tree.args[2]))
check("nonfresh-index", header, b.binary())
b.proofs["cancelRight"] = tree
# Give an actual proof of truth (the base) in place of formation evidence.
shell = b.proofs["sectionPasses"]
b.proofs["sectionPasses"] = replace(shell, proofs=(shell.proofs[1], *shell.proofs[1:]))
check("truth-in-sg-slot", header, b.binary())
b.proofs["sectionPasses"] = shell
# The statement must be read from the specification.
altered = header.replace(b"(pr (al i (ex v matrix)))", b"(pr (al i (al v matrix)))")
assert altered != header
check("changed-quantifier", altered, binary)
changed_rank = header.replace(b"(lt s r)", b"(lt r s)")
assert changed_rank != header
check("reversed-predecessor", changed_rank, binary)
check("truncated", header, binary[:len(binary) // 2])
assert header == b.header() and binary == b.binary()
print("Verified only the three theorem statements in this specification.")
