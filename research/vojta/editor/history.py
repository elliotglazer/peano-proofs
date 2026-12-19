"""Restore superseded texts for inspection, checking all input contexts and hashes."""
import csv
from hashlib import sha256
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NOTES = HERE / 'notes'
SOURCE = ROOT.parents[1] / 'releases' / 'vojta-v1.0.0' / 'vojta.tex'


def require(cond, what):
    if not cond:
        raise ValueError(what)


def digest(data):
    return sha256(data).hexdigest()


def patch(data, diff, reverse=False):
    lines = data.splitlines(True)
    stream = diff.splitlines(True)
    require(stream[0].startswith(b'--- ') and stream[1].startswith(b'+++ '), 'diff header')
    i, j, answer = 2, 0, []
    while i < len(stream):
        header = re.fullmatch(rb'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@[^\n]*\n', stream[i])
        require(header, ('hunk header', i, stream[i]))
        start, size, next_start, next_size = (int(v or b'1') for v in header.groups())
        if reverse:
            start, size, next_start, next_size = next_start, next_size, start, size
        start -= int(size != 0)
        next_start -= int(next_size != 0)
        require(j <= start <= len(lines), 'hunk position')
        answer.extend(lines[j:start])
        require(len(answer) == next_start, 'target position')
        j, i = start, i + 1
        while i < len(stream) and not stream[i].startswith(b'@@'):
            sign, body = stream[i][:1], stream[i][1:]
            require(sign in (b' ', b'-', b'+'), ('bad marker', i))
            if reverse:
                sign = {b'+': b'-', b'-': b'+'}.get(sign, sign)
            if sign != b'+':
                require(j < len(lines) and lines[j] == body, ('context mismatch', j, body))
                j += 1
            if sign != b'-':
                answer.append(body)
            i += 1
        require(j == start + size and len(answer) == next_start + next_size, 'hunk length')
    return b''.join(answer + lines[j:])


def modules(data):
    sections = re.split(rb'^% ==== ([A-Za-z0-9_\-/]+\.tex) ====\n', data, flags=re.M)
    require(len(sections) == 29 and not sections[0], 'module count')
    return {p.decode(): body.rstrip()+b'\n' for p, body in zip(sections[1::2], sections[2::2])}


def ancestors(current):
    versions = {'current': current}
    with (NOTES / '05-history.tsv').open(encoding='utf8', newline='') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            current = versions[row['input']]
            name = row['patch']
            old = current if name == '-' else patch(current, (NOTES / name).read_bytes())
            require(digest(old) == row['output_sha256'], row['output'])
            versions[row['output']] = old
    originals = {
        'arithmetic': ('recover-first', False, 'b423eff9fc9ac84625dedfa4c884eecdba57ea1a38bc0813c971800a271bef0c'),
        'contact': ('04-revisions', True, '5803072aafc302b826f2c25cd6f71132be69033c7aea5b4978d2b3c617622b5f'),
        'bridge': ('04-revisions', True, '3a4a32d16690f5dad35eb5c3f82294207f190ce3efdccdd1cbf56f06419f8a42'),
    }
    for directory, (name, reverse, checksum) in originals.items():
        base = ROOT / directory
        old = patch((base / (directory+'.tex')).read_bytes(),
                    (base / 'notes' / (name+'.patch')).read_bytes(), reverse)
        require(digest(old) == checksum, directory)
        versions[directory+'-first'] = old
    return versions


def restore(folder):
    texts = ancestors(SOURCE.read_bytes())
    folder.mkdir(parents=True, exist_ok=False)
    for key, data in texts.items():
        if key != 'current':
            (folder / (key+'.tex')).write_bytes(data)
            print(key, digest(data))
    for version in ('d0', 'r2', 'r3'):
        for name, data in modules(texts[version]).items():
            out = folder / version / name
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit("usage: history.py NEW_DIRECTORY")
    restore(Path(sys.argv[1]))
