"""Read the actual inputBounded formula from finite.mm0, independently of its generator."""
from collections import deque
from itertools import product
from math import factorial, prod
from pathlib import Path
import re

here = Path(__file__).resolve().parent
src = (here.parent / "proof" / "finite.mm0").read_text()
literal = src.split("theorem inputBounded ", 1)[1].split("$")[1]
tokens = iter(re.findall(r"\w+|[()]", literal))


def parse(x):
    if x != "(":
        return x
    tag, result = next(tokens), []
    while (y := next(tokens)) != ")":
        result.append(parse(y))
    return (tag, *result)


tree = parse(next(tokens))
assert list(tokens) == [] and tree[0] == "bd" and len(tree) == 2


def evaluate(t, env):
    if isinstance(t, str):
        return 0 if t == "zero" else env[t]
    op, *args = t
    if op == "bex" and args[1] == "qrem":
        # The range may be huge. Eliminate this existential by exact division.
        bound, _, equation = args
        name = equation[1]
        assert name in ("b", "maskCode", "w")
        assert bound == ("succ", name) and equation[0] == "eq"
        total = equation[2]
        assert total[0] == "add" and total[1][:2] == ("mul", "qrem")
        mod = evaluate(total[1][2], env)
        value = evaluate(total[2], env)
        assert mod > 0
        q, rem = divmod(env[name] - value, mod)
        return 0 <= q < env[name] + 1 and rem == 0
    if op in ("ball", "bex"):
        bound, name, body = args
        assert bound == "n"
        test = all if op == "ball" else any
        return test(evaluate(body, {**env, name: v}) for v in range(env["n"]))
    left = evaluate(args[0], env)
    if op == "succ":
        return left + 1
    if op == "imp":
        return not left or evaluate(args[1], env)
    if op == "con":
        return left and evaluate(args[1], env)
    right = evaluate(args[1], env)
    return {"lt": left < right, "eq": left == right, "add": left + right,
            "mul": left * right}[op]


def encode(values):
    c = factorial(len(values)) * (1 + max(values, default=0))
    moduli = [1 + (k+1)*c for k in range(len(values))]
    m = prod(moduli)
    b = sum(v * (m//a) * pow(m//a, -1, a) for v, a in zip(values, moduli)) % m
    assert all(b % a == v for v, a in zip(values, moduli))
    return b, c


def accepts(n, data, root=tree):
    b, c = encode(data)
    return evaluate(root[1], dict(n=n, b=b, c=c))


def cyclic(n):
    return [(x+y) % n for x in range(n) for y in range(n)]


def ranks(n):
    result = [0] * n
    for a in range(1, n):
        distances = [n] * n
        distances[0] = 0
        q = deque([0])
        while q:
            x = q.popleft()
            if distances[(x+a) % n] == n:
                distances[(x+a) % n] = distances[x] + 1
                q.append((x+a) % n)
        result.extend(distances)
    return result


def main():
    assert __debug__
    for n in (0, 1, 2, 3, 4):
        ok = accepts(n, cyclic(n) + ranks(n))
        assert ok == (n in (2, 3))
        print("Cyclic order", n, "with reaching ranks", ok)
    for n in (2, 3):
        assert not evaluate(tree[1], dict(n=n, b=0, c=0))
        table = cyclic(n)
        assert accepts(n, table + [n+7]*n + ranks(n)[n:])  # unused row
        # Vary the nontrivial ranks, independently predicting strict rise
        # around each cycle up to the final return to the identity.
        seen = 0
        for tail in product(range(n), repeat=(n-1)**2):
            candidate = [0]*n
            for i in range(n-1):
                candidate.extend([0, *tail[i*(n-1):(i+1)*(n-1)]])
            ok = accepts(n, table + candidate)
            assert ok == (candidate == ranks(n))
            seen += ok
        print("order", n, "varying rank arrays", n**((n-1)**2), "accepted", seen)
        rejected = 0
        for k in range(n*n):
            bad = list(table)
            bad[k] = (bad[k]+1) % n
            assert not accepts(n, bad+ranks(n))
            rejected += 1
        print("order", n, "single table changes rejected", rejected)
    bad = cyclic(3)
    bad[1] = 3
    assert not accepts(3, bad+ranks(3))
    assert not accepts(3, cyclic(3)+[0]*9)
    print("out-of-range label and false zero ranks rejected")
    print("All examples used the MM0 formula expression. No theorem inferred.")


if __name__ == "__main__":
    main()
