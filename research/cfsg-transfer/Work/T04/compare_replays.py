"""Compare *all* P1 and P2 coefficients with independent.py, after redoing T04."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import review_exponent


def compare():
    polys, residues = review_exponent.run()
    folder = Path(__file__).resolve().parents[2] / "HighRank/projective/ree"
    source = folder / "independent.py"
    key = sha256(source.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    if key != "adc50cc8f54cd94fca102f39629bd3c016eb8881be282018393e3b38b59f56f1":
        raise ValueError("source changed")
    spec = spec_from_file_location("checked_source", source)
    other = module_from_spec(spec)
    spec.loader.exec_module(other)
    data = json.loads((folder / "witnesses.json").read_bytes())
    previous = None
    for row, poly in zip(data["specializations"], polys, strict=True):
        k, ell, distance, sign, values = row
        if previous != k:
            other.make_field(k)
            previous = k
        z = []
        for i in range(4):
            turns, index = divmod(i, ell)
            if sign == -1:
                turns = max(1, 3//ell)-turns
            z.append(other.Poly(values[index]) ** (3**(distance*turns)))
        # The symmetric Bezout determinant has the opposite sign.
        if tuple((-other.relation_polynomial(z)).v) != poly:
            raise ArithmeticError("P1 polynomial mismatch")
    print("exact P1 polynomial matches", len(polys), flush=True)

    if list(residues) != list(other.candidates()):
        raise ArithmeticError("candidate discrepancy")
    other_rings = {int(f): other.F3Ring(int(f), {int(i): c for i, c in a.items()})
                   for f, a in data["moduli"].items()}
    for (f, j), residue in residues.items():
        x = other_rings[f].residual(j)
        if x != sum(c << (24*i) for i, c in enumerate(residue)):
            raise ArithmeticError("P2 remainder mismatch")
    print("exact P2 remainder matches", len(residues))


if __name__ == "__main__":
    compare()
