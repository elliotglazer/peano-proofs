"""Bounded exact examples for the two-endpoint and signed-count calculation.

Only Python 3.9+ standard library. There is no full compressor, accelerator,
asymptotic estimate or proof verifier in this file.
"""
from fractions import Fraction
from itertools import product, permutations
from math import prod


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def bits(n):
    return product((0, 1), repeat=n)


def sign(t):
    return (-1 if t < 0 else 1) if t else 0


def digits(t):
    return [(k, sign(t)) for k in range(abs(t).bit_length())
            if abs(t) & (1 << k)]


def integer_tables():
    """Local contractions followed by independent signed digit expansion."""
    count = 0
    for n in range(4):
        for values in product(range(-7, 8), repeat=n):
            mass = sum((1 << sum(j for j, s in row)) * prod(s for j, s in row)
                       for row in product(*(digits(t) for t in values)))
            require(mass == prod(values), "wrong integer after local contractions")
            count += 1
    wrong = sum(1 << (2*k) for k, _ in digits(3))
    require(wrong == 5 and wrong != 3*3, "shared digit control")
    return count


def sorted_trace(records):
    """Bitonic network over (address, time, old, new). Record every layer."""
    n = len(records)
    require(n > 0 and not n & (n-1), "power of two")
    x, layers = list(records), []
    length = 2
    while length <= n:
        jump = length // 2
        while jump:
            for i in range(n):
                j = i ^ jump
                if j > i:
                    lo, hi = sorted((x[i], x[j]), key=lambda r: r[:2])
                    x[i], x[j] = (lo, hi) if not i & length else (hi, lo)
            layers.append(tuple(x))
            jump //= 2
        length *= 2
    return tuple(layers)


def valid(records, layers):
    if not layers or any(t != i for i, (_, t, _, _) in enumerate(records)):
        return False
    if sorted_trace(records) != layers:
        return False
    prior, last = None, -1
    for addr, time, old, new in layers[-1]:
        if old != (last if addr == prior else 0):
            return False
        prior, last = addr, new
    return True


def temporal_check():
    """For each short read/write program enumerate *all* former-value claims."""
    total = 0
    for addresses in bits(4):
        for commands in product((None, 0, 1), repeat=4):
            memory, expected = [0, 0], []
            for a, cmd in zip(addresses, commands):
                expected.append(memory[a])
                if cmd is not None:
                    memory[a] = cmd
            good = []
            for olds in bits(4):
                rows = [(a, t, b, b if cmd is None else cmd)
                        for t, (a, b, cmd) in enumerate(zip(addresses, olds, commands))]
                layers = sorted_trace(rows)
                require(layers[-1] == tuple(sorted(rows)), "bitonic order")
                if valid(rows, layers):
                    good.append(olds)
                    # Keep the last sorted records fixed and corrupt the first layer.
                    corrupt = ((layers[0][1], layers[0][0], *layers[0][2:]), *layers[1:])
                    require(not valid(rows, corrupt), "accepted false comparison copy")
                total += 1
            require(good == [tuple(expected)], "trace was not forced")
    return total


# Each tuple has distinct names, pin, exponent, legal flag. In particular
# selectors "" and "0" are distinct despite coinciding padded contents.
SELECTORS = (("", 0, 0, True), ("0", 0, 0, True),
             ("1", 1, -1, True), ("10", 0, 0, False))
DESCRIPTORS = ((0, 0, 0, True), (1, 1, 1, True), (2, 1, -1, False))


def pin_rows(bucket):
    for d, x, a, legal in SELECTORS:
        for t, y, b, good in DESCRIPTORS:
            if legal and good and a+b == bucket:
                yield d, t, (x, y)


def compiled(bucket, truth, force_tail=True):
    """One wire, two checked copies and one zero pad in a two-bit slice.

    Compare a fixed-width guess encoding and explicit message assignment
    with a direct sum over legal variable-length selectors and descriptors.
    Each task reads the corresponding endpoint, with its sign on the last task.
    """
    weight, paths = 0, 0
    for length in range(4):
        for contents in bits(2):
            if length > 2 or any(contents[length:]):
                continue
            name = ''.join(map(str, contents[:length]))
            for t in range(4):
                ds = [item for item in SELECTORS if item[0] == name and item[3]]
                ts = [item for item in DESCRIPTORS if item[0] == t and item[3]]
                if len(ds) != 1 or len(ts) != 1 or ds[0][2] + ts[0][2] != bucket:
                    continue
                address = 2*ds[0][1] + ts[0][1]
                for msg, tail in bits(2):
                    if force_tail and tail:
                        continue
                    # Enumerate the two endpoint assignments independently.
                    for source, dest in bits(2):
                        if source != msg or dest != msg or source != (address & 1):
                            continue
                        table_value = truth[(address & 2) + dest]
                        paths += int(bool(table_value))
                        weight += table_value
    return weight, paths


def coefficients():
    cases = 0
    for truth in product((-1, 0, 1), repeat=4):
        for j in range(-2, 3):
            values = [truth[2*x+y] for _, _, (x, y) in pin_rows(j)]
            require(compiled(j, truth) == (sum(values), sum(map(abs, values))),
                    "coincident pins or multiplicity")
            cases += 1
    table = (-1, 0, 0, 0)
    require(compiled(0, table) == (-2, 2), "repeated selectors at equal pins")
    require(compiled(2, table) == (0, 0), "wrong exponent bucket")
    require(compiled(0, table, force_tail=False) == (-4, 4), "free pad control")
    quotient = set(pins for _, _, pins in pin_rows(0))
    require(sum(table[2*x+y] for x, y in quotient) == -1, "collapsed pins control")
    return cases


def endpoints():
    cases = 0
    for rails in range(5):
        n = 1 << rails
        for perm in permutations(range(rails)):
            def route(r):
                return tuple(r[i] for i in perm)
            require(len({route(r) for r in bits(rails)}) == n, "lost alphabet")
            for a in bits(rails):
                for b in bits(rails):
                    require((route(a) == route(b)) == (a == b), "identity mismatch")
                    cases += 1
    # A joint permutation of entry positions need not preserve rank.
    identity = (1, 0, 0, 1)
    def det(m):
        return m[0]*m[3] - m[1]*m[2]
    require(det(identity) == 1 and det(tuple(identity[i] for i in [0, 3, 2, 1])) == 0,
            "joint routing control")
    return cases


def tail_check():
    """Exact rational equality at and just outside both cutoff boundaries."""
    E = 2
    powers = (-30*E-1, -30*E, 0, 20*E-1, 20*E)
    cases = 0
    for a in product((-1, 0, 1), repeat=len(powers)):
        entries = [(j, t*Fraction(2)**j) for j, t in zip(powers, a)]
        low = sum(x for j, x in entries if j < -30*E)
        keep = sum(x for j, x in entries if -30*E <= j < 20*E)
        high = sum(x for j, x in entries if 20*E <= j)
        require(low + keep + high == sum(x for j, x in entries), "weight mismatch")
        require(abs(low) <= Fraction(2)**(-21*E), "small tail")
        require(high % (1 << (20*E)) == 0, "high divisibility")
        cases += 1
    require((Fraction(1, 2)*(1 << (20*E))) % (1 << (20*E)) != 0,
            "high divisibility requires integrality")
    return cases


if __name__ == "__main__":
    print("Products of independent signed digits", integer_tables())
    print("Proposed memory traces", temporal_check())
    print("Exterior coefficient tests", coefficients())
    print("Separate-terminal comparisons", endpoints())
    print("Dyadic boundary sums", tail_check())
    print("Controls: shared digit, altered comparator, wrong bucket, free padding,")
    print("collapsed selectors, joint permutation and nonintegral high part detected.")
    print("Finite diagnostics only. No full accelerator or universal bound is checked.")
