"""Replay and challenge the extended specification. Run in a fresh process."""
import argparse
from collections import Counter
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile
import rank

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("verifier", type=Path, nargs="?")
parser.add_argument("--samples", type=Path, help="save binary cases for another checker")
opts = parser.parse_args()
assert __debug__
b = rank.build()
spec = b.header()
binary = b.binary()
for ext, data in [("mm0", spec), ("mmb", binary)]:
    name = "rank." + ext
    assert (here / name).read_bytes() == data
    print(name, len(data), sha256(data).hexdigest())
print(len(b.sorts), "sorts,", len(b.terms), "terms,", len(b.rules)-len(b.proofs),
      "axioms/rules,", len(b.proofs), "theorems")
assert tuple(b.proofs) == ("cancelRight", "cellUnique", "simpleMask")
for name, proof in b.proofs.items():
    assert not b.rules[name][1]
    all_nodes = Counter()
    shared = set()

    def count(p):
        assert not p.name.startswith("#")
        all_nodes[p.name] += 1
        shared.add(p)
        for q in p.proofs:
            count(q)

    count(proof)
    counts = Counter(p.name for p in shared)
    assert counts["induct"] == int(name != "cellUnique")
    if name == "simpleMask":
        assert counts["cellUnique"] == 1
    if name == "cellUnique":
        assert counts["cancelRight"] == 1
    print(name, sum(all_nodes.values()), "tree applications,", len(shared), "shared, 0 premises,",
          counts["induct"], "direct induction rules")
    print(" ".join(f"{n}={v}" for n, v in sorted(counts.items())))
if opts.verifier is None:
    print("No external check requested.")
    raise SystemExit(0)


def test(label, header, data, accept=False):
    assert (header == spec and data == binary) == accept
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "mask.mmb"
        f.write_bytes(data)
        r = subprocess.run([str(opts.verifier.resolve()), str(f)], input=header,
                           capture_output=True, timeout=25)
    if (r.returncode == 0) != accept or r.returncode < 0:
        raise ValueError((label, r.returncode, r.stderr[:500]))
    if opts.samples is not None and header == spec:
        assert (data == binary) == accept
        with (opts.samples / ("rank." + label + ".mmb")).open("xb") as out:
            out.write(data)
    print(label, "accepted" if accept else "rejected", r.returncode)


test("original", spec, binary, True)
for name in b.proofs:
    test("unproved-" + name, spec, b.binary(damage=name))


def damage(p, rule, mutate):
    if p.name == rule:
        return mutate(p)
    for i, q in enumerate(p.proofs):
        v = damage(q, rule, mutate)
        if v is not None:
            return replace(p, proofs=(*p.proofs[:i], v, *p.proofs[i+1:]))
    return None


def challenge(label, rule, mutate):
    orig = b.proofs["simpleMask"]
    bad = damage(orig, rule, mutate)
    assert bad is not None and bad != orig
    b.proofs["simpleMask"] = bad
    test(label, spec, b.binary())
    b.proofs["simpleMask"] = orig


challenge("unguarded-induction", "induct",
          lambda p: replace(p, proofs=(p.proofs[0].proofs[0], *p.proofs[1:])))
challenge("captured-replacement", "substBex",
          lambda p: replace(p, args=(*p.args[:2], p.args[1], *p.args[3:])))
challenge("same-binder", "boundCases",
          lambda p: replace(p, args=(p.args[0], p.args[0], *p.args[2:])))
challenge("unjustified-remainder-value", "cellUnique",
          lambda p: replace(p, args=(*p.args[:3], p.args[2], *p.args[4:])))
for name, start, end in [
        ("rank-direction", b"(lt s r)", b"(lt r s)"),
        ("vacuous-antecedent", b"(lt zero a)", b"(lt a zero)"),
        ("mask-read", b"(eq maskCode ", b"(eq maskStep "),
        ("existential-conclusion", b"(ball n target ", b"(bex n target ")]:
    test(name, spec.replace(start, end), binary)
test("truncation", spec, binary[:len(binary)//2])
assert b.header() == spec and b.binary() == binary
print("The admissibility of the declared rules is a separate mathematical check.")
