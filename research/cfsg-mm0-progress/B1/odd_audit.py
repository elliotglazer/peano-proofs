"""Replay the B1 arithmetic adapter and inspect its exact statement.

The formula reader in check_boundary uses the independent readers shipped
with the earlier inputs. No theorem generator functions enter that comparison.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "Shared" / "mm0"
sys.path.insert(0, str(SHARED))
from eight_boundary import (arrow, block, boxed, boundary, eq, false, image_of_subgroup,
                            image_premise, join, no, one, pr_imp, renamed, s, some, theorem)
from local_boundary import free

if not __debug__:
    raise RuntimeError("Do not disable assertions")


def check_boundary(data):
    base = (SHARED / "local.mm0").read_bytes()
    assert data.startswith(base.rstrip())
    extra = data[len(base.rstrip()):]
    assert re.findall(rb"^(?:theorem|axiom) (\w+)", extra, re.M) == [
        b"oddSimpleEven", b"localFromOddMinimum"]
    text = data.decode("ascii")
    even = some("factor", eq(("mul", "factor", s(one)), "n"), s("n"))
    raw = boundary.guard_expr
    abelian = boundary.ab_expr
    is_bad = join(raw, arrow(abelian, false), arrow(even, false))
    src = "sourceN sourceB sourceC"
    dst = "imageN imageB imageC"
    sigma = dict(zip(("n", "b", "c"), src.split()))
    tau = dict(zip(("n", "b", "c"), dst.split()))
    descends = boxed("ex", dst, join(renamed(is_bad, tau), renamed(image_of_subgroup(), sigma)))
    minimal = boxed("ex", src, join(renamed(is_bad, sigma), arrow(descends, false)))
    premise = pr_imp(minimal, false)
    assert not free(minimal)
    first = theorem(text, "oddSimpleEven")
    assert first == [premise, pr_imp(join(raw, no(abelian)), even)]
    local = theorem(text, "localInputs")
    assert local[5] == pr_imp(join(raw, no(abelian), image_premise()), even)
    root = theorem(text, "localFromOddMinimum")
    assert len(local) == len(root) == 14
    assert root == local[:5] + [premise] + local[6:]
    print("Checked exact closed minimum denial, unconditional input guard and evenness test.")
    print("Matched five syntax and seven other branch premises and original root conclusion.")


def dependencies(data, binary):
    from inventory import statements, actions
    declarations = re.findall(rb"^(axiom|theorem) (\w+)(?=[ :])", data, re.M)
    names = [x.decode() for _, x in declarations]
    assert len(set(names)) == len(names)
    blobs = list(statements(binary))
    header = len(blobs) - len(names)
    assert header > 0 and all(k in (4, 5) for k, _, _ in blobs[:header])
    deps = {}
    axioms = set()
    result = {}
    for i, ((kind, _), name) in enumerate(zip(declarations, names)):
        tag, offset, blob = blobs[i + header]
        assert tag == (6 if kind == b"theorem" else 2)
        if tag == 2:
            axioms.add(name)
        used = set()
        hyps = 0
        for op, addr in actions(blob):
            if op in (0x14, 0x15):
                assert addr < i
                used.add(names[addr])
            if op == 0x16:
                hyps += 1
        deps[name] = used.union(*(deps[u] for u in used))
        if name in ("oddSimpleEven", "localFromOddMinimum"):
            result[name] = (hyps, used, offset, blob)
    assert len(axioms) == 67 and len(names) - len(axioms) == 140
    assert result["oddSimpleEven"][0] == 1
    assert {"induct", "sigmaEx", "properSmaller", "properHalf"} <= deps["oddSimpleEven"]
    assert "localInputs" not in deps["oddSimpleEven"]
    assert result["localFromOddMinimum"][0] == 13
    assert {"oddSimpleEven", "localInputs"} <= result["localFromOddMinimum"][1]
    for key in result:
        print(key, "premises", result[key][0], "prior theorems", len(deps[key] - axioms),
              "prior primitive rules", len(deps[key] & axioms))
    return result


def rebuild(data, binary):
    import odd_adapter as producer
    producer.construct_local()
    producer.eliminate_minimal()
    producer.consume()
    assert producer.b.header() == data and producer.b.binary() == binary
    print("Regenerated the specification and proof byte for byte.")
    return producer.b


def verify_c(checker, spec, binary, extra, generator, mutate):
    # Temporary files contain only the producer's newly generated negative examples.
    temp_root = HERE.parents[1] / "work" / "b1"
    scratch = temp_root if temp_root.is_dir() else HERE
    with TemporaryDirectory(dir=scratch) as folder:
        test = Path(folder) / "check.mmb"
        def run(header, proof, good):
            test.write_bytes(proof)
            p = subprocess.run([str(checker.resolve()), str(test)], input=header,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
            assert p.returncode in ((0,) if good else (255, 4294967295)), p.returncode

        run(spec, binary, True)
        print("C accepted the specification and proof.")
        if not mutate:
            return
        for target in extra:
            run(spec, generator.binary(damage=target), False)
        edits = [
            (b"(ex sourceN", b"(al sourceN"),
            (b"(ex imageB", b"(al imageB"),
            (b"(ball imageN u", b"(bex imageN u"),
            (b"(lt d sourceN)", b"(lt sourceN d)"),
            (b"(mul factor (succ (succ zero)))", b"(mul factor (succ zero))"),
            (b"(lt (succ zero) imageN)", b"(lt zero imageN)"),
            (b"(lt s r)", b"(lt r s)"),
            (b"(lt zero sourceC)", b"(lt sourceC zero)"),
            (b"(mul sourceN x)", b"(mul sourceN y)"),
            (b"(add (mul imageN x) y)", b"(add (mul imageN y) x)"),
            (b"(lt zero h)", b"(lt h zero)"),
        ]
        for target in extra:
            at = spec.index(("theorem " + target + " ").encode())
            end = spec.index(b";", at)
            for old, new in edits:
                loc = spec.index(old, at, end)
                run(spec[:loc] + new + spec[loc+len(old):], binary, False)
        print("C rejected", len(extra) * (1 + len(edits)), "missing proofs and statement mutations.")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--ccheck", type=Path)
    parser.add_argument("--js", type=Path)
    parser.add_argument("--mutations", action="store_true")
    args = parser.parse_args()
    if args.mutations and not args.ccheck:
        parser.error("The negative checks require --ccheck.")
    spec = (HERE / "odd.mm0").read_bytes()
    proof = (HERE / "odd.mmb").read_bytes()
    for file, data in (("odd.mm0", spec), ("odd.mmb", proof)):
        print(file, len(data), sha256(data).hexdigest())
    check_boundary(spec)
    extra = dependencies(spec, proof)
    generator = rebuild(spec, proof)
    if args.ccheck:
        verify_c(args.ccheck, spec, proof, extra, generator, args.mutations)
    else:
        print("C verification skipped.")
    if args.js:
        command = ["node", "--no-warnings", "--experimental-transform-types",
                   str(SHARED / "verify.mjs"), str(args.js.resolve()), "odd.mmb"]
        verified = subprocess.run(command, cwd=HERE, check=True, timeout=180, capture_output=True)
        print(verified.stdout.decode().strip())
    else:
        print("JavaScript verification skipped.")
