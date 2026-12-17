"""Short independent controls, plus corrupt-input tests of the C++ checker."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys
import cover
import sieve


def need(test, what):
    if not test:
        raise ValueError(what)


def simple_prime(n):
    return n >= 2 and all(n % d for d in range(2, n) if d*d <= n)


def test_small():
    count = accepted = 0
    for h in [2, 4, 8, 16, 32, 64, 128, 256, 1024]:
        size = min(1600, 16000//h+1)
        marks = sieve.progression(h, size)
        for i, bit in enumerate(marks):
            v = h*i+1
            answer = simple_prime(v)
            count += 1
            need(answer == bool(bit), ("sieve", v))
            a = cover.witness(h, i)
            if a:
                need(answer and pow(a, (v-1)//2, v) == v-1, ("order", v))
                accepted += 1
    print("Direct factor tests", count, "positive order witnesses", accepted)

    # An Euler congruence alone can accept a composite for this modulus.
    # Use a case which passes the generator's small-divisor filter too.
    for v in range(33, 1000000, 4):
        if any(v % p == 0 for p in (3,5,7,11,13,17,19,23,29,31)):
            continue
        if pow(2, v//2, v) == v-1:
            div = next((d for d in range(3, 1001, 2)
                        if d*d <= v and v%d == 0), None)
            if div is not None:
                need(not cover.witness(4, v//4), "Euler pseudoprime accepted")
                print("Excluded Euler pseudoprime", v, "factor", div)
                break
    else:
        raise ValueError("missing pseudoprime test")


def mutants(exe, trace):
    original = Path(trace).read_bytes()
    rep = bytearray(original)
    rep[0] = 0                              # the number 1
    table = bytearray(original)
    table[1+4] = 2                          # index 4 would give 9
    first = 1+cover.W+cover.C
    anchor = bytearray(original)
    anchor[first:first+3] = b'\4\0\2'        # index 4 in the first block
    missing = bytearray(original)
    missing[first:first+3] = b'\0\0\0'       # no first-block anchors
    gap = bytearray(original)
    gap[0] = 2                              # prime 5 loses 9
    with TemporaryDirectory() as temp:
        path = Path(temp)/"bad.bin"
        for data, why in [
                (original[:1], "incomplete file"),
                (rep, "bad odd representative"),
                (table, "bad small prime"),
                (anchor, "bad anchor prime"),
                (missing, "uncovered sum"),
                (gap, "gap between intervals"),
                (original+b'\0', "trailing bytes or read error")]:
            path.write_bytes(data)
            p = run([str(Path(exe).resolve()), str(path)], capture_output=True, text=True)
            need(p.returncode == 1 and p.stderr.strip() == "Rejected: "+why,
                 (why, p.returncode, p.stderr))
            print("Expected rejection", why)


if __name__ == "__main__":
    test_small()
    if len(sys.argv) == 3:
        mutants(*sys.argv[1:])
    elif len(sys.argv) != 1:
        raise SystemExit("usage: control.py [REPLAY FILE]")

