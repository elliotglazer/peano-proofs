"""Additional binary checks at literal 23, starting with Local23 L2-L3."""
L = (0, 1, 1, 2, 12, 9, 44, 54)
J = (2, 1, 8, 4, 64, 128, 16, 32)
K = (4, 1, 16, 32, 107, 409, 42, 376)
P = (1, 0, 3, 2, 5, 4, 7, 6, 8)
Q = (0, 2, 4, 5, 6, 3, 7, 8, 1)
I = tuple(1 << i for i in range(8))
B = tuple(range(9))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def mul(x, y):
    sign = sum((y & mask).bit_count() for i, mask in enumerate(L) if x >> i & 1)
    return x ^ y ^ ((sign & 1) << 8)


def image(x, g):
    y = x & 256
    for i, row in enumerate(g):
        if x >> i & 1:
            y = mul(y, row)
    return y


def action(word):
    g, p = I, B
    for a in word:
        r, s = {"j": (J, P), "k": (K, Q)}[a]
        g, p = tuple(image(x, r) for x in g), tuple(s[t] for t in p)
    return g, p


def inverse(word):
    return "".join("j" if a == "j" else "kkkkk" for a in reversed(word))


def equation(word, i):
    g, p = action(word)
    require(p == B, "not a permutation relation")
    require(tuple(x & 255 for x in g) == I, "nonidentity linear action")
    x, mask = I[i], 0
    for a in word:
        mask ^= ((x & 255) << (8 if a == "k" else 0))
        x = image(x, K if a == "k" else J)
    require(x == g[i], "inconsistent word evaluation")
    return mask, x >> 8


def check():
    require(action("jj") == action("kkkkkk") == (I, B), "generator orders")
    require(action("jk" * 6)[0] != I, "missing inner displacement")
    try:
        equation("j", 0)
    except ValueError as error:
        require(str(error) == "not a permutation relation", "wrong rejection")
    else:
        raise ValueError("accepted nonrelation")
    for word, moved in (("j", 8), ("jkjkjkkkjkjkkjkkkjkkk", 4)):
        g, p = action(word)
        require(action(word * 2)[1] == B and sum(x != y for x, y in zip(B, p)) == moved, "class")
        fixed = [x for x in range(256) if image(x, g) & 255 == x]
        singular = sum(mul(x, x) == 0 for x in fixed)
        require(len(fixed) == 16 and singular == (8 if moved == 8 else 16), "fixed space")
        print("moved", moved, "fixed", len(fixed), "singular including zero", singular)

    words = (("jj", 4), ("k" * 6, 0), ("jk" * 6, 7), ("jkjkkk" * 4, 2))
    a, b = 0, 0
    for word, i in words:
        mask, bit = equation(word, i)
        print("equation", i, mask, bit)
        a ^= mask
        b ^= bit
    require((a, b) == (0, 1), "equations consistent")
    print("sum", a, b)

    w = "kjkjkjkkkkjkkkk"
    g, p = action("j" + inverse(w) + "j" + w)
    require(p == (4, 5, 2, 3, 0, 1, 6, 7, 8), "double transposition")
    require(tuple(image(x, g) for x in g) == I, "noncentral square")
    print("product", *g)
    print("permutation", *p)


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(newline="\n")
    check()
