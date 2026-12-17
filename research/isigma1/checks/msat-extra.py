"""Independent small comparisons for the reference LC evaluator.

    python -B checks/msat-extra.py

Requires Python 3.10+ with assertions enabled. The determinant, integral
coordinate, and small irreducibility routines come from the two companion
diagnostics. The p-index search here enumerates integral vectors, and the
residue tests enumerate homomorphisms to fields. Neither step uses the
reference evaluator's order enlargement or its Frobenius rank formula.
"""
from fractions import Fraction
from itertools import combinations, product
from math import lcm
from pathlib import Path
import runpy
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import erh_lc as lc

small = runpy.run_path(str(Path(__file__).with_name("msat-irreducible.py")))
tools = small["tools"]


def is_integral(f, x):
    """Test the characteristic polynomial of multiplication by x."""
    d = len(x)
    den = lcm(*(a.denominator for a in x))
    row = tuple(int(den*a) for a in x)
    rows = []
    for _ in range(d):
        rows.append(row)
        row = (-row[-1]*f[0],) + tuple(
            row[j-1]-row[-1]*f[j] for j in range(1, d))
    for k in range(1, d+1):
        elementary = sum(small["determinant"](
            [[rows[i][j] for j in indices] for i in indices])
            for indices in combinations(range(d), k))
        if elementary % den**k:
            return False
    return True


def enlarge_once(f, basis, p):
    """Search the projective lines of (1/p)L modulo L."""
    d = len(basis)
    for j in range(d):
        for tail in product(range(p), repeat=d-1-j):
            c = (0,)*j + (1,) + tail
            x = tuple(Fraction(y)/p for y in tools["linear"](c, basis))
            if is_integral(f, x):
                basis[j] = x
                return True
    return False


def local_table(f, disc, p):
    """Return v_p([O:A]) and an order table if p divides the index."""
    d = len(f)-1
    basis = [tools["unit"](d, i) for i in range(d)]
    steps = 0
    while disc % (p*p) == 0 and enlarge_once(f, basis, p):
        disc //= p*p
        steps += 1
    if steps == 0:
        return 0, None
    return steps, tools["order_table"](f, basis)


def field(q):
    if q == 4:
        # Binary digits a+bu, u^2=u+1.
        add = lambda x, y: x ^ y
        mul = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
        return 2, add, mul
    assert q in (2, 3, 5)
    add = lambda x, y: (x+y) % q
    mul = tuple(tuple((x*y) % q for y in range(q)) for x in range(q))
    return q, add, mul


def hom_count(f, table, q):
    """Count unital maps from the local order to F_q."""
    p, add, mul = field(q)
    if table is None:
        # A map from Z[t]/(f) is determined by a root of f.
        roots = 0
        for a in range(q):
            value = 0
            for c in reversed(f):
                value = add(mul[value][a], c % p)
            roots += value == 0
        return roots
    d = len(table)
    constraints = [(i, j, [(k, c % p) for k, c in enumerate(table[i][j]) if c % p])
                   for i in range(d) for j in range(i+1)]
    count = 0
    for x in product(range(q), repeat=d):
        if not any(x):
            continue
        for i, j, terms in constraints:
            rhs = 0
            for k, c in terms:
                rhs = add(rhs, mul[c][x[k]])
            if rhs != mul[x[i]][x[j]]:
                break
        else:
            count += 1
    return count


def check_polynomials():
    total = valid = enlarged = raw_errors_2 = raw_errors_5 = 0
    for d in range(1, 5):
        for coefficients in product(range(-2, 3), repeat=d):
            f = coefficients+(1,)
            total += 1
            result = lc.evaluate(f, 5, details=True)
            assert result["valid_input"] == small["elementary"](f), f
            if not result["valid_input"]:
                assert result["lc"] is None and result["predicate"], f
                continue
            valid += 1
            disc = small["discriminant"](f)
            assert result["disc_abs"] == disc, f
            at_two = lc.evaluate(f, 2)
            assert [entry["p"] for entry in result["local"]] == [2, 3, 5], f
            norm = raw = 1
            for entry in result["local"]:
                p = entry["p"]
                index, table = local_table(f, disc, p)
                enlarged += index > 0
                assert sum(entry["order_index_powers"]) == index, (f, p)
                targets = (2, 4) if p == 2 else (p,)
                exponent = 0
                for q in targets:
                    count = hom_count(f, table, q)
                    check = sum(h for h in entry["degrees"]
                                if (2 if q == 4 else 1) % h == 0)
                    assert count == check, (f, p, q)
                    exponent += count
                    unsaturated = hom_count(f, None, q)
                    raw *= p**unsaturated
                    if q == 2:
                        assert at_two["norm"] == 2**count and at_two["lc"], f
                        raw_errors_2 += unsaturated != count
                assert entry["norm_exponent"] == exponent, (f, p)
                norm *= p**exponent
            assert result["norm"] == norm and result["lc"], f
            raw_errors_5 += raw != norm
    assert (total, valid, enlarged) == (780, 446, 15)
    assert (raw_errors_2, raw_errors_5) == (13, 0)
    print(f"{total} monic polynomials, {valid} valid inputs at n=2 and 5, "
          f"{enlarged} enlarged (f,p) pairs.")
    print(f"Wrong unsaturated norms at n=2 and 5 respectively: "
          f"{raw_errors_2} and {raw_errors_5}.")


def coefficients(k):
    return tuple(a for a in range(1-2**k, 2**k) if max(1, abs(a).bit_length()) == k)


def short_encodings(bound):
    """Generate the syntax forward from the lengths, independently of decode."""
    words = {}
    # Minimum total length 5(d+1)+1. k_i>=1.
    for d in range(1, (bound-1)//5):
        max_k = 1+(bound-5*(d+1)-1)//2
        for lengths in product(range(1, max_k+1), repeat=d+1):
            remaining = bound-3*(d+1)-2*sum(lengths)
            if remaining < 1:
                continue
            for f in product(*(coefficients(k) for k in lengths)):
                prefix = "1"*d+"0"
                for a, k in zip(f, lengths):
                    prefix += str(int(a < 0))+"1"*k+"0"+format(abs(a), "b")
                for n in range(1, remaining+1):
                    word = prefix+"1"*n
                    assert len(word) <= bound and word not in words
                    assert lc.encode(f, n) == word
                    words[word] = f, n
    return words


def check_words():
    words = short_encodings(18)
    total = canonical = valid = 0
    for length in range(19):
        for word in map("".join, product("01", repeat=length)):
            total += 1
            try:
                parsed = lc.decode(word)
            except ValueError:
                assert word not in words, word
                assert lc.predicate(word), word
            else:
                canonical += 1
                assert parsed == words[word], word
                f, n = parsed
                admissible = f[-1] == 1 and small["elementary"](f)
                result = lc.evaluate_bits(word)
                assert result["valid_input"] == admissible, word
                assert result["predicate"] and result["lc"] is (True if admissible else None)
                valid += admissible
    assert (total, canonical, valid) == (524287, 981, 143)
    assert canonical == len(words)
    print(f"{total} binary words of lengths 0 through 18, {canonical} canonical, "
          f"{valid} valid inputs.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions for these diagnostics.")
    check_polynomials()
    check_words()
