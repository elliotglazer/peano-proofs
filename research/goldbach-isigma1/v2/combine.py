"""Produce an independent one-file TeX article. The extras are read at their pinned revisions."""
from pathlib import Path
from hashlib import sha256
import json
import sys

base = Path(__file__).resolve().parent
parts = ['components/preamble.tex','components/intro.tex','components/finite.tex',
         'extras/local/primitive-v2.tex','extras/range/large.tex',
         'components/return.tex','components/bib.tex']


def assemble(destination, extras):
    items = []
    data = {}
    def load(part):
        source = (extras / part[7:] if part.startswith("extras/") else base/part).read_bytes()
        data[part] = {'sha256': sha256(source).hexdigest(), 'lines': []}
        return source.decode('utf-8').splitlines()
    def stage(part, rows, first=1):
        items.append("% ---- " + part + " ---- " + str(first))
        start = len(items)+1
        items.extend(rows)
        data[part]['lines'].append([first, start, len(items)])
    slot = "% ---- gamma.tex ----"
    for part in parts:
        lines = load(part)
        if part.endswith("primitive-v2.tex"):
            if lines.count(slot) != 1:
                raise ValueError("gamma slot")
            i = lines.index(slot)
            stage(part, lines[:i])
            gamma = "extras/range/gamma.tex"
            stage(gamma, load(gamma))
            stage(part, lines[i+1:], i+2)
        else:
            stage(part, lines)
        items.append('')
    destination.mkdir(parents=True, exist_ok=True)
    result = "\n".join(items).encode('utf-8')
    (destination/"goldbach-isigma1.tex").write_bytes(result)
    (destination/"components.json").write_text(json.dumps(data,indent=2)+"\n", encoding="utf-8")
    print(len(items)-1, 'lines', sha256(result).hexdigest())


if __name__ == '__main__':
    assemble(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv)>2 else base.parent/"extras")
