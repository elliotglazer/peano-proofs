"""Exact, in-memory comparisons for single-file unified changes. Never opens diff paths."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RELEASE = ROOT / 'releases/v1.28.0'


def require(ok, why):
    if not ok:
        raise ValueError(why)


def digest(data):
    return sha256(data).hexdigest()


def exact(source, patch):
    """Input and result are bytes, including line endings. Context must match literally."""
    lines = patch.splitlines(keepends=True)
    require(len(lines) > 3 and lines[0].startswith(b'--- ') and
            lines[1].startswith(b'+++ ') and patch.endswith(b'\n'), 'single-file header')
    old = source.splitlines(keepends=True)
    i = 2
    at = 0
    result = []
    while i < len(lines):
        match = re.fullmatch(rb'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@[^\n]*\n', lines[i])
        require(match, 'missing hunk')
        x, u, y, v = [int(a or b'1') for a in match.groups()]
        start = x - int(u > 0)
        require(at <= start <= len(old) and u+v, 'hunk offset')
        result.extend(old[at:start])
        at = start
        previous = len(result)
        require(previous == y - int(v > 0), 'result offset')
        i += 1
        while i < len(lines) and not lines[i].startswith(b'@@ '):
            tok, body = lines[i][:1], lines[i][1:]
            require(tok in (b' ', b'-', b'+'), 'unexpected diff line')
            if tok != b'+':
                require(at < len(old) and old[at] == body, 'changed input')
                at += 1
            if tok != b'-':
                result.append(body)
            i += 1
        require(at-start == u and len(result)-previous == v, 'hunk length')
    return b''.join(result + old[at:])


def reject(expected, fn, *args):
    try:
        fn(*args)
    except ValueError as err:
        if str(err) == expected:
            return
        raise
    raise ValueError('negative test accepted: ' + expected)


def apply_changes(source_path, *patches):
    data = source_path.read_bytes()
    for p in patches:
        data = exact(data, p.read_bytes())
    return data


def compare(data, destination):
    require(data == destination.read_bytes(), 'different result for ' + destination.name)
    print(destination.relative_to(ROOT).as_posix(), digest(data))


def run_py(folder, script, *args, options=()):
    cmd = [sys.executable, '-B', '-I', '-X', 'utf8', *options, script, *args]
    return subprocess.check_output(cmd, cwd=folder, stderr=subprocess.STDOUT)


def replay(folder, script, output, *args, options=(), prefix=b''):
    data = prefix + run_py(folder, script, *args, options=options)
    compare(data, folder/output)


if __name__ == '__main__':
    p = b'--- a\n+++ b\n@@ -1 +1 @@\n-a\n+b\n'
    require(exact(b'a\n', p) == b'b\n', 'valid control')
    reject('changed input', exact, b'z\n', p)
    reject('hunk offset', exact, b'a\n', p.replace(b'-1 ', b'-4 '))
    reject('hunk length', exact, b'a\n', p.replace(b'+1 ', b'+1,2 '))
    reject('result offset', exact, b'a\n', p.replace(b'+1 ', b'+3 '))
    reject('unexpected diff line', exact, b'a\n', p.replace(b'+b\n', b'!b\n'))
    print('Exact-context controls passed, including five rejected changes.')
