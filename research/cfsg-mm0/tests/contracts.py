"""Independent statement checks for the two restricted MM0 specifications."""
from itertools import product
from pathlib import Path
import re
from input import tree

assert __debug__
here = Path(__file__).resolve().parents[1]


def rules(file):
    data = (here / "proof" / file).read_text()
    data = re.sub(r"--[^\n]*", "", data)
    records = {}
    for item in data.split(";"):
        s = " ".join(item.split())
        if not s.startswith(("theorem ", "axiom ")):
            continue
        kind, name, body = s.split(" ", 2)
        sig, *fields = body.split("$")
        assert fields[-1] == "" and all(f.strip() == ">" for f in fields[1:-1:2])
        assert name not in records
        records[name] = kind, sig.strip(), [u.strip() for u in fields[::2]]
    return records


a, b = rules("finite.mm0"), rules("rank.mm0")
axioms = {key for key in a if a[key][0] == "axiom"}
assert len(axioms) == 30 and sum(v[0] == "axiom" for v in b.values()) == 61
assert all(a[k] == b[k] for k in axioms | {"cancelRight"})
assert set(a)-axioms == {"cancelRight", "sectionPasses", "inputBounded"}
assert {k for k in b if b[k][0] == "theorem"} == {"cancelRight", "cellUnique", "simpleMask"}
assert a["cancelRight"][2] == ["(pr (al i (imp (eq (add a i) (add d i)) (eq a d))))"]
for ruleset in (a, b):
    assert {k for k, (_, _, clauses) in ruleset.items() if clauses[-1].startswith("(sg ")} == {
        "sigmaZero", "sigmaEx"}
    assert ruleset["sigmaZero"][2] == ["(bd p)", "(sg p)"]
    assert ruleset["sigmaEx"][2] == ["(sg p)", "(sg (ex i p))"]
    assert ruleset["induct"][1:] == ("{i: num} {j: num} (p: form i):", [
        "(sg p)", "(pr (al i (imp (eq i zero) p)))",
        "(pr (imp (al i (imp (eq i j) p)) (al i (imp (eq i (succ j)) p))))",
        "(pr (al i p))"])
print("Shared 30 rules and cancellation identical. Checked formation outputs and induction contract.")


def conjunction(*xs):
    y = xs[0]
    for x in xs[1:]:
        y = ("con", y, x)
    return y


def bound(tag, names, formula):
    for x in reversed(names):
        formula = (tag, "n", x, formula)
    return formula


def product_read(x, y, value, rank=False):
    k = ("add", ("mul", "n", x), y)
    if rank:
        k = ("add", ("mul", "n", "n"), k)
    m = ("succ", ("mul", ("succ", k), "c"))
    return ("con", ("lt", value, m),
            ("bex", ("succ", "b"), "qrem", ("eq", "b", ("add", ("mul", "qrem", m), value))))


T = product_read
total = bound("ball", "xy", bound("bex", "z", T("x", "y", "z")))
unit = bound("ball", "x", conjunction(T("zero", "x", "x"), T("x", "zero", "x"),
             bound("bex", ["ix"], ("con", T("x", "ix", "zero"), T("ix", "x", "zero")))))
assoc = bound("ball", "xyz", bound("bex", "uvw", conjunction(
    T("x", "y", "u"), T("y", "z", "v"), T("u", "z", "w"), T("x", "v", "w"))))
pred = bound("bex", "bpred d g prod r s".split(), conjunction(T("a", "h", "r", True),
    T("a", "bpred", "s", True), ("lt", "s", "r"), T("g", "d", "prod"),
    T("a", "g", "prod"), T("bpred", "d", "h")))
nonzero = bound("ball", "h", ("imp", ("lt", "zero", "h"), pred))
simple = bound("ball", "a", ("imp", ("lt", "zero", "a"),
               ("con", T("a", "zero", "zero", True), nonzero)))
assert tree == ("bd", conjunction(("lt", ("succ", "zero"), "n"), ("lt", "zero", "c"),
                                  total, unit, assoc, simple))
print("Literal input compared to both arrays, group laws, rank witnesses and strict direction.")


def parse(text):
    tokens = iter(re.findall(r"\w+|[()]", text))

    def read(t):
        if t != "(":
            return t
        val = [next(tokens)]
        while (u := next(tokens)) != ")":
            val.append(read(u))
        return tuple(val)

    v = read(next(tokens))
    assert list(tokens) == []
    return v


_, sig, forms = a["sectionPasses"]
names = "active ab even pre small conn comp charTwo thin three known answer".split()
assert sig == ("{i: num} {j: num} {t: num} {v: num} (matrix: form i v) " +
               " ".join(f"({name}: form j t)" for name in names) + ":")
assert len(forms) == 15 and forms[0] == "(bd matrix)"
assert forms[1] == "(pr (al i (imp (eq i zero) (ex v matrix))))"
assert forms[-2] == "(pr (imp (al t (imp active answer)) (al i (imp (eq i (succ j)) (ex v matrix)))))"
assert forms[-1] == "(pr (al i (ex v matrix)))"
prev = "(al i (imp (eq i j) (ex v matrix)))"
local = [parse(f.replace(prev, "previous")) for f in forms[2:-2]]
assert all(f[0] == "pr" and f[1][0] == "imp" for f in local)


def evaluate(t, x):
    if isinstance(t, str):
        return x[t]
    op, p, *q = t
    f = evaluate(p, x)
    if op == "neg":
        return not f
    assert op in ("dis", "con")
    return (f or evaluate(q[0], x)) if op == "dis" else (f and evaluate(q[0], x))


def intended(x):
    g, a, e, p, r, h, m, d, q, u, k, c = [x[n] for n in names]
    b = g and not a
    return [(g and x["previous"], k), (b, e), (g and a, c), (b and e and not p, c),
            (b and e and r, c), (b and e and p, h), (b and not r and h, m or d),
            (b and k and not r and m, c), (b and k and d and q, c), (b and k and d and u, c),
            (b and k and d and not q and not u, c)]


necessary = set()
for bits in product([False, True], repeat=len(names)+1):
    x = dict(zip(names+["previous"], bits))
    pairs = [(evaluate(f[1][1], x), evaluate(f[1][2], x)) for f in local]
    assert pairs == intended(x)
    if x["active"] and x["previous"] and not x["answer"]:
        false = [i for i, (p, q) in enumerate(pairs) if p and not q]
        assert false
        if len(false) == 1:
            necessary.add(false[0])
assert len(necessary) == len(local) == 11
print("Verified the binders, 14 premises and goal of sectionPasses.")
print("8192 Boolean assignments matched both sides of 11 local implications.")
print("Omitting any one of the 11 admits a propositional counterexample with unconstrained flags.")
print("No assertion of independence for actual group-theoretic predicates.")
