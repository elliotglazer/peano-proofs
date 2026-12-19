"""T11 signed comparisons, binary action and arithmetic. Standard Python 3."""
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def reject(msg, f, *args):
    try:
        f(*args)
    except ValueError as e:
        check(str(e) == msg, 'wrong rejection')
        return
    raise ValueError('accepted invalid input')


def read(path, digest):
    b = (ROOT/path).read_bytes()
    check(sha256(b).hexdigest() == digest, 'digest')
    return json.loads(b) if path.endswith('.json') else b.decode('ascii').splitlines()


ROWS = read('Shared/catalogue_data/words.json',
            '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198')['rows']


def hsw():
    # The commutator and exponent conventions of Havas--Soicher--Wilson.
    def inv(x):
        return x[::-1].swapcase()

    def conj(x, y):
        return inv(y)+x+y

    def comm(x, y):
        return inv(x)+conj(x, y)

    def eq(x, y):
        return x+inv(y)

    p, q, r = conj('ac', 'b'), conj('u', 'd'), conj('u', 'ss')
    w1 = [x*2 for x in 'abcde']+['ab'*3, 'ae'*2, 'bc'*3, 'bd'*2, 'be'*2,
          eq('a', 'cd'*4), 'ce'*2, 'de'*3, 'bcde'*8]
    w2 = ['s'*7]+[comm('s', x) for x in 'abc']+['sd'*2, eq(comm('e', 's'), conj('e', 'sss'))]
    w3 = ['t'*3]+[comm('t', x) for x in 'abcde']+[eq(conj('s', 't'), 'ss')]
    w4 = [eq('uu', 'ac')]+[comm('u', x) for x in 'ace']+[
        ('de'+conj('d', 'u'))*2, eq(comm('u', p), 'e'), eq(comm(q, p), 'ue'+p+q+'ec')]
    w5 = [eq(conj('t', 'u'), 'T')]
    w6 = [comm('e', r), eq('ac', 'us'*3), eq('us'*3, comm('u', 's')*4),
          eq(('d'+r)*4, 'ac'+conj('c', 'd')+conj('c', 'deS')+conj('c', 'dess'))]
    return [w1, w2, w3, w4, w5, w6]


def compare23(words):
    row = ROWS[23]
    signed = sorted(['aAbBcCdDeEsStTuU'.index(c) for c in w] for w in words)
    check((row['name'], row['generators']) == ('Th', 8) and
          signed == row['words'], 'signed mismatch')


def diagram_words():
    for i, arms, powers, literal in [
            (24, ('dcba', 'fgh', 'ijk'), (213, 312), ('edcfghi', 'edcfijk')),
            (25, ('bcde', 'fghi', 'jkl'), (312,), ('ajklbcf',))]:
        center = 'e' if i == 24 else 'a'
        edges = {''.join(sorted((a, b))) for arm in arms for a, b in zip(center+arm, arm)}
        for digits, w in zip(powers, literal):
            a, b, c = [arms[int(j)-1] for j in str(digits)]
            f = list(center+a[:3]+b[:2]+c[:1])
            # Use only swaps of commuting pairs.
            for x, letter in enumerate(w):
                k = f.index(letter)
                while k > x:
                    check(''.join(sorted(f[k-1:k+1])) not in edges, 'noncommuting')
                    f[k], f[k-1] = f[k-1], f[k]
                    k -= 1
            check(''.join(f) == w and [2*(ord(j)-97) for j in w*9] in ROWS[i]['words'],
                  'ninth power')
            print(i, 'f'+str(digits), w)


ONE = tuple(1 << k for k in range(248))


def invert(a):
    # Augmented row reduction in the binary field.
    b = [x | (v << len(a)) for x, v in zip(a, ONE)]
    for j in range(len(a)):
        i = next((k for k in range(j, len(a)) if b[k] & ONE[j]), -1)
        check(i >= 0, 'singular')
        b[j], b[i] = b[i], b[j]
        for k in range(len(a)):
            if k != j and b[k] & ONE[j]:
                b[k] ^= b[j]
    return tuple(x >> len(a) for x in b)


def table(b):
    out = []
    for j in range(0, 248, 8):
        block = [0]
        for x in b[j:j+8]:
            block += [v ^ x for v in block]
        out.append(block)
    return out


def times(v, tab):
    ans = 0
    for t, b in zip(tab, v.to_bytes(31, 'little')):
        ans ^= t[b]
    return ans


def mul(a, b):
    t = table(b)
    return tuple(times(x, t) for x in a)


def word(g, letters):
    a = ONE
    for c in letters:
        a = mul(a, g[c])
    return a


def verify_words(g, words):
    check(all(word(g, w) == ONE for w in words), 'failed binary relation')


def order(a, expected):
    b = ONE
    for i in range(1, expected+1):
        b = mul(b, a)
        check((b == ONE) == (i == expected), 'wrong order')


def orbit(g, expected, seed=1):
    q = [seed]
    seen = {seed}
    t = [table(a) for a in g]
    for x in q:
        for a in t:
            y = times(x, a)
            if y not in seen:
                check(len(q) < expected, 'orbit cap')
                seen.add(y)
                q.append(y)
    check(len(q) == expected, 'short orbit')
    return len(q)


def generators():
    lines = read('B7/data/ThImages.txt',
                 'cbcb459ea21d52abf86b66273669944dfc70d24445816f9d219de9f137e977cd')
    check(len(lines) == 8*248 and all(len(s) == 62 for s in lines), 'dimensions')
    return [tuple(sum(int(x, 16) << (4*j) for j, x in enumerate(s))
                  for s in lines[k:k+248]) for k in range(0, len(lines), 248)]


def odd_sylows(pair5, pair7):
    def check5(u, v):
        z = word([invert(u), invert(v), u, v], range(4))
        check(z != ONE, 'trivial commutator')
        for matrix in (u, v, z):
            order(matrix, 5)
            check(mul(matrix, z) == mul(z, matrix), 'commutator not central')

    def check7(u, v):
        order(u, 7)
        order(v, 7)
        check(mul(u, v) == mul(v, u), 'noncommuting')
        check(all(v != word([u], [0]*i) for i in range(7)), 'dependent')

    a, b = pair5
    p = mul(a, b)
    order(p, 10)
    u = mul(p, p)
    check5(u, mul(mul(invert(a), u), a))
    reject('trivial commutator', check5, u, u)
    a, b = pair7
    p = word({'a': a, 'b': b}, 'ababbabbabbb')
    order(p, 21)
    u = word([p], [0]*3)
    check7(u, mul(mul(invert(b), u), b))
    reject('dependent', check7, u, u)
    print('23 odd Sylows: 5 nonabelian exponent 5, 7 elementary rank 2')


def binary():
    a = generators()
    signed = []
    for b in a:
        c = invert(b)
        check(mul(b, c) == ONE == mul(c, b), 'inverse')
        signed.extend((b, c))
    verify_words(signed, ROWS[23]['words'])
    reject('singular', invert, (0, 0))
    reject('failed binary relation', verify_words, signed, [[0]])
    rec = read('B7/data/sporadic.json',
               '72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75')['Th']
    indices = {(-1 if j % 2 else 1)*(j//2+1): b for j, b in enumerate(signed)}
    g, h = [word(indices, w) for w in rec['std']]
    c, d = [word({'a': g, 'b': h}, w) for w in rec['w']]
    p = [word({'c': c, 'd': d}, w) for w in rec['p']]
    check(len(p) == 10, 'orbit generators')
    x, y = mul(g, h), mul(g, mul(h, h))
    tests = (a[5], mul(x, y), word([x, y], map(int, '000010001')), x,
             word(a, map(int, '532171364764043')))
    for b, o in zip(tests, [7, 10, 13, 19, 31]):
        order(b, o)
    reject('wrong order', order, x, 18)
    z = a[0]
    q = [z]
    for digits, k in [('460152557137300413', 3), ('101274460615527236', 3),
                      ('030610515231612164', 2)]:
        b = word(a, map(int, digits))
        v = word([z, invert(b), b], [0, 1, 0, 2])
        order(v, 2*k)
        q.append(word([v], [0]*k))
    reject('orbit cap', orbit, q, 1)
    powers = orbit(q, 1024), orbit(p, 59049)
    print('23 binary orders 7 10 13 19 31, orbits', *powers)
    m = prod(powers)*5*7*13*19*31
    # Stronger, independent lower bound. The origin of these trial
    # words is recorded separately. Only recomputed orbits are used.
    def conjugate(t, w):
        b = word({'x': x, 'y': y}, w)
        return mul(mul(invert(b), t), b)
    w = word({'a': g, 'b': h}, 'abababababb'*5)
    pair5 = [conjugate(g, 'x'*5+'yy'), conjugate(w, 'y'*17+'x'*8)]
    pair7 = [conjugate(h, 'x'*5+'y'*8+'xx'), conjugate(w, 'x'*10+'y'*9)]
    div5, div7 = orbit(pair5, 1000), orbit(pair7, 7056)
    u = 155043379007193295947171499295518164035407916175521110265877299073039182316
    small = a[3:7]
    large = a[:1]+a[2:]
    check(all(times(u, table(b)) == u for b in small), 'stabilizer')
    div2 = orbit(small, 1512)*orbit(large, 61440, u)
    n = lcm(m, div2, div5, div7)
    check(n == 90745943887872000, 'full divisor')
    print('23 additional orbits', div5, div7, 1512, 61440, 'full divisor', n)
    odd_sylows(pair5, pair7)
    return m


def prime_power(n):
    if n < 2:
        return False
    p = next((j for j in range(2, isqrt(n)+1) if n % j == 0), n)
    while n % p == 0:
        n //= p
    return n == 1


def B(r):
    return r*r*(r**4-1)//2


def sieve23(m):
    check(m == 16204632837120, 'lower divisor')
    tests = []
    for r in range(5, 498, 2):
        if prime_power(r) and r % 8 in (1, 7):
            d = r*(r*r-1)//2
            u = m//gcd(m, d)
            v = r*(r*r+1)
            check(u > 2*v, 'sieve failure')
            tests.append((r, u, v))
    j, u, v = next(t for t in tests if t[0] == 433)
    check(len(tests) == 54 and all(v*a >= u*b for _, a, b in tests), 'extremum')
    print('23 sieve', m, len(tests), 'closest r', j, 'ratio', u, v)


def factor(n, data):
    out = []
    for t in data.split():
        x, _, y = t.partition('^')
        p, e = int(x), int(y or '1')
        check(p >= 2 and all(p % j for j in range(2, isqrt(p)+1))
              and (not out or p > out[-1][0]) and e > 0, 'bad factor')
        out.append((p, e))
    check(prod(p**e for p, e in out) == n, 'factorization')
    return dict(out)


def order_sieve():
    n = prod([31671, 28160, 3159, 288, 35, 3, 8, 3, 2])
    k = 2*n//31671
    check(k*31671 == 2*n, 'Y332 order')
    y = k*2370830336*27143910000
    z = y*97239461142009186000
    check(y % 4 == 0 and z % 2 == 0, 'quotient factors')
    known = [
        (19, n, '2^18 3^13 5^2 7 11 13 17 23', 25),
        (20, n*306936, '2^21 3^16 5^2 7^3 11 13 17 23 29', 49),
        (23, 12096*17472*3*143127000, '2^15 3^10 5^3 7^2 13 19 31', 49),
        (24, y//4, '2^41 3^13 5^6 7^2 11 13 17 19 23 31 47', 49),
        (25, z//2, '2^46 3^20 5^9 7^6 11^2 13^3 17 19 23 29 31 41 47 59 71', 169)]
    for i, m, data, cap in known:
        d = factor(m, data)
        check((m if i == 23 else n) > B(cap) and (i == 23 or m % n == 0), 'lower test')
        r = sorted(p**j for p, e in d.items() if p > 2 for j in range(1, e+1)
                   if p**j >= 5 and p**j % 8 in (1, 7) and
                   2*m % (p**j*(p**(2*j)-1)) == 0)
        check(r[-1] == cap, 'maximum')
        print(i, m, 'B', B(cap), 'candidates', *r)
    reject('factorization', factor, z, known[-1][2])
    n25, exp = known[-1][1], factor(*known[-1][1:3])
    for term, p in [(9**5-1, 61), (9**5+1, 1181), (9**6-1, 73)]:
        check(term % p == 0 and gcd(n25, p) == 1, 'missing factor')
    sp = lambda m: 5**(m*m)*prod(5**(2*j)-1 for j in range(1, m+1))//2
    check(n25 % sp(3) == 0 and n25 > sp(5), 'symplectic comparison')
    for p, e in exp.items():
        if p == 2:
            continue
        c = e
        while (n25//sp(3)) % p**c:
            c -= 1
        check((p != 31 or c == 0) and all(pow(p, j, 31) != 1 for j in range(1, c+1)),
              '31 in auxiliary GL')
    print('PSp6(5)', sp(3), 'PSp10(5)', sp(5), '31 excluded')


if __name__ == '__main__':
    blocks = hsw()
    words = sum(blocks, [])
    compare23(words)
    reject('signed mismatch', compare23, words[:-1])
    reject('signed mismatch', compare23, [words[0].swapcase()]+words[1:])
    reject('signed mismatch', compare23, [('deDud'*2 if w == 'deUdu'*2 else w) for w in words])
    print('23 signed blocks', *map(len, blocks), 'letters', sum(map(len, words)))
    diagram_words()
    order_sieve()
    sieve23(binary())
    print('PASS')
