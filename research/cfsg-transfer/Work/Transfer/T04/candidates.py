"""Read-only search aid for representation and character consumers.
Supply the pinned bare Git pack and the matching git ls-tree -r inventory.
No Lean source is executed or written. Output lists lexical candidates only.
"""
from collections import defaultdict
from pathlib import Path
import subprocess
import sys
import threading

PIN = 'a41915e0ff87cecea74bdae2913db9b498a39c90'

MARKERS = {
    'C': 'ℂ Complex. Complex) Complex] Complex, IsROrC RCLike',
    'R': 'ℝ Real. NormedSpace InnerProductSpace MeasureTheory',
    'B': 'BlocksI BlocksC BlocksB BlocksA BlocksP BlocksV BlocksM BlocksD PrincipalBlock principalBlock Principal2Block principal2Block BrauerCharacter BrauerMap BrauerBlock',
    'F': 'FrobeniusKernel frobeniusKernel frobenius_kernel frobeniusKernel FrobeniusComplement IsFrobenius FrobeniusPair',
    'Z': 'ZStar zStar Zstar zstar z_star Z_star',
    'T': 'CharacterTheory ClassFun IrrChar IrrRep irrChar IrreducibleCharacter FDRep VirtualChar IsCharacter CharacterTable charInner GeneralizedChar ordinaryCharacter BrauerInduction .character',
    'D': 'Representation ModuleCat SimpleModule IsIrreducible Maschke Clifford ProjectiveRep HallHigman',
    'Q': 'IsAlgClosed AlgebraicClosure IsSepClosed IsSplittingField FiniteDimensional.finrank',
    'P': 'Padic WittVector Cyclotomic IsIntegralClosure RingOfIntegers NumberField GalRing',
}
MARKERS = {tag: tuple(w.encode() for w in ws.split()) for tag, ws in MARKERS.items()}


def catalog(tsv):
    blobs = defaultdict(list)
    for row in Path(tsv).read_text('utf8').splitlines():
        if row.endswith('.lean'):
            desc, path = row.split('\t', 1)
            if path.startswith(('CFSG/FeitThompson/', 'Certificates/')):
                continue
            blobs[desc.split()[2].encode()].append(path[:-5])
    return blobs


def source_stream(repo, blobs):
    args = ['git', '--no-lazy-fetch', '-C', repo, 'cat-file', '--batch', '--buffer']
    with subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        def send():
            for sha in blobs:
                proc.stdin.write(sha+b'\n')
            proc.stdin.close()
        thread = threading.Thread(target=send)
        thread.start()
        for sha in blobs:
            head = proc.stdout.readline().split()
            if head[:2] != [sha, b'blob']:
                raise ValueError(head)
            data = proc.stdout.read(int(head[2]))
            if proc.stdout.read(1) != b'\n':
                raise EOFError()
            for path in blobs[sha]:
                yield path, data
        thread.join()
        if proc.wait():
            raise OSError('git cat-file failed')


def audit(repo, tsv):
    blobs = catalog(tsv)
    imports, hits = {}, {}
    count = 0
    for path, data in source_stream(repo, blobs):
        count += 1
        # Import relations and token occurrences overcount genuine dependencies.
        lines = data.splitlines()
        imps = []
        cut = 0
        for i, line in enumerate(lines):
            if b'import ' in line:
                tail = line.partition(b'import ')[2].split()
                if tail:
                    imps.append(tail[0].decode().replace('.', '/'))
                    cut = i + 1
            elif i > cut + 40:
                break
        imports[path] = imps
        body = b'\n'.join(lines[cut:])
        flags = ''.join(k for k, words in MARKERS.items() if any(w in body for w in words))
        if flags:
            hits[path] = flags
    starts = [p for p in imports if p in {'CFSG/Assembly/'+str(x) for x in [
        'Disconnected', 'Dichotomy', 'ComponentType',
        'Quasithin', 'RankThreeEven', 'LargeEven'
    ]}]
    def closure(todo):
        seen = set()
        while todo:
            p = todo.pop()
            if p in seen:
                continue
            seen.add(p)
            todo.extend(imports.get(p, ()))
        return seen
    covered = closure(['CFSG/Statement'])
    partial = closure(starts.copy())
    print('#', PIN, count, len(hits), 'candidates', *starts)
    for path in sorted(hits):
        flag = '+' if path in partial else '*' if path in covered else '-'
        print(flag + hits[path], path.removeprefix('CFSG/'))


if __name__ == '__main__':
    audit(*sys.argv[1:])
