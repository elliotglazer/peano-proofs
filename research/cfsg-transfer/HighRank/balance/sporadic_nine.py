"""Orders test for the quotient in Theorem N9 of ../standard/Nine.md.
Run beside sporadic_balance.py against the same CTblLib archive.
"""
from pathlib import Path
from math import comb, factorial
import sys
from sporadic_balance import NAMES, inputs, parse, require, validate, reject

EXTENDED = 'M12 M22 J2 J3 HS McL He ON Suz Fi22 F3+ HN'.split()


def outer(inner, extension):
    # Both arguments are lists of (class index, centralizer order).
    require(len({v for _, v in inner}) == len(inner), 'possible inner class fusion')
    require(all(w % 2 == 0 for _, w in extension), 'not even')
    rows = [(i, w // 2) for i, w in extension]
    for _, order in inner:
        hits = [row for row in rows if row[1] == order]
        require(len(hits) == 1, 'ambiguous extension class')
        rows.remove(hits[0])
    return rows


def candidates(order, inner):
    size, rank = 20160, 8  # 8!/2
    while size <= order:
        denom = (2 if inner else 1) * size
        ratio, rem = divmod(order, denom)
        if rem == 0 and (ratio in (1, 2) if inner else ratio % 4 != 0):
            yield rank
        rank += 1
        size *= rank


def last_case(c, inv, t, s, inner, extension_data):
    if inner:
        require(len(inv) == 1 and c[t] == factorial(s), 'single class square test')
        return 'square'
    require(c[t] == factorial(s), 'symmetric centralizer')
    d, power = extension_data
    threes = [d[j] for j in range(2, len(d)) if power[3][j] == 1]
    bound = max(threes) // (6 * factorial(s - 3))
    require(bound < 1 + 3 * comb(s - 3, 4), 'orbit bound')
    return ','.join(map(str, threes))


def main(path):
    reject(outer, [(2, 20), (3, 20)], [(2, 40)])
    reject(outer, [(2, 20)], [(2, 40), (3, 40)])
    reject(outer, [(2, 20)], [(2, 20)])
    require(list(candidates(2 * 181440, True)) == [9], 'missed 2.A9 order')
    require(list(candidates(10 * 181440, False)) == [8, 9, 10], 'bad odd part test')
    files = inputs(Path(path).read_bytes())
    data, residual = [], []
    for name in NAMES:
        c, power = parse(files, name)
        inside = [(i, c[i]) for i in validate(c, power)]
        outside = []
        extension_data = None
        if name in EXTENDED:
            d, other = parse(files, name + '.2')
            extension_data = d, other
            require(d[1] == 2 * c[1], 'wrong extension order')
            outside = outer(inside, [(j, d[j]) for j in validate(d, other)])
        for label, pairs in [('inner', inside), ('outer', outside)]:
            for j, v in pairs:
                ratio, rem = divmod(v, 181440)
                ranks = list(candidates(v, label == 'inner'))
                residual.extend((name, label, rank) for rank in ranks)
                evidence = [last_case(dict(pairs), inside, j, rank, label == 'inner',
                                      extension_data) for rank in ranks]
                data.append((name, label, j, v, ratio if rem == 0 else '-',
                             ','.join(map(str, ranks)) or '-', '/'.join(evidence) or '-'))
    require(len(data) == 67, 'expected 49 inner and 18 outer classes')
    require(sorted(residual) == [('HN', 'outer', 10), ('HS', 'outer', 8),
                                 ('Ly', 'inner', 11), ('McL', 'inner', 8)],
            'unexpected alternating component order')
    header = 'group\tkind\tt\tcentralizer_in_simple\tratio_to_A9\tcompatible_s\tfinal_test'
    lines = [header] + ['\t'.join(map(str, row)) for row in data]
    sys.stdout.buffer.write(('\n'.join(lines) + '\n').encode('ascii'))


if __name__ == '__main__':
    main(sys.argv[1])
