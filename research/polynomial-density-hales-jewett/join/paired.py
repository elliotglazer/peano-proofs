"""Apply the three editorial changes to additive draft 06. Keep its line numbers."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

def assemble():
    where = Path(__file__).resolve().parent.parent / 'arithmetic'
    cmd = [sys.executable, '-I', '-B', str(where/'join.py')]
    old = subprocess.check_output(cmd)
    assert sha256(old).hexdigest() == '6c6c86c6c168895caab5bd5e8aa46bdcd6e55a4a3ba890cbecffd2fcc22771dd'
    assert old == (where/'drafts/06/paired.tex').read_bytes()
    assert subprocess.check_output(cmd+['--map']) == (where/'drafts/06/paired.tsv').read_bytes()
    new = old.decode('utf8').splitlines(keepends=True)
    for n, before, after in (
        (1031, 'suggested by HJ-H', r'suggested by \cite[\S50]{HJ-H}'),
        (1032, r'\S50 and the statistic of HJ-O Appendix G (source keys in PROJECT.md).',
               r'and the statistic of \cite[Appendix G]{HJ-O}.'),
        (1981, 'is empty too. Otherwise, from', 'is empty too. Indeed, from')):
        assert new[n-1].count(before) == 1
        new[n-1] = new[n-1].replace(before,after)
    return ''.join(new)

if __name__ == '__main__':
    assert __debug__
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    (out/'paired.tex').write_bytes(assemble().encode('utf8'))
