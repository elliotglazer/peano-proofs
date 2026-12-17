"""Concrete small records for the numerical program conventions."""
from math import isqrt


def pair(a, b):
    assert a >= 0 and b >= 0
    return (a+b)**2+a


def unpair(p):
    s = isqrt(p)
    x = p-s*s
    if x > s:
        raise ValueError("unused pair code")
    return x, s-x


def word(values):
    values = list(values)
    width = max([1]+[v.bit_length() for v in values])
    payload = sum(v << (i*width) for i, v in enumerate(values))
    return pair(len(values), pair(width, payload))


def read(t):
    n, data = unpair(t)
    w, p = unpair(data)
    if w < 1 or p.bit_length() > w*n:
        raise ValueError("bad width or excess payload")
    return [(p >> (w*i)) % (1 << w) for i in range(n)]


def ins(op, r=0, a=0, b=0, j=0):
    # Fixed instruction subfields, encoded by elementary packing in this test.
    if any(x < 0 or x >= 64 for x in (op, r, a, b, j)):
        raise ValueError("instruction out of toy bounds")
    return op + (r << 6) + (a << 12) + (b << 18) + (j << 24)


def decode(t):
    return tuple((t >> (6*i)) % 64 for i in range(5))


def config(pc, regs):
    return pair(pc, word(regs))


def state(c):
    pc, registers = unpair(c)
    return pc, read(registers)


def step(instructions, level, oracle, old):
    pc, regs = state(old)
    op, r, a, b, j = decode(instructions[pc])
    if op == 0:  # halt
        return None
    if op == 1:  # increment
        regs[r] += 1
    elif op == 2:  # subtract one or zero branch
        if regs[r] == 0:
            a = b
        else:
            regs[r] -= 1
    elif op == 3:  # query
        if not (1 <= j <= level):
            raise ValueError("illegal query")
        if not oracle[(j, regs[r])]:
            a = b
    else:
        raise ValueError("bad opcode")
    return config(a, regs)


def check(program, initial, tr, final, level, oracle):
    try:
        instructions = read(program)
        width = 1+max(decode(code)[1] for code in instructions)
        entries = read(tr)
        if entries[0] != config(0, [initial]+[0]*(width-1)):
            return False
        for old, new in zip(entries, entries[1:]):
            if step(instructions, level, oracle, old) != new:
                return False
        return (step(instructions, level, oracle, entries[-1]) is None
                and state(entries[-1])[1][0] == final)
    except (ValueError, KeyError, IndexError):
        return False


def run(program, initial, level, oracle):
    instructions = read(program)
    width = 1+max(decode(code)[1] for code in instructions)
    out = [config(0, [initial]+[0]*(width-1))]
    for _ in range(1000):
        result = step(instructions, level, oracle, out[-1])
        if result is None:
            return out
        out.append(result)
    raise ValueError("unterminated toy example")


def main():
    for i in range(32):
        for j in range(32):
            assert unpair(pair(i,j)) == (i,j)
    for bad in [3, 7, 13, 14]:
        try:
            unpair(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    print("pair round trips", 32**2, "unused codes rejected", 4)
    # Increment a counter twice per decrement of input, then transfer.
    twice = word([ins(2,0,1,3), ins(1,1,2), ins(1,1,0),
                  ins(2,1,4,5), ins(1,0,3), ins(0)])
    # Query answers supplied as test data, not real halting decisions.
    conditional = word([ins(3,0,1,2,1), ins(1,0,2), ins(0)])
    for n in range(21):
        rows = run(twice, n, 0, {})
        assert check(twice, n, word(rows), 2*n, 0, {})
        assert not check(twice, n, word(rows[:-1]), 2*n, 0, {})
        assert not check(twice, n, word(rows+[rows[-1]]), 2*n, 0, {})
        assert not check(twice, n, word(rows), 2*n+1, 0, {})
        for bit in (0, 1):
            oracle = {(1,n):bit}
            rows = run(conditional,n,1,oracle)
            assert check(conditional,n,word(rows),n+bit,1,oracle)
            assert not check(conditional,n,word(rows),n+bit,0,oracle)
            assert not check(conditional,n,word(rows),n+bit,1,{(1,n):1-bit})
    print("complete traces", 21+42, "rejected bad traces or queries", 21*3+42*2)


if __name__ == "__main__":
    main()

