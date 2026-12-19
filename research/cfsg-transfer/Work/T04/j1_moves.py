"""Supplement to VI.16.4. A compressed generator of the literal J1 moves.

Python 3.10+, standard library only. Run with no arguments.
No search for a derivation by increasing depth. Each stored circuit uses
only older circuits in context, with leaves the exact allowed moves.
See J1.md for the replay, the bounds and the scope of the checks.
"""
from array import array
from hashlib import sha256
import json
from pathlib import Path
from struct import pack

BASE = Path(__file__).resolve().parents[2]
FILE = BASE / "Shared/catalogue_data/words.json"
DIGEST = "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198"
a, ai, b, bi = (bytes([i]) for i in range(4))
c = a+b
unit = b""
SEVEN = "6d83116a4270da5afadf89a862c433f85cadd30f6c82d2f5abdb27a2c7ecb520"
ORDER = 175560
CAP = 30000


def need(test, msg):
    if not test:
        raise ValueError(msg)


def reject(test, *args):
    try:
        test(*args)
    except ValueError:
        return
    raise AssertionError("accepted invalid control")


def inverse(w):
    return bytes(i ^ 1 for i in reversed(w))


def source(raw):
    need(sha256(raw).hexdigest() == DIGEST, "word digest")
    row = json.loads(raw)['rows'][5]
    need(row["name"] == "J1" and row["generators"] == 2, "index five")
    return [bytes(w) for w in row["words"]]


class Moves:
    """Positive reference rewrites left to right. A negative one reverses it."""
    def __init__(self, words):
        need([len(w) for w in words] == [2, 14, 70, 68, 3], "word lengths")
        need(words[0] == 2*a and words[1] == 7*c and words[-1] == 3*b, "powers")
        need(all(max(w) < 4 for w in words), "letters")
        self.left = [None]
        self.right = [None]
        self.end = [0]
        self.steps = array("i")
        self.erase = {}
        for w in words + [inverse(w) for w in words] + [a+ai, ai+a, b+bi, bi+b]:
            self.erase[w] = len(self.left)
            self.left.append(w)
            self.right.append(unit)
            self.end.append(0)
        self.leaves = len(self.left) - 1
        self.aa = self.erase[2*a]
        self.bbb = self.erase[3*b]
        self.seven = self.erase[7*c]
        self.a_inv = self.prove(ai, a, ((1, -self.aa), (0, self.erase[ai+a])))
        self.b_inv = self.prove(bi, 2*b, ((1, -self.bbb), (0, self.erase[bi+b])))
        self.drops = {}

    def verify(self, x, y, steps, limit):
        for i, j in steps:
            need(0 < abs(j) < limit, "forward or null reference")
            u, v = (self.left[j], self.right[j]) if j > 0 else (self.right[-j], self.left[-j])
            need(0 <= i <= len(x) and x.startswith(u, i), "substring mismatch")
            x = x[:i] + v + x[i+len(u):]
        need(x == y, "wrong target")

    def prove(self, x, y, steps):
        # Each operation is checked even when it reuses a long proof.
        k = len(self.left)
        self.verify(x, y, steps, k)
        self.left.append(x)
        self.right.append(y)
        self.steps.extend(z for pair in steps for z in pair)
        self.end.append(len(self.steps))
        return k

    def uses(self, j):
        data = self.steps
        for p in range(self.end[j-1], self.end[j], 2):
            yield data[p], data[p+1]

    def replay(self):
        # A separate pass checks all directed edges of the saved circuit.
        for j in range(self.leaves + 1, len(self.left)):
            self.verify(self.left[j], self.right[j], self.uses(j), j)

    def expand(self, x, y, steps):
        # Streaming expansion. Context offsets stay relative to the start
        # of the rewritten substring, including when a chain is reversed.
        self.verify(x, y, steps, len(self.left))
        yield x
        todo = list(reversed(steps))
        while todo:
            i, j = todo.pop()
            if abs(j) <= self.leaves:
                w = self.left[abs(j)]
                if j > 0:
                    need(x.startswith(w, i), "leaf deletion")
                    x = x[:i] + x[i+len(w):]
                else:
                    need(0 <= i <= len(x), "leaf insertion")
                    x = x[:i] + w + x[i:]
                yield x
            elif j > 0:
                todo.extend((i+k, r) for k, r in reversed(list(self.uses(j))))
            else:
                todo.extend((i+k, -r) for k, r in self.uses(-j))
        need(x == y, "expansion target")

    def drop(self, w):
        if w not in self.drops:
            steps = [(i, self.erase[w[i:i+1] + inverse(w[i:i+1])])
                     for i in reversed(range(len(w)))]
            self.drops[w] = self.prove(w + inverse(w), unit, steps)
        return self.drops[w]

    def rotations(self, words):
        known = {}
        for r in words[1:-1]:
            for w in (r, inverse(r)):
                for i in range(len(w)):
                    if w[i] >= 2:
                        continue
                    p = w[:i]
                    z = w[i:] + p
                    scan = z.replace(ai, a)
                    if scan in known:
                        continue
                    need(set(scan[::2]) == {0} and set(scan[1::2]) <= {2, 3}, "alternation")
                    steps = [(j, -self.a_inv) for j, x in enumerate(z) if x == 1]
                    # BA -> A^-1 A B A -> A^-1 A -> empty.
                    d = self.drop(inverse(p))
                    steps.extend([(0, -d), (i, self.erase[w]), (0, d)])
                    known[scan] = self.prove(scan, unit, steps)
        need(len(known) == 50, "rotation count")
        return list(known.items())


def turn(x, k):
    return x - x % 3 + (x + k) % 3


class Table:
    """A row assertion has form r_i = c^h r_j, or r_i a = c^h r_j."""
    def __init__(self, words, cap=CAP):
        self.cap = cap
        self.m = Moves(words)
        self.scans = self.m.rotations(words)
        self.rows = []
        self.up = []
        self.edge = []
        self.todo = []
        self.joins = []
        self.blocks = []
        self.writes = self.merges = self.deductions = 0

    def new(self, i):
        x = len(self.rows)
        need(x + 3 <= self.cap, "row cap")
        w = unit if i is None else self.rows[i] + a
        self.blocks.append(i)
        self.rows.extend((w, w + b, w + 2*b))
        self.up.extend([None]*3)
        self.edge.extend([None]*3)
        return x

    def root(self, x):
        while self.up[x] is not None:
            x = self.up[x][0]
        return x

    def add(self, steps, u, v):
        if u + v >= 7:
            steps.append((0, self.m.seven))
        return (u + v) % 7

    def follow(self, steps, x, h):
        while self.up[x] is not None:
            x, k, proof = self.up[x]
            steps.append((2*h, proof))
            h = self.add(steps, h, k)
        return x, h

    def walk(self, i, w):
        # Prefix induction from r_i w to c^h r_x.
        x, h, steps = i, 0, []
        for letter in w:
            if letter < 2:
                if letter == 1:
                    steps.append((2*h+len(self.rows[x]), self.m.a_inv))
                x, k, p = self.edge[x]
                steps.append((2*h, p))
                h = self.add(steps, h, k)
            else:
                d = letter - 1
                if letter == 3:
                    steps.append((2*h+len(self.rows[x]), self.m.b_inv))
                if x % 3 + d >= 3:
                    steps.append((2*h+len(self.rows[x])-x%3, self.m.bbb))
                x = turn(x, d)
            x, h = self.follow(steps, x, h)
        return x, h, steps

    def reverse(self, h, p):
        # Given U -> c^h V, start at V and reach c^(-h mod 7) U.
        return ([(0, -self.m.seven)] if h else []) + [(2*(-h % 7), -p)]

    def install(self, x, y, h, proof):
        need(self.up[x] is None, "nonroot source")
        if self.edge[x] is None:
            self.edge[x] = y, h, proof
            self.todo.append(x)
            self.writes += 1
            return
        z, k, p = self.edge[x]
        if z == y and h == k:
            return
        steps = self.reverse(k, p)
        steps.append((2*(-k % 7), proof))
        d = self.add(steps, -k % 7, h)
        self.joins.append((z, y, d, self.m.prove(self.rows[z], d*c+self.rows[y], steps)))

    def pair(self, x, y, h, proof):
        self.install(x, y, h, proof)
        d = -h % 7
        steps = self.reverse(h, proof)
        steps.append((2*d+len(self.rows[x]), self.m.aa))
        self.install(y, x, d, self.m.prove(self.rows[y]+a, d*c+self.rows[x], steps))

    def merge(self):
        while self.joins:
            i, j, h, p = self.joins.pop()
            left, right = [], [(0, p)]
            x, l = self.follow(left, i, 0)
            y, r = self.follow(right, j, h)
            if x == y:
                need(l == r, "inconsistent weights")
                continue
            if x < y:
                x, y, l, r, left, right = y, x, r, l, right, left
            # c^l r_x <- r_i -> c^r r_y. Prefix c^(-l mod 7).
            d = -l % 7
            steps = [(0, -self.m.seven)] if l else []
            steps.extend((2*d+k, -v) for k, v in reversed(left))
            steps.extend((2*d+k, v) for k, v in right)
            h = self.add(steps, d, r)
            p = self.m.prove(self.rows[x], h*c+self.rows[y], steps)
            self.up[x] = y, h, p
            self.merges += 1
            if self.edge[x] is not None:
                z, k, v = self.edge[x]
                steps = self.reverse(h, p)
                steps.append((2*(-h % 7), v))
                g = self.add(steps, -h % 7, k)
                self.install(y, z, g, self.m.prove(self.rows[y]+a, g*c+self.rows[z], steps))
            # Apply one b step to the merge on both sides.
            s, t = turn(x, 1), turn(y, 1)
            steps = []
            if x % 3 == 2:
                steps.append((len(self.rows[s]), -self.m.bbb))
            steps.append((0, p))
            if y % 3 == 2:
                steps.append((2*h+len(self.rows[t]), self.m.bbb))
            v = self.m.prove(self.rows[s], h*c+self.rows[t], steps)
            self.joins.append((s, t, h, v))

    def scan(self, i, w, p):
        # Selection pass only. A productive scan is replayed as a proof.
        x = i
        for gap in range(0, len(w), 2):
            edge = self.edge[x]
            if edge is None:
                break
            x = self.root(turn(self.root(edge[0]), w[gap+1] - 1))
        else:
            if x != i:
                j, h, steps = self.walk(i, w)
                steps.insert(0, (len(self.rows[i]), -p))
                self.joins.append((i, j, h, self.m.prove(self.rows[i], h*c+self.rows[j], steps)))
                self.merge()
            return
        y = i
        for j in range(len(w)-1, gap, -2):
            y = self.root(turn(y, 1-w[j]))
            if j > gap+1:
                edge = self.edge[y]
                if edge is None:
                    return
                y = self.root(edge[0])
        # w = prefix a suffix. Derive the missing edge, never assuming
        # that representational coincidences imply word equations.
        s = w[gap+1:]
        z, l, left = self.walk(i, w[:gap])
        t, r, right = self.walk(i, inverse(s))
        need((x, y) == (z, t), "scan endpoint")
        h = -l % 7
        steps = [(0, -self.m.seven)] if l else []
        steps.extend((2*h+k, -v) for k, v in reversed(left))
        pos = 2*h + len(self.rows[i])
        steps.extend([(pos+gap+1, -self.m.drop(s)), (pos, p)])
        steps.extend((2*h+k, v) for k, v in right)
        d = self.add(steps, h, r)
        proof = self.m.prove(self.rows[x]+a, d*c+self.rows[y], steps)
        self.deductions += 1
        self.pair(x, y, d, proof)
        self.merge()

    def close(self):
        self.merge()
        while self.todo:
            i = self.todo.pop()
            for w, p in self.scans:
                self.scan(self.root(i), w, p)

    def build(self):
        self.new(None)
        # r_0 a = a = (ab)b^2 = c r_2.
        proof = self.m.prove(a, c+self.rows[2], [(1, -self.m.bbb)])
        self.pair(0, 2, 1, proof)
        self.close()
        for i, w in enumerate(self.rows):
            if self.up[i] is None and self.edge[i] is None:
                j = self.new(i)
                self.pair(i, j, 0, self.m.prove(w+a, self.rows[j], []))
                self.close()
        self.live = [i for i in range(len(self.rows)) if self.up[i] is None]
        need(not self.joins and not self.todo and
             len(self.live) == len(self.rows)-self.merges == ORDER//7, "live count")
        need(all(self.edge[i] is not None for i in self.live), "missing transition")
        self.m.replay()

    def transition(self, i, h, letter):
        # Returns the target pair and last, unshared layer of a circuit.
        j, k, steps = self.walk(i, bytes([letter]))
        steps = [(2*h+pos, v) for pos, v in steps]
        d = self.add(steps, h, k)
        return j, d, steps

    def expand(self, i, h, letter):
        j, k, steps = self.transition(i, h, letter)
        return self.m.expand(h*c+self.rows[i]+bytes([letter]), k*c+self.rows[j], steps)

    def validate(self):
        index = {i: j for j, i in enumerate(self.live)}
        actions = [array("I") for _ in range(4)]
        words = []
        for i in self.live:
            for h in range(7):
                w = h*c + self.rows[i]
                words.append(w)
                for letter in range(4):
                    j, d, steps = self.transition(i, h, letter)
                    self.m.verify(w+bytes([letter]), d*c+self.rows[j], steps, len(self.m.left))
                    actions[letter].append(7*index[j]+d)
        need(words[0] == unit and len(set(words)) == ORDER, "representative words")
        self.actions = actions
        self.words = words
        for x in range(ORDER):
            need(all(actions[l ^ 1][actions[l][x]] == x for l in range(4)), "inverse edges")
        self.matrix_index = None

    def match_matrices(self):
        # Import the reviewed VI.16 data at its checked digest.
        import sys
        seven_path = BASE / "Abelian/seven.py"
        need(sha256(seven_path.read_bytes()).hexdigest() == SEVEN, "matrix checker hash")
        sys.path.insert(0, str(seven_path.parent))
        import seven
        need(Path(seven.__file__).resolve() == seven_path, "matrix checker path")
        u, v = seven.D, seven.product([seven.Y, seven.D, seven.perm_inverse(seven.C),
                                      seven.T, seven.C, seven.D, seven.Y])
        seven.word_test(u, v, source(FILE.read_bytes()))
        rows = [seven.I]
        ids = {seven.I: 0}
        actions = [array("I"), array("I")]
        for M in rows:
            for k, z in enumerate((u, v)):
                y = seven.mul(M, z)
                if y not in ids:
                    need(len(rows) < ORDER, "matrix cap")
                    ids[y] = len(rows)
                    rows.append(y)
                actions[k].append(ids[y])
        need(len(rows) == ORDER, "matrix count")
        need(tuple(ids[z] for z in (seven.C, seven.T, seven.Y)) == (88363, 73475, 95613),
             "forced generators")
        renaming = []
        for w in self.words:
            x = 0
            for letter in w:
                need(letter in (0, 2), "representative alphabet")
                x = actions[letter // 2][x]
            renaming.append(x)
        need(len(set(renaming)) == ORDER and renaming[0] == 0, "representative evaluation")
        for k in range(2):
            for i, j in enumerate(self.actions[2*k]):
                need(actions[k][renaming[i]] == renaming[j], "matrix edge")
        self.matrix_index = [None]*ORDER
        for i, x in enumerate(renaming):
            self.matrix_index[x] = i
        # The two matrices are generator images in VI.16 order.
        self.generator_images = ids[u], ids[v]

    def literal_lists(self):
        # Return the two labels, a list in matrix order and the iterable
        # of all literal derivations in (matrix label, signed letter) order.
        need(self.matrix_index is not None, "run match_matrices first")
        reps = [self.words[i] for i in self.matrix_index]
        paths = (self.expand(self.live[i // 7], i % 7, l)
                 for i in self.matrix_index for l in range(4))
        return self.generator_images, reps, paths


def lengths(m):
    steps = [0] + [1]*m.leaves
    for j in range(m.leaves+1, len(m.left)):
        steps.append(sum(steps[abs(k)] for _, k in m.uses(j)))
    return steps


def validate_literal(words, path, x, y):
    units = set(words + [inverse(w) for w in words] + [a+ai, ai+a, b+bi, bi+b])
    it = iter(path)
    need(next(it) == x, "start word")
    count = 0
    for z in it:
        short, long = (x, z) if len(x) < len(z) else (z, x)
        k = len(long)-len(short)
        need(k > 0 and any(long[:i] + long[i+k:] == short and long[i:i+k] in units
                           for i in range(len(short)+1)), "illegal primitive move")
        x = z
        count += 1
    need(x == y, "end word")
    return count


def fingerprint(T):
    # Include all proof nodes, positive representative words, all four
    # targets per representative, and the labels mapping to matrix order.
    h = sha256()
    def word(w):
        h.update(pack("<I", len(w)))
        h.update(w)
    for j in range(1, len(T.m.left)):
        word(T.m.left[j])
        word(T.m.right[j])
        h.update(pack("<I", T.m.end[j]))
        for k, p in T.m.uses(j):
            h.update(pack("<Ii", k, p))
    for i, w in enumerate(T.words):
        word(w)
        h.update(pack("<4I", *(v[i] for v in T.actions)))
    h.update(pack(f"<{ORDER}I", *T.matrix_index))
    return h.hexdigest()


def main():
    raw = FILE.read_bytes()
    words = source(raw)
    T = Table(words)
    T.build()
    m = T.m
    print("allocated, merges, live, writes, gaps", len(T.rows), T.merges, len(T.live),
          T.writes, T.deductions)
    print("rotations, leaves, derived proofs, uses", len(T.scans), m.leaves,
          len(m.left)-1-m.leaves, len(m.steps)//2)
    T.validate()
    print("representatives, longest, signed transitions", len(T.words), max(map(len, T.words)),
          sum(map(len, T.actions)))
    depth = lengths(m)
    total = largest = 0
    example = (0, 0, 0)
    for i in T.live:
        for l in range(4):
            _, k, steps = T.transition(i, 0, l)
            count = sum(depth[abs(j)] for _, j in steps)
            # The k exponents h with h+k >= 7 need one further relator.
            total += 7*count+k
            largest = max(largest, count+int(k > 0))
            if example[0] < count <= 2048:
                example = (count, i, l)
    print("expanded moves total, maximum per transition", total, largest)
    count, i, l = example
    j, k, steps = T.transition(i, 0, l)
    x, y = T.rows[i]+bytes([l]), k*c+T.rows[j]
    need(validate_literal(words, T.expand(i, 0, l), x, y) == count, "expansion count")
    print("literal path checked at row, residue, letter, length", i, 0, l, count)
    T.match_matrices()
    gens, reps, paths = T.literal_lists()
    p = next(paths)
    need(validate_literal(words, p, a, reps[gens[0]]) == 1, "first matrix transition")
    print("matrix generator labels, matched matrices", *gens, len(T.matrix_index))
    print("circuit, targets and matrix order sha256", fingerprint(T))
    reject(source, raw+b" ")
    reject(Moves, [a+ai] + words[1:])
    reject(Table(words, cap=2).build)
    reject(m.verify, x, y, [(0, len(m.left))], len(m.left))
    reject(m.verify, x, y+a, steps, len(m.left))
    reject(m.verify, x, y, [(len(x)+1, -1)]+steps, len(m.left))
    reject(validate_literal, words, [a, b], a, b)
    print("negative controls 7 PASS")


if __name__ == '__main__':
    main()
