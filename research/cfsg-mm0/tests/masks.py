"""A separate reader checks what the second MM0 file says. No generator imports."""
from itertools import product
from pathlib import Path
import re
from input import tree, evaluate, encode, cyclic, ranks
from groups import symmetric

assert __debug__
text = (Path(__file__).resolve().parents[1] / "proof" / "rank.mm0").read_text()


def read_theorem(name, parameters):
    title, body, tail = text.split("theorem " + name + " ", 1)[1].split(";", 1)[0].split("$")
    assert not tail.strip() and title.endswith(": ")
    assert re.findall(r"\((\w+): num\)", title) == parameters.split()
    tokens = iter(re.findall(r"\w+|[()]", body))

    def parse(head):
        if head != "(":
            return head
        items = [next(tokens)]
        while (tok := next(tokens)) != ")":
            items.append(parse(tok))
        return tuple(items)

    result = parse(next(tokens))
    assert list(tokens) == [] and result[0] == "pr" and len(result) == 2
    return result[1]


def cell(v, m, r):
    return ("con", ("lt", r, m), ("bex", ("succ", v), "qrem",
            ("eq", v, ("add", ("mul", "qrem", m), r))))


def product_cell(x, y, z):
    row = ("add", ("mul", "n", x), y)
    return cell("b", ("succ", ("mul", ("succ", row), "c")), z)


def member(x):
    return cell("maskCode", ("succ", ("mul", ("succ", x), "maskStep")), ("succ", "zero"))


def peel(f, names):
    for x in names.split():
        assert f[:3] == ("ball", "n", x) and len(f) == 4
        f = f[3]
    return f


def con(f):
    assert len(f) == 3 and f[0] == "con"
    return f[1:]


uni = read_theorem("cellUnique", "w m r t")
assert uni == ("imp", ("con", cell("w", "m", "r"), cell("w", "m", "t")), ("eq", "r", "t"))
stmt = read_theorem("simpleMask", "n b c maskCode maskStep")
assert stmt[0] == "imp" and len(stmt) == 3
ambient, extra = con(stmt[1])
guard, closure = con(ambient)
assert guard == tree[1]  # the literal input of the earlier theorem
partial, normal = con(closure)
identity, multiplicative = con(partial)
assert identity == member("zero")
assert peel(multiplicative, "x d h") == ("imp",
    ("con", ("con", member("x"), member("d")), product_cell("x", "d", "h")), member("h"))
assert peel(normal, "a g d prod") == ("imp",
    ("con", ("con", member("a"), product_cell("g", "d", "prod")),
     product_cell("a", "g", "prod")), member("d"))
assert extra == ("bex", "n", "a", ("con", ("lt", "zero", "a"), member("a")))
assert peel(stmt[2], "target") == member("target")
print("cellUnique and simpleMask matched. The expanded In is identical in both specifications.")

for label, T in [("C2", cyclic(2)), ("C3", cyclic(3)), ("C4", cyclic(4)),
                 ("S3", sum((list(row) for row in symmetric(3)), []))]:
    n = int(len(T)**0.5)
    X = range(n)
    b, c = encode(T + (ranks(n) if n < 5 else [0]*n*n))

    def times(x, y):
        return T[n*x+y]

    inv = [next(y for y in X if times(x, y) == 0) for x in X]
    valid = evaluate(guard, dict(n=n, b=b, c=c))
    assert valid == (n in (2, 3))
    count = nonnormal = 0
    for bits in product([0, 1], repeat=n):
        v, s = encode(bits)
        env = dict(n=n, b=b, c=c, maskCode=v, maskStep=s)
        U = {x for x in X if bits[x]}
        assert evaluate(extra, env) == bool(U - {0})
        assert evaluate(identity, env) == (0 in U)
        assert evaluate(stmt[2], env) == (len(U) == n)
        mult = all(times(x, y) in U for x in U for y in U)
        conj = all(times(inv[g], times(a, g)) in U for a in U for g in X)
        assert evaluate(multiplicative, env) == mult and evaluate(normal, env) == conj
        proper = 1 < len(U) < n and 0 in U and mult
        count += proper and conj
        nonnormal += proper and not conj
        assert not (valid and proper and conj)
        if valid:
            assert evaluate(stmt, env)
    print(label, 2**n, "masks, proper nontrivial normal", count, "nonnormal", nonnormal)
    assert (count, nonnormal) == {"C2": (0, 0), "C3": (0, 0), "C4": (1, 0), "S3": (1, 3)}[label]
print("Diagnostics on small codes only.")
