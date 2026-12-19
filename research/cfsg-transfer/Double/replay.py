"""Replay the bounded character, permutation and orbit checks from this tree."""
from pathlib import Path
from hashlib import sha256
import sys
import subprocess


def require(ok, why):
    if not ok:
        raise ValueError(why)


def replay(root, folder, command, expected):
    p = root / 'HighRank' / folder
    v = subprocess.run(command, cwd=p, check=True, stdout=subprocess.PIPE)
    actual = v.stdout.replace(b'\r\n', b'\n')
    saved = (p / expected).read_bytes().replace(b'\r\n', b'\n')
    require(actual == saved, (folder, expected, actual[:200], saved[:200]))
    print(folder, expected, sha256(saved).hexdigest(), flush=True)


def run(root, extra):
    for d, base in (('transfer', 'columns'), ('transfer', 'second'),
                    ('transfer', 'order'), ('transfer', 'ly'),
                    ('balance', 'mcl_local'), ('balance', 'mcl_glue'),
                    ('standard', 'ly_closure')):
        replay(root, d, [sys.executable, '-B', '-X', 'utf8', base+'.py'], base+'.txt')
    args = ['node', 'cosets.mjs', '../../Shared/catalogue_data/words.json']
    replay(root, 'transfer', args, 'cosets.txt')
    if extra:
        replay(root, 'transfer', args + ['7', 'action'], 'janko3.txt')


if __name__ == '__main__':
    require(sys.argv[1:] in ([], ['extra']), 'optional argument: extra')
    run(Path(__file__).resolve().parents[1], len(sys.argv)==2)
