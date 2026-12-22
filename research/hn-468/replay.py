"""Verify the records, degree recurrence and order bound for the 468-pair theorem.

Run also with --angles for the full angular computation (NumPy).
"""
from argparse import ArgumentParser
from hashlib import sha256
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SINGLE = ROOT/'research/hn-459/single'
FIVE = ROOT/'research/hn-459/lower/eighty-six/five'
ED = FIVE/'edition149'
ORD = FIVE/'ordered'
REVIEW = SINGLE/'review468'
SECOND = SINGLE/'reviewcap86'
ARTICLE = ROOT/'releases/v1.49.0/double.tex'


def read(p):
    return p.read_text(encoding='utf8')


def sources():
    checks = [(d/'SHA256SUMS', d) for d in
              (FIVE/'singlehit', ORD, ED, REVIEW, SECOND)]
    checks += [(d/'INPUTS.sha256', FIVE) for d in (FIVE/'singlehit', ORD, ED)]
    checks += [(ED/'PREDECESSORS', ROOT), (REVIEW/'INPUTS.sha256', ORD),
               (REVIEW/'RELATED.sha256', SINGLE), (SECOND/'INPUTS.sha256', ED),
               (SECOND/'ARCHIVE.sha256', ROOT), (SECOND/'ASSEMBLY.sha256', ED),
               (SECOND/'RELATED.sha256', SINGLE)]
    n = 0
    for f, d in checks:
        for line in read(f).splitlines():
            digest, s = line.split('  ')
            p = (d/s).resolve()
            if f == SECOND/'ASSEMBLY.sha256' and s == '../../../../../edition148/tex/lower.tex':
                p = ROOT/'releases/v1.48.0/lower.tex'
            if f == SECOND/'INPUTS.sha256' and s == 'assemble.py':
                p = FIVE/'assembly-before149.py'
            assert p.is_relative_to(ROOT) and p.is_file(), s
            assert sha256(p.read_bytes().replace(b'\r\n', b'\n')).hexdigest() == digest, p
            n += 1
    print(n, 'source and result hashes agreed.', flush=True)
    angular = read(ED/'lower.tex')
    joint = read(ARTICLE)
    for i,j in ((88,1338),(1340,1394),(1396,1565)):
        assert '\n'.join(angular.splitlines()[i-1:j]) in joint
    assert sha256(angular.encode()).hexdigest() == 'd699d82cb590419c2ebc2a5848df559163ae68a19a7d9bdac3c525162fcde773'


def replay(p, *args, output=None):
    a = [sys.executable, '-E', '-B', '-X', 'utf8', str(p), *map(str, args)]
    out = subprocess.run(a, cwd=p.parent, check=True, stdout=subprocess.PIPE,
                         input=b'').stdout.decode('utf8').splitlines()
    assert out[-1] == 'PASS', p
    if output is not None:
        assert out == read(p.parent/output).splitlines(), p
    return out


def degree_cap(n, r):
    return min((r*(r-1)+n*j*(j+1)//2)//j for j in range(1, 17))


def largest(n, price):
    # Keep prefix length and excess over degree five. At threshold i
    # admit every prefix whose last excess is at least i.
    cap = (n-1)//2-5
    total = 934-5*n
    prev = [[0] for _ in range(cap+1)]
    best = n*price[5] if degree_cap(n, n) >= 5*n else 0
    for r in range(1, n+1):
        upto = min(total, degree_cap(n, r)-5*r)
        high = min(len(prev)-1, upto//r)
        if high < 1:
            break
        bad = -10**9
        new = [None]*(high+1)
        front = [bad]*(upto+1)
        for i in range(high, 0, -1):
            row = front.copy()
            before = prev[i]
            val = price[i+5]
            for j in range(i*r, min(upto+1, len(before)+i)):
                cand = before[j-i]+val
                if cand > row[j]:
                    row[j] = cand
            new[i] = front = row
        best = max(best, max(front)+(n-r)*price[5])
        prev = new
    return best


def degree_bound(price):
    results = [(largest(n, price), n) for n in range(11, 187)]
    high, n = max(results)
    assert high == 228807 and n == 87 and len(results) == 176
    def upper(m):
        return Q(10270161*m, 10**9)+Q(1779531*high, 2*10**12)
    assert upper(467) == Q(9999499523517, 2*10**12) < 5 < upper(468)
    print('Maximum 228807 at 87. Bound', upper(467), '< 5. Rejected m = 468.', flush=True)


def main():
    if not __debug__:
        raise ValueError('Assertions required')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--angles', action='store_true')
    args = parser.parse_args()
    sources()
    out = replay(ED/'assemble.py', ROOT/'releases/v1.48.0/lower.tex', '--check')
    assert out[0].startswith('2136 lines, 42 labels')
    if args.angles:
        for folder, name, log in [(ORD, 'angles', 'angles'), (ORD, 'vertex', 'vertex'),
                                  (ORD, 'controls', 'controls'),
                                  (FIVE/'singlehit', 'five', 'certificate'),
                                  (FIVE/'singlehit', 'check', 'checks')]:
            replay(folder/(name+'.py'), output=log+'.txt')
            print(name, 'matched', log+'.txt', flush=True)
    else:
        print('Saved angular bounds. Use --angles to recompute them.')
    out = replay(ED/'interfaces.py', output='interfaces.txt')
    assert out[:3] == ['degree table 38', 'triples and quartets 132', 'quintets 6']
    print('Reassembled 2136 lines. Checked 38 prices and 138 angular bounds against the paper.')
    price, = [s for s in read(ORD/'vertex.txt').splitlines() if s.startswith('prices ')]
    prices = dict(enumerate(map(int, price.split()[1:]), 5))
    assert len(prices) == 89 and all(0 <= q <= 430*d for d, q in prices.items())
    degree_bound(prices)
    replay(ED/'cap86.py', ROOT, output='cap86.txt')
    assert 'gap at 472 against journal -5290884378793/130725000000' in out
    print('At order 86 the upper endpoint is 472. The same comparison fails at 472.')
    print('PASS')


if __name__ == '__main__':
    main()
