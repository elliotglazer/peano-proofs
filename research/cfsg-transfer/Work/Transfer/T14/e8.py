"""Check the E8 sign orbit used by Harris 5.1, with no Lean execution."""
from hashlib import sha1
import json
from pathlib import Path
import sys

OID = "3f0a1d47914cbb744bc80f49d8050972690a1cd9"
EDGES = [(0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
WORD = [0, 2, 3, 4, 5, 6, 7]


def require(test):
    if not test:
        raise ValueError("failed E8 sign test")


def parse(raw):
    require(sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == OID)
    src = raw.decode("utf8")

    def decl(name):
        val = src.split("def " + name + " :", 1)[1].split(":=", 1)[1].split("@[", 1)[0]
        return json.loads(val.translate(str.maketrans("()", "[]")))

    return decl("e8SignReps"), decl("e8SignOrbit")


def bits(seq):
    require(len(seq) == 8 and all(type(b) is bool for b in seq))
    return sum(1 << j for j, b in enumerate(seq) if b)


def toggle(i):
    return sum(1 << (a ^ b ^ i) for a, b in EDGES if i in (a, b))


def act(mask, word):
    for i in reversed(word):
        require(type(i) is int and 0 <= i < 8)
        if mask & (1 << i):
            mask ^= toggle(i)
    return mask


def orbit(rep):
    seen = {rep}
    todo = [rep]
    while todo:
        m = todo.pop()
        for i in range(8):
            n = act(m, [i])
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return seen


def check(reps, entries):
    require(reps == [0, 1, 3])
    buckets = [set() for _ in reps]
    for mask, idx, word in entries:
        require(type(idx) is int and 0 <= idx < 3)
        require(bits(mask) == act(reps[idx], word))
        buckets[idx].add(bits(mask))
    require(len(entries) == 256 and set.union(*buckets) == set(range(256)))
    require(buckets == [orbit(rep) for rep in reps])
    require(act(128, WORD) == reps[2])
    return [len(b) for b in buckets]


def main():
    raw = sys.stdin.buffer.read() if len(sys.argv) == 1 else Path(sys.argv[1]).read_bytes()
    seq, entries = parse(raw)
    reps = [bits(m) for m in seq]
    print("E8 signs:", len(entries), "word images; orbit sizes", check(reps, entries))
    print("Harris word:", WORD, "takes 128 to", act(128, WORD))
    bad = [entries[1][0], 0, entries[1][2]]
    for sample in (entries[1:], [bad] + entries[1:], [entries[0]] * 256):
        try:
            check(reps, sample)
        except ValueError:
            continue
        raise AssertionError("bad sample accepted")
    require(act(128, WORD[::-1]) != reps[2])
    print("4 negative controls rejected")


if __name__ == "__main__":
    main()
