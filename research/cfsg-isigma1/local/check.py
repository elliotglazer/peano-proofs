"""Small exact checks and an optional source inventory. Run under Python 3."""
from fractions import Fraction
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import re
import subprocess
import sys

PIN = 'a41915e0ff87cecea74bdae2913db9b498a39c90'
HERE = Path(__file__).resolve().parent


def source_check(repo):
    """Use git objects so the working tree need not match or be checked out."""
    output = ['path\tgit_blob\tsha256\tline_ranges']
    pattern = r'https://github.com/AxiomMath/CFSG/blob/([0-9a-f]+)/([^#)]+)#L([0-9]+)-L([0-9]+)'
    sources = {}
    for path in sorted(HERE.glob('*.md')):
        txt = path.read_text()
        links = re.findall(pattern, txt)
        assert txt.count('https://github.com/AxiomMath/CFSG/blob/') == len(links)
        for rev, name, first, last in links:
            assert rev == PIN
            sources.setdefault(name, set()).add((int(first), int(last)))
    for name, ranges in sorted(sources.items()):
        git = ['git', '-C', repo]
        obj = PIN + ':' + name
        blob = subprocess.check_output(git + ['rev-parse', obj]).decode().strip()
        contents = subprocess.check_output(git + ['cat-file', 'blob', blob])
        n = len(contents.splitlines())
        assert all(1 <= a <= b <= n for a,b in ranges), (name, ranges, n)
        output.append('\t'.join((name, blob, sha256(contents).hexdigest(),
                                 ','.join(f'{a}-{b}' for a,b in sorted(ranges)))))
    print('\n'.join(output))


def sign_grid(n, denominator, cluster=True):
    """Exact signs on a smaller test grid. Skip all possible rational roots."""
    changes = 0
    prev = None
    scale = denominator
    if cluster:
        denominator = scale**2
        candidates = [2*(denominator-k*k) for k in range(scale+1)]
        nodes = [-q for q in candidates] + candidates[::-1]
    else:
        nodes = range(-2*denominator,2*denominator+1)
    for a in nodes:
        if a in (-denominator, 0, denominator):
            continue
        u, v = 0, 1
        signs = []
        for j in range(1, n + 1):
            assert v
            signs.append(v > 0)
            u, v = v, a * v - denominator**2 * u
        if prev:
            changed = [i for i in range(n) if signs[i] != prev[i]]
            if any(i+1 in changed for i in changed):
                return False
            assert all(signs[i - 1] != signs[i + 1] for i in changed if i < n - 1)
            changes += int(n - 1 in changed)
        prev = signs
    assert changes == n - 1
    print(f'CL-F4 N={n} denominator={denominator} last-column changes={changes}')
    return True


def cyclic():
    # The tuple (0,i,j) denotes the values (1,zeta^i,zeta^j).
    tuples = [(0,i,j) for i,j in product(range(3),repeat=2)]
    keep = [a for a in tuples if all(a[(u+v)%3] == (a[u]+a[v])%3
                                   for u,v in product(range(3),repeat=2))]
    assert keep == [(0,0,0),(0,1,2),(0,2,1)]
    assert sum(abs(2)**2 for i in range(3)) == 4*3
    print('CL-F6 C3 nine norm-one candidates, three multiplicative, scaled principal fails norm')


def symmetric():
    group = list(permutations(range(3)))
    one = tuple(range(3))
    def mul(g,h):
        return tuple(g[h[i]] for i in one)
    inv = {g: next(h for h in group if mul(g,h)==one) for g in group}
    def chars(g):
        fixed = sum(g[i]==i for i in one)
        return (1, -1 if fixed==1 else 1, fixed-1)
    degrees = chars(one)
    allowed=[]
    for mask in product(range(2),repeat=3):
        a = {g: Fraction(sum(mask[i]*d*chars(inv[g])[i] for i,d in enumerate(degrees)),6)
             for g in group}
        z = {g: sum(a[h]*a[mul(inv[g],h)] for h in group) for g in group}
        assert all(z[g] == z[inv[g]] for g in group)
        for i,d in enumerate(degrees):
            rhs = sum(z[g]*(chars(g)[i]-d) for g in group)
            assert rhs == d*(mask[i]-mask[0])
        if all(t.denominator%2 for t in a.values()):
            allowed.append(mask)
            assert mask[0]==mask[1]
    assert allowed == [(0,0,0),(0,0,1),(1,1,0),(1,1,1)]
    print('CL-B2 S3 eight subsets, four admissible at 2, degree-two character separates')


if __name__ == '__main__':
    if len(sys.argv)==2:
        source_check(sys.argv[1])
    else:
        assert not sign_grid(32,32**2,False)
        print('CL-F4 coarse uniform test grid at N=32 fails to separate adjacent changes')
        for n in (4,8,12,20,32,60):
            # Cluster grid points near the endpoints via x = +/- 2 (1-t^2).
            assert sign_grid(n,n*n)
        cyclic()
        symmetric()
