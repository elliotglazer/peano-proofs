"""Check the integer inequalities of T07/Fischer.md, using its four electronic tables.
Only the identity, involutions, elements of order three and primes dividing
one of the involution centralizers in the same group need to be entered.
The completeness and interpretation of the cited tables are source checks.
"""
import csv
from pathlib import Path
from math import prod
from hashlib import sha256

HERE = Path(__file__).resolve().parent
CLASSES = {
    'J4': {1:1, 2:2, 3:1, 5:1, 7:2, 11:2},
    'Fi22.2': {1:1, 2:6, 3:4, 5:1, 7:1, 11:1},
    'Fi23': {1:1, 2:3, 3:4, 5:1, 7:1, 11:1, 13:2},
    'Fi24.2': {1:1, 2:4, 3:5, 5:1, 7:2, 11:1, 13:1, 17:1, 23:2}
}

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def valuation(n, p):
    require(n > 0 and p > 1, 'valuation')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def verify(rows):
    expected = {(g, str(p)+chr(65+i)) for g, ps in CLASSES.items()
                for p, n in ps.items() for i in range(n)}
    require(set(rows) == expected, 'missing or extra class')
    results = []
    for g, ps in CLASSES.items():
        data = {p:[rows[g, str(p)+chr(65+i)] for i in range(k)]
                for p, k in ps.items()}
        for p, orders in data.items():
            for b in orders:
                require(b > 0 and data[1][0] % b == b % p == 0, 'invalid order')
        m = max(valuation(h, 2) for h in data[3])
        for i, h in enumerate(data[2]):
            label = '2'+chr(i+65)
            s, a = valuation(h, 2), valuation(h, 3)
            require(prod(p**valuation(h,p) for p in ps if p > 1) == h,
                    'prime not covered')
            # Normality gives a strict lower bound |H| / |O(H)| for
            # the ambient centralizer of each nonidentity element of O(H).
            lower = 2**s
            if g == 'Fi24.2':
                require(h % 7 == 0 and max(data[7]) < lower, 'first exclude 7')
                lower *= 7
            for p in ps:
                if p >= 5 and h % p == 0:
                    require(max(data[p]) < lower, 'large odd prime')
            if g == 'J4':
                require((3**a-1)*max(data[3]) < h, 'order three in J4')
                results.append((g, label, s, a, m, 'size'))
                continue
            require(s > m, 'orbit modulus')
            ranks = [r for r in range(1, a+1) if (3**r-1) % (2**(s-m)) == 0]
            exception = g == 'Fi22.2' and label == '2F'
            require(ranks == ([2,4] if exception else []), 'candidate ranks')
            for r in ranks:
                require(h % 7 == 0 and prod(3**r-3**j for j in range(r)) % 7,
                        'order of the linear group')
                require(all(b % 3**r for b in data[7]), 'fixed space at 7')
            results.append((g, label, s, a, m, 'order 7' if ranks else 'orbits'))
    return results

def main():
    source = HERE / 'primeclasses.tsv'
    rows = {}
    with source.open(encoding='utf8', newline='') as f:
        for rec in csv.DictReader(f, delimiter='\t'):
            key = rec['group'], rec['class']
            require(key not in rows, 'duplicate class')
            rows[key] = int(rec['order'])
    print('Input with LF:',sha256(source.read_bytes().replace(b'\r\n', b'\n')).hexdigest())
    result = verify(rows)
    print('group, class, s, a, m, exclusion')
    for r in result:
        print(*r)
    print(len(rows), 'orders,', len(result), 'involution classes')
    for key, order, target in [(('Fi22.2','2F'), None, 'missing or extra class'),
                               (('Fi22.2','7A'), 252, 'fixed space at 7')]:
        bad = rows.copy()
        if order is None:
            del bad[key]
        else:
            bad[key] = order
        try:
            verify(bad)
        except ValueError as e:
            require(str(e) == target, 'wrong rejection')
            print('Rejected:', e)
        else:
            raise ValueError('failed control')

if __name__ == '__main__':
    main()
