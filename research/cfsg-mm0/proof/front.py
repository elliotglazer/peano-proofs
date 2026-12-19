"""The two-array input to exhaustiveness, as a formula over 0, S, +, *, <."""
from functools import reduce

# All local variables are numeric binders. Reuse names only in disjoint scopes.
NAMES = "x y z ix u v w a h r s g d bpred prod qrem".split()


def guard(n="n", b="b", c="c"):
    zero = ("zero",)
    one = ("succ", zero)

    def all_of(*args):
        return reduce(lambda x, y: ("con", x, y), args)

    def bind(symbol, names, body):
        for x in reversed(names.split()):
            body = (symbol, n, x, body)
        return body

    def cell(row, col, value, rank=False):
        k = ("add", ("mul", n, row), col)
        if rank:
            k = ("add", ("mul", n, n), k)
        modulus = ("succ", ("mul", ("succ", k), c))
        return ("con", ("lt", value, modulus),
                ("bex", ("succ", b), "qrem",
                 ("eq", b, ("add", ("mul", "qrem", modulus), value))))

    total = bind("ball", "x y", bind("bex", "z", cell("x", "y", "z")))
    identity = bind("ball", "x", all_of(cell(zero, "x", "x"), cell("x", zero, "x"),
                    bind("bex", "ix", all_of(cell("x", "ix", zero), cell("ix", "x", zero)))))
    associative = bind("ball", "x y z", bind("bex", "u v w", all_of(
        cell("x", "y", "u"), cell("y", "z", "v"),
        cell("u", "z", "w"), cell("x", "v", "w"))))
    step = bind("bex", "bpred d g prod r s", all_of(
        cell("a", "h", "r", True), cell("a", "bpred", "s", True), ("lt", "s", "r"),
        cell("g", "d", "prod"), cell("a", "g", "prod"), cell("bpred", "d", "h")))
    reachable = bind("ball", "a", ("imp", ("lt", zero, "a"),
        all_of(cell("a", zero, zero, True),
               bind("ball", "h", ("imp", ("lt", zero, "h"), step)))))
    return all_of(("lt", one, n), ("lt", zero, c), total, identity, associative, reachable)


def bd_proof(b, x):
    """Syntactic derivation for a bounded formula. No general quantifiers."""
    f, *args = x
    if f in ("eq", "lt"):
        return b.use({"eq": "bdEq", "lt": "bdLt"}[f], *args)
    if f in ("ball", "bex"):
        return b.use({"ball": "bdAll", "bex": "bdEx"}[f], *args, bd_proof(b, args[-1]))
    rule = {"imp": "bdImp", "con": "bdAnd"}[f]
    return b.use(rule, *args, *(bd_proof(b, a) for a in args))


def insert(b):
    f = guard()
    decl = "n:num b:num c:num " + " ".join(v + ":!num" for v in NAMES)
    b.rule("inputBounded", decl, [], ("bd", f), bd_proof(b, f),
           "Syntactic boundedness only. The input also contains the ranks for simplicity.")
