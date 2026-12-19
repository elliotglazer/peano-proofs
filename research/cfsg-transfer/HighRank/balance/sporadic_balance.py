"""Replay the local odd-normal-subgroup screen in Sporadic.md, using CTblLib 1.3.11.
Use python sporadic_balance.py path/to/ctbllib-1.3.11.tar.gz
This program reads only class centralizer orders and prime power maps. It does
not execute GAP code, decompress files to disk, or certify any published group.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import sys
import tarfile

SHA256 = 'f201e9da571c681a7bbfb1e4683bdb2c80a23b005099ed0453521f59cb443434'
NAMES = ('M11 M12 M22 M23 M24 J1 J2 J3 J4 HS McL He Ru Suz ON Co1 Co2 Co3 '
         'Fi22 Fi23 F3+ HN Ly Th B M').split()
FILES = ('mathi', 'conja', 'spora', 'fisc1', 'fisc2', 'monst')
HEADER = re.compile(r'\s*\[\s*"origin: ATLAS of finite groups,[^"]*"'
                    r'(?:\s*,\s*"[^"]*")*\s*\]\s*,\s*'
                    r'\[([\d\s,]+)\]\s*,\s*\[((?:[\d\s,]|\[[\d\s,]+\])*)\]\s*,')


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def inputs(raw):
    require(sha256(raw).hexdigest() == SHA256, 'wrong archive digest')
    with tarfile.open(mode='r:gz', fileobj=BytesIO(raw)) as tf:
        names = tf.getnames()
        contents = []
        for suffix in FILES:
            name = f'ctbllib-1.3.11/data/cto{suffix}.tbl'
            require(names.count(name) == 1 and tf.getmember(name).isfile(), name)
            contents.append(tf.extractfile(name).read().decode('latin1'))
        return contents


def parse(files, name):
    marker = f'MOT("{name}",'
    require(sum(s.count(marker) for s in files) == 1, 'table count ' + name)
    src = next(s for s in files if marker in s)
    h = HEADER.match(src, src.index(marker) + len(marker))
    require(h, 'unexpected header ' + name)
    # Preserve the one-based indices in both GAP lists. A comma that follows
    # another comma in the outer power-map list denotes an unbound entry.
    central = [0] + list(map(int, h[1].split(',')))
    powers = {}
    tail = ''.join(h[2].split()) + ','
    k = 0
    while tail:
        k += 1
        m = re.match(r'(?:\[([0-9]+(?:,[0-9]+)*)\])?,', tail)
        require(m, 'unexpected power-map entry ' + name)
        if m[1]:
            powers[k] = [0] + list(map(int, m[1].split(',')))
        tail = tail[m.end():]
    return central, powers


def validate(c, power):
    idx = range(1, len(c))
    require(c[1] > 1 and all(v > 0 and c[1] % v == 0 for v in c[1:]), 'orders')
    require(sum(c[1] // v for v in c[1:]) == c[1], 'class equation')
    n = c[1]
    for p, row in power.items():
        require(p >= 2 and all(p % d for d in range(2, p)) and n % p == 0, 'prime')
        while n % p == 0:
            n //= p
        require(len(row) == len(c) and row[1] == 1, 'power-map width or identity')
        require(all(row[i] in idx and c[row[i]] % c[i] == 0 for i in idx),
                'power-map range or centralizer inclusion')
    require(n == 1 and 2 in power, 'incomplete prime coverage')
    for a in power.values():
        for b in power.values():
            require(all(a[b[i]] == b[a[i]] for i in idx), 'noncommuting maps')
    inv = [i for i in idx if i != 1 and power[2][i] == 1]
    require(inv and all(c[i] % 2 == 0 for i in inv), 'involutions')
    return inv


def survivors(lengths, odd):
    # This path deliberately ignores every power map except the involution labels.
    # Distinct indexed orbits of equal size must each be available once.
    result = []
    for mask in range(1, 1 << len(lengths)):
        chosen = tuple(d for j, d in enumerate(lengths) if mask & (1 << j))
        order = 1 + sum(chosen)
        if odd % order == 0:
            result.append((order, chosen))
    return result


def screen(c, inv, t):
    odd = c[t]
    while odd % 2 == 0:
        odd //= 2
    remaining = [j for j in range(2, len(c)) if j not in inv]
    lengths = sorted(c[t] // c[z] for z in remaining
                     if c[z] % 2 == 0 and c[t] % c[z] == 0 and c[t] // c[z] < odd
                     and any(y != z and c[y] % c[z] == 0 for y in remaining))
    return odd, lengths, survivors(lengths, odd)


def prime_test(c, power, t):
    # Separate corroboration using prime power maps and solvability.
    count, largest, indices = 0, 1, []
    for p, row in power.items():
        if p == 2 or c[t] % p:
            continue
        count += 1
        a = p
        while c[t] % (p * a) == 0:
            a *= p
        largest = max(largest, a)
        indices.extend(c[t] // c[z] for z in range(2, len(c)) if z != t and row[z] == t)
    require(indices and min(indices) > largest, 'prime-orbit comparison')
    return count, largest, min(indices)


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError('negative control accepted')


def controls():
    reject(inputs, b'')
    # C6 enumerated by exponents 0..5 is a live obstruction.
    c = [0] + [6] * 6
    power = {p: [0] + [1 + p * x % 6 for x in range(6)] for p in (2, 3)}
    inv = validate(c, power)
    require(inv == [4] and screen(c, inv, 4)[2], 'C6 obstruction lost')
    reject(prime_test, c, power, 4)
    reject(validate, [0, 6, 3, 6, 6, 6, 6], power)
    reject(validate, c, {2: power[2]})
    reject(validate, c, {2: [0, 1, 7, 5, 1, 3, 5], 3: power[3]})
    reject(parse, ['MOT("X",', 'MOT("X",'], 'X')
    require(survivors([4, 4], 9) == [(9, (4, 4))], 'equal lengths merged')
    require(survivors([2], 3) == [(3, (2,))], 'boundary missed')


def main(path):
    controls()
    files = inputs(Path(path).read_bytes())
    rows, residual, primes = [], {}, 0
    for name in NAMES:
        c, power = parse(files, name)
        inv = validate(c, power)
        for t in inv:
            odd, lengths, choices = screen(c, inv, t)
            if choices:
                residual[name, t] = choices
            if name == 'J1':
                require(all(v % 4 for j, v in enumerate(c) if j >= 2 and j not in inv),
                        'order-four escape')
            count, largest, smallest = prime_test(c, power, t)
            primes += count
            cells = (name, t, len(c)-1, c[t], odd, ','.join(map(str, lengths)) or '-',
                     ','.join(str(n) for n, _ in choices) or '-', largest, smallest)
            rows.append('\t'.join(map(str, cells)))
    require((len(NAMES), len(rows), primes) == (26, 49, 151), 'coverage')
    require(residual == {('J1', 2): [(5, (4,))] * 3, ('Co3', 3): [(45, (44,))]},
            'unexpected unresolved orbit pattern')
    header = 'group\tt\tclasses\tcentralizer\todd\tlengths\torders\tlargest_p_part\tleast_prime_orbit'
    sys.stdout.buffer.write(('\n'.join([header] + rows) + '\n').encode('ascii'))


if __name__ == '__main__':
    main(sys.argv[1])
