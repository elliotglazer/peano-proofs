"""Assemble the conditional arity paper and identify its exact inputs."""
from hashlib import sha256
from pathlib import Path
import re
import sys

inputs = [
    'arity/preamble.tex', 'arity-join/opening.tex',
    'arithmetic/probability.tex', 'arity/compact.tex',
    'ramsey/ordered.tex', 'ramsey/translations.tex', 'arity/unary.tex',
    'arity/prefix.tex', 'arity/classes.tex', 'arity/markers.tex',
    'diagonal/projection.tex', 'diagonal/diagonal.tex',
    'matches/transport.tex', 'matches/packets.tex', 'unit-lines/unit-lines.tex',
    'leaves/split.tex', 'leaves/amplify.tex', 'common-group/return.tex',
    'arity-join/closing.tex'
]

def assemble(base, destination):
    combined = []
    digests = []
    locations = []
    line = 1
    for filename in inputs:
        raw = (base / filename).read_bytes()
        digests.append(f'{sha256(raw).hexdigest()}  {filename}\n')
        module = raw.decode('utf8').rstrip() + '\n\n'
        length = module.count('\n')
        locations.append(f'{line:5d} {line+length-2:5d}   {filename}\n')
        line += length
        combined.append(module)
    body = ''.join(combined).rstrip() + '\n'
    labels = re.findall(r'\\label\{([^}]+)\}', body)
    refs = re.findall(r'\\(?:eq)?ref\{([^}]+)\}', body)
    bad = sorted(set(refs) - set(labels))
    dup = sorted(k for k in set(labels) if labels.count(k) > 1)
    result = destination / 'arity-pa.tex'
    destination.mkdir(exist_ok=True, parents=True)
    result.write_text(body, encoding='utf8')
    (destination / 'MODULES.sha256').write_text(''.join(digests), encoding='utf8')
    (destination / 'MODULES.lines').write_text(''.join(locations), encoding='utf8')
    status = (f'{sha256(result.read_bytes()).hexdigest()}  arity-pa.tex\n'
              f'{len(labels)} labels, {len(refs)} references\n'
              f'undefined {bad!r}\nduplicate {dup!r}\n')
    (destination / 'ASSEMBLY.txt').write_text(status, encoding='utf8')
    print(status, end='')
    if bad or dup:
        raise SystemExit(1)

if __name__ == '__main__':
    base = Path(__file__).resolve().parents[1]
    target = Path(sys.argv[1]) if len(sys.argv)>1 else Path('build')
    assemble(base, target)
