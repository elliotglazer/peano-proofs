"""Fixed and difference tests of Fusion.md on the two binary spin parities."""
from itertools import combinations, product


def basis(parity):
    return [i for i in range(64) if i.bit_count() % 2 == parity]


def flag(word):
    return sum(1 << (int(c) - 1) for c in word)


def swap(i, p, q):
    return i if (i >> p) % 2 == (i >> q) % 2 else i ^ (1 << p) ^ (1 << q)


def perms(i, r, singular):
    if not singular:
        return i ^ ((1 << r) - 1)
    for p in range(0, r, 2):
        i = swap(i, p, p + 1)
    return i


def product_letter(i, r, singular):
    image = {i}
    if not singular and not i & 1:
        image.add(i ^ 33)
    for p in range(0 if singular else 1, r - 1, 2):
        pair = 3 << p
        image ^= {j | pair for j in image if not j & pair}
    return image


def pairing(i, j):
    return int(i ^ j == 63)


def norm(vector):
    return sum(1 for i in vector if i < 32 and (i ^ 63) in vector) % 2


def linear_image(columns):
    rows = {}
    for column in columns:
        subtract(column, rows, True)
    return rows


def subtract(column, rows, add=False):
    column = set(column)
    while column:
        p = max(column)
        if p not in rows:
            if add:
                rows[p] = column
            return False
        column ^= rows[p]
    return True


def pure(vector):
    # Rank six for the twelve Clifford images is maximal annihilator.
    cols = []
    for p in range(6):
        bit = 1 << p
        for insert in (True, False):
            cols.append({i ^ bit for i in vector if bool(i & bit) != insert})
    return len(linear_image(cols)) == 6


def test_image(r, singular, parity, triple):
    d = basis(parity)
    cols = [product_letter(i, r, singular) ^ {i} for i in d]
    rows = linear_image(cols)
    assert all(all(j in d for j in v) for v in cols)
    assert len(d) == len(cols) == 32
    for v in cols:
        sum_image = set()
        for j in v:
            sum_image ^= product_letter(j, r, singular)
        assert v == sum_image
    for i, ci in zip(d, cols):
        assert norm(ci ^ {i}) == 0
        for j, cj in zip(d, cols):
            assert (sum(pairing(a, b) for a in ci ^ {i} for b in cj ^ {j}) % 2
                    == pairing(i, j))
    assert len(set(triple)) == 3
    assert all(subtract({i}, rows) for i in triple)
    assert all(pure(set(j)) for n in (1, 2, 3) for j in combinations(triple, n))
    return len(rows), any(map(norm, cols))


def tensor_cube():
    products = []
    for a, b, c in product(range(1, 4), repeat=3):
        v = sum(1 << (4 * i + 2 * j + k) for i, j, k in product(range(2), repeat=3)
                if (a >> i) & (b >> j) & (c >> k) & 1)
        products.append((a, b, c, v))
    assert len({p[-1] for p in products}) == 27
    counts = []
    for f in range(256):
        zero = [p for p in products if (p[-1] & f).bit_count() % 2 == 0]
        counts.append(sum(all(x != y for x, y in zip(a[:3], b[:3]))
                          for a, b in combinations(zero, 2)))
    assert min(counts) > 0
    print("tensor cube functionals", len(counts), "opposite pairs", min(counts), max(counts))


def run():
    triples = {
        (2, True, 0): ("12", "1234", "1235"),
        (4, True, 0): ("1234", "1235", "1236"),
        (6, True, 0): ("123456", "1235", "1236"),
        (6, True, 1): ("12345", "12346", "12356"),
    }
    for r, singular, parity in product((2, 4, 6), (True, False), (0, 1)):
        d = basis(parity)
        fixed = [i for i in d if perms(i, r, singular) == i]
        rank = (len(d) - len(fixed)) // 2
        opposite = any(perms(i, r, singular) ^ i == 63 for i in d)
        if rank < 16:
            cube = {sum((3 << (2 * j)) for j in range(3) if (u >> j) & 1)
                    for u in range(8)}
            if parity:
                cube = {i ^ 32 for i in cube}
            assert cube <= set(fixed)
        assert (rank, opposite) == (
            (16, r == 6) if not singular
            else {(2, 0): (8, False), (2, 1): (8, False),
                  (4, 0): (12, False), (4, 1): (12, False),
                  (6, 0): (12, False), (6, 1): (16, True)}[r, parity])
        triple = triples.get((r, singular, parity))
        if not singular:
            triple = ("124", "12346", "12456") if parity else ("1234", "1245", "1246")
        if triple is None:
            triple = [k[:-1] if k.endswith("6") else k + "6"
                      for k in triples[r, singular, 0]]
        shape = test_image(r, singular, parity, list(map(flag, triple)))
        # For six singular positions the two choices of basis need not have
        # the same parity. Compare the unordered pair of outcomes below.
        print("singular" if singular else "linear norm", r, parity,
              "permutation", rank, opposite, "product", *shape)
        if singular and r == 6:
            assert shape == ((12, False) if parity else (16, True))
        else:
            assert shape == (rank, opposite)
    tensor_cube()
    assert not pure({flag("12"), flag("34")})
    assert not pure({flag("123"), flag("145")})
    print("two nonpure pairs rejected")


if __name__ == "__main__":
    run()

