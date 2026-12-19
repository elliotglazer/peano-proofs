"""Small, independent MMB v1 emitter. No parser, local declarations or conversions.

Only variables, term applications, hypotheses and theorem applications are used.
The reference verifier must check the binary against the separate specification.
"""
from dataclasses import dataclass
from struct import pack, pack_into
from functools import cached_property


def cmd(op, value=0):
    assert 0 <= op < 64 and 0 <= value < 2**32
    k = 0 if not value else (1 if value < 256 else (2 if value < 65536 else 3))
    return bytes([op | k << 6]) + value.to_bytes((0, 1, 2, 4)[k], "little")


def stmt(op, body=b""):
    # 4-byte data field always, so length includes five bytes.
    return pack("<BI", op | 0xC0, len(body) + 5) + body


def varlist(spec):
    ans = []
    for chunk in spec.split():
        name, kind = chunk.split(":")
        bound = kind[0] == "!"
        sort, *deps = kind.lstrip("!").split(".")
        assert not (bound and deps)
        ans.append((name, sort, bound, deps))
    return ans


def binders(decl):
    return "".join(" " + ("{" if b else "(") + name + ": " +
                   " ".join([typ, *deps]) + ("}" if b else ")")
                   for name, typ, b, deps in varlist(decl))


def formula(x):
    if isinstance(x, str):
        return x
    return "(" + " ".join(map(formula, x)) + ")" if len(x) > 1 else x[0]


def substitute(x, env):
    if isinstance(x, str):
        return env[x]
    return (x[0], *(substitute(y, env) for y in x[1:]))


@dataclass(frozen=True)
class Proof:
    conclusion: object
    name: str
    args: tuple = ()
    proofs: tuple = ()

    @cached_property
    def _hash(self):
        # Avoid traversing an already shared subproof on every dictionary lookup.
        return hash((self.conclusion, self.name, self.args, self.proofs))

    def __hash__(self):
        return self._hash


class Builder:
    def __init__(self):
        self.sorts = {}
        self.terms = {}
        self.rules = {}
        self.proofs = {}
        self.comments = {}

    def sort(self, name, flags):
        self.sorts[name] = flags

    def term(self, name, decl, result):
        self.terms[name] = decl, result

    def rule(self, name, decl, hyps, concl, proof=None, comment=""):
        assert name not in self.rules
        if proof is not None:
            assert proof.conclusion == concl, name
            self.proofs[name] = proof
        self.rules[name] = (decl, tuple(hyps), concl)
        if comment:
            self.comments[name] = comment

    def use(self, name, *items):
        decl, hyps, goal = self.rules[name]
        names = [v[0] for v in varlist(decl)]
        args, proofs = items[:len(names)], items[len(names):]
        assert len(args) == len(names) and len(proofs) == len(hyps), name
        env = dict(zip(names, args))
        for h, p in zip(hyps, proofs):
            assert substitute(h, env) == p.conclusion, (name, h, p.conclusion)
        return Proof(substitute(goal, env), name, args, proofs)

    @staticmethod
    def assume(*hyps):
        return tuple(Proof(h, f"#{i}") for i, h in enumerate(hyps))

    def header(self):
        kinds = {3: "three", 5: "five"}[sum(ty == "judg" for _, ty in self.terms.values())]
        lines = ["-- CFSG pilot. The hypotheses of a theorem must themselves be proved.",
                 f"-- judg has {kinds} constructors. Only pr denotes theoremhood.",
                 "delimiter $ ( ) $;"]
        for s, flags in self.sorts.items():
            prefix = "strict provable " if flags == 6 else ("strict " if flags == 2 else "")
            lines.append(f"{prefix}sort {s};")
        for name, (decl, result) in self.terms.items():
            lines.append(f"term {name}{binders(decl)}: {result};")
        lines.append("")
        for name, (decl, hyps, goal) in self.rules.items():
            if name in self.comments:
                lines += ["", "-- " + self.comments[name]]
            typ = "theorem" if name in self.proofs else "axiom"
            forms = [f"$ {formula(x)} $" for x in (*hyps, goal)]
            lines.append(f"{typ} {name}{binders(decl)}:" +
                         ("\n  " if len(forms) > 1 else " ") +
                         " >\n  ".join(forms) + ";")
        return ("\n".join(lines) + "\n").encode("ascii")

    def binary(self, damage="", share="repeated"):
        assert share in ("tree", "all", "repeated")
        sort = {s: i for i, s in enumerate(self.sorts)}
        term = {s: i for i, s in enumerate(self.terms)}
        rule = {s: i for i, s in enumerate(self.rules)}
        data = bytearray(40) + bytes(self.sorts.values())

        def pad():
            data.extend(bytes(-len(data) % 8))
            return len(data)

        def args(decl):
            dep = {}
            for v, t, b, ds in varlist(decl):
                if b:
                    dep[v] = 1 << len(dep)
                    ty = 1 << 63 | dep[v]
                else:
                    ty = sum(dep[d] for d in ds)
                data.extend(pack("<Q", ty | sort[t] << 56))

        tt = pad()
        data.extend(bytes(8 * len(term)))
        th = pad()
        data.extend(bytes(8 * len(rule)))
        stream = bytearray(stmt(4) * len(sort))
        for name, (decl, result) in self.terms.items():
            pack_into("<HBBI", data, tt + 8 * term[name],
                      len(varlist(decl)), sort[result], 0, pad())
            args(decl)
            data.extend(pack("<Q", sort[result] << 56))
            stream.extend(stmt(5))

        for name, (decl, hyps, goal) in self.rules.items():
            vs = {x[0]: i for i, x in enumerate(varlist(decl))}
            pack_into("<HHI", data, th + 8 * rule[name], len(vs), 0, pad())
            args(decl)
            # The pinned mm0-c reads the unifier inline after the arguments.

            def unify(x):
                if isinstance(x, str):
                    return cmd(0x32, vs[x])
                return cmd(0x30, term[x[0]]) + b"".join(map(unify, x[1:]))

            data.extend(unify(goal))
            for h in reversed(hyps):
                data.extend(cmd(0x36) + unify(h))
            data.extend(b"\0")
            heap = vs.copy()
            body = bytearray()

            def expr(x):
                if x in heap:
                    body.extend(cmd(0x12, heap[x]))
                    return
                for y in x[1:]:
                    expr(y)
                body.extend(cmd(0x11, term[x[0]]))
                heap[x] = len(heap)

            uses = {}

            def mark(p):
                uses[p] = uses.get(p, 0) + 1
                if uses[p] == 1:
                    for q in p.proofs:
                        mark(q)

            def prove(p):
                if p.name.startswith("#"):
                    body.extend(cmd(0x12, heap[p.name]))
                    return
                if p in heap:
                    body.extend(cmd(0x12, heap[p]))
                    return
                for q in p.proofs:
                    prove(q)
                for a in p.args:
                    expr(a)
                expr(p.conclusion)
                assert rule[p.name] < rule[name]
                save = share == "all" or (share == "repeated" and uses[p] > 1)
                body.extend(cmd(0x15 if save else 0x14, rule[p.name]))
                if save:
                    heap[p] = len(heap)

            for i, h in enumerate(hyps):
                expr(h)
                body.extend(cmd(0x16))
                heap[f"#{i}"] = len(heap)
            if name in self.proofs:
                if damage == name:
                    expr(goal)  # A bare expression is not a proof.
                else:
                    mark(self.proofs[name])
                    prove(self.proofs[name])
            else:
                expr(goal)
            stream.extend(stmt(6 if name in self.proofs else 2, body + b"\0"))

        pack_into("<4sBBHIIIIIIQ", data, 0, b"MM0B", 1, len(sort), 0, len(term),
                  len(rule), tt, th, len(data), 0, 0)
        return bytes(data + stream + bytes(5))
