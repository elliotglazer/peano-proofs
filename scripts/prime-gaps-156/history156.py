"""Check the exact historical TeX drafts in memory, without applying a patch to a checkout."""
from pathlib import Path
from hashlib import sha256
import re

if not __debug__:
    raise RuntimeError("Assertions are required. Run without -O.")

BASE = Path(__file__).resolve().parents[2]/"research"/"prime-gaps-156"
DRAFTS = [
    ("first-assembly.tex", "95bb219d82aa2bec606a152bbc0cbb8589bc61315f46538c23d87b5062f3905a"),
    ("draft55.diff", "abfc6102b21e5e5964b3b5c14b6b48d7587fb1f9e468af9176da1d944e51fcc2"),
    ("draft57.diff", "c0bbc4549c3e66c861988e7db24d35e84abb68448d164e1a2973444f4899a738")]


def apply(old, delta):
    body = delta.splitlines(keepends=True)
    assert body[0].startswith(b'--- ') and body[1].startswith(b'+++ ')
    original = old.splitlines(keepends=True)
    i, j = 0, 2
    result = []
    while j < len(body):
        start, count, new, target = re.fullmatch(
            rb'@@ -(\d+),(\d+) \+(\d+),(\d+) @@\n', body[j]).groups()
        start, count, new, target = int(start)-1, int(count), int(new)-1, int(target)
        assert i <= start <= len(original)
        result.extend(original[i:start])
        assert len(result) == new
        i = start
        j += 1
        while j < len(body) and not body[j].startswith(b'@@ '):
            op, line = body[j][0:1], body[j][1:]
            assert op in (b' ', b'-', b'+')
            if op != b'+':
                assert original[i] == line
                i += 1
            if op != b'-':
                result.append(line)
            j += 1
        assert i == start+count and len(result) == new+target
    result.extend(original[i:])
    return b''.join(result)


def recover():
    data = None
    for name, pin in DRAFTS:
        raw = (BASE/"notes"/name).read_bytes()
        data = raw if data is None else apply(data, raw)
        assert sha256(data).hexdigest() == pin
        yield name, data


if __name__ == "__main__":
    for name, data in recover():
        print(name, "restored TeX", sha256(data).hexdigest())
