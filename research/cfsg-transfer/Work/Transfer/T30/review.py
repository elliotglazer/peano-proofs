"""Review of the fixed sporadic comparisons. Local numerical data only."""

from functools import lru_cache
from itertools import combinations
from math import lcm, prod
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[3]
ROWS = json.loads((ROOT / 'Shared/catalogue_data/words.json').read_text('utf8'))['rows']


def require(test):
    if not test:
        raise ArithmeticError('inconsistent data')


def tree(center, arms, extras):
    n = len(center + ''.join(arms))
    letters = 'abcdefghijkl'[:n]
    require(sorted(center + ''.join(arms)) == list(letters))
    edges = {frozenset(pair) for arm in arms for pair in zip(center + arm, arm)}
    spider = ''.join(center + arm[:2] for arm in arms)
    words = [a*2 for a in letters]
    words += [(a+b) * (3 if frozenset([a, b]) in edges else 2)
              for a, b in combinations(letters, 2)]
    words.append(spider * 10)
    words.extend(w*9 for w in extras)
    return sorted([[2*letters.index(x) for x in word] for word in words])


def diagrams():
    for r, c, arms, extras in [
        (24, 'e', ['dcba', 'fgh', 'ijk'], ['edcfghi', 'edcfijk']),
        (25, 'a', ['bcde', 'fghi', 'jkl'], ['ajklbcf'])
    ]:
        words = tree(c, arms, extras)
        require(words == sorted(ROWS[r]['words']))
        wrong = tree(c, arms, extras[:-1])
        require(wrong != sorted(ROWS[r]['words']))
        print(r, 'words, length', len(words), sum(map(len, words)))
    f = 4089470473293004800
    y332, rem = divmod(2*f, 31671)
    require(rem == 0)
    y333 = y332 * 2370830336
    y433 = y333 * 27143910000
    y443 = y433 * 97239461142009186000
    b = 4154781481226426191177580544000000
    m = 808017424794512875886459904961710757005754368000000000
    require(y433 == 4*b and y443 == 2*m)
    require(2*f == prod([31671, 28160, 728, 243, 72, 6, 5, 4, 3, 2]))
    print('orders B, M', b, m)
    caps = [(2, 5), (3, 4), (5, 4), (23, 1), (31, 1), (47, 1)]
    bound = prod(p**e for p, e in caps)
    require(2*b == bound*(y333//4) and f > bound and f % 17 == 0)
    require(all(p != 17 and all((p**i-1) % 17 for i in range(1, e+1))
                for p, e in caps))
    print('24 proper normal order bound', bound)


def index8():
    sizes = [1, 3795, 318780, 5100480, 1912680, 81607680, 15301440,
             40803840, 1275120, 7650720, 478170, 12241152, 2550240,
             2550240, 212520, 967680, 53130, 11385, 26565, 1771]
    weights = [15180, 3400320, 32643072, 28336, 54405120, 82575360]
    n = 173067389
    require(sum(sizes) == n == 1+sum(weights))
    choices = [m for m in range(64)
               if n % (1+sum(w for i, w in enumerate(weights) if m >> i & 1)) == 0]
    require(choices == [0, 63])
    require(1+sum(weights[:-1]) < n and n % (1+sum(weights[:-1])) != 0)
    require(n*244823040*2048 == 86775571046077562880)
    require(n == 11**2*29*31*37*43)
    d = [11**a * 29**b * 31**c * 37**e for a in range(3)
         for b in range(2) for c in range(2) for e in range(2)]
    require([t for t in d if t % 43 == 1] == [1])
    print('8 index, subset masks, Sylow counts', n, choices, [1])


I = tuple(1 << i for i in range(248))


@lru_cache(maxsize=48)
def table(m):
    # Images of each possible byte in its own position.
    out = []
    for i in range(0, 248, 8):
        t = [0]
        for x in m[i:i+8]:
            t = t + [v ^ x for v in t]
        out.append(t)
    return out


def apply(t, v):
    y = 0
    for a, i in zip(t, v.to_bytes(31, 'little')):
        y ^= a[i]
    return y


def mul(a, b):
    t = table(b)
    return tuple(apply(t, v) for v in a)


def word(seq):
    a = I
    for b in seq:
        a = mul(a, b)
    return a


def inverse(m):
    t = [x | (1 << (i+248)) for i, x in enumerate(m)]
    for i in range(248):
        k = next(j for j in range(i, 248) if t[j] >> i & 1)
        t[i], t[k] = t[k], t[i]
        for j in range(248):
            if i != j and t[j] >> i & 1:
                t[j] ^= t[i]
    b = tuple(x >> 248 for x in t)
    require(mul(m, b) == I == mul(b, m))
    return b


def conj(a, b):
    return word([inverse(b), a, b])


def orbit(matrices, size):
    gen = [table(g) for g in matrices]
    queue = [1]
    seen = {1}
    for v in queue:
        for t in gen:
            w = apply(t, v)
            if w not in seen:
                seen.add(w)
                queue.append(w)
                require(len(seen) <= size)
    require(len(seen) == size)
    return size


def part2(g, x, y):
    def delta(w):
        return word([inverse(mul(w, g)), g, w])

    p = word([x, x, y])
    q = word([x, x, x, y, x, y, y])
    j = word([delta(q)]*14)
    k = word([g, p] + [delta(p)]*9)
    e = word([j, k]*6)
    sub = [conj(e, word(v)) for v in [[], [j], [k], [k,j], [k,k],
                                      [k,j,k], [k,k,j], [k,j,k,j]]]
    sub.append(g)
    require(all(mul(z, z) == I for z in sub))
    require(all(mul(g, v) == mul(v, g) for v in sub + [j, k]))
    require(all(word([a, b]*2) in (I, g) for a, b in combinations(sub, 2)))
    elements = [I]
    for a in sub:
        elements = elements + [mul(v, a) for v in elements]
    require(len(set(elements)) == 512)
    generators = []
    for a in (j, k):
        t = [0]
        for v in sub[:8]:
            value = elements.index(conj(v, a)) % 256
            t = t + [x ^ value for x in t]
        require(len(set(t)) == 256)
        generators.append(bytes(t))
    queue = [bytes(1 << i for i in range(8))]
    seen = set(queue)
    for v in queue:
        for t in generators:
            w = v.translate(t)
            if w not in seen:
                queue.append(w)
                seen.add(w)
                require(len(seen) <= 181440)
    require(len(seen) == 181440)
    return 512*len(seen)


def index23():
    path = ROOT / 'B7/data'
    lines = (path / 'ThImages.txt').read_text('ascii').split()
    require(len(lines) == 8*248 and all(len(s) == 62 for s in lines))
    rows = [int(s[::-1], 16) for s in lines]
    gens = [tuple(rows[i:i+248]) for i in range(0, len(rows), 248)]
    signed = [u for a in gens for u in (a, inverse(a))]
    require(all(word(signed[t] for t in w) == I for w in ROWS[23]['words']))
    data = json.loads((path / 'sporadic.json').read_text('utf8'))['Th']
    g, h = [word(signed[2*abs(t)-2+(t < 0)] for t in v) for v in data['std']]
    x = mul(g, h)
    y = mul(x, h)
    w = word([mul(word([x]*5), h)]*5)
    divisors = [part2(g, x, y)]
    c, d = [word({'a': g, 'b': h}[t] for t in v) for v in data['w']]
    p = [word({'c': c, 'd': d}[t] for t in v) for v in data['p']]
    divisors.append(orbit(p, 59049))
    divisors.append(orbit([conj(g, word([x]*5+[y]*2)),
                           conj(w, word([y]*17+[x]*8))], 1000))
    divisors.append(orbit([conj(h, word([x]*5+[y]*8+[x]*2)),
                           conj(w, word([x]*10+[y]*9))], 7056))
    for v, p in [('000010001', 13), ('0', 19), ('00010010011', 31)]:
        a = word([x, y][int(t)] for t in v)
        require(a != I and word([a]*p) == I)
        divisors.append(p)
    n = 12096*3*17472*143127000
    require(lcm(*divisors) == n == 90745943887872000)
    require(31*lcm(*divisors[:-1]) == n)
    require(word([signed[t] for t in ROWS[23]['words'][0]]+[g]) != I)
    print('23 divisors, lcm', divisors, n)


if __name__ == '__main__':
    diagrams()
    index8()
    index23()
