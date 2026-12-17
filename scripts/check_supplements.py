"""Checks of the prime-gap and three-exponential abc supplements. Standard library only."""
import sys
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import re
import runpy

from release_text import ROOT, require


def guard(event, args):
    if event in ('os.system', 'os.exec', 'os.spawn', 'os.posix_spawn', 'subprocess.Popen',
                 'socket.connect', 'socket.getaddrinfo', 'os.startfile'):
        raise RuntimeError('unexpected external operation ' + event)


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def main():
    require(__debug__ and sys.version_info >= (3, 11), 'need Python 3.11+ with assertions')
    sys.addaudithook(guard)
    path = ROOT/'research/abc-three/followup/checks'
    with redirect_stdout(StringIO()) as output:
        runpy.run_path(str(path/'examples.py'), run_name='__main__')
    require(output.getvalue() == (path/'examples.txt').read_text(encoding='utf8'), 'abc examples')
    print('Three-exponential abc examples matched. No inference of a three-exponential bound.')
    area = ROOT/'research/prime-gaps-156'
    pg = ROOT/'research/history/editions/pg156'
    previous = re.findall(r'^\| \[(W\d+)\]\([^)]+\) \| `([0-9a-f]{64})` \| [^\n]*?PDF SHA-256 `([0-9a-f]{64})`',
                          (area/'REVIEW.md').read_text(encoding='utf8'), re.M)
    require([k for k, _, _ in previous] == ['W60','W95','W103','W116','W256'], 'working versions')
    for k, source, pdf in previous:
        for ext, h in [('.tex', source), ('.pdf', pdf)]:
            require(digest(pg/k/('prime-gaps-156-pa'+ext)) == h, 'historical PG156 source or paper')
    print('Five early prime-gap manuscripts and PDFs matched all ten recorded hashes.')
    folder = ROOT/'scripts/prime-gaps-156'
    sys.path.insert(0, str(folder))
    try:
        import verify156
        count = verify156.hashes()
        h = verify156.verify(None)
        require(verify156.hashes() == count and h == digest(area/'offline-output.txt'), 'offline comparison')
    finally:
        sys.path.pop(0)
    print('PG156 verified', count, 'files, negative controls and offline arithmetic from saved enclosures.')
    print('Offline output SHA-256', h)
    print('No external program or interval regeneration.')


if __name__ == '__main__':
    main()
