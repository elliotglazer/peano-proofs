"""Compile the 26 presentation definitions at one Tau Ceti revision.

This reads a small, fixed expression language and three explicit diagram constructions.
It neither invokes Lean nor infers a property of any group from a source theorem.
The output is sorted within each relator list, retaining multiplicities.
"""
import ast
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

PIN = "8da081f38942c3b2b4930ac863f772106d6ef9d8"
ROOT = "TauCeti/GroupTheory/"
BASE = ROOT + "SpecificGroups/CFSG/"
DIR = BASE + "Sporadic/"
NAMES = ("M11 M12 M22 M23 M24 J1 J2 J3 J4 HS McL He Ru Suz ONan Co1 Co2 Co3 "
         "Fi22 Fi23 Fi24Prime HN Ly Th B M").split()
NOTICE = ("Compiled and reordered mathematical data from Tau Ceti at " + PIN +
          ". Copyright (c) 2026 The Tau Ceti contributors. All rights reserved. "
          "Apache License 2.0, see LICENSE and README.md.")


def inv(x):
    return tuple(t ^ 1 for t in reversed(x))


def operate(op, x, y):
    if op == "mul":
        return x + y
    if op == "commInvInv":
        return inv(x) + inv(y) + x + y
    if op == "comm":
        return x + y + inv(x) + inv(y)
    if op == "div":
        return x + inv(y)
    if op == "conj":
        return inv(y) + x + y
    raise ValueError(op)


class Reader:
    def __init__(self, text, env):
        # Prefix forms come from .op and Relator.op. A method may also follow
        # a name or a closing parenthesis directly. Juxtaposed prefixes are
        # fully applied before the local left associative product.
        text = text.replace("Relator.", ".")
        text = re.sub(r"(?<=[\w)])\.(\w+)", r" @\1 ", text)
        self.tokens = re.findall(r"\+\+|[.@]?\w+|\S", text)
        assert "".join(self.tokens) == "".join(text.split())
        self.env = env
        self.tokens.append(None)
        self.i = 0

    def next(self):
        return self.tokens[self.i]

    def take(self, expected=None):
        t = self.next()
        assert t is not None and (expected is None or t == expected), (t, expected, self.i)
        self.i += 1
        return t

    def natural(self):
        x = self.take()
        assert x.isdecimal()
        return int(x)

    def atom(self):
        t = self.take()
        if t == "(":
            a = self.word()
            self.take(")")
        elif t == ".gen":
            a = (2*self.natural(),)
        elif t == ".inv":
            a = inv(self.atom())
        elif t == ".pow":
            a = self.atom() * self.natural()
        elif t == "sourceConj":
            a = operate("conj", self.atom(), self.atom())
        elif t[0] == ".":
            a = operate(t[1:], self.atom(), self.atom())
        else:
            a = self.env[t]
        assert isinstance(a, tuple)
        while self.next() and self.next().startswith("@"):
            op = self.take()[1:]
            if op == "pow":
                a *= self.natural()
            elif op == "inv":
                a = inv(a)
            else:
                a = operate(op, a, self.atom())
        return a

    def word(self):
        a = self.atom()
        while self.next() == "⬝":
            self.take()
            a += self.atom()
        return a

    def block(self):
        if self.next() != "[":
            name = self.take()
            if name == "coxeterRelators":
                name = self.take()
            result = self.env[name]
            assert isinstance(result, list)
            return result
        self.take("[")
        rows = [self.word()]
        while self.next() == ",":
            self.take()
            rows.append(self.word())
        self.take("]")
        return rows

    def read(self, multiple):
        result = self.block() if multiple else self.word()
        while multiple and self.next() == "++":
            self.take()
            result = result + self.block()
        assert self.next() is None, self.tokens[self.i:self.i+7]
        return result


def coxeter(d, edges, diagonal=True):
    undirected = {tuple(sorted(pair)) for pair in edges}
    assert all(0 <= i < j < d for i, j in undirected) and len(undirected) == len(edges)
    return [(2*i, 2*j) * (1 if i == j else (3 if (i, j) in undirected else 2))
            for i in range(d) for j in range(i if diagonal else i+1, d)]


def schreier(row, positive):
    # Every source letter toggles parity, even if its generator has index 0.
    # The sign of the source letter plays no role. False then true for each row.
    assert len(row) % 2 == 0
    return tuple(2*(k//2 - 1) + int(not (positive ^ (i % 2 == 1)))
                 for i, k in enumerate(row) if k//2 != 0)


def remove_comments(s):
    # The inputs contain Lean block comments and end-of-line comments.
    # Retain positions for source line numbers.
    chars = list(s)
    i = level = 0
    while i < len(s):
        if s.startswith("/-", i):
            level += 1
            chars[i:i+2] = "  "
            i += 2
        elif level and s.startswith("-/", i):
            level -= 1
            chars[i:i+2] = "  "
            i += 2
        elif not level and s.startswith("--", i):
            j = s.find("\n", i)
            j = len(s) if j < 0 else j
            chars[i:j] = " " * (j-i)
            i = j
        else:
            if level and chars[i] != "\n":
                chars[i] = " "
            i += 1
    assert level == 0
    return "".join(chars)


def clean(s):
    return " ".join(s.split())


def compile_file(src, path):
    src = remove_comments(src)
    if ": GroupPresentation where" not in src:
        return
    assert 'local infixl:70 " ⬝ " => Relator.mul' in src
    env = {}
    name = path[len(DIR):-5]
    declarations = re.finditer(r"(?sm)^(?:private )?(?:def|abbrev) (\w+)(.*?)(?=^\S|\Z)", src)
    for match in declarations:
        key, body = match.groups()
        line = src.count("\n", 0, match.start()) + 1
        body = clean(body)
        try:
            if body.startswith(": GroupPresentation where"):
                m = re.fullmatch(r": GroupPresentation where generatorCount := (\d+) "
                                 r"expectedRelatorCount := (\d+) transcribed := (.*)", body)
                assert m, (key, body[:120])
                d, count = int(m[1]), int(m[2])
                rows = Reader(m[3], env).read(True)
                assert len(rows) == count
                assert all(0 <= t < 2*d for r in rows for t in r)
                length, = re.findall(r"\b" + key + r"\.totalLength\s*=\s*(\d+)", src)
                assert sum(map(len, rows)) == int(length)
                symbol = key if key != "presentation" else name + "." + key
                assert ("namespace TauCeti.Sporadic" + ("." + name if key == "presentation" else "")) in src
                yield symbol, (name, line, d, sorted(rows))
                if name != "Mathieu" or key == "m22Presentation":
                    break
            elif key == "sourceConj":
                assert name == "Janko/Four" and body.endswith(":= .inv s ⬝ r ⬝ s")
            elif name == "BabyMonster" and key == "branchNode":
                env[key] = int(body.split(":= ")[1])
            elif name == "BabyMonster" and key == "arms":
                env[key] = ast.literal_eval(body.split(":= ")[1])
            elif name == "BabyMonster" and key == "edges":
                assert body.endswith(":= arms.flatMap fun arm => (branchNode :: arm).zip arm")
                env[key] = [edge for arm in env["arms"] for edge in zip([env["branchNode"]] + arm, arm)]
            elif key in ("edges", "fi24AutomorphismEdges"):
                env[key] = ast.literal_eval(body.split(":= ")[1])
            elif key == "coxeterMatrix":
                assert body.endswith(":= coxeterMatrixOfEdges edges")
                env[key] = coxeter(11 if name == "BabyMonster" else 12, env["edges"])
            elif key == "fi24SourcePairRelators":
                assert "coxeterMatrixOfEdges fi24AutomorphismEdges" in clean(src)
                assert "(List.finRange 12).sym2.filter fun z => z.inf ≠ z.sup" in clean(src)
                assert body.endswith("sourcePairs.map fun z => coxeterRelator fi24AutomorphismCoxeterMatrix z.inf z.sup")
                env[key] = coxeter(12, env["fi24AutomorphismEdges"], False)
            elif key == "fi24PrimeRelators":
                assert body.endswith("(fi24SourcePairRelators ++ fi24AutomorphismAdditionalRelators).flatMap "
                                     "fun r => [fi24SchreierRewrite false r, fi24SchreierRewrite true r]")
                raw = env["fi24SourcePairRelators"] + env["fi24AutomorphismAdditionalRelators"]
                env[key] = [schreier(w, sign) for w in raw for sign in [False, True]]
            elif key in ("fi24SchreierFactors", "relatorOfFactors", "fi24SchreierRewrite",
                         "fi24AutomorphismRelators"):
                continue  # the fixed parity recipe above is read directly from these declarations
            elif re.match(r"^: (?:Relator |List \(Relator )", body):
                assert key not in env
                env[key] = Reader(body.split(":= ")[1], env).read(body.startswith(": List"))
        except Exception:
            print(path, line, key, body[:160], file=sys.stderr)
            raise


def encode(data):
    return (json.dumps(data, separators=(",", ":")) + "\n").encode("ascii")


def compile_all(repo):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    def blob(path):
        return git("show", PIN + ":" + path).decode("utf8")

    index = blob(BASE + "Index.lean").split("inductive SporadicName where")[1].split("deriving")[0]
    assert re.findall(r"\|\s*(\w+)", index) == NAMES
    choice = blob(DIR + "Presentation.lean").split("def SporadicName.presentation :")[1].split("/-")[0]
    rows = re.findall(r"\| \.(\w+) => Sporadic\.([\w.]+)", choice)
    assert [name for name, _ in rows] == NAMES
    sources = {}
    for path in git("ls-tree", "--name-only", "-r", PIN, "--", DIR).decode().splitlines():
        if path.endswith(".lean"):
            for key, source in compile_file(blob(path), path):
                assert key not in sources
                sources[key] = source
    assert set(sources) == {target for _, target in rows} and len(sources) == 26
    data = []
    for name, target in rows:
        path, line, d, words = sources[target]
        data.append(dict(name=name, generators=d, words=words,
                         source=path + ".lean#L" + str(line)))
    return {"notice": NOTICE, "rows": data}


if __name__ == "__main__":
    assert __debug__
    out = compile_all(Path(sys.argv[1]))
    sys.stdout.buffer.write(encode(out))
