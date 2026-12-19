"""Measure exact sharing on the same declarations, with and without proof backreferences."""
from pathlib import Path
import subprocess
import re
import sys
import tempfile
if "--rank" in sys.argv[1:]:
    sys.argv.remove("--rank")
    import rank as pilot
    stem = "rank"
else:
    import pilot
    stem = "finite"

assert __debug__ and len(sys.argv) <= 2
b = pilot.build()
root = Path(__file__).resolve().parent
header = (root / (stem + ".mm0")).read_bytes()
assert b.header() == header
assert b.binary() == (root / (stem + ".mmb")).read_bytes()


def count(tree, memo):
    if tree.name.startswith("#") or (memo is not None and tree in memo):
        return 0
    if memo is not None:
        memo.add(tree)
    return 1 + sum(count(ch, memo) for ch in tree.proofs)


print("Theorem, proof applications in tree, applications with sharing")
for name, proof in b.proofs.items():
    print(name, count(proof, None), count(proof, set()))

print("Specification bytes", len(header))
for share in ["tree", "all", "repeated"]:
    binary = b.binary(share=share)
    print("Proof sharing", share, "MMB bytes", len(binary))
    if len(sys.argv) > 1:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "pilot.mmb"
            path.write_bytes(binary)
            r = subprocess.run([str(Path(sys.argv[1]).resolve()), str(path)],
                               input=header, capture_output=True, check=True, timeout=25)
        lines = r.stderr.decode().splitlines()
        assert len(lines) == 6 and all(re.fullmatch(r"[a-z ]+ highwater: \d+ / \d+", line)
                                       for line in lines), lines
        print(*lines, sep="\n")
    else:
        print("No measurement of verifier occupancy.")
