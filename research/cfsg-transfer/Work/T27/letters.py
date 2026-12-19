"""Independent binary letter tests for the three exceptional closures.

Run with a stock Python 3.12 interpreter. There is no file or network input.
The only diagram and starting-weight data are from the literal v2 index.
"""
from collections import Counter
from itertools import combinations


def check(ok, what):
    if not ok:
        raise ValueError(what)


def unit(n, i):
    return tuple(int(j == i) for j in range(n))


def add(x, y, k=1):
    return tuple(a + k*b for a, b in zip(x, y, strict=True))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def neg(x):
    return tuple(-a for a in x)


def close(seeds, step):
    items = list(dict.fromkeys(seeds))
    seen = set(items)
    for s in items:
        for x in step(s):
            if x not in seen:
                seen.add(x)
                items.append(x)
    return sorted(items)


def apply(cols, x):
    """Each column is a binary bit mask, with least significant bit first."""
    y = 0
    while x:
        bit = x & -x
        y ^= cols[bit.bit_length()-1]
        x ^= bit
    return y


def mul(a, b):
    return tuple(apply(a, x) for x in b)


def identity(n):
    return tuple(1 << i for i in range(n))


def cartan(n):
    edges = [(0, 2), (1, 3)] + [(i, i+1) for i in range(2, n-1)]
    return tuple(tuple(2 if i == j else -int((min(i,j), max(i,j)) in edges)
                       for j in range(n)) for i in range(n))


class Row:
    def __init__(self, n, doubled=False):
        self.n = n
        self.c = cartan(n)
        self.letters = tuple(unit(n, i) for i in range(n))
        self.roots = close(self.letters, self.root_steps)
        self.rindex = {a: i for i, a in enumerate(self.roots)}
        self.rc = {a: tuple(dot(a, c) for c in self.c) for a in self.roots}
        if n == 8:
            self.size = len(self.roots)+n
            self.weight = None
        else:
            self.weight = close([unit(n, 0 if n == 6 else 6)], self.weight_steps)
            if doubled:
                self.weight += [neg(w) for w in self.weight]
            self.size = len(self.weight)
            self.windex = {w: i for i, w in enumerate(self.weight)}
            check(len(self.windex) == self.size, "weight labels")
        self.one = identity(self.size)
        self.x = {a: self.column_map(a) for a in self.roots}

    def root_steps(self, a):
        for c, e in zip(self.c, self.letters, strict=True):
            yield add(a, e, -dot(a, c))

    def weight_steps(self, w):
        for i, c in enumerate(self.c):
            yield add(w, c, -w[i])

    def column_map(self, a, quadratic=True):
        if self.weight is not None:
            return tuple((1 << i) ^ ((1 << self.windex[add(w, self.rc[a])])
                                     if dot(w, a) == -1 else 0)
                         for i, w in enumerate(self.weight))
        # Binary adjoint formulas in the simple zero-space coordinates.
        # Check all transports from the simple letters subsequently.
        bit = 1 << self.rindex[a]
        z = sum((b % 2) << (len(self.roots)+i) for i, b in enumerate(a))
        out = list(self.one)
        for i, b in enumerate(self.roots):
            if b == neg(a):
                out[i] ^= z ^ (bit if quadratic else 0)
            elif (c := add(a, b)) in self.rindex:
                out[i] ^= 1 << self.rindex[c]
        for i, x in enumerate(self.rc[a]):
            if x % 2:
                out[len(self.roots)+i] ^= bit
        return tuple(out)

    def reflection(self, i):
        a = self.letters[i]
        return mul(self.x[a], mul(self.x[neg(a)], self.x[a]))

    def verify(self, extra=False):
        x = self.x
        for a in self.roots:
            check(mul(x[a], x[a]) == self.one, "letter square")
        for i in range(self.n):
            r = self.reflection(i)
            check(mul(r, r) == self.one, "representative square")
            for a in self.roots:
                image = add(a, self.letters[i], -self.rc[a][i])
                check(mul(r, x[a]) == mul(x[image], r), "Weyl transport")
        tested = 0
        active = 0
        for a, b in combinations(self.roots, 2):
            if a == neg(b):
                continue
            c = add(a, b)
            nontrivial = c in x
            check(nontrivial == (dot(self.rc[a], b) == -1), "sum root")
            right = mul(x[b], x[a])
            if nontrivial:
                right = mul(right, x[c])
                active += 1
            check(mul(x[a], x[b]) == right, "root commutator")
            tested += 1
        grade = {6: 1, 7: 0, 8: 7}[self.n]
        counts = Counter(a[grade] for a in self.roots)
        check(set(counts) == set(range(-2,3)), "grading")
        check(tuple(counts[j] for j in range(3)) == {
            6: (30,20,1), 7: (60,32,1), 8: (126,56,1)
        }[self.n], "graded counts")
        highest, = [a for a in self.roots if a[grade] == 2]
        for a in self.roots:
            check(dot(a, self.rc[highest]) == a[grade], "highest root degree")
        print("E", self.n, "matrix", self.size, "roots", len(x),
              "positive grades", counts[1], counts[2],
              "transports", self.n*len(x), "pairs", tested, "active", active)
        if self.n == 6:
            self.twisted(extra)
        if self.n == 8:
            a = self.letters[0]
            bad = self.column_map(a, quadratic=False)
            check(bad != x[a], "missing quadratic step escaped")
            # x(a)^2=1 alone does not detect this omission in characteristic two.
            check(mul(bad, bad) == self.one, "negative control premise")
            check(mul(self.reflection(0), bad) != mul(x[neg(a)], self.reflection(0)),
                  "missing quadratic step escaped transport")

    def twisted(self, extra):
        sigma = lambda a: (a[5], a[1], a[4], a[3], a[2], a[0])
        fixed = 0
        n1 = 0
        for a in self.roots:
            b = sigma(a)
            check(b in self.x, "graph root")
            if a == b:
                fixed += 1
                n1 += int(a[1] == 1)
            else:
                check(dot(self.rc[a], b) == 0, "graph orthogonality")
        check((fixed, n1) == (24, 8), "graph orbit counts")
        if extra:
            size = self.size // 2
            perm = []
            for i, w in enumerate(self.weight):
                j = self.windex[sigma(w)]
                check(i//size != j//size, "graph summand")
                check((sum(w[1:5]) - sum(self.weight[j][1:5])) % 2 == 0,
                      "integral graph sign")
                perm.append(1 << j)
            for a in self.roots:
                check(mul(perm, self.x[a]) == mul(self.x[sigma(a)], perm),
                      "doubled root transport")
            for i, row in enumerate(self.c):
                check(sum(row[1:5]) % 2 == 1, "graph sign change")
            print("twisted E6 fixed roots", fixed, "fixed degree one", n1)
        else:
            pos = Counter(sum(a) for a in self.roots if all(j >= 0 for j in a))
            heights = tuple(pos[i] for i in range(1,12))
            check(heights == (6,5,5,5,4,3,3,2,1,1,1), "height distribution")
            index = sum(v*((1 << (11-h))+(1 << (10+h))) for h,v in pos.items())
            check(index == 17*73*4095, "centralizer index")
            print("split E6 heights", heights, "index", index)
            self.cubic()

    def cubic(self):
        n = self.size
        triples = {indices for indices in combinations(range(n),3)
                   if not any(add(add(self.weight[indices[0]],self.weight[indices[1]]),
                                  self.weight[indices[2]]))}
        check(len(triples) == 45, "Cayley triples")
        def preserves(a, bad=False):
            rows = [[i] for i in range(n)]
            for i, w in enumerate(self.weight):
                if dot(w,a) == -1:
                    j = self.windex[add(w,self.rc[a])]
                    if bad:
                        bad = False
                    else:
                        rows[j].append(i)
            terms = set()
            for i, j, k in triples:
                for p in rows[i]:
                    for q in rows[j]:
                        for r in rows[k]:
                            shape = tuple(sorted((p,q,r)))
                            terms.symmetric_difference_update([shape])
            return terms == triples
        check(all(preserves(a) for a in self.roots), "formal cubic preservation")
        check(not preserves(self.letters[0], True), "omitted arrow escaped")
        print("formal cubic triples", len(triples), "root substitutions", len(self.roots))


def main():
    for n, doubled in ((6, False), (6, True), (7, False), (8, False)):
        row = Row(n, doubled)
        check(row.size == (54 if doubled else {6:27, 7:56, 8:248}[n]), "size")
        row.verify(doubled)
    print("negative controls rejected the missing E6 arrow and E8 quadratic step")


if __name__ == "__main__":
    main()
