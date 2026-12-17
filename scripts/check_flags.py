"""Exact finite checks for the exterior flags paper. Python 3.11+, stdlib.

Generate the integer matrices in the original generators. Independently
count the ranks predicted by the change of coordinates in the paper.
The second calculation never uses a boundary matrix.
"""

from collections import Counter
from copy import deepcopy
from functools import cache
from heapq import heappush, heappop
from itertools import combinations_with_replacement
import json
from math import comb, gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "research" / "308-twisted-corner-integral-window-2026-12-14.md"


def require(test, message):
    if not test:
        raise ValueError(message)


def add(row, key, coefficient):
    total = row.get(key, 0) + coefficient
    if total:
        row[key] = total
    elif key in row:
        del row[key]


def unit_rank(columns):
    """Eliminate short columns first, allowing Euclid on a primitive row."""
    row_id = {}
    cols = [{row_id.setdefault(k, len(row_id)): v for k, v in c.items()} for c in columns if c]
    rows = {}
    active = set(range(len(cols)))
    queue = []
    for i, col in enumerate(cols):
        heappush(queue, (len(col), i))
        for key in col:
            rows.setdefault(key, set()).add(i)

    def clear(i, j, scale):
        # Add scale times column j to column i and update row lists.
        col = cols[i]
        for key, value in cols[j].items():
            if key not in col:
                if scale:
                    col[key] = scale * value
                    rows[key].add(i)
            else:
                col[key] += scale * value
                if not col[key]:
                    del col[key]
                    rows[key].remove(i)
        if cols[i]:
            heappush(queue, (len(cols[i]), i))
        else:
            active.remove(i)

    rank = 0
    while active:
        while queue:
            size, j = heappop(queue)
            if j not in active or len(cols[j]) != size:
                continue
            hit = min((r for r, v in cols[j].items() if abs(v) == 1),
                      key=lambda r: len(rows[r]), default=None)
            if hit is not None:
                break
        else:
            # Perform Euclidean column additions to produce a unit.
            hit = next((r for r, inds in rows.items() if inds and
                        gcd(*(cols[i][r] for i in inds)) == 1), None)
            require(hit is not None, "unresolved nonunit minor")
            x, *others = sorted(rows[hit])
            for y in others:
                while cols[y].get(hit, 0):
                    clear(x, y, -(cols[x][hit] // cols[y][hit]))
                    x, y = y, x
                if abs(cols[x][hit]) == 1:
                    break
            continue
        rank += 1
        for key in cols[j]:
            rows[key].remove(j)
        active.remove(j)
        for i in sorted(rows[hit]):
            clear(i, j, -cols[i][hit] * cols[j][hit])
    return rank


def masks(bits):
    sub = bits
    while sub:
        yield sub
        sub = (sub - 1) & bits
    yield 0


def counts(n, target, enlarged):
    return tuple(((target >> (2 * i)) & 3).bit_count() if enlarged
                 else (target >> i) & 1 for i in range(n))


def residual(demand, parts):
    return tuple(t + sum((m >> i) & 1 for m in parts)
                 for i, t in enumerate(demand[:-1]))


def undoubled_counts(n):
    total = nonleading = largest = 0

    def visit(demand, active, twisted, order):
        nonlocal total, nonleading, largest
        if not demand:
            total += 1
            largest = max(largest, order)
            if twisted:
                nonleading += 1
                require(active and all(b < target for b in masks(active)), "binary cut")
            else:
                require(active == target, "leading cut")
            return
        i = len(demand) - 1
        for slots in combinations_with_replacement(range(1 << i), demand[-1]):
            if any(m.bit_count() % 2 and v > 1 for m, v in Counter(slots).items()):
                continue
            visit(residual(demand, slots), active | ((0 in slots) << i),
                  twisted or any(slots), order + len(slots))

    for target in range(1, 1 << n):
        visit(counts(n, target, False), 0, False, 0)
    return total, nonleading, largest


class Algebra:
    """Monomials are sorted tuples of letter identifiers, coefficients first."""

    def __init__(self, n, enlarged):
        self.n, self.enlarged = n, enlarged
        self.height = 2 if enlarged else 1
        self.names = []
        self.deg, self.filtration, self.bit = [], [], []
        self.by_source = [[] for _ in range(n)]
        self.d = {}

        def new(kind, i, m, degree, bit=0):
            atom = len(self.names)
            self.names.append((kind, i, m))
            self.deg.append(degree)
            self.filtration.append(1 if kind == "h" else self.height)
            self.bit.append(bit)
            self.by_source[i].append(atom)
            self.d[atom] = {}
            return atom

        z = {(i, m): new("z", i, m, -m.bit_count())
             for i in range(n) for m in range(1 << i)}
        if enlarged:
            x = [new("X", i, 0, 0) for i in range(n)]
            h = {(i, m): new("h", i, m, 1 - m.bit_count())
                 for i in range(n) for m in range(1 << i)}
        e, f = [], []
        for i in range(n):
            b = 1 << (self.height * i)
            e.append(new("e", i, 0, 1, b))
            if enlarged:
                f.append(new("f", i, 0, 1, 2 * b))
                self.d[f[i]][x[i],] = 1
        # Solve d^2 e_i=0 and d(sum h_{i,S} e_S)=de_i-X_i by comparison.
        for i in range(n):
            for m in range(1 << i):
                exterior = tuple(e[j] for j in range(i) if (m >> j) & 1)
                self.d[e[i]][(z[i, m],) + exterior] = 1
                if enlarged:
                    self.d[h[i, m]][z[i, m],] = 1
                    if not m:
                        self.d[h[i, m]][x[i],] = -1
                for table in ([z, h] if enlarged else [z]):
                    a = table[i, m]
                    for word, value in self.differentiate(exterior).items():
                        mask = sum(1 << self.names[b][1] for b in word if self.bit[b])
                        coeff = tuple(b for b in word if not self.bit[b])
                        monomial, sign = self.normalize((a,) + coeff)
                        if sign:
                            add(self.d[table[i, mask]], monomial,
                                value * sign * (-1 if self.deg[a] % 2 == 0 else 1))

    def normalize(self, word):
        # Distinct odd letters only. Count earlier odd letters of larger index.
        odds, sign = 0, 1
        for a in word:
            if self.deg[a] % 2:
                if odds & (1 << a):
                    return (), 0
                if (odds >> (a+1)).bit_count() % 2:
                    sign = -sign
                odds |= 1 << a
        return tuple(sorted(word)), sign

    def differentiate(self, word):
        result, koszul = {}, 1
        for i, a in enumerate(word):
            for b, value in self.d[a].items():
                term, sign = self.normalize(word[:i] + b + word[i+1:])
                if sign:
                    add(result, term, koszul * value * sign)
            if self.deg[a] % 2:
                koszul = -koszul
        return result

    def grade(self, word):
        return sum(self.filtration[a] for a in word)

    def binary(self, word):
        return sum(self.bit[a] for a in word)

    def degree(self, word):
        return sum(self.deg[a] for a in word)

    def words(self, demand, current=()):
        if not demand:
            yield tuple(sorted(current))
            return
        atoms = self.by_source[len(demand) - 1]
        for slots in combinations_with_replacement(atoms, demand[-1]):
            if any(a == b and self.deg[a] % 2 for a, b in zip(slots, slots[1:])):
                continue
            parts = tuple(self.names[a][2] for a in slots)
            yield from self.words(residual(demand, parts), current + slots)

    def matrix(self, demand):
        basis = tuple(self.words(demand))
        data = {word: self.differentiate(word) for word in basis}
        require(len(data) == len(basis), "duplicate basis")
        self.info = {w: (self.degree(w), self.grade(w), self.binary(w)) for w in basis}
        for word, col in data.items():
            degree, grade, binary = self.info[word]
            square = {}
            for term, v in col.items():
                deg, g, b = self.info[term]
                require(deg == degree - 1 and g >= grade and b <= binary, "grading")
                for out, u in data[term].items():
                    add(square, out, u * v)
            require(not square, "nonzero square")
        return data

    def window(self, target, bottom, top=None, short=False):
        demand = counts(self.n, target, self.enlarged)
        q = target.bit_count()
        if getattr(self, "_demand", None) != demand:
            self._data = self.matrix(demand)
            self._demand = demand
        data = self._data

        def keep(w):
            _, grade, binary = self.info[w]
            return (binary < target and grade >= bottom
                    and not (short and grade == bottom and binary.bit_count() == q))

        if top is None:
            return {w: col for w, col in data.items() if keep(w)}
        return {w: {y: a for y, a in col.items() if self.info[y][1] <= top}
                for w, col in data.items() if keep(w) and self.info[w][1] <= top}

    def homology(self, matrix, reuse=None):
        # Reuse a reduction only for identical matrices with identical row
        # and column labels in the two complexes for the same target.
        if reuse is None:
            reuse = {}
        groups = {}
        for w, col in matrix.items():
            groups.setdefault(self.info[w][0], {})[w] = col
            require(all(t in matrix for t in col), "broken window")
        dimensions = Counter({d: len(group) for d, group in groups.items()})
        for d, group in groups.items():
            if d in reuse and reuse[d][0] == group:
                rank = reuse[d][1]
            else:
                rank = unit_rank(group.values())
                reuse[d] = group, rank
            dimensions[d] -= rank
            dimensions[d-1] -= rank
        require(min(dimensions.values(), default=0) >= 0, "negative dimension")
        return +dimensions


def audit_fixture(algebra, fixture):
    letters = "azuZvwtEFG"
    require(set(fixture) == {"order2Through4", "fullFormal"}, "fixture keys")
    for name, top in (("order2Through4", 4), ("fullFormal", None)):
        record = fixture[name]
        matrix = algebra.window(6, 2, top)
        require(algebra.homology(matrix) == {1: 1}, "twisted ranks")
        formula = {''.join(letters[a] for a in word): word for word in matrix}
        grades = {str(algebra.degree(w)) for w in matrix}
        require(set(record) == {"basis", "columns", "invariantDiagonals"}
                and all(set(data) == grades for data in record.values()), "fixture grades")
        for key in sorted(grades):
            words = record["basis"][key]
            require(len(words) == len(set(words)) and set(words) ==
                    {v for v in formula if algebra.degree(formula[v]) == int(key)},
                    "fixture basis")
            rows = record["basis"].get(str(int(key) - 1), [])
            columns = [matrix[formula[w]] for w in words]
            expected = [[c.get(formula[v], 0) for v in rows] for c in columns]
            require(expected == record["columns"][key] and
                    all(type(v) is int for c in record["columns"][key] for v in c),
                    "fixture differential")
            factors = record["invariantDiagonals"][key]
            require(len(factors) == unit_rank(columns) and all(x in {"1", "-1"} for x in factors),
                    "fixture unit factors")


@cache
def full_ranks(demand, extra=0):
    """Truncated cube count for F_{2q+extra} of the full enlarged complex."""
    q = sum(demand)
    if not q:
        return Counter() if extra else Counter({0: 1})
    ranks = Counter()

    def visit(t, deficit, edges, offset):
        if not t:
            r = q + extra - deficit - offset
            if 1 <= r <= edges:
                ranks[deficit - extra] += comb(edges - 1, r - 1)
            return
        i = len(t) - 1
        # Zero mask denotes the single available closed exterior letter.
        for slots in combinations_with_replacement(range(1 << i), t[-1]):
            if slots.count(0) > 1:
                continue
            labels = Counter(m for m in slots if m)
            visit(residual(t, slots), deficit + sum(m.bit_count() for m in slots),
                  edges + len(labels),
                  offset + sum(k - 1 for m, k in labels.items() if m.bit_count() % 2 == 0))

    visit(demand, 0, 0, 0)
    return ranks


def predicted(n, target, short, extra=0):
    q = target.bit_count()
    t = counts(n, target, True)
    answer = full_ranks(t, extra).copy()
    if not extra:
        answer[q-1] += 1
    for j in range(n):
        if (target >> (2 * j)) & 3 == 1:
            for d, b in full_ranks(t[:j], extra).items():
                answer[d + q - sum(t[:j]) - 1] += b
    if short:
        require(extra == 0, "shorter flag outside initial order")
        answer[q-1] += sum(counts(n, u, True) == t for u in range(target))
    return answer


def audit_rows(algebra, target, matrix):
    """Recover the earlier words by their designated degree-one incidence rows."""
    q = target.bit_count()
    selected = {}
    for word in matrix:
        if len(word) != q or not all(algebra.bit[c] for c in word):
            continue
        kind, i, _ = algebra.names[word[-1]]
        letter = algebra.names.index(("z" if kind == "e" else "X", i, 0))
        row = (letter,) + word[:-1]
        require(row in matrix and row not in selected, "missing or repeated named row")
        selected[row] = word
    for word, column in matrix.items():
        for r, coefficient in column.items():
            if r in selected:
                require(selected[r] == word and coefficient == (-1)**(q-1), "named row incidence")
    require(all(row in matrix[word] for row, word in selected.items()), "zero named row")


def must_reject(test, expected):
    try:
        test()
    except ValueError as error:
        require(str(error) == expected, "unexpected rejection")
        return
    raise ValueError("accepted bad data")


def main():
    fixture = json.loads(FIXTURE.read_text(encoding="utf8").split("```json\n")[1].split("```")[0])
    bare = Algebra(3, False)
    audit_fixture(bare, fixture)
    for target in (5, 6):
        for lower in range(2, 6):
            for upper in range(lower, 6):
                require(bare.homology(bare.window(target, lower, upper))
                        == ({1: 1} if lower == 2 else {}), "interval")
    print("23 and 27 monomials, both integer matrices and 20 order intervals verified")
    stats = [undoubled_counts(n) for n in range(1, 6)]
    require(stats == [(1, 0, 1), (5, 2, 3), (33, 26, 6), (549, 534, 12),
                      (46145, 46114, 23)], "undoubled counts")
    print("sectors, nonleading, maximum order for n=1..5", stats)
    enlarged = Algebra(3, True)
    tested = 0
    for t, top, expected in ((2, 4, {0: 2}), (2, 2, {0: 2, 1: 1}),
                             (3, 4, {0: 1}), (3, 3, {0: 1}), (4, 4, {})):
        require(enlarged.homology(enlarged.window(4, t, top)) == expected, "e1 transgression")
    print("enlarged e1 old module, five windows verified")
    strata = 0
    for target in range(1, 16):
        s = 2 * target.bit_count()
        whole = enlarged.window(target, s)
        for t in range(s, 1 + max(map(enlarged.grade, whole))):
            ranks = enlarged.homology(enlarged.window(target, t))
            require(ranks == predicted(3, target, False, t - s), "higher filtration")
            if t > s:
                graded = enlarged.homology(enlarged.window(target, t-1, t-1))
                shifted = Counter({k+1: c for k, c in ranks.items()})
                require(graded == previous + shifted, "nonzero inclusion")
            previous = ranks
            strata += 1
    print("all occupied filtration ranges through index one", strata)
    for target in sorted(range(1, 64), key=lambda b: counts(3, b, True)):
        reuse = {}
        for short in (False, True):
            matrix = enlarged.window(target, 2 * target.bit_count(), short=short)
            if not short:
                audit_rows(enlarged, target, matrix)
            actual = enlarged.homology(matrix, reuse)
            require(actual == predicted(3, target, short), f"mixed word {target}, J={short}")
            tested += 1
    print("integral mixed-word matrices against the cube formula", tested)
    for key, fault in (("basis", "fixture basis"), ("columns", "fixture differential"),
                       ("invariantDiagonals", "fixture unit factors")):
        damaged = deepcopy(fixture)
        row = damaged["fullFormal"][key]["1"]
        if key == "basis":
            row[0] = row[1]
        elif key == "columns":
            row[0][0] *= -1
        else:
            row[0] = "2"
        must_reject(lambda: audit_fixture(bare, damaged), fault)
    require(unit_rank([{0: 2}, {0: 3}]) == 1, "primitive row")
    must_reject(lambda: unit_rank([{0: 2}]), "unresolved nonunit minor")
    print("rejected duplicate word, wrong Koszul sign, factor 2 and nonunit pivot")


if __name__ == "__main__":
    main()
