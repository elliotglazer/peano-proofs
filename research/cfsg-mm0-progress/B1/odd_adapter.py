"""Prove the B1 arithmetic reduction from the absence of a minimal odd table.

Run with Python -B. This producer never writes into Shared. The single
unproved mathematical premise of oddSimpleEven is spelled out in arithmetic.
The separate paper proof supplies a candidate proof of that premise.
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "Shared" / "mm0"
sys.path.insert(0, str(SHARED))
from local_group import *
from arithmetic import ex_ind, IH, false
from grid import negative, contrary


def bad(group):
    # Implication to 0 < 0 keeps the tests substitution-friendly.
    return copy_to(all_of(A, contrary(abel), contrary(E)), group)


def descent(group):
    domain = copy_to(proper, group)
    return deduce.U(" ".join(image_group), con(bad(image_group), domain))


source = ["sourceN", "sourceB", "sourceC"]
minimal = deduce.U(" ".join(source), con(bad(source), contrary(descent(source))))
no_minimal = contrary(minimal)


def step_exists(k, previous, premise):
    goal = descent(previous)

    def fail(h):
        witness = h.exists(minimal, previous, fork(h.find(bad(previous)), negative(h, goal)))
        impossible = chain(witness, premise)
        return chain(impossible, use("contradict", goal))

    return conditional_scope(k, goal, goal, lambda h: h.find(goal), fail)


def fact(k, label, *args):
    return weaken(k.ctx, use(label, *args))


def eliminate_minimal():
    facts = b.assume(pr(no_minimal))
    prior = "priorN priorB priorC".split()
    after = "laterN laterB laterC".split()
    variables = "trialN trialB trialC"

    def matrix(i, m, code, stride):
        return con(bad([m, code, stride]), le(add(m, i), n))

    def start(k, goal):
        initial = change_to(fact(k, "leSame", n), lambda t: le(t, n), sym(fact(k, "addZero", n)))
        return k.exists(goal, G0, fork(k.find(bad(G0)), initial))

    def step(k, goal, guard, previous):
        IH(k, previous, guard, " ".join(prior))
        k.take(step_exists(k, prior, facts[0]), " ".join(after))
        m, t = prior[0], after[0]
        image = copy_to(mathlib.proper_image(*after), prior)
        smaller = k.infer(use("properSmaller", *prior, *after),
                          copy_to(A[1], prior), image, lt(one, t))
        i = "step"
        shifted = chain(smaller, use("addLt", t, m, i))
        left_shifted = change_to(shifted, lambda v: lt(v, add(i, m)), fact(k, "plusComm", i, t))
        ordered = change_to(left_shifted, lambda v: lt(add(t, i), v), fact(k, "plusComm", i, m))
        below = k.infer(use("ltLe", add(t, i), add(m, i), n), ordered, le(add(m, i), n))
        bound = chain(below, use("nextLe", add(t, i), n))
        updated = change_to(bound, lambda v: le(v, n), sym(fact(k, "addSucc", t, i)))
        return k.exists(goal, after, fork(k.find(bad(after)), updated))

    every = ex_ind(variables, S(n), lambda i: bad(G0), matrix, start, step)
    k = Block(bad(G0))
    k.take(every, "finalN finalB finalC")
    m = "finalN"
    lower = change_to(fact(k, "plusLe", S(n), m), lambda v: le(S(n), v),
                      fact(k, "plusComm", S(n), m))
    impossible = k.infer(use("leChain", S(n), add(m, S(n)), n), lower, le(add(m, S(n)), n))
    contradiction = k.done(k.infer(use("asym", n, S(n), false), fact(k, "selfLess", n), impossible))
    assert contradiction.conclusion == pr(contrary(bad(G0)))

    def no(h):
        witness = join(h.find(A), negative(h, abel), negative(h, E))
        return chain(witness, contradiction, use("contradict", E))

    raw = con(A, neg(abel))
    final = conditional_scope(Block(raw), E, E, lambda h: h.find(E), no)
    assert final.conclusion == pr(imp(raw, E))
    table_name("oddSimpleEven", G0, [], "", facts, final,
               "The sole premise denies an odd nonabelian passing table with no such proper image.")


def consume():
    s = len(syntax)
    assert s == 5 and assumptions[s] == pr(imp(nonabelian, E))
    premises = assumptions.copy()
    premises[s] = pr(no_minimal)
    facts = b.assume(*premises)
    even_proof = selfcall("oddSimpleEven", facts[s])
    exact = chain(mk("left", con(A, neg(abel)), K), even_proof)
    assert exact.conclusion == assumptions[s]
    args = [*facts[:s], exact, *facts[s+1:]]
    final = selfcall("localInputs", *args)
    assert final.conclusion == pr(close_group(imp(A, accept)))
    table_name("localFromOddMinimum", N0 + G0 + [witness], [], formal_args(rest), facts, final,
               "The five syntax and seven other branch premises remain unchanged.")


def build():
    construct_local()
    eliminate_minimal()
    consume()
    assert set(b.rules) - set(b.proofs) and len(b.rules) - len(b.proofs) == 67
    spec, proof = b.header(), b.binary()
    assert spec.startswith((SHARED / "local.mm0").read_bytes().rstrip())
    (HERE / "odd.mm0").write_bytes(spec)
    (HERE / "odd.mmb").write_bytes(proof)
    print("Theorems", len(b.proofs), "primitive rules", len(b.rules) - len(b.proofs))
    print("Bytes", len(spec), len(proof))


if __name__ == "__main__":
    build()
