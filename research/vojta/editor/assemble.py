"""Build the single-file Vojta manuscript from the mathematical sources."""
from pathlib import Path
import sys
import json

root = Path(__file__).resolve().parents[1]
sections = ('editor/preamble', 'editor/opening', 'editor/foundations',
            'arithmetic/arithmetic', 'contact/contact', 'editor/jacobian',
            'geometry/critical', 'bridge/projection', 'editor/volume',
            'bridge/bridge', 'geometry/geometry', 'editor/search',
            'editor/ordinary', 'editor/references')


def section(p):
    body = (root / (p + '.tex')).read_text(encoding='utf8')
    # Keep the reviewed fragments immutable. Each change applies only once.
    corrections = root / 'editor' / 'amendments.json'
    edits = json.loads(corrections.read_text(encoding='utf8'))
    if any(k not in sections for k in edits):
        raise ValueError('amendment refers to an unknown section')
    for issue, old, new in edits.get(p, ()):
        if not old or old == new or body.count(old) != 1:
            raise ValueError((p, issue, old))
        body = body.replace(old, new)
    return body


def assemble():
    pairs = [(p, section(p)) for p in sections]
    return ''.join('% ==== ' + p + '.tex ====\n' + body.rstrip() + '\n\n'
                   for p, body in pairs).rstrip() + '\n'


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: assemble.py output.tex')
    Path(sys.argv[1]).write_text(assemble(), encoding='utf8')
