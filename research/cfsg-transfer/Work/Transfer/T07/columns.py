"""Supplementary finite check of ColumnReview.md, Python 3.10 or later.

The published input uses selected numerical facts.
SOURCE gives the position, count, SHA256 of normalized pairs and path relative to
https://brauer.maths.qmul.ac.uk/Atlas/v3/ (Wilson et al., version 3.004).
Use the last conjugacy table on the indicated page, for the full Aut(T).
DATA gives the position, name, involution centralizer orders in class order,
then p=distinct centralizer orders for elements of order 2p which divide
at least one involution centralizer order. A missing field is an empty set.
McL is outside this check. No class representatives or power maps are used.
"""

from argparse import ArgumentParser
from hashlib import sha256
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import re


SOURCE = """0 10 5464d74094e100e8700eaef5dd95b12ee4c3af40a445894e78520a0969f0fa0d spor/M11/
1 21 7d55d2c7d4d902d89c515ecf1f585cb3bf6da8789f05fbf41526b905276b44fd spor/M12/
2 21 1e84d40a31dc00e2466b5b37a1af349d25c0be27cb3817f5ee02a7d54af7949d scripts/group2.php?id=167&subpage=12
3 17 9b5ff65c8ab1b3f85828a219000a9dc43aa581efd7009c4d18a3ce1634696b96 spor/M23/
4 26 bf125fd4632974b90317c4e48366fe6cbbefaea7c1b8b096464ec705594788cc spor/M24/
5 15 1e8cf22b95f2c015b22e329d1898415c3bd6a08ea06192a3998011d520b5980f spor/J1/
6 27 e5be49994f0da27c247e19cf9b914e238ab7720c906e1a0613a6bf11580fd6ef spor/J2/
7 30 bbdebe5d9c807d5dbf53b5b102207f52439419a1e885bdf886e140a0e85c2e23 spor/J3/
8 62 3d89ef160ab9afd3afe89b832122315e00083358f594af6a754ee7ec7e1759d9 group/J4/
9 39 382f0372ec68e53588f1169b5898ab7ef56449b3260fab10b28daadf589dcb13 spor/HS/
11 45 9ad0424cb5a8e4e34ed5c50e9eb6eaa0c57ef343ced4f45546670a5f0c42ba53 spor/He/
12 36 202946b8d0b155613164c67b6764c5bf790c24fec94f052858d2a6474d518f56 spor/Ru/
13 68 5506b501bf8e39660a8dbedba1343509c92b0c78e8038a69f0c8ef8f1f62cd21 spor/Suz/
14 45 7f65847d23e6126ee753c794628420e5987b0dbe467b89b6d45d3578c8194b2b spor/ON/
15 101 2b9e038685d7c4e6fc3b6e5c035867b35ff78b19bc4c9f6262be9b947535a01b spor/Co1/
16 60 3c83b71abe19ac446ca9416a60ade01a9f89b63e412b077ed7c9a3418fd7ae1a spor/Co2/
17 42 0d4f50b999eaab075020a04775444a7d4c55442c5d96c4a59d387963417e460d spor/Co3/
18 112 1b6bc886e3144d5215cb7a8ed9f292bf199abfa050c56f43ad26a9b7e4b1985f group/Fi22
19 98 309458d2e3f67ab4fe8c2a07b78522052efaaaa4121a9251126c48817b001e80 spor/F23/
20 183 aa1fd4d9f6fe8f09ca8b92f7fd65ef19b1ff722169c91adb49f9ca2502203841 spor/F24/
21 78 11b1ddcdd4fd6e42ca08aab2351f91176a0fb6197ebaaed491fcad1d21dbc1a6 spor/HN/
22 53 d7f913e30ed6e791cb27109a4f7512dc69aa0ffc93d4c3c87b13589af4ffbad8 spor/Ly/
23 48 39256dc9f6fd9308eb622d2741cf364677589a0043bd172300a18ea01edfee09 spor/Th/
24 184 6ec510a680870e1703e23d012cdb42f77ece6cfadfe5cd41aed3f5af95673264 spor/B/
25 194 40ded2a1410b834bfa945f2cd06b1a8b1a123ebec640539e182510b118dd2b4b spor/M/"""

DATA = """0 M11 48 3=6
1 M12:2 480,384,240 3=24,12 5=20
2 M22:2 768,2688,640 3=24,12 5=10 7=14
3 M23 2688 3=12 7=14
4 M24 21504,7680 3=24 5=20 7=14
5 J1 120 3=6 5=10
6 J2:2 3840,480,672 3=48,24,12 5=20,10 7=14
7 J3:2 3840,4896 3=48,18 5=10 17=34
8 J4 21799895040,1816657920 3=2661120,2304 5=960,80 7=84,56 11=264,22
9 HS:2 15360,5760,80640,3840 3=72,48,720 5=40,60,10 7=14
11 He:2 322560,43008,30240 3=144,48,15120,36 5=40,60 7=56,14,42
12 Ru 245760,116480 3=48 5=40,20 7=28 13=52
13 Suz:2 6635520,322560,2419200,380160 3=6912,1296,864,144,4320,216 5=80,40,600,100 7=56,28 11=22
14 O'N:2 322560,351120 3=144,60 5=40,60 7=56,14 11=22 19=38
15 Co1 89181388800,2012774400,389283840 3=9953280,483840,155520,20736,15552,3456,1440,576 5=9600,1200,600,160 7=168,56 11=22 13=52
16 Co2 743178240,41287680,1474560 3=5760,5184,4320,3456,576,288 5=120,60,40 7=56,28
17 Co3 2903040,190080 3=4320,1296,216,108,72 5=60,20 7=14 11=22
18 Fi22:2 36787322880,106168320,3538944,2090188800,6635520,5806080 3=311040,186624,20736,13824,7776,6912,3456,1728,864,432,72576,23328,8640,2592,1296 5=120,80,1200 7=28,84 11=22
19 Fi23 129123503308800,73574645760,318504960 3=39191040,5038848,622080,373248,279936,248832,155520,62208,41472,34992,15552,10368,5184,3888,1296 5=1200,240 7=84,56 11=44 13=26
20 Fi24':2 516494013235200,321052999680,8178940946586009600,441447874560 3=156764160,39191040,20155392,5971968,4478976,1119744,139968,124416,46656,10368,27512110080,3265173504,82114560,75582720,3732480,2239488,1889568,933120,93312,23328,9072 5=4800,1920,50400,1440 7=336,84,1680 11=88,264 13=52,156 17=34 23=46
21 HN:2 354816000,7372800,7257600 3=2880,1152,720,30240,864,324 5=4000,2400,1600,600,200,100,1200 7=56,84 11=44
22 Ly 39916800 3=120960,2160,324 5=3600,50 7=168 11=22
23 Th 92897280 3=2160,1728,648 5=120 7=56
24 B 306129918735099415756800,354883595661213696000,26489012826931200,11689182992793600 3=110361968640,6270566400,318504960,40310784,19906560,17418240,14929920,10616832,9953280,497664,373248 5=403200,76800,28800,24000,19200,9600 7=564480,4704,1792 11=132,88 13=104,52 17=68 19=38 23=46
25 M 8309562962452852382355161088000000,139511839126336328171520000 3=774741019852800,2690072985600,481579499520,130606940160,1612431360,278691840 5=887040000,18432000,12000000,6048000,480000 7=1128960,150528,35280 11=2640,2112 13=624,312 17=136 19=76 23=184,92 31=62 47=94"""


def check(condition, message):
    if not condition:
        raise ValueError(message)


def numbers(text):
    return tuple(map(int, text.split(",")))


def read_data():
    groups = {}
    for row in DATA.splitlines():
        i, name, involutions, *blocks = row.split()
        cs = {}
        for block in blocks:
            p, entries = block.split("=")
            cs[int(p)] = numbers(entries)
        groups[int(i)] = name, numbers(involutions), cs
    return groups


def odd_parts(n):
    """Map each odd prime divisor to its full primary part."""
    while n % 2 == 0:
        n //= 2
    result = {}
    p = 3
    while n > 1:
        if n % p == 0:
            result[p] = 1
            while n % p == 0:
                n //= p
                result[p] *= p
        p += 2
    return result


def possible_ranks(p, support, outside, parts, candidates):
    ranks = []
    power = p
    r = 1
    while power <= parts[p]:
        ds = [outside // gcd(outside, c)
              for c in candidates[p] if c % power == 0]
        if ds and (power - 1) % gcd(*ds) == 0:
            gl = prod(power - p**j for j in range(r))
            if all(q in support or gl % q == 0
                   or any(c % power == 0 for c in candidates[q])
                   for q in parts):
                ranks.append(r)
        power *= p
        r += 1
    return tuple(ranks)


def possible(h, cs):
    """All prime supports not ruled out by the three necessary tests."""
    parts = odd_parts(h)
    cand = {p: [c for c in cs.get(p, ()) if h % c == 0] for p in parts}
    primes = [p for p, options in cand.items() if options]
    results = []
    for k in range(1, len(primes) + 1):
        for support in combinations(primes, k):
            upper = prod(parts[p] for p in support)
            if 1 + sum(h // max(cand[p]) for p in support) > upper:
                continue
            ranks = {p: possible_ranks(p, support, h // upper, parts, cand)
                     for p in support}
            if all(ranks.values()):
                results.append(ranks)
    return results


def verify_sources(groups, get_bytes):
    """Optional verification from normalized exports of the two columns."""
    digest = sha256()
    nrows = 0
    for line in SOURCE.splitlines():
        number, count, expected, _path = line.split()
        i = int(number)
        data = get_bytes(i)
        check(sha256(data).hexdigest() == expected, (i, "hash"))
        digest.update(data)
        pairs = [line.split() for line in data.decode("ascii").splitlines()]
        check(len(pairs) == int(count) == len({k for k, v in pairs}),
              (i, "class count or duplicate label"))
        nrows += len(pairs)
        check(pairs[0][0] == "1A", (i, "identity"))
        n = int(pairs[0][1])
        by_order = {}
        total = 0
        for tag, raw in pairs:
            order = int(re.match(r"[0-9]+", tag)[0])
            c = int(raw)
            check(n % c == c % order == 0, (i, tag, "divisibility"))
            total += n // c
            by_order.setdefault(order, []).append(c)
        check(n == total, (i, "class equation"))
        _name, hs, cs = groups[i]
        check(tuple(by_order[2]) == hs, (i, "involutions"))
        primes = set().union(*(odd_parts(h) for h in hs))
        expected_cs = {}
        for p in primes:
            values = {c for c in by_order.get(2*p, ()) if any(h % c == 0 for h in hs)}
            if values:
                expected_cs[p] = values
        check(expected_cs == {p: set(v) for p, v in cs.items()}, (i, "2p values"))
        if i == 11:
            check(9 not in by_order and by_order[6].count(15120) == 1,
                  (i, "Held"))
        if i == 20:
            check(["12A1", "144"] in pairs, (i, "Fi24 row"))
    print("source rows", nrows, "combined SHA256", digest.hexdigest())


def short_test(groups):
    """The six rows of section 15.1, in ATLAS involution order."""
    bounds = {
        6: ((5, 5, 7), (48,) * 3),
        21: ((125, 25, 81), (30240,) * 3),
        11: ((9, 7, 27), (144, 144, 15120)),
        13: ((81, 9, 27, 27), (6912,) * 4),
        14: ((9, 19), (144,) * 2),
        15: ((243, 27, 27), (9953280,) * 3),
    }
    survivors = []
    count = 0
    for i, (bs, ds) in bounds.items():
        name, hs, cs = groups[i]
        check(len(hs) == len(bs) == len(ds), name)
        for j, (n, b, d) in enumerate(zip(hs, bs, ds)):
            check(max(odd_parts(n).values()) == b, (name, n, "prime power"))
            orders = [c for values in cs.values() for c in values if n % c == 0]
            check(max(orders) <= d, (name, n, "centralizer bound"))
            if n <= d * (b - 1):
                survivors.append((name, j))
            count += 1
    check(survivors == [("He:2", 2)], survivors)
    _, hs, cs = groups[11]
    n = hs[2]
    check(n == 30240 and max(cs[5]) == 60 and max(cs[7]) == 56, "Held bounds")
    check(n // 60 + n // 56 > 945 and min(n // 60, n // 56) > 27 * 7,
          "Held orbits")
    print("short test", count, "classes, only He:2 2C excepted")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--columns", type=Path,
                        help="directory with normalized files 00.txt through 25.txt, omitting 10")
    args = parser.parse_args()
    groups = read_data()
    check(set(groups) == set(range(26)) - {10}, "positions")
    if args.columns is not None:
        verify_sources(groups, lambda i: (args.columns / f"{i:02d}.txt").read_bytes())
    short_test(groups)
    survivors = []
    total = 0
    for i, (name, hs, cs) in groups.items():
        for p, options in cs.items():
            check(all(c % (2*p) == 0 and any(h % c == 0 for h in hs)
                      for c in options), (i, p))
        for j, h in enumerate(hs):
            total += 1
            for outcome in possible(h, cs):
                survivors.append((name, "2" + chr(ord("A") + j), outcome))
    check(total == 65 and survivors == [("He:2", "2C", {3: (1,)})], survivors)
    print("groups", len(groups), "involution classes", total)
    print("survivors", survivors)
    _name, hs, cs = groups[11]
    check([h for h in hs if h % 15120 == 0] == [30240], "cube class")
    check(30240 // 15120 == 2 and max(c for c in cs[3] if c != 15120) <= 144,
          "Held class sizes")
    check(possible(6, {3: (6,)}) == [{3: (1,)}], "cyclic order six")
    damaged = {**cs, 3: tuple(c for c in cs[3] if c != 15120)}
    check(possible(30240, damaged) == [], "deletion of 6C")
    print("controls OK (cyclic order six, deletion of 6C)")


if __name__ == "__main__":
    main()
