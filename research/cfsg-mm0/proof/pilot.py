"""Arithmetic and assembly pilots. Run in this directory with Python 3.9+."""
from pathlib import Path
from emit import Builder
import front

b = Builder()
b.sort("num", 0)
b.sort("form", 2)
b.sort("judg", 6)


def op(name, decl, result):
    b.term(name, decl, result)
    return lambda *args: (name, *args)


z = op("zero", "", "num")()
S = op("succ", "k:num", "num")
add = op("add", "m:num n:num", "num")
mul = op("mul", "m:num n:num", "num")
eq = op("eq", "m:num n:num", "form")
lt = op("lt", "m:num n:num", "form")
neg = op("neg", "p:form", "form")
imp = op("imp", "p:form q:form", "form")
con = op("con", "p:form q:form", "form")
dis = op("dis", "p:form q:form", "form")
al = op("al", "x:!num p:form.x", "form")
ex = op("ex", "x:!num p:form.x", "form")
ba = op("ball", "m:num x:!num p:form.x", "form")
be = op("bex", "m:num x:!num p:form.x", "form")
pr = op("pr", "p:form", "judg")
bd = op("bd", "p:form", "judg")
sg = op("sg", "p:form", "judg")


def at(i, t, p):
    return al(i, imp(eq(i, t), p))


def logic():
    p, q, r, s = "pqrs"
    i, j = "ij"
    m, n = "mn"
    one = "p:form"
    two = one + " q:form"
    three = two + " r:form"
    nums = "m:num n:num"

    def ax(name, decl, hyps, goal, note=""):
        b.rule(name, decl, list(map(pr, hyps)), pr(goal), comment=note)

    ax("ident", one, [], imp(p, p), "Propositional inferences, in empty proof context.")
    ax("left", two, [], imp(con(p, q), p))
    ax("right", two, [], imp(con(p, q), q))
    ax("chain", three, [imp(p, q), imp(q, r)], imp(p, r))
    ax("fork", three, [imp(p, q), imp(p, r)], imp(p, con(q, r)))
    ax("weaken", two, [q], imp(p, q))
    ax("curry", three, [imp(con(p, q), r)], imp(p, imp(q, r)))
    ax("split", three, [imp(con(p, q), r), imp(con(p, neg(q)), r)], imp(p, r))
    ax("either", three + " s:form", [imp(p, dis(q, r)), imp(con(p, q), s),
                                     imp(con(p, r), s)], imp(p, s))

    ax("generalize", "i:!num p:form q:form.i",
       [imp(p, q)], imp(p, al(i, q)), "The antecedent does not depend on i.")
    ax("renameAt", "i:!num j:!num p:form.i q:form.j",
       [imp(con(eq(i, j), p), q)], imp(at(i, j, p), q),
       "Equality at a fresh variable. Choose i equal to j.")
    ax("eqSym", nums, [], imp(eq(m, n), eq(n, m)), "Elementary equality and addition.")
    ax("eqTrans", nums + " k:num", [], imp(con(eq(m, n), eq(n, "k")), eq(m, "k")))
    ax("addCong", nums + " k:num", [], imp(eq(m, n), eq(add("k", m), add("k", n))))
    ax("addZero", "m:num", [], eq(add(m, z), m))
    ax("addSucc", nums, [], eq(add(m, S(n)), S(add(m, n))))
    ax("inj", nums, [], imp(eq(S(m), S(n)), eq(m, n)))

    b.rule("bdEq", nums, [], bd(eq(m, n)), comment="Formation judgements, never proofs of truth.")
    b.rule("bdLt", nums, [], bd(lt(m, n)))
    b.rule("bdNeg", one, [bd(p)], bd(neg(p)))
    for name, f in [("bdImp", imp), ("bdAnd", con), ("bdOr", dis)]:
        b.rule(name, two, [bd(p), bd(q)], bd(f(p, q)))
    for name, f in [("bdAll", ba), ("bdEx", be)]:
        b.rule(name, "m:num i:!num p:form.i", [bd(p)], bd(f(m, i, p)))
    b.rule("sigmaZero", one, [bd(p)], sg(p))
    b.rule("sigmaEx", "i:!num p:form.i", [sg(p)], sg(ex(i, p)))
    b.rule("induct", "i:!num j:!num p:form.i",
           [sg(p), pr(at(i, z, p)), pr(imp(at(i, j, p), at(i, S(j), p)))],
           pr(al(i, p)), comment="The only induction rule. Its first premise is mandatory.")


def endpoints(proof):
    tag, (head, p, q) = proof.conclusion
    assert tag == "pr" and head == "imp"
    return p, q


def chain(f, g, *rest):
    p, q = endpoints(f)
    r, s = endpoints(g)
    assert q == r, (q, r)
    proof = b.use("chain", p, q, s, f, g)
    return chain(proof, *rest) if rest else proof


def fork(f, g):
    p, q = endpoints(f)
    r, s = endpoints(g)
    assert p == r
    return b.use("fork", p, q, s, f, g)


def get(ctx, target):
    if ctx == target:
        return b.use("ident", ctx)
    if ctx[0] == "con":
        _, a, d = ctx
        try:
            return chain(b.use("left", a, d), get(a, target))
        except LookupError:
            pass
        try:
            return chain(b.use("right", a, d), get(d, target))
        except LookupError:
            pass
    if target[0] == "con":
        return fork(get(ctx, target[1]), get(ctx, target[2]))
    raise LookupError(target)


def introduce(f):
    (_, p, q), r = endpoints(f)
    return b.use("curry", p, q, r, f)


def generalize(i, f):
    p, q = endpoints(f)
    return b.use("generalize", i, p, q, f)


def arithmetic():
    i, j, a, d = "ijad"

    def test(k):
        return imp(eq(add(a, k), add(d, k)), eq(a, d))

    def same(g, t, r, s):
        # Given g ==> t = r, conclude g ==> s+t = s+r.
        return chain(g, b.use("addCong", t, r, s))

    def sym(f):
        _, (_, x, y) = endpoints(f)
        return chain(f, b.use("eqSym", x, y))

    def trans(f, g, *rest):
        _, (_, x, y) = endpoints(f)
        _, (_, w, u) = endpoints(g)
        assert y == w
        h = chain(fork(f, g), b.use("eqTrans", x, y, u))
        return trans(h, *rest) if rest else h

    def move(ctx, k):
        # Transport a+i = d+i along i = k.
        h = get(ctx, eq(i, k))
        return trans(sym(same(h, i, k, a)), get(ctx, test(i)[1]), same(h, i, k, d))

    p = test(i)
    bd1 = b.use("bdEq", add(a, i), add(d, i))
    bd2 = b.use("bdEq", a, d)
    shape = b.use("sigmaZero", p, b.use("bdImp", p[1], p[2], bd1, bd2))
    ctx = con(eq(i, z), p[1])

    def zero(k):
        return b.use("weaken", ctx, eq(add(k, z), k), b.use("addZero", k))

    base0 = introduce(trans(sym(zero(a)), move(ctx, z), zero(d)))
    # Close the outer equality guard. There is no extra antecedent.
    b.rule("close", "i:!num p:form.i", [pr("p")], pr(al(i, "p")),
           comment="Universal generalization of a proved open formula.")
    base = b.use("close", i, imp(eq(i, z), p), base0)
    ctx = con(con(eq(i, j), p), test(j)[1])
    # a+j=d+j gives a+i=d+i under the equality guard.
    e = get(ctx, eq(i, j))
    back = trans(same(e, i, j, a), get(ctx, test(j)[1]), sym(same(e, i, j, d)))
    b.rule("applyImp", "p:form q:form r:form",
           [pr(imp("p", imp("q", "r"))), pr(imp("p", "q"))], pr(imp("p", "r")),
           comment="Modus ponens with a common antecedent.")
    ren = introduce(b.use("applyImp", ctx, p[1], p[2], get(ctx, p), back))
    pj = b.use("renameAt", i, j, p, test(j), ren)
    stepctx = con(con(test(j), eq(i, S(j))), p[1])

    def succ(k):
        goal = eq(add(k, S(j)), S(add(k, j)))
        return b.use("weaken", stepctx, goal, b.use("addSucc", k, j))

    cancel = chain(trans(sym(succ(a)), move(stepctx, S(j)), succ(d)),
                   b.use("inj", add(a, j), add(d, j)))
    out = b.use("applyImp", stepctx, test(j)[1], p[2], get(stepctx, test(j)), cancel)
    step = chain(pj, generalize(i, introduce(introduce(out))))
    proof = b.use("induct", i, j, p, shape, base, step)
    b.rule("cancelRight", "i:!num j:!num a:num d:num", [], pr(al(i, p)), proof,
           "Cancellation of an added summand, without hypotheses.")


def route():
    i, j, t, v = "ijtv"
    names = "active ab even pre small conn comp charTwo thin three known answer".split()
    g, a, e, p, r, h, m, d, q, u, k, c = names
    mat = "matrix"
    A = ex(v, mat)
    prev = at(i, j, A)
    goal = al(i, A)
    bare = con(g, neg(a))
    even = con(bare, e)
    local = con(bare, k)
    high = con(bare, neg(r))
    two = con(local, d)
    all_ok = al(t, imp(g, c))
    hyps = [
        bd(mat),                             # matrix(i,v) codes the certificate check
        pr(at(i, z, A)),                    # initial list
        pr(imp(con(prev, g), k)),           # proper sections from smaller entries
        pr(imp(bare, e)),                   # odd-order consequence
        pr(imp(con(g, a), c)),              # abelian
        pr(imp(con(even, neg(p)), c)),      # disconnected
        pr(imp(con(even, r), c)),           # small two-rank
        pr(imp(con(even, p), h)),           # connectedness
        pr(imp(con(high, h), dis(m, d))),   # dichotomy
        pr(imp(con(con(local, neg(r)), m), c)),
        pr(imp(con(two, q), c)),
        pr(imp(con(two, u), c)),
        pr(imp(con(con(two, neg(q)), neg(u)), c)),
        pr(imp(all_ok, at(i, S(j), A))),    # collection
    ]
    (shape, base, known, odd, abelian, disc, low, connect, dich,
     component, thin, three, large, collect) = b.assume(*hyps)

    def specialize(ctx, proof):
        return chain(get(ctx, endpoints(proof)[0]), proof)

    def extend(ctx, fact, consequence):
        return chain(fork(b.use("ident", ctx), specialize(ctx, fact)), consequence)

    def divide(ctx, atom, yes, no):
        return b.use("split", ctx, atom, c, yes, no)

    def characteristic(ctx):
        nr = con(ctx, neg(q))
        rest = divide(nr, u, specialize(con(nr, u), three),
                      specialize(con(nr, neg(u)), large))
        return divide(ctx, q, specialize(con(ctx, q), thin), rest)

    def connected(ctx):
        full = con(ctx, h)
        alternatives = b.use("either", full, m, d, c, specialize(full, dich),
                             specialize(con(full, m), component),
                             characteristic(con(full, d)))
        return extend(ctx, connect, alternatives)

    def cases(ctx):
        yes = con(ctx, p)
        right = divide(yes, r, specialize(con(yes, r), low), connected(con(yes, neg(r))))
        return divide(ctx, p, right, specialize(con(ctx, neg(p)), disc))

    start = con(prev, g)
    nonab = con(start, neg(a))
    with_k = con(nonab, k)
    hard = extend(nonab, known, extend(with_k, odd, cases(con(with_k, e))))
    branches = divide(start, a, specialize(con(start, a), abelian), hard)
    step = chain(generalize(t, introduce(branches)), collect)
    shape_proof = b.use("sigmaEx", v, mat, b.use("sigmaZero", mat, shape))
    proof = b.use("induct", i, j, A, shape_proof, base, step)
    decl = "i:!num j:!num t:!num v:!num matrix:form.i.v " + " ".join(
        x + ":form.j.t" for x in names)
    b.rule("sectionPasses", decl, hyps, pr(goal), proof,
           "Conditional section induction. The matrix and the branch premises are inputs.")


def build():
    logic()
    arithmetic()
    route()
    front.insert(b)
    return b


if __name__ == "__main__":
    pilot = build()
    Path("finite.mm0").write_bytes(pilot.header())
    Path("finite.mmb").write_bytes(pilot.binary())
