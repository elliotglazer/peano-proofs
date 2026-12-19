"""MM0 deductions about fixed-point-free involutions on finite labels."""
from odd_adapter import *
from arithmetic import true
from cyclic_proof import Div, listed
from pigeon import Inj
from vectors import defined
import selection as choose


def lemma(label, names, proof, note=""):
    """A theorem without premises and with ordinary numerical arguments."""
    table_name(label, [], [], nat(names), [], proof, note)


def invoke(label, *args):
    types, hyps, target = b.rules[label]
    assert not hyps
    names = varlist(types)
    assert sum(not bd for _, _, bd, _ in names) == len(args), label
    public = vars_of(target)
    used = public | set().union(*(vars_of(arg) for arg in args))
    scratch = iter("private"+str(j) for j in range(250) if "private"+str(j) not in used)
    numbers = iter(args)
    assigned = [(name if name in public else next(scratch)) if bound else next(numbers)
                for name, _, bound, _ in names]
    return mk(label, *assigned)


def app(k, label, *args):
    return weaken(k.ctx, invoke(label, *args))


def infer(k, label, args, *evidence):
    return k.infer(invoke(label, *args), *evidence)


def distinct(x, y):
    return contrary(eq(x, y))


def force(k, contradiction, goal):
    return chain(k.lift(contradiction), use("contradict", goal))


def equal_entries(f, g):
    total = val(f)[2][1][1]
    modulus = val(f)[1][2]
    x, y = val(f)[1][1], val(g)[1][1]
    return chain(fork(f, g), use("cellUnique", total, modulus, x, y))


def relation(length, limit, H):
    return ba(length, choose.T, be(limit, choose.W, H(choose.T, choose.W)))


def record(length, limit, H, B, C):
    saved = listed(B, C)
    return relation(length, limit, lambda x, y: con(H(x, y), saved(x, y)))


def selection(length, limit, H):
    """Prove the syntax obligations of boundedSelection at this numerical relation."""
    formulas = {
        choose.Q: H(choose.T, choose.W),
        choose.QJ: H(choose.J, choose.W),
        choose.QX: H(choose.X, choose.W),
        choose.QJY: H(choose.J, choose.Y),
        choose.QXU: H(choose.X, choose.U),
    }
    formulas.update({choose.length: length, choose.cap: limit})
    renamings = [deduce.subst(premise[1], premise[2], formulas[premise[3]])
                 for premise in choose.formation[1:]]
    # The body H may itself contain remainder tests. Use a separate binder for
    # the new residue and convert it by opening and closing its bounded witness.
    formulas["qrem"] = "otherQuotient"
    params = [formulas.get(name, name) for name, _, _, _ in varlist(b.rules["boundedSelection"][0])]
    pf = mk("boundedSelection", *params, bounded(formulas[choose.Q]), *renamings)
    assert endpoints(pf)[0] == relation(length, limit, H)
    k = Block(endpoints(pf)[0])
    code, step, row, tag = "savedCode savedStep savedRow savedTag".split()
    opening = k.take(pf, step)
    data = k.take(right(opening), code)
    h = k.subproof()
    cell = h.all(record(length, limit, H, code, step), row)
    entry = h.take(h.inst(data, row), tag)
    quotient = h.take(right(right(entry)), "savedQuotient")
    rem = listed(code, step)(row, tag)
    restored = h.exists(rem[2], ["savedQuotient"], quotient)
    item = fork(h.lift(left(entry)), fork(h.lift(left(right(entry))), restored))
    selected = h.done(h.exists(cell, [tag], item))
    target = ex("choiceC", con(lt(z, "choiceC"),
                ex("arrayCode",record(length, limit, H, "arrayCode", "choiceC"))))
    goal = ex("arrayCode", record(length, limit, H, "arrayCode", step))
    return k.done(k.exists(target, [step], fork(k.find(lt(z, step)), k.exists(goal, [code], selected))))


def select(k, length, limit, H, total, B, C):
    k.take(chain(k.lift(total), selection(length, limit, H)), C)
    k.take(ex("arrayCode", record(length, limit, H, "arrayCode", C)), B)


def read_relation(k, length, limit, H, B, C, x, y, tag):
    """When the chosen code reads y at x, retrieve the original relation."""
    L = listed(B, C)
    h = k.subproof()
    saved = h.take(h.inst(record(length, limit, H, B, C), x), tag)
    same = equal_entries(right(saved), h.find(L(x, y)))
    return h.done(change_to(left(saved), lambda t: H(x, t), same))


def read_total(k, length, limit, H, B, C):
    h = k.subproof()
    x, y = "rowRead", "picked"
    goal = h.all(defined(length, limit, listed(B, C)), x)
    saved = h.take(h.inst(record(length, limit, H, B, C), x), y)
    return h.done(h.exists(goal, [y], right(saved)))


def present(r, L, x):
    return be(r, "where", L("where", x))


def good(r, L):
    return con(defined(r, n, L), Inj(r, n, L))


def missing(r, L):
    return be(n, "lost", contrary(present(r, L, "lost")))


def bound_unique(k, a, d):
    def strict(h):
        return infer(h, "asym", [a, d, eq(a, d)], lt(a, d), le(d, a))
    return k.cases(chain(k.find(le(a, d)), use("leCases", a, d)), strict,
                   lambda h: h.find(eq(a, d)))


def missing_entry():
    r, B, C = "slots arrB arrC".split()
    L = listed(B, C)
    k = Block(con(lt(r, n), good(r, L)))
    goal = missing(r, L)
    # An array of preimages would inject n into r.
    def all_hit(h):
        def inv(x, i):
            return L(i, x)
        total = h.subproof()
        x = "anyLabel"
        q = total.all(relation(n, r, inv), x)
        have = present(r, L, x)

        def hit(u):
            w = u.take(have, "found")
            return u.exists(q, ["found"], w)

        def gap(u):
            witness = u.exists(goal, [x], negative(u, have))
            return u.infer(mk("excluded", goal, q), witness, neg(goal))

        complete = total.done(conditional_scope(total, have, q, hit, gap))
        A, D = "invB", "invC"
        select(h, n, r, inv, complete, A, D)
        F = listed(A, D)
        total_inv = read_total(h, n, r, inv, A, D)
        d = h.subproof()
        x, y, i = "leftLabel rightLabel slot".split()
        claim = d.all(Inj(n, r, F), "leftLabel rightLabel slot")
        d.assume(claim[1])
        xread = read_relation(d, n, r, inv, A, D, x, i, "invX")
        yread = read_relation(d, n, r, inv, A, D, y, i, "invY")
        injective = d.done(equal_entries(xread, yread))
        bound = h.infer(use("injectionSize", r, n, A, D), total_inv, injective)
        return h.infer(use("asym", r, n, goal), lt(r, n), bound)

    found = conditional_scope(k, goal, goal, lambda h: h.find(goal), all_hit)
    lemma("unfilledPosition", "n slots arrB arrC", found,
          "An array shorter than its target has an omitted label.")


def enlarged(r, L, A, x):
    y = "label"
    lhs = present(S(r), A, y)
    rhs = dis(present(r, L, y), eq(y, x))
    return ba(n, y, con(imp(lhs, rhs), imp(rhs, lhs)))


def extend_one():
    r, B, C, x = "slots arrB arrC nextLabel".split()
    L = listed(B, C)
    k = Block(all_of(good(r, L), lt(x, n), contrary(present(r, L, x))))

    def H(i, y):
        return dis(con(lt(i, r), L(i, y)), con(eq(i, r), eq(y, x)))

    def choose_side(h, f, i, y, first):
        return result(f, "orLeft" if first else "orRight", *H(i, y)[1:])

    h = k.subproof()
    i, j, y = "srcI srcJ tgtY".split()
    goal = h.all(relation(S(r), n, H), i)

    def old(u):
        f = u.take(u.inst(defined(r, n, L), i), y)
        return u.exists(goal, [y], choose_side(u, fork(u.find(lt(i, r)), f), i, y, True))

    def new(u):
        f = fork(u.find(eq(i, r)), u.fact("reflexive", x))
        return u.exists(goal, [x], choose_side(u, f, i, x, False))

    full = h.done(h.cases(infer(h, "leCases", [i, r], le(i, r)), old, new))
    A, D = "newB", "newC"
    select(k, S(r), n, H, full, A, D)
    V = listed(A, D)
    total = read_total(k, S(r), n, H, A, D)
    h = k.subproof()
    goal = h.all(Inj(S(r), n, V), "srcI srcJ tgtY")
    h.assume(goal[1])

    def pattern(u, d, f):
        return read_relation(u, S(r), n, H, A, D, d, y, f)

    def collide(u, a, d):
        chosen = change_to(u.find(L(a, y)), lambda t: L(a, t), u.find(eq(y, x)))
        was = u.exists(present(r, L, x), [a], chosen)
        return force(u, apply(u.find(contrary(present(r, L, x))), was), eq(i, j))

    def initial(u):
        def both(g):
            return apply(g.inst(Inj(r, n, L), i, j, y), g.find(con(L(i, y), L(j, y))))
        return u.cases(pattern(u, j, "readJ"), both, lambda g: collide(g, i, j))

    def last(u):
        return u.cases(pattern(u, j, "readJ"), lambda g: collide(g, j, i),
                       lambda g: trans(g.find(eq(i, r)), sym(g.find(eq(j, r)))))

    unique0 = h.done(h.cases(pattern(h, i, "readI"), initial, last))
    h = k.subproof()
    h.all(enlarged(r, L, V, x), y)
    lhs = present(S(r), V, y)
    rhs = dis(present(r, L, y), eq(y, x))
    u = h.subproof()
    u.assume(lhs)
    u.take(lhs, i)

    def early(g):
        old_place = g.exists(present(r, L, y), [i], g.find(L(i, y)))
        return result(old_place, "orLeft", *rhs[1:])

    def late(g):
        return result(g.find(eq(y, x)), "orRight", *rhs[1:])

    to_old = u.done(u.cases(pattern(u, i, "readI"), early, late))
    u = h.subproof()
    u.assume(rhs)
    t = "chosenLabel"

    def copy(g):
        g.take(present(r, L, y), i)
        g.keep(infer(g, "ltWeaken", [i, r], lt(i, r)))
        g.take(g.inst(record(S(r), n, H, A, D), i), t)

        def found(f):
            same = equal_entries(f.find(L(i, t)), f.find(L(i, y)))
            proof = change_to(f.find(V(i, t)), lambda a: V(i, a), same)
            return f.exists(lhs, [i], proof)

        def bad(f):
            return infer(f, "contra", [i, r, lhs], lt(i, r), eq(i, r))

        return g.cases(g.find(H(i, t)), found, bad)

    def append(g):
        g.keep(app(g, "selfLess", r))
        g.take(g.inst(record(S(r), n, H, A, D), r), t)

        def bad(f):
            return infer(f, "asym", [r, r, lhs], lt(r, r), app(f, "leSame", r))

        def found(f):
            same = trans(f.find(eq(t, x)), sym(f.find(eq(y, x))))
            proof = change_to(f.find(V(r, t)), lambda a: V(r, a), same)
            return f.exists(lhs, [r], proof)

        return g.cases(g.find(H(r, t)), bad, found)

    to_new = u.done(u.cases(u.find(rhs), copy, append))
    both = h.done(fork(to_old, to_new))
    dest = listed("longerB", "longerC")
    goal = deduce.U("longerB longerC", con(good(S(r), dest), enlarged(r, L, dest, x)))
    result0 = k.done(k.exists(goal, [A, D], join(total, unique0, both)))
    lemma("appendFresh", "n slots arrB arrC nextLabel", result0,
          "Append a fresh label to an injection, specifying exactly the new image.")


def matching(F, size=n):
    x, y = "hereX", "thereY"
    laws = ba(size, x, ba(size, y, imp(F(x, y), con(F(y, x), distinct(x, y)))))
    return con(defined(size, size, F), laws)


def packed(r, L, F):
    x, y = "fromX", "toY"
    pairs = ba(n, x, ba(n, y, imp(con(present(r, L, x), F(x, y)), present(r, L, y))))
    return con(good(r, L), pairs)


def extend_pair():
    r, B, C, W, Z = "slots arrB arrC pairB pairC".split()
    L, F = listed(B, C), listed(W, Z)
    k = Block(all_of(matching(F), packed(r, L, F), lt(r, n)))
    x, y = "freshX", "freshY"
    k.take(infer(k, "unfilledPosition", [n, r, B, C], lt(r, n), good(r, L)), x)
    k.take(k.inst(defined(n, n, F), x), y)
    law = k.keep(apply(k.inst(matching(F)[2], x, y), k.find(F(x, y))))
    swap = k.keep(left(law))
    different = k.keep(right(law))
    a, d, b0, c0 = "middleB middleC afterB afterC".split()
    M, D0 = listed(a, d), listed(b0, c0)
    first = infer(k, "appendFresh", [n, r, B, C, x], good(r, L), lt(x, n),
                  contrary(present(r, L, x)))
    k.take(first, "middleB middleC")
    h = k.subproof()
    at_y = h.assume(present(S(r), M, y))
    options = apply(left(h.inst(enlarged(r, L, M, x), y)), at_y)

    def old(u):
        was = apply(u.inst(packed(r, L, F)[2], y, x), fork(u.find(present(r, L, y)), u.lift(swap)))
        return apply(u.find(contrary(present(r, L, x))), was)

    def same(u):
        return apply(u.lift(different), sym(u.find(eq(y, x))))

    y_free = h.done(h.cases(options, old, same))
    second = infer(k, "appendFresh", [n, S(r), a, d, y], good(S(r), M), lt(y, n), y_free)
    k.take(second, "afterB afterC")
    i, j = "argFrom", "argTo"
    h = k.subproof()
    p = h.all(packed(S(S(r)), D0, F)[2], "argFrom argTo")
    h.assume(p[1])
    mid = enlarged(r, L, M, x)
    end = enlarged(S(r), M, D0, y)
    opts = apply(left(h.inst(end, i)), h.find(present(S(S(r)), D0, i)))

    def back(u, f, old_side):
        bridge = right(u.inst(end, j))
        return apply(bridge, result(f, "orLeft" if old_side else "orRight", *val(bridge)[1][1:]))

    def from_x(u):
        bridge = right(u.inst(mid, j))
        return apply(bridge, result(u.find(eq(j, x)), "orRight", *val(bridge)[1][1:]))

    def prior(u):
        def known(g):
            was = apply(g.inst(packed(r, L, F)[2], i, j), g.find(con(present(r, L, i), F(i, j))))
            bridge = right(g.inst(mid, j))
            saved = apply(bridge, result(was, "orLeft", *val(bridge)[1][1:]))
            return back(g, saved, True)

        def first_new(g):
            entry = change_to(g.find(F(i, j)), lambda t: F(t, j), g.find(eq(i, x)))
            return back(g, equal_entries(entry, g.find(F(x, y))), False)

        return u.cases(apply(left(u.inst(mid, i)), u.find(present(S(r), M, i))), known, first_new)

    def second_new(u):
        entry = change_to(u.find(F(i, j)), lambda t: F(t, j), u.find(eq(i, y)))
        u.keep(equal_entries(entry, u.lift(swap)))
        return back(u, from_x(u), True)

    closed0 = h.done(h.cases(opts, prior, second_new))
    target = packed(S(S(r)), listed("longB", "longC"), F)
    goal = deduce.U("longB longC", target)
    result0 = k.done(k.exists(goal, [b0, c0], fork(k.find(good(S(S(r)), D0)), closed0)))
    lemma("extendByPair", "n slots arrB arrC pairB pairC", result0,
          "A shorter injection with invariant image extends by the two members of an omitted pair.")


def double(i):
    return mul(S(one), i)


def even_matching():
    W, Z = "pairB", "pairC"
    F = listed(W, Z)
    context = con(matching(F), contrary(E))
    max_i = S(n)

    def guard(i):
        return con(context, le(i, max_i))

    def matrix(i, a, c):
        return packed(double(i), listed(a, c), F)

    def start(k, goal):
        L = listed(z, z)
        h = k.subproof()
        target = h.all(defined(z, n, L), "missing0")
        total = h.done(infer(h, "noneLt", ["missing0", target], lt("missing0", z)))
        h = k.subproof()
        target = h.all(Inj(z, n, L), "missing0 missing1 missing2")
        unique0 = h.done(infer(h, "noneLt", ["missing0", target], lt("missing0", z)))
        h = k.subproof()
        target = h.all(packed(z, L, F)[2], "label0 label1")
        h.assume(target[1])
        h.take(present(z, L, "label0"), "impossibleIndex")
        stable = h.done(infer(h, "noneLt", ["impossibleIndex", target[2]], lt("impossibleIndex", z)))
        initial = change_to(join(total, unique0, stable), lambda t:packed(t, L, F),
                            sym(app(k, "mulZero", S(one))))
        return k.exists(goal, [z, z], initial)

    def step(k, goal, condition, previous):
        t = "step"
        r = double(t)
        a, c = "oldB", "oldC"
        L = listed(a, c)
        k.keep(infer(k, "succLtIff", [t, S(n)], le(S(t), S(n))))
        k.keep(infer(k, "ltWeaken", [t, S(n)], lt(t, S(n))))
        IH(k, previous, condition, "oldB oldC")
        bound = k.infer(use("injectionSize", n, r, a, c), defined(r, n, L), Inj(r, n, L))

        def exact(h):
            product = trans(app(h, "mulComm", t, S(one)), h.find(eq(r, n)))
            possible = h.exists(E, [t], product)
            return force(h, apply(h.find(contrary(E)), possible), lt(r, n))

        short = k.cases(chain(bound, use("leCases", r, n)), lambda h: h.find(lt(r, n)), exact)
        longer = infer(k, "extendByPair", [n, r, a, c, W, Z], matching(F), packed(r, L, F), short)
        b0, c0 = "extendedB", "extendedC"
        new = k.take(longer, "extendedB extendedC")
        length = app(k, "mulSucc", S(one), t)
        length = trans(length, app(k, "addSucc", r, one))
        length = change_to(length, lambda v:eq(double(S(t)), S(v)), app(k, "addSucc", r, z))
        length = change_to(length, lambda v:eq(double(S(t)), S(S(v))), app(k, "addZero", r))
        update = change_to(new, lambda v:packed(v, listed(b0, c0), F), sym(length))
        return k.exists(goal, [b0, c0], update)

    loop = ex_ind("trialB trialC", max_i, guard, matrix, start, step)
    k = Block(matching(F))

    def impossible(h):
        final = h.infer(loop, matching(F), negative(h, E), app(h, "leSame", max_i))
        B, C = "finalB", "finalC"
        h.take(final, "finalB finalC")
        L = listed(B, C)
        m = double(max_i)
        bound = h.infer(use("injectionSize", n, m, B, C), defined(m, n, L), Inj(m, n, L))
        lower = app(h, "plusLe", max_i, max_i)
        half = app(h, "mulSucc", max_i, z)
        half = change_to(half, lambda v:eq(mul(max_i, one), add(v, max_i)), app(h, "mulZero", max_i))
        half = follow(half, app(h, "plusComm", z, max_i), app(h, "addZero", max_i))
        total = follow(app(h, "mulComm", S(one), max_i), app(h, "mulSucc", max_i, one))
        total = change_to(total, lambda v:eq(m, add(v, max_i)), half)
        lower = change_to(lower, lambda v:le(max_i, v), sym(total))
        too_large = infer(h, "leChain", [max_i, m, n], lower, bound)
        return infer(h, "asym", [n, max_i, E], app(h, "selfLess", n), too_large)

    conclusion = conditional_scope(k, E, E, lambda h:h.find(E), impossible)
    lemma("matchedSizeEven", "n pairB pairC", conclusion,
          "Any fixed-point-free involution of n labels forces n to be divisible by two.")


def reversible(H):
    i, j = "srcLabel", "dstLabel"
    return ba(n, i, ba(n, j, imp(H(i, j), con(H(j, i), distinct(i, j)))))


def functional(H):
    i, j, u = "srcLabel", "dstLabel", "otherLabel"
    return ba(n, i, ba(n, j, ba(n, u, imp(con(H(i, j), H(i, u)), eq(j, u)))))


def even_from_relation(name, free, H):
    """Compile a specific reversible, loopless function into matchedSizeEven."""
    k = Block(all_of(relation(n, n, H), reversible(H), functional(H)))
    B, C = "storedB", "storedC"
    select(k, n, n, H, k.find(relation(n, n, H)), B, C)
    F = listed(B, C)
    full = read_total(k, n, n, H, B, C)
    h = k.subproof()
    x, y, v = "argIndex argImage argReturn".split()
    t = h.all(matching(F)[2], "argIndex argImage")
    h.assume(t[1])
    entry = read_relation(h, n, n, H, B, C, x, y, "trueImage")
    ret = h.keep(apply(h.inst(reversible(H), x, y), entry))
    next_entry = h.take(h.inst(record(n, n, H, B, C), y), v)
    same = apply(h.inst(functional(H), y, v, x), fork(left(next_entry), left(h.lift(ret))))
    stored = change_to(right(next_entry), lambda t:F(y, t), same)
    laws = h.done(fork(stored, right(h.lift(ret))))
    result0 = k.done(infer(k, "matchedSizeEven", [n, B, C], full, laws))
    lemma(name, free, result0)


def extend():
    choose.choice_theorems()
    missing_entry()
    extend_one()
    extend_pair()
    even_matching()
