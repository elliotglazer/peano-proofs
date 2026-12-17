"""R32. Two separate dimension papers, including fixed certificate replays."""
from release_text import ROOT, RELEASE, apply_changes, compare, digest, replay, require
import re

H = ROOT / 'research/hn-dimension'
S = H / 'editor/six'
N = H / 'editor/nine'
U = H / 'inputs/uyar'
W = ROOT / 'verification/r32/changes'
PIN = {
    'harmonics.json':'f821934d5bdcbc3ad23c4be0e3212cf0d88da4b216a1fd209a2d1ac06b5ad14e',
    'record.json':'7eb5fea24aa9d011316a80be6042d9242eff58a803b859dba8fe5a98a7434abb',
    'independent.py':'1e430eaecf5802c9ab729d3695bad84ad5e2e1db02b56ab66305005cefd5ed39',
    'harmonic_check.py':'5db8f3f1691fc9c3ce1ff4ca493762661990c680194a9cb79b83fa66a4951434',
    'LICENSE-CODE':'6a0e2377289c131710aafb8a45f6b487c393bf97a425261bc1c23dd50a5b66de',
}


def plain(b):
    return [t.rstrip() for t in re.sub(rb'\\href\{https://[^}]+\}', b'', b).splitlines()]


def proof(t):
    return t.split(b'\\begin{thebibliography}', 1)[0]


def assembly():
    # Both audits compared against the Astra copy. Only five bibliography URLs move.
    flight = (ROOT/'releases/v1.22.0/hopflight.tex').read_bytes()
    peano = b'https://github.com/elliotglazer/peano-proofs/tree/public-v1.39.0/releases'
    astra = b'https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/'
    require(flight.count(peano) == 5 and peano not in proof(flight), 'rotation references')
    require(digest(flight.replace(peano, astra)) ==
            '55c1e0837e176bf8583ef21ba8a3b72701f992d186a48baf9cfeaf346c45e57f',
            'rotation article')
    print('Squarefree rotations: compared all but five bibliography addresses.')
    old = ROOT/'releases/v1.21.0/double.tex'
    new = apply_changes(old, H/'peano-six.patch')
    compare(new, RELEASE/'double.tex')
    require(plain(new) == plain((S/'double.tex').read_bytes()), 'Astra text')
    before, after = proof(old.read_bytes()), proof(new)
    require(before.split(b'\\section{Introduction}')[0] ==
            after.split(b'\\section{Introduction}')[0], 'title or abstract')
    add = (S/'cor18.tex').read_bytes()
    require(after.count(add)==1, 'insertion')
    head = before.index(b'\\begin{document}')
    claim = b'Section~\\ref{all} treats colour-labelled certificates in arbitrary dimension.'
    require(before.count(claim)==1 and head < before.index(claim), 'headline')
    added = b' Corollary~\\ref{dimension} gives a bound depending only on dimension and recovers Corollary~\\ref{five} in the plane.'
    require(before.replace(claim,claim+added).rstrip()==after.replace(add,b'').rstrip(),
            'unexpected revision before bibliography')
    nine = apply_changes(N/'nine.tex',W/'nine.patch')
    compare(nine, RELEASE/'nine.tex')
    require(nine[:4000]==(N/'nine.tex').read_bytes()[:4000],
            'nine introduction')
    print('Planar headline and earlier arguments retained. Separate nine-colour note assembled.')


def main():
    assembly()
    for f,h in PIN.items():
        require(digest((U/f).read_bytes()) == h,'external input ' + f)
        require(any(h+'  '+f in (path/'source.sha256').read_text().splitlines()
                    for path in [S,N]), 'missing source row ' + f)
    print('Two arrays, two implementations and copyright notice verified against upstream pins.')
    h, r = U/'harmonics.json', U/'record.json'
    for rec, q, folder in [(h,'7/50',S), (r,'1241/10000',N)]:
        replay(U,'harmonic_check.py',folder/'primary.txt',rec.name,q)
        replay(U,'independent.py',folder/'independent.txt',rec.name,q)
    for opt in [(),('-O',)]:
        replay(S,'verify_six.py','verified.txt',h,options=opt)
        replay(N,'check_nine.py','check.txt',r,options=opt)
    replay(S,'controls.py','controls.txt',h)
    replay(S,'dimension.py','dimension.txt')
    replay(H/'six-audit','support.py','support.txt',U)
    replay(N,'controls.py','controls.txt',U,'--compare')
    replay(N,'check_latitude_alt.py','latitude_alt.txt',r)
    for opt in [(),('-O',)]:
        replay(H/'uyar-analysis','check_latitude.py','check.txt',r,options=opt)
        replay(H/'uyar-analysis','challenge.py','challenge.txt',r,options=opt)
    for name in ('alternatives','dyadic'):
        replay(H/'uyar-analysis',name+'.py',name+'.txt')
    for label in ('short/check','editor/check','review/short-check/check_short',
                  'rank/check_dimension','review/check_cor18','review/check_simplex',
                  'review/eight-proof/verify_eight','review/eight-proof/controls'):
        f = H / label
        replay(f.parent, f.name+'.py', f.name+'.txt')
    print('Both exact certificate replays, dimension cases, extensions, variants and controls matched.')


if __name__ == '__main__':
    main()
