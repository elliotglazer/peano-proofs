"""Reconstruct the three superseded files for comparison, without execution."""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import sys

import readings


FOLDER = readings.ROOT/readings.DIR/'eightyseven/ready'


def previous(name, record):
    p = FOLDER/name
    reviewed = readings.original(p, p.read_text(encoding='utf8').encode())
    if sha256(reviewed).hexdigest()!=record['corrected']:
        raise ValueError(name)
    lines = reviewed.decode().splitlines(keepends=True)
    for i, j, replacement in reversed(record['edits']):
        lines[i:j] = replacement
    out = ''.join(lines).encode()
    if sha256(out).hexdigest()!=record['superseded']:
        raise ValueError(name)
    return out


def main():
    record = json.loads(Path(__file__).with_name('earlier.json').read_text(encoding='utf8'))
    parser = argparse.ArgumentParser()
    parser.add_argument('--show',choices=('order87.tex','verify87.py','verify87.txt'))
    args = parser.parse_args()
    for name in ('order87.tex','verify87.py','verify87.txt'):
        data = previous(name,record[name])
        if args.show==name:
            sys.stdout.buffer.write(data)
    if not args.show:
        print('Three superseded files reconstructed in memory. Digests agree.')


if __name__ == '__main__':
    main()
