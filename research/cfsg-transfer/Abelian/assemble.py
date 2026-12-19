"""Write the one-file manuscript to stdout. The source tree stays unchanged."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASTER = HERE / "abelian-sylow.tex"
INPUT = re.compile(r'\\input\{([^{}]+)\}%?\s*')

def expand():
    out = []
    chapters = 0
    for line in MASTER.read_text(encoding="utf-8").splitlines():
        ref = INPUT.fullmatch(line)
        if ref is None:
            if r'\input' in line:
                raise ValueError("Unexpected input syntax")
            out.append(line)
            continue
        name = ref.group(1)
        path = (HERE / (name + '.tex')).resolve()
        if not path.is_relative_to(HERE.parent):
            raise ValueError(name)
        body = path.read_text(encoding="utf-8")
        if r'\input' in body or r'\include{' in body:
            raise ValueError("Unexpected nested input: " + name)
        chapters += len(re.findall(r'^\\chapter(?:\[.*?\])?\{',body,flags=re.M))
        out.extend(body.splitlines())
    if chapters != 31:
        raise ValueError(f"{chapters} chapter headings")
    return "\n".join(out) + "\n"

if __name__ == '__main__':
    sys.stdout.buffer.write(expand().encode("utf-8"))
