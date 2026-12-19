"""A second MM0 proof. Remainder functionality and simplicity for supplied masks.

Build in a separate process from pilot.py. All object formulas use the same
first-order language as the first file. Syntax proofs now include substitutions.
"""
from functools import lru_cache, reduce
from pathlib import Path
import front
from pilot import (b, logic, arithmetic, op, z, S, add, mul, eq, lt, imp, con, dis,
                   al, ba, be, pr, at, endpoints, chain, fork, introduce)

sn = op("sn", "i:!num u:num x:num.i y:num", "judg")
sf = op("sf", "i:!num u:num p:form.i q:form", "judg")


def ax(name, decl, hyps, goal, comment=""):
    b.rule(name, decl, list(map(pr, hyps)), pr(goal), comment=comment)


def substitution():
    i, j, u, x, y, m, n, p, q = "ijuxymnpq"
    one = "i:!num u:num"
    num = " x:num.i y:num"
    form = " p:form.i q:form"
    b.rule("selfN", one, [], sn(i, u, i, u),
           comment="sn and sf check capture-free substitution. They prove no truth.")
    b.rule("fixedN", one + " x:num", [], sn(i, u, x, x))
    b.rule("fixedF", one + " p:form", [], sf(i, u, p, p))
    b.rule("substSucc", one + num, [sn(i, u, x, y)], sn(i, u, S(x), S(y)))
    for name, f, g in [("Add", add, sn), ("Mul", mul, sn), ("Eq", eq, sf), ("Lt", lt, sf)]:
        b.rule("subst" + name, one + num + " m:num.i n:num",
               [sn(i, u, x, y), sn(i, u, m, n)], g(i, u, f(x, m), f(y, n)))
    for name, f in [("Imp", imp), ("Con", con)]:
        b.rule("subst" + name, one + form + " r:form.i s:form",
               [sf(i, u, p, q), sf(i, u, "r", "s")], sf(i, u, f(p, "r"), f(q, "s")))
    for name, f in [("Ball", ba), ("Bex", be)]:
        b.rule("subst" + name, "i:!num j:!num u:num" + num + " p:form.i.j q:form.j",
               [sn(i, u, x, y), sf(i, u, p, q)], sf(i, u, f(x, j, p), f(y, j, q)))
    for name, a, d in [("fromAt", at(i, u, p), q), ("toAt", q, at(i, u, p)),
                       ("spec", al(i, p), q), ("replace", con(eq(i, u), q), p)]:
        b.rule(name, one + form, [sf(i, u, p, q)], pr(imp(a, d)),
               comment="Equality and quantifier rules with explicit substitution." if name == "fromAt" else "")
    b.rule("boundSpec", one + " m:num" + form, [sf(i, u, p, q)],
           pr(imp(con(ba(m, i, p), lt(u, m)), q)))
    decl = "i:!num j:!num m:num p:form.i q:form.j a:form.i"
    b.rule("boundAll", decl, [sf(i, j, p, q), pr(imp(con("a", lt(j, m)), q))],
           pr(imp("a", ba(m, i, p))))
    b.rule("boundCases", decl + " r:form.i",
           [sf(i, j, p, q), pr(imp(con(con("a", lt(j, m)), q), "r"))],
           pr(imp(con("a", be(m, i, p)), "r")))
    ax("detach", "p:form q:form", [p, imp(p, q)], q)


def le(x, y):
    return lt(x, S(y))


def discrete():
    x, y, a, r = "xyar"
    one = "x:num"
    two = one + " y:num"
    three = two + " a:num"
    ax("noneLt", one + " r:form", [], imp(lt(x, z), r), "Discrete order and semiring rules.")
    ax("compare", two, [], dis(eq(x, y), dis(lt(x, y), lt(y, x))))
    ax("contra", two + " r:form", [], imp(con(lt(x, y), eq(x, y)), r))
    ax("ltLe", three, [], imp(con(lt(x, y), le(y, a)), lt(x, a)))
    ax("nextLe", two, [], imp(lt(x, y), le(S(x), y)))
    ax("addLt", three, [], imp(lt(x, y), lt(add(a, x), add(a, y))))
    ax("plusLe", two, [], le(x, add(x, y)))
    ax("timesLe", three, [], imp(le(x, y), le(mul(x, a), mul(y, a))))
    ax("mulStep", two, [], eq(mul(S(x), y), add(mul(x, y), y)))
    ax("plusComm", two, [], eq(add(x, y), add(y, x)))
    ax("orderEq", three, [], imp(con(eq(x, y), lt(a, y)), lt(a, x)))


@lru_cache(None)
def occurs(x, i):
    if isinstance(x, str):
        return x == i
    if x[0] in ("ball", "bex") and x[2] == i:
        return occurs(x[1], i)
    return any(occurs(y, i) for y in x[1:])


@lru_cache(None)
def sub(i, u, x):
    if x == i:
        return b.use("selfN", i, u)
    if not occurs(x, i):
        num = isinstance(x, str) or x[0] in ("zero", "succ", "add", "mul")
        return b.use("fixedN" if num else "fixedF", i, u, x)
    f, *a = x
    bound = f in ("ball", "bex")
    prefix = (i, a[1], u) if bound else (i, u)
    if bound:
        assert not occurs(u, a[1])
        a = [a[0], a[2]]
    proofs = [sub(i, u, v) for v in a]
    args = [e for v, p in zip(a, proofs) for e in (v, p.conclusion[-1])]
    return b.use("subst" + f.capitalize(), *prefix, *args, *proofs)


def change(i, u, p, name):
    proof = sub(i, u, p)
    return b.use(name, i, u, p, proof.conclusion[-1], proof)


def specialize(f, u):
    _, (_, m, i, p) = endpoints(f)
    proof = sub(i, u, p)
    return b.use("boundSpec", i, u, m, p, proof.conclusion[-1], proof)


def introduce_all(ctx, a, witness, fn):
    _, m, i, p = a
    proof = sub(i, witness, p)
    q = proof.conclusion[-1]
    result = fn(con(ctx, lt(witness, m)), q)
    return b.use("boundAll", i, witness, m, p, q, ctx, proof, result)


def take(ctx, f, witness, fn):
    _, (_, m, i, p) = endpoints(f)
    proof = sub(i, witness, p)
    q = proof.conclusion[-1]
    out = fn(con(con(ctx, lt(witness, m)), q), q)
    claim = endpoints(out)[1]
    return chain(fork(b.use("ident", ctx), f),
                 b.use("boundCases", i, witness, m, p, q, ctx, claim, proof, out))


def take_many(ctx, f, xs, fn):
    if not xs:
        return fn(ctx, endpoints(f)[1])
    return take(ctx, f, xs[0], lambda c, q: take_many(c, get(c, q), xs[1:], fn))


def path(ctx, x):
    if x == ctx:
        return b.use("ident", ctx)
    if ctx[0] == "con":
        for k, name in [(1, "left"), (2, "right")]:
            p = path(ctx[k], x)
            if p:
                return chain(b.use(name, *ctx[1:]), p)
    return None


def get(ctx, x):
    f = path(ctx, x)
    if f:
        return f
    if x[0] == "con":
        return fork(get(ctx, x[1]), get(ctx, x[2]))
    raise LookupError(x)


def weaken(ctx, proof):
    return b.use("weaken", ctx, proof.conclusion[1], proof)


def apply(f, proof):
    ctx, (_, q, r) = endpoints(f)
    return b.use("applyImp", ctx, q, r, f, proof)


def closed(f, arrow):
    return b.use("detach", *endpoints(arrow), f, arrow)


def choose(f, yes, no):
    c, (_, a, d) = endpoints(f)
    left = yes(con(c, a))
    right = no(con(c, d))
    return b.use("either", c, a, d, endpoints(left)[1], f, left, right)


def inst(ctx, f, *xs):
    for t in xs:
        bound = endpoints(f)[1][1]
        f = chain(fork(f, get(ctx, lt(t, bound))), specialize(f, t))
    return f


def sym(f):
    return chain(f, b.use("eqSym", *endpoints(f)[1][1:]))


def trans(f, g):
    _, x, y = endpoints(f)[1]
    return chain(fork(f, g), b.use("eqTrans", x, y, endpoints(g)[1][-1]))


def mixed(f, g):
    _, x, y = endpoints(f)[1]
    return chain(fork(f, g), b.use("ltLe", x, y, endpoints(g)[1][-1][-1]))


def read(total, modulus, value):
    return con(lt(value, modulus),
               be(S(total), "qrem", eq(total, add(mul("qrem", modulus), value))))


def words(names):
    return " ".join(x + ":!num" for x in names)


def remainder():
    w, m, r, t, x, y = "wmrtxy"
    c0 = con(read(w, m, r), read(w, m, t))
    goal = eq(r, t)

    def total(q, v):
        return add(mul(q, m), v)

    def same(ctx):
        # x = y. Replace x by y throughout w = x m + r.
        z1 = eq(w, total(x, r))
        z2 = eq(w, total(y, t))
        right = chain(fork(sym(get(ctx, eq(x, y))), get(ctx, z1)),
                      change(y, x, eq(w, total(y, r)), "replace"))
        left = trans(sym(right), get(ctx, z2))
        u = mul(y, m)
        commuted = trans(trans(weaken(ctx, b.use("plusComm", r, u)), left),
                         weaken(ctx, b.use("plusComm", u, t)))
        predicate = imp(eq(add(r, "i"), add(t, "i")), goal)
        cancel = closed(b.use("cancelRight", "i", "j", r, t),
                        change("i", u, predicate, "spec"))
        return chain(commuted, cancel)

    def smaller(ctx, a, bq, v, d):
        # a < bq. Then a m + v < a m + m = (a+1)m <= bq m <= bq m + d.
        h = mul(a, m)
        first = chain(get(ctx, lt(v, m)), b.use("addLt", v, m, h))
        bound = mul(S(a), m)
        from_add = b.use("mulStep", a, m)
        # The substitution rule replaces a free variable. For a compound term
        # as target use the elementary equality rule for order.
        next1 = chain(fork(weaken(ctx, from_add), first),
                      b.use("orderEq", bound, add(h, m), total(a, v)))
        next2 = chain(get(ctx, lt(a, bq)), b.use("nextLe", a, bq),
                      b.use("timesLe", S(a), bq, m))
        strict = mixed(mixed(next1, next2), weaken(ctx, b.use("plusLe", mul(bq, m), d)))
        identical = trans(sym(get(ctx, eq(w, total(a, v)))), get(ctx, eq(w, total(bq, d))))
        return chain(fork(strict, identical), b.use("contra", total(a, v), total(bq, d), goal))

    def compare(ctx, q):
        return choose(weaken(ctx, b.use("compare", x, y)), same, lambda d:
                      choose(get(d, dis(lt(x, y), lt(y, x))),
                             lambda e: smaller(e, x, y, r, t),
                             lambda e: smaller(e, y, x, t, r)))

    result = take(c0, get(c0, c0[1][2]), x, lambda c, q:
                  take(c, get(c, c0[2][2]), y, compare))
    b.rule("cellUnique", "w:num m:num r:num t:num " + words(["qrem", x, y, "i", "j"]),
           [], pr(imp(c0, goal)), result, "A read has at most one value, for any modulus.")


def all_of(*args):
    return reduce(con, args)


def forall(xs, p):
    for name in reversed(xs.split()):
        p = ba("n", name, p)
    return p


def modulus(k, step):
    return S(mul(S(k), step))


def cell(x, y, v):
    return read("b", modulus(add(mul("n", x), y), "c"), v)


def ranking(x, h, r):
    k = add(mul("n", "n"), add(mul("n", x), h))
    return read("b", modulus(k, "c"), r)


def L(h):
    return read("maskCode", modulus(h, "maskStep"), S(z))


def mask():
    n, key, hp, rp = "n", "key", "hp", "rp"
    i, j, target, height = "i", "j", "target", "height"
    A = front.guard()
    closed_mult = forall("x d h", imp(all_of(L("x"), L("d"), cell("x", "d", "h")), L("h")))
    closed_conj = forall("a g d prod", imp(all_of(
        L("a"), cell("g", "d", "prod"), cell("a", "g", "prod")), L("d")))
    ambient = con(A, all_of(L(z), closed_mult, closed_conj))
    extra = be(n, "a", con(lt(z, "a"), L("a")))
    context = con(con(ambient, lt(key, n)), con(lt(z, key), L(key)))
    goal = ba(n, target, L(target))
    domain = con(ambient, extra)
    base = "xx dd gg yy tt ss".split()
    xx, dd, gg, yy, tt, ss = base

    def P(bound):
        return imp(context, ba(n, target, ba(bound, height,
                   imp(ranking(key, target, height), L(target)))))

    def off_zero(c, fn):
        # For 0 < hp use the last line of the actual guard, opening its
        # existential quantifiers with fresh variables. Handle equality at 0.
        def zero_case(c0):
            p = fork(get(c0, eq(hp, z)), get(c0, L(z)))
            return chain(p, change(hp, z, L(hp), "replace"))

        def positive(cp):
            premise = inst(cp, get(cp, A[-1]), key)
            pair = apply(premise, get(cp, lt(z, key)))
            step = chain(pair, b.use("right", *endpoints(pair)[1][1:]))
            more = apply(inst(cp, step, hp), get(cp, lt(z, hp)))
            return take_many(cp, more, base, lambda d, q: fn(d))

        return choose(weaken(c, b.use("compare", hp, z)), zero_case,
                      lambda d: choose(get(d, dis(lt(hp, z), lt(z, hp))),
                            lambda e: chain(get(e, lt(hp, z)), b.use("noneLt", hp, L(hp))),
                            positive))

    def descend(c):
        # The first rank is the one assumed at the outer universal,
        # the second is supplied by the input. Prove equality, then s < j.
        r1, r2 = ranking(key, hp, rp), ranking(key, hp, tt)
        unique = b.use("cellUnique", "b", r1[1][2], rp, tt,
                       "qrem", "firstQ", "secondQ", "ci", "cj")
        same = chain(get(c, con(r1, r2)), unique)
        lower = chain(fork(same, get(c, lt(ss, tt))), b.use("orderEq", rp, tt, ss))
        below_j = mixed(lower, get(c, lt(rp, S(j))))
        prior = apply(get(c, P(j)), get(c, context))
        row = inst(c, prior, xx)
        fact = chain(fork(row, below_j), specialize(row, ss))
        in_x = apply(fact, get(c, ranking(key, xx, ss)))
        norm = inst(c, get(c, closed_conj), key, gg, dd, yy)
        in_d = apply(norm, get(c, all_of(L(key), cell(gg, dd, yy), cell(key, gg, yy))))
        mult = inst(c, get(c, closed_mult), xx, dd, hp)
        return apply(mult, fork(fork(in_x, in_d), get(c, cell(xx, dd, hp))))

    def step_rank(c, q):
        return introduce(off_zero(con(c, q[1]), descend))

    def step_h(c, q):
        return introduce_all(c, q, rp, step_rank)

    p = P(i)
    empty = introduce_all(context, P(z)[2], hp, lambda c, row:
            introduce_all(c, row, rp, lambda d, q:
            chain(get(d, lt(rp, z)), b.use("noneLt", rp, q))))
    initial = closed(empty, change(i, z, p, "toAt"))
    up = introduce(introduce_all(con(P(j), context), P(S(j))[2], hp, step_h))
    step = chain(change(i, j, p, "fromAt"), up, change(i, S(j), p, "toAt"))
    allowed = b.use("sigmaZero", p, front.bd_proof(b, p))
    all_ranks = b.use("induct", i, j, p, allowed, initial, step)
    last = closed(all_ranks, change(i, n, p, "spec"))

    def finish(c):
        good = chain(get(c, context), last)
        return apply(inst(c, good, hp, tt), get(c, ranking(key, hp, tt)))

    covered = introduce_all(context, goal, hp, lambda c, q: off_zero(c, finish))
    proof = b.use("boundCases", "a", key, n, extra[-1], context[2],
                  ambient, goal, sub("a", key, extra[-1]), covered)
    names = front.NAMES + [i, j, target, height, key, hp, rp] + base + ["firstQ", "secondQ", "ci", "cj"]
    assert len(set(names)) == len(names) < 56
    decl = "n:num b:num c:num maskCode:num maskStep:num " + words(names)
    b.rule("simpleMask", decl, [], pr(imp(domain, goal)), proof,
           "Any normal product-closed mask containing zero and a nonzero label covers the table.")


def build():
    logic()
    arithmetic()
    substitution()
    discrete()
    remainder()
    mask()
    return b


if __name__ == "__main__":
    build()
    Path("rank.mm0").write_bytes(b.header())
    Path("rank.mmb").write_bytes(b.binary())
