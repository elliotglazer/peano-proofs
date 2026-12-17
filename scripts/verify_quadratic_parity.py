#!/usr/bin/env python3
"""Replay the quadratic parity identity using integer multiplicities."""
import base64
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = (0, 0, 0, 0)
EXPECTED_TIMES = [1, 2, 3, 4, 7]
EXPECTED_COUNTS = [3876, 2619, 213, 524, 3]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(certificate):
    require(certificate["times"] == EXPECTED_TIMES, "unexpected time list")
    require(certificate["counts"] == EXPECTED_COUNTS, "unexpected support sizes")
    require(certificate["order"] == ["x", "y", "u", "v"], "unexpected variable order")
    bias = certificate["exponent_bias"]
    require(type(bias) is int and 0 <= bias <= 255, "invalid exponent bias")
    data = base64.b64decode(certificate["data"], validate=True)
    require(len(data) == 4 * sum(EXPECTED_COUNTS), "wrong encoded length")

    multiplicity = Counter()
    offset = 0
    for t, count in zip(EXPECTED_TIMES, EXPECTED_COUNTS):
        support = set()
        for _ in range(count):
            point = tuple(byte - bias for byte in data[offset:offset + 4])
            offset += 4
            require(point not in support, f"repeated multiplier term at t={t}")
            support.add(point)
            x, y, u, v = point
            multiplicity.update((
                point,
                (x + t, y, u + t*t, v),
                (x, y + t, u, v + t*t),
            ))

    require(len(multiplicity) == 10300, "unexpected count before reduction")
    require(multiplicity[ORIGIN] == 3, "unexpected origin multiplicity")
    odd = {point for point, n in multiplicity.items() if n % 2}
    require(odd == {ORIGIN}, "parity identity failed")
    return len(multiplicity), multiplicity[ORIGIN]


if __name__ == "__main__":
    path = ROOT / "research" / "quadratic-parity-7235.json"
    count, origin = verify(json.loads(path.read_text(encoding="utf-8")))
    print(f"Verified: {count:,} distinct monomials, origin multiplicity {origin}, "
          "only the origin survives mod 2.")
