"""Finite checks for ordered product faces and the repeated-letter bar.

Only standard Python integer and finite-sequence operations are used.
The geometric gluing and the stable comparison require separate proofs.
"""

from collections import Counter
from itertools import permutations, product


def require(condition, message):
    if not condition:
        raise ValueError(message)


# kind -> (normalized degree, filtration order, weight coordinates)
DATA = {
    "a": (0, 2, (1, 0, 0)), "b": (0, 2, (1, 0, 0)),
    "u": (-1, 2, (-1, 1, 0)), "z": (0, 2, (0, 1, 0)),
    "y": (0, 2, (0, 1, 0)), "k": (1, 1, (1, 0, 0)),
    "v": (0, 1, (-1, 1, 0)), "h": (1, 1, (0, 1, 0)),
    "C": (-2, 2, (-1, -1, 1)), "B": (-1, 2, (0, -1, 1)),
    "A": (-1, 2, (-1, 0, 1)), "Z": (0, 2, (0, 0, 1)),
    "X": (0, 2, (0, 0, 1)), "S": (-1, 1, (-1, -1, 1)),
    "R": (0, 1, (0, -1, 1)), "Q": (0, 1, (-1, 0, 1)),
    "P": (1, 1, (0, 0, 1)),
    "i": (1, 2, (1, 0, 0)), "j": (1, 2, (0, 1, 0)),
}
# The two lower exterior letters are i=e_0, j=e_1. Higher exterior
# differentials are specified as b_i and do not require an e_2 symbol.
DIFF = {
    "a": (), "b": (), "u": (), "y": (), "C": (), "X": (),
    "z": ("ua",), "k": ("a", "-b"), "v": ("u",), "h": ("z", "-va", "-y"),
    "B": ("-Ca",), "A": ("Bu", "Cz"), "Z": ("Aa", "Bz"),
    "S": ("C",), "R": ("B", "Sa"), "Q": ("A", "-Ru", "-Sz"),
    "P": ("Z", "-X", "-Qa", "-Rz"),
    "i": ("a",), "j": ("z", "ui"),
}
B = (("a",), ("z", "ui"), ("Z", "Ai", "Bj", "Cij"))
H = (("k",), ("h", "vi"), ("P", "Qi", "Rj", "Sij"))


def parts(term):
    return (-1, term[1:]) if term.startswith("-") else (1, term)


def add(polynomial, word, coefficient):
    odd = [a for a in word if DATA[a][0] % 2]
    if len(set(odd)) < len(odd):
        return
    inversions = sum(a > b for i, a in enumerate(odd) for b in odd[i+1:])
    key = "".join(sorted(word))
    polynomial[key] += coefficient * (-1)**inversions
    if not polynomial[key]:
        del polynomial[key]


def polynomial(terms):
    result = Counter()
    for term in terms:
        sign, word = parts(term)
        add(result, word, sign)
    return result


def differential(table, terms):
    result = Counter()
    for term in terms:
        sign, word = parts(term)
        for i, a in enumerate(word):
            for t in table[a]:
                coeff, replacement = parts(t)
                add(result, word[:i] + replacement + word[i+1:], sign * coeff)
            if DATA[a][0] % 2:
                sign = -sign
    return result


def check_coefficients(table):
    count = 0
    for letter, terms in table.items():
        degree, order, weight = DATA[letter]
        require(0 <= weight[0] + weight[1] + 2 * weight[2] <= 2, "scalar range")
        for t in terms:
            word = parts(t)[1]
            actual = tuple(sum(DATA[c][2][j] for c in word) for j in range(3))
            require(actual == weight, "weight")
            require(sum(DATA[c][0] for c in word) == degree - 1, "degree")
            if letter not in "ij":
                count += 1
                require(sum(DATA[c][1] for c in word) >= 2 * order, "raised order")
        require(not differential(table, terms), "square")
    for i, label in enumerate(("b", "y", "X")):
        require(not differential(table, B[i]), "exterior cycle")
        require(differential(table, H[i]) == polynomial(B[i] + ("-" + label,)),
                "enlargement")
    require(count == 22, "coefficient term count")


# Strings give the actual ordered labels. A lower-case l or r denotes
# the unlabelled stabilization on the corresponding a parameter.
# Only @, the external scalar multiplication, may be moved.
def scalar(word):
    return word.count("@"), word.replace("@", "")


def agree(x, y):
    require(scalar(x) == scalar(y), "product face")


def check_faces(left="Cl", right="ur", z_faces=("A@", "Bz")):
    b0, z0 = "@Cl", "@ur"
    # Faces of A and the corner of B times z.
    first, second = left + "z", "B" + right
    agree(left + z0, b0 + right)
    agree(first + "@", b0 + "z")
    agree(second + "@", "B" + z0)
    # Faces of R, then the three edges of the Q boundary.
    south = "S@l"
    agree(south.replace("S", "C"), b0)
    f, h, g = "A", "Slz", "R" + right
    agree(first, h.replace("S", "C"))
    agree(second, g.replace("R", "B"))
    agree(h.replace("z", z0), g.replace("R", south))
    # Q times scalar and R times z agree on H and G. The two F faces
    # give precisely A times scalar and B times z.
    agree(h + "@", south + "z")
    agree(g + "@", "R" + z0)
    agree(f + "@", z_faces[0])
    agree(("Rz").replace("R", "B"), z_faces[1])


def check_fans():
    def determinant(a, b):
        return a[0] * b[1] - a[1] * b[0]

    def signs(rays):
        return [determinant(a, b) for a, b in zip(rays, rays[1:])]

    before = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, 0)]
    after = [(1, 0), (0, 1), (-1, 0), (-1, -1), (0, -1), (1, -1), (1, 0)]
    require(min(signs(before) + signs(after)) > 0, "sector orientation")
    first = [(1, 0), (1, 1), (0, 1)]
    second = [(-1, 0), (-1, 1), (0, 1)]
    require(signs(first) == [1, 1] and signs(second) == [-1, -1] and
            first[-1] == second[-1], "partial double")


def translate(order):
    return order.translate(str.maketrans("01", "10"))


def edge(x, y, scale=1):
    if x == y:
        return Counter()
    label = min((x, y), (translate(x), translate(y)))
    return Counter({label: scale})


def chain(*summands):
    result = Counter()
    for scale, terms in summands:
        for key, n in terms.items():
            result[key] += scale * n
    return Counter({key: n for key, n in result.items() if n})


def boundary(x, y, z):
    return chain((1, edge(y, z)), (-1, edge(x, z)), (1, edge(x, y)))


def parity(c):
    def orient(x):
        return int(x.index("1") < x.index("0"))
    return sum(v * (orient(y) - orient(x)) for (x, y), v in c.items()) % 2


def check_bar(r="Cu10"):
    p, q = "C0u1", "Cu01"
    require(r == translate(q), "shared occurrence")
    e = chain((1, edge(p, q)), (-1, edge(p, r)))
    loop = edge(q, r)
    first, second = boundary(p, q, r), boundary(q, r, q)
    require(first == chain((1, e), (1, loop)), "first triangle")
    require(second == chain((2, loop)), "second triangle")
    require(chain((2, first), (-1, second)) == chain((2, e)), "double boundary")
    require(parity(e) == parity(loop) == 1, "nonzero parity")
    words = ["".join(s) for s in permutations(p)]
    require(all(x != translate(x) and x == translate(translate(x)) for x in words),
            "free involution")
    for x, y, z in product(words, repeat=3):
        require(parity(boundary(x, y, z)) == 0, "cocycle")
    for action, expected in ((1, (0, 2, 0)), (-1, (-2, 0, -2))):
        require(tuple(action + (-1)**i for i in range(1, 4)) == expected,
                "alternating coefficients")


def reject(test, message):
    try:
        test()
    except ValueError as e:
        require(str(e) == message, "unexpected rejection")
        return
    raise ValueError("accepted bad data")


def main():
    check_coefficients(DIFF)
    check_faces()
    check_fans()
    check_bar()
    reject(lambda: check_coefficients({**DIFF, "A": ("Bu", "-Cz")}), "square")
    reject(lambda: check_coefficients({**DIFF, "Q": ("Z", "-Ru", "-Sz")}), "weight")
    reject(lambda: check_faces("C", "ur"), "product face")
    reject(lambda: check_faces("Cr", "ul"), "product face")
    reject(lambda: check_faces(z_faces=("A", "Bz")), "product face")
    reject(lambda: check_bar("Cu01"), "shared occurrence")
    print("22 coefficient terms, 3 exterior cycles, 3 enlargement identities")
    print("ordered faces, scalar multiplicities and the two sector identifications verified")
    print("24 orderings, 13824 triangles before quotient, a nonzero loop killed by 2")
    print("rejected wrong sign, wrong weight, omitted slot, exchanged slots, omitted scalar and wrong occurrence")


if __name__ == "__main__":
    main()
