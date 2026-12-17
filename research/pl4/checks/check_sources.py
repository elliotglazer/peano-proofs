#!/usr/bin/env python3
"""Check the PL4 method inventory and optional local copies. Python 3.9+.

This does not execute any source text, verify Lean or check the proof.
No Git, network, package or compiler access is required.
"""

from argparse import ArgumentParser
import csv
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODULES = ROOT / 'modules' if (ROOT / 'modules').is_dir() else ROOT
FIELDS = 'id repository revision path lines sha256 locations targets use'.split()
PINS = {
    'math': 'd8a83e95f2784780115951f4e26343f0de305676',
    'alpoge': '91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14',
    'peano': 'bd42e48ef8c78a8aea8e9dcbf97ba487e816ebf1',
}
EXPECTED = """F-bib F-corner F-disk F-grid F-integrate F-intro F-local F-pack
F-refs F-surgery F-sweep F-weight F-main
X-a X-ann X-arcs X-b X-bib X-c X-charge X-close X-d X-flag X-geometry X-head
X-history X-jets X-page X-param X-peripheral X-planar X-polygon X-positive
X-prelim X-refs X-sew X-vertical X-weight X-main
L01 L02 L03 L04 L05 L06 L07 L08 L09 L10 L11 S01 S02 S03 S04 A01 A02 P01""".split()


def require(ok, why):
    if not ok:
        raise ValueError(why)


def reject(why, test):
    try:
        test()
    except ValueError as err:
        require(str(err) == why, ("unexpected rejection", str(err)))
    else:
        raise ValueError("incorrect data accepted")


def path_ok(path):
    require(all(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9._-]*", s)
                for s in path.split("/")), "unsafe path")


def actual(base, path):
    path_ok(path)
    f = (base / path).resolve()
    require(base.resolve() in f.parents, "path outside designated source")
    return f


def locations(text, length):
    require(length > 0, "line count")
    if text == 'file':
        return 0
    parts = text.split(',')
    for item in parts:
        require(re.fullmatch(r'[1-9][0-9]*-[1-9][0-9]*', item), "range syntax")
        low, high = map(int, item.split('-'))
        require(1 <= low <= high <= length, "range")
    return len(parts)


def compare(payload, count, digest):
    require(sha256(payload).hexdigest() == digest, "SHA-256")
    require(len(payload.decode('utf8').splitlines()) == count, "line count")


def main():
    parser = ArgumentParser(description=__doc__)
    for name in PINS:
        parser.add_argument('--'+name, type=Path,
                            help='root of a local copy for byte comparison')
    sources = vars(parser.parse_args())

    labels = set()
    for name in MODULES.glob('*.tex'):
        if name.name == 'pl4.tex':
            continue
        labels.update(re.findall(r'\\label\{([^}]+)\}', name.read_text(encoding='utf8')))
    with (ROOT/'source-map.tsv').open(encoding='utf8', newline='') as f:
        records = csv.DictReader(f, delimiter='\t')
        require(records.fieldnames == FIELDS, 'headers')
        rows = list(records)
    require(sorted(r['id'] for r in rows) == sorted(EXPECTED), 'id coverage')
    seen = set()
    ranges, used = 0, set()
    checked = {name: 0 for name in PINS}
    for row in rows:
        require(set(row) == set(FIELDS) and all(row.values()), 'malformed row')
        source = row['repository']
        require(source in PINS and row['revision'] == PINS[source], 'revision')
        path = row['path']
        path_ok(path)
        require((source, path) not in seen, 'duplicate path')
        seen.add((source, path))
        n = int(row['lines'])
        ranges += locations(row['locations'], n)
        require(re.fullmatch(r'[0-9a-f]{64}', row['sha256']), 'malformed SHA-256')
        if row['targets'] != '-':
            for label in row['targets'].split(','):
                require(label in labels, 'missing target '+label)
                used.add(label)
        base = sources[source]
        if base is not None:
            payload = actual(base, path).read_bytes()
            compare(payload, n, row['sha256'])
            checked[source] += 1
    print("records", len(rows), "line ranges", ranges, "target labels", len(used))
    for source in PINS:
        if sources[source] is not None:
            print("matched", source, checked[source])
    reject("unsafe path", lambda: path_ok("missing/../outside"))
    reject("range", lambda: locations("1-7", 6))
    reject("range", lambda: locations("2-1", 6))
    reject("SHA-256", lambda: compare(b"a\n", 1, sha256(b"b\n").hexdigest()))
    reject("line count", lambda: compare(b"a\n", 2, sha256(b"a\n").hexdigest()))
    print("negative controls rejected")


if __name__ == "__main__":
    main()

