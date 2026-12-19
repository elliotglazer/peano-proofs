"""Index two pinned sources without running their code. Python 3.12, Git."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import re
import subprocess

GI = 'e8619b6f6d1ec3be87b79aa1de09359e856e51aa'
MA = '024b9e6b063e6f74f60025cf52f70a0578f1eca0'
ROOT = 'Workspace.Assembly.Main'
IMPORT = re.compile(r'^(?:(?:public|meta|private)\s+)*import\s+(?:all\s+)?([^\s]+)')
TOKENS = {
    'real': r'\b(?:Real|NNReal|ENNReal|Complex|RCLike|IsROrC|Continuous|IsCompact|Tendsto|IsClosed|Filter|Asymptotics|MeasureTheory)\b|ℝ|ℂ',
    'closure': r'\b(?:AlgebraicClosure|IsAlgClosed|IsSepClosed|SplittingField|IsSplittingField|IsAlgebraic|AlgebraicIndependent|IsIntegral|IsArtinian|IsNoetherian)\b',
    'recursion': r'\b(?:termination_by|decreasing_by|partial|unsafe|WellFounded|Acc|WellFoundedRelation|measure_wf|lex_wf|Nat\.find|Nat\.findGreatest)\b',
    'choice': r'\b(?:Zorn|zorn\w*|Classical\.choose|Classical\.choice|Classical\.epsilon|Nat\.sInf|sInf|sSup|Countable|Infinite|Ordinal|Cardinal)\b',
    'check': r'\b(?:sorryAx|admit|sorry|axiom|native_decide|run_tac|debug\.proofAsSorry|skipKernelTC)\b'
}
PATTERNS = {k: re.compile(p) for k, p in TOKENS.items()}


def strip(src):
    """Preserve line numbers. Lean nested comments, ordinary strings and line comments."""
    depth = 0
    quoted = False
    out = []
    for line in src.splitlines():
        i = 0
        acc = []
        while i < len(line):
            if quoted:
                if line[i] == '\\':
                    i += 2
                    continue
                if line[i] == '"':
                    quoted = False
            elif line.startswith('/-', i):
                acc.append(' ')
                depth += 1
                i += 2
                continue
            elif depth:
                if line.startswith('-/', i):
                    depth -= 1
                    i += 2
                    continue
            elif line.startswith('--', i):
                break
            elif line[i] == '"':
                quoted = True
                acc.append(' ')
            else:
                acc.append(line[i])
            i += 1
        out.append(''.join(acc))
    return out


def load(tree, rev, top):
    git = ['git', '--no-lazy-fetch', '-C', str(tree)]
    raw = subprocess.check_output(git + ['ls-tree', '-r', '-z', rev, '--', top])
    files = []
    for line in raw.split(b'\0'):
        if not line:
            continue
        meta, path = line.decode('utf8').split('\t', 1)
        if path.endswith('.lean'):
            mode, typ, oid = meta.split()
            if typ != 'blob' or mode != '100644':
                raise ValueError(path)
            files.append((path, oid))
    if not files:
        raise ValueError(top)
    stream = subprocess.Popen(git + ['cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        for path, oid in files:
            stream.stdin.write((oid + '\n').encode('ascii'))
            stream.stdin.flush()
            info = stream.stdout.readline().decode('ascii').split()
            if info[:2] != [oid, 'blob']:
                raise ValueError(info)
            buf = stream.stdout.read(int(info[2]))
            if len(buf) != int(info[2]) or stream.stdout.read(1) != b'\n':
                raise ValueError(path)
            yield path[:-5].replace('/', '.'), oid, buf
    finally:
        stream.stdin.close()
        if stream.wait() != 0:
            raise RuntimeError('cat-file failed')


def scan(gi, ma, folder):
    folder.mkdir(parents=True, exist_ok=False)
    imports = defaultdict(list)
    meta, hits = {}, {}
    for repo, pin, prefix in [(gi, GI, 'Workspace'), (ma, MA, 'Maroti')]:
        for name, oid, raw in load(repo, pin, prefix):
            code = strip(raw.decode('utf8'))
            meta[name] = oid, len(raw), len(code), sha256(raw).hexdigest()
            hits[name] = []
            for lineno, line in enumerate(code, 1):
                m = IMPORT.match(line.lstrip())
                if m:
                    imports[name].append(m.group(1))
                    continue
                for kind, pattern in PATTERNS.items():
                    for token in sorted({m.group(0) for m in pattern.finditer(line)}):
                        hits[name].append((lineno, kind, token))
    reach, todo = set(), [ROOT]
    while todo:
        here = todo.pop()
        if here not in reach:
            reach.add(here)
            for mod in imports[here]:
                if mod.startswith(('Workspace.', 'Maroti.')):
                    if mod not in meta:
                        raise KeyError((here, mod))
                    todo.append(mod)

    def save(name, rows):
        raw = ''.join('\t'.join(map(str, row))+'\n' for row in rows).encode('utf8')
        (folder/(name+'.tsv')).write_bytes(raw)
        print(name, raw.count(b'\n'), sha256(raw).hexdigest())

    save('sources', ((k, *meta[k], int(k in reach)) for k in sorted(meta)))
    save('imports', ((k, j) for k in sorted(reach) for j in imports[k]))
    save('events', ((k, *row) for k in sorted(reach) for row in hits[k]))
    for prefix in ('Workspace.', 'Maroti.'):
        block = sorted(k for k in reach if k.startswith(prefix))
        print(prefix, len(block), 'of', sum(k.startswith(prefix) for k in meta),
              'lines', sum(meta[k][2] for k in block))
        for kind in PATTERNS:
            count = Counter(row[2] for k in block for row in hits[k] if row[1] == kind)
            print(' ', kind, sum(count.values()), *(f'{k}:{v}' for k,v in sorted(count.items())))


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('gi', type=Path)
    p.add_argument('maroti', type=Path)
    p.add_argument('folder', type=Path)
    a = p.parse_args()
    scan(a.gi, a.maroti, a.folder)
