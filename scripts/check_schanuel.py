"""Offline integrity and example checks. Optional external source-range audit.

This never fetches data and does not use any publication as a theorem.
Run from an unmodified LF checkout. Python 3.9 or later, standard library.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from contextlib import redirect_stdout
from urllib.parse import unquote
from io import StringIO
import argparse
import csv
import json
import re
import subprocess
import sys

import schanuel_examples


ROOT = Path(__file__).resolve().parents[1]
VERSION = 'v1.23.0'
PAPER = ROOT / 'releases' / VERSION
HISTORY = ROOT / 'research/primitive-schanuel'
CHECK = ROOT / 'verification/schanuel'
MATH = 'd8a83e95f2784780115951f4e26343f0de305676'
ASTRA = 'f85acaa66a368c350b9083ea1793fdc5fc294115'
PS1 = '32a2feb5895c77649b649b1be6ef6610955c7b09'
PS2 = '4b57f3a1b4334495260de6f12bda8d1189d66da2'
PE = '1d4c0854835eacb458aa5f01630d1bd87c7d8577'
DIGEST = '7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7'
PREFIX = 'https://github.com/openai/math/blob/' + MATH + '/'


def require(value, label):
    if not value:
        raise ValueError(label)


def digest(data):
    return sha256(data).hexdigest()


def hashed_file(root, name, expected):
    require(re.fullmatch(r'[A-Za-z0-9_./-]+', name) and '..' not in name and
            not name.startswith('/'), 'unsafe path')
    path = root / name
    data = path.read_bytes()
    require(digest(data) == expected, 'hash: ' + name)
    return data


def check_inventory():
    record = json.loads((ROOT / 'verification/schanuel-files.json').read_bytes())
    require(record['version'] == VERSION, 'version')
    items = record['files']
    for name in ('README.md', 'PROJECT.md', 'verification/schanuel.md',
                 'verification/schanuel/components.json', 'scripts/check_schanuel.py',
                 'scripts/schanuel_examples.py', 'research/primitive-schanuel/RESEARCH.md',
                 'research/primitive-schanuel/history/ps0.tex',
                 'releases/'+VERSION+'/schanuel.tex', 'releases/'+VERSION+'/schanuel.pdf'):
        require(name in items, 'manifest omits ' + name)
    for name, value in items.items():
        hashed_file(ROOT, name, value)
    for folder in (CHECK, HISTORY):
        for path in folder.rglob('*'):
            if path.is_file() and path.suffix in {'.md', '.tex', '.json', '.txt', '.tsv'}:
                require(path.relative_to(ROOT).as_posix() in items, 'unbound record: '+path.name)
    print('PS manifest:', len(items), 'entries checked')


def check_tex(tex):
    require(tex.count(r'\begin{document}') == tex.count(r'\end{document}') == 1, 'envelope')
    labels = Counter(re.findall(r'\\label\{([^}]+)\}', tex))
    refs = re.findall(r'\\(?:eq)?ref\{([^}]+)\}', tex)
    require(all(v == 1 for v in labels.values()), 'duplicate label')
    require(set(refs) <= set(labels), 'unknown label')
    cites = set()
    for c in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}', tex):
        cites.update(x.strip() for x in c.split(','))
    bib = set(re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}', tex))
    require(cites == bib, 'bibliography mismatch')
    require(not re.search(r'\\(?:input|include|includegraphics|write18)\b', tex),
            'external TeX input')
    return len(labels), len(refs), len(bib)


def check_components(data, rows, out=None):
    starts = list(re.finditer(rb'^% ===== ([a-z]+\.tex) =====\n', data, re.M))
    require([m[1].decode() for m in starts] == [row['file'] for row in rows], 'component list')
    for i, (entry, row) in enumerate(zip(starts, rows)):
        until = starts[i+1].start() if i+1 < len(starts) else len(data)
        part = data[entry.end():until]
        part = re.sub(rb'\\(?:begin|end)\{document\}\s*$', b'', part)
        raw = part.rstrip()
        start = data.count(b'\n', 0, entry.end()) + 1
        end = start + raw.count(b'\n')
        require([start, end] == row['lines'], 'line bounds: '+row['file'])
        require(digest(raw + b'\n') == row['one_lf'], 'component: '+row['file'])
        full = raw + b'\n'*row['final_lfs']
        require(digest(full) == row['original'], 'source: '+row['file'])
        if out is not None:
            # Only write the basename from the matched lowercase section marker.
            with (out / row['file']).open('xb') as f:
                f.write(full)


def check_pdf(pdf):
    require(pdf.startswith(b'%PDF-') and b'%%EOF' in pdf[-64:], 'PDF envelope')


def require_rejection(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError('negative control accepted')


def article(out=None):
    data = (PAPER / 'schanuel.tex').read_bytes()
    require(b'\r' not in data, 'expected LF in article')
    tex = data.decode()
    labels, refs, sources = check_tex(tex)
    components = json.loads((CHECK / 'components.json').read_bytes())
    if out is not None:
        out.mkdir(exist_ok=False)
    check_components(data, components, out)
    pdf = (PAPER / 'schanuel.pdf').read_bytes()
    check_pdf(pdf)
    print('article:', len(components), 'parts,', labels, 'labels,', refs,
          'references,', sources, 'bibliography entries')
    require_rejection(check_tex, tex + r'\ref{PS-unknown}')
    require_rejection(check_tex, tex + r'\label{th:main}')
    require_rejection(check_tex, tex + r'\cite{PS-unknown}')
    require_rejection(check_components, data.replace(b'Peano', b'Peanx', 1), components)
    require_rejection(check_pdf, pdf[:100])
    print('article: 5 invalid inputs rejected')


def links():
    count = 0
    paths = [CHECK.with_suffix('.md')] + list(CHECK.glob('*.md')) + list(HISTORY.rglob('*.md'))
    for path in paths:
        data = path.read_text(encoding='utf8')
        # The mathematical expression [K:Q](n+1) is not a Markdown link.
        data = re.sub(r'\$\$[\s\S]*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$', '', data)
        for loc in re.findall(r'\]\(([^ )\n]+)\)', data):
            if re.match(r'https?://|#', loc):
                continue
            p = (path.parent / unquote(loc.split('#', 1)[0])).resolve()
            require(ROOT in p.parents and p.exists(), 'link in '+path.name+' to '+loc)
            count += 1
    print('PS records:', count, 'relative paths checked (anchors excluded)')


def examples():
    result = StringIO()
    with redirect_stdout(result):
        schanuel_examples.main()
    require(result.getvalue().encode() == (CHECK / 'examples.txt').read_bytes(), 'example output')
    print(result.getvalue(), end='')


def range_at(data, tag):
    m = re.fullmatch(r'L(\d+)(?:-L(\d+))?', tag)
    require(m, 'line fragment')
    lo, hi = int(m[1]), int(m[2] or m[1])
    lines = data.decode().rstrip('\n').split('\n')
    require(1 <= lo <= hi <= len(lines) and any(s.strip() for s in lines[lo-1:hi]), 'line range')


def provenance(astra, math_root, pdf_links):
    # astra is the exponential-graph subdirectory of the indicated checkout.
    files = {}
    for line in (astra / 'SHA256SUMS').read_text(encoding='utf8').splitlines():
        value, name = line.split('  ', 1)
        require(name not in files, 'duplicate Astra entry')
        files[name] = value
        hashed_file(astra, name, value)
    require(files['manuscript/exponential-graph.tex'] == DIGEST and len(files) == 315,
            'expected Astra v30')
    text = (astra / 'manuscript/exponential-graph.tex').read_text(encoding='utf8').splitlines()
    require('2\\uparrow\\uparrow 6' in text[196], 'Astra constant')
    require(r'\label{finsc}' in text[202], 'Astra statement')
    with (astra / 'verification/lean/RANGES.tsv').open(encoding='utf8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    sources, urls = {}, set()
    for row in rows:
        url = row['url']
        require(url.startswith(PREFIX), 'pin')
        name, fragment = url[len(PREFIX):].split('#')
        if name not in sources:
            sources[name] = hashed_file(math_root, name, row['file-sha256'])
        require(digest(sources[name]) == row['file-sha256'], 'changed source')
        require(fragment in text[int(row['line'])-1], 'range not cited')
        range_at(sources[name], fragment)
        urls.add(url)
    require((len(rows), len(sources), len(urls)) == (343, 128, 329), 'range counts')
    require_rejection(range_at, next(iter(sources.values())), 'L1-L99999999')
    print('Astra v30: 315 manifest entries, 343 ranges, 128 sources, 329 URLs')
    if pdf_links:
        pdf = astra / 'manuscript/exponential-graph.pdf'
        report = subprocess.check_output(['pdfinfo', '-url', str(pdf)], text=True)
        actual = {s.split()[-1] for s in report.splitlines() if PREFIX in s and '#L' in s}
        require(actual == urls, 'Astra PDF URLs')
        print('Astra PDF: 329 distinct source URLs matched')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--astra', type=Path, help='exponential-graph directory in Astra release')
    ap.add_argument('--math', type=Path, help='OpenAI mathematics checkout')
    ap.add_argument('--pdf-links', action='store_true', help='also check Astra links with pdfinfo')
    ap.add_argument('--extract', type=Path, help='create a new directory with the reviewed section sources')
    options = ap.parse_args()
    if bool(options.astra) != bool(options.math) or (options.pdf_links and not options.astra):
        ap.error('external checks require both --astra and --math')
    check_inventory()
    article(options.extract)
    links()
    examples()
    if options.astra:
        provenance(options.astra, options.math, options.pdf_links)
    print('Checks passed. These checks do not verify the mathematical proof.')


if __name__ == '__main__':
    main()
