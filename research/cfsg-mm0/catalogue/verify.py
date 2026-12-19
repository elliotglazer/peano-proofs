"""Verify each integer left inverse and decompose balanced words. No search imports."""
from pathlib import Path
from hashlib import sha256
import json

assert __debug__


def inverse(w):
    return [k ^ 1 for k in reversed(w)]


def reduce_word(w):
    reduced = []
    for a in w:
        if reduced and reduced[-1] == a ^ 1:
            reduced.pop()
        else:
            reduced.append(a)
    return reduced


def peel(w):
    # Write a reduced word as U V U^-1 W and leave V W for the next step.
    data = []
    current = reduce_word(w)
    while current:
        best = None
        for last, letter in enumerate(current):
            if letter != current[0] ^ 1:
                continue
            j = 1
            while 2*j+2 <= last+1 and current[j] == current[last-j] ^ 1:
                j += 1
            if best is None or j > best[0]:
                best = j, last
        assert best, "unbalanced"
        j, last = best
        u, v = current[:j], current[j:last+1-j]
        data.append((u, v))
        current = reduce_word(v + current[last+1:])
    return data


def evaluate_pairs(pairs):
    rebuilt = []
    for u, v in pairs:
        rebuilt += u + v + inverse(u) + inverse(v)
    return reduce_word(rebuilt)


def coefficient_word(row, words):
    out = []
    old = -1
    for j, m in row:
        assert type(j) is type(m) is int and m != 0 and old < j < len(words)
        old = j
        out += (words[j] if m > 0 else inverse(words[j])) * abs(m)
    return out


def check_linear(row, words, d, g):
    totals = [0] * d
    for j, m in row:
        for a in words[j]:
            totals[a//2] += m if a % 2 == 0 else -m
    return totals == [int(i == g) for i in range(d)]


def verify(name, d, words, U):
    assert type(d) is int and 1 <= d <= 12 and len(U) == d
    assert all(type(a) is int and 0 <= a < 2*d for w in words for a in w)
    assert words == sorted(words)
    ways = []
    for i, row in enumerate(U):
        assert check_linear(row, words, d, i)
        # W evaluates to 1 in every assignment satisfying the presentation.
        # The exponent vector of W is e_i. Thus the following word is balanced.
        W = coefficient_word(row, words)
        target = inverse(W) + [2*i]
        pairs = peel(target)
        assert evaluate_pairs(pairs) == reduce_word(target)
        assert 2*len(pairs) <= len(target)
        # Altering any single nonzero coefficient contributing to the product
        # in a row with nonzero exponent vector must be detected.
        j = next(k for k, (index, a) in enumerate(row)
                 if any(words[index].count(2*p) != words[index].count(2*p+1) for p in range(d)))
        bad = [list(x) for x in row]
        bad[j][1] += 1
        assert not check_linear(bad, words, d, i)
        assert evaluate_pairs(pairs) != reduce_word(inverse(W) + [2*i+1])
        ways.append((len(target), len(pairs), max(abs(t) for _, t in row), len(row)))
    return ways


def main():
    here = Path(__file__).resolve().parent
    data = (here / "words.json").read_bytes()
    certs = (here / "inverses.jsonl").read_bytes()
    rows = json.loads(data)["rows"]
    rows_u = [json.loads(s) for s in certs.splitlines()]
    assert len(rows) == len(rows_u) == len(set(r["name"] for r in rows)) == 26
    print("words.json", sha256(data).hexdigest())
    print("inverses.jsonl", sha256(certs).hexdigest())
    print("index name generators relators letters max-balanced-length max-pairs max-abs-coeff source")
    results = []
    for j, (r, (name, U)) in enumerate(zip(rows, rows_u)):
        assert name == r["name"]
        w = r["words"]
        ways = verify(name, r["generators"], w, U)
        results.extend(ways)
        print(j, name, len(ways), len(w), sum(map(len, w)),
              *(max(x[k] for x in ways) for k in range(3)), r["source"])
    print("generators", len(results), "relators", sum(len(r["words"]) for r in rows),
          "letters", sum(len(w) for r in rows for w in r["words"]))
    print("max balanced length, pairs, absolute coefficient", *(max(x[k] for x in results)
                                                              for k in range(3)))
    print("nonzero coefficients", sum(x[3] for x in results))
    print(len(results), "damaged coefficients and", len(results), "flipped targets rejected")
    print("All left inverses and free reductions checked. No finiteness or simplicity claim.")


if __name__ == "__main__":
    main()
