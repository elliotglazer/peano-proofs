"""Cross-check public paper, note, page and link inventories. Standard library."""
from collections import Counter
import csv
from functools import lru_cache
import gzip
from hashlib import sha256
import posixpath
import re
import sys
from urllib.parse import unquote

from protocol_a import MANIFEST, ROOT, VERSION, files
from release_text import require, reject

LOC = 'verification/public/'
GIT = 'https://github.com/elliotglazer/peano-proofs'
RAW = 'https://raw.githubusercontent.com/elliotglazer/peano-proofs'
LINK = re.compile(r'\]\(([^()\s]+)\)')
# Instances of f[x](y) and related mathematical expressions in the papers.
VARIABLES = {"-1", "5", "E'", "X", "Z", "n+1", "u^{-1}y", "v", "x", "y", "z", "z-w", "a,a'"}


def text(key):
    return (ROOT/key).read_text(encoding='utf8')


def table(name):
    with (ROOT/LOC/(name+'.tsv')).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(b):
    return sha256(b).hexdigest()


@lru_cache(None)
def headings(path):
    s = text(path)
    result = {re.sub(r'[^\w\- ]', '', t.lstrip('#').lower()).strip().replace(' ', '-')
              for t in s.splitlines() if t.startswith('#')}
    return result | set(re.findall(r'(?:id|name)="([^"]+)"', s))


@lru_cache(None)
def count_lines(path):
    return len((ROOT/path).read_bytes().splitlines())


def target(doc, uri, paths, pages):
    base = posixpath.dirname(doc)
    if uri in (GIT, GIT+'/'):
        return True
    if uri.startswith((GIT+'/', RAW+'/')):
        for prefix in [GIT+'/tree/', GIT+'/blob/', RAW+'/']:
            if uri.startswith(prefix+VERSION+'/'):
                uri = uri[len(prefix+VERSION+'/'):]
                base = ''
                break
        else:
            raise ValueError('wrong edition')
    elif uri.startswith(('https://', 'http://', 'mailto:')):
        return False
    raw, _, frag = unquote(uri).partition('#')
    name = posixpath.normpath(posixpath.join(base, raw)) if raw else doc
    require(name in paths, 'missing destination ' + name)
    if not frag:
        return True
    if re.fullmatch(r'L\d+(?:-L?\d+)?', frag):
        lines = list(map(int, re.findall(r'\d+', frag)))
        require(1 <= lines[0] <= lines[-1] <= count_lines(name), 'line range ' + name)
    elif name in pages:
        require(re.fullmatch(r'page=[0-9]+', frag) and
                1 <= int(frag[5:]) <= pages[name], 'page range ' + name)
    else:
        require(name.endswith('.md') and frag in headings(name), 'anchor ' + name + '#' + frag)
    return True


def system_table(keys, rows, pages):
    counts = Counter(row['primary'] for row in rows if row['edition'] == 'current')
    require(counts == {'PA':36, 'IΣ₁':3, 'PA supplement':4, 'ACA₀':25, 'Other':18}, 'scope totals')
    require(sum(int(r['pages']) for r in rows if r['edition'] == 'current') == 4109, 'pages in use')
    require(len(rows) == 88 and {r['path'] for r in rows} == keys, 'paper keys')
    guide = text('STRENGTH.md')
    index = text('verification/papers.md')
    articles = re.findall(r'^\| \[(.*?)\]\(\.\./(releases/[^)]+\.pdf)\) \| \[TeX\]\(\.\./([^)]+)\) \| (\d+) \| (.*) \|$', index, re.M)
    require(len(articles) == len(rows), 'article register')
    by_path = {pdf: (name, source, int(n), entry) for name, pdf, source, n, entry in articles}
    require(set(by_path) == keys, 'article list')
    for row in rows:
        k = row['path']
        name, tex, n, entry = by_path[k]
        require(tex == k[:-3]+'tex' and row['title'] == name, 'source pair')
        require(pages[k] == int(row['pages']) == n, 'article pages')
        require(']('+k+')' in guide and ']('+tex+')' in guide, 'system index')
        require('['+row['entry']+'](' in entry and ']('+row['record']+')' in guide, 'application')
    require({r['path'] for r in rows if r['edition'] == 'earlier'} ==
            {'releases/v1.21.0/double.pdf','releases/v1.23.0/schanuel.pdf'}, 'earlier editions')
    require({r['path'].split('/')[-1] for r in rows if r['primary'] == 'IΣ₁'} ==
            {'erh-isigma1.pdf','schanuel-isigma1.pdf','goldbach-isigma1.pdf'}, 'induction claims')


def catalogue(keys, rows):
    require(len(rows) == len(set(rows)) == len(keys) == 1429, 'research count')
    require(keys == set(rows), 'research documents')


def paper_sources(keys, paths, pages):
    pat = re.compile(rb'https://github\.com/elliotglazer/peano-proofs/(?:tree|blob|commit)/[a-zA-Z0-9./%_+\-]+(?:#[a-zA-Z0-9.:=_\-]+)?')
    rows = table('article-texts')
    require(len(rows) == len(keys) and {r['path'] for r in rows} ==
            {k[:-3]+'tex' for k in keys}, 'article source coverage')
    links = 0
    for row in rows:
        k = row['path']
        data = (ROOT/k).read_bytes()
        require(digest(data) == row['edition_sha256'], 'article source ' + k)
        require(digest(pat.sub(b'PUBLIC-REFERENCE', data)) == row['masked_sha256'], 'article prose ' + k)
        found = pat.findall(data)
        require(len(found) == int(row['links']), 'link count ' + k)
        for uri in found:
            require(target(k, uri.decode('ascii'), paths, pages), 'article target ' + k)
        links += len(found)
    require(links == 227, 'source addresses')
    print('88 TeX digests, 88 digests masking project URLs and 227 source destinations agreed.')


def paths_and_pages(names):
    paths = {'.', MANIFEST} | names
    for key in names:
        while '/' in key:
            key = key.rsplit('/', 1)[0]
            if key in paths:
                break
            paths.add(key)
    rows = table('page-images')
    pages = {r['path']: int(r['pages']) for r in rows}
    require(len(rows) == len(pages) == 278 and sum(pages.values()) == 12972, 'print inventory')
    require(set(pages) == {k for k in names if k.endswith(('.pdf', '.pdf.gz'))}, 'PDF files')
    for r in rows:
        k = r['path']
        b = (ROOT/k).read_bytes()
        if k.endswith('.gz'):
            b = gzip.decompress(b)
        require(digest(b) == r['public_sha256'] and b.startswith(b'%PDF-'), 'print digest ' + k)
        require(re.fullmatch(r'[0-9a-f]{64}', r['rgb_sha256']), 'raster record')
    links = table('pdf-targets')
    require(len(links) == 589 and Counter(r['paper'] for r in links) ==
            Counter({r['path']: int(r['retargeted']) for r in rows}), 'PDF targets')
    for r in links:
        require(1 <= int(r['page']) <= pages[r['paper']], 'source page')
        require(target(r['paper'], r['target'], paths, pages), 'PDF target')
    return paths, pages


def links(paths, pages):
    total = 0
    errors = []
    for k in sorted(paths):
        if not k.endswith('.md'):
            continue
        for match in LINK.finditer(text(k)):
            uri = match[1]
            if uri in VARIABLES or (k.endswith('/bridge-energy/conditioning.md') and uri in ('a', "a'")):
                continue
            try:
                total += target(k, uri, paths, pages)
            except (ValueError, OSError) as e:
                errors.append((k, uri, str(e)))
    if errors:
        for entry in errors[:15]:
            print(*entry)
        raise ValueError(str(len(errors)) + ' unresolved links')
    return total


def copies(rows, names):
    require(len(rows) == 480, 'reading copies')
    seen = set()
    for r in rows:
        pair = r['edition'], r['source_path']
        require(pair not in seen, 'repeated reading')
        seen.add(pair)
        p = r['edition_path']
        require(p in names and digest((ROOT/p).read_bytes()) == r['edition_sha256'], 'reading ' + p)


def main():
    require(__debug__ and sys.version_info >= (3, 11), 'need Python 3.11+ with assertions')
    names = set(files())
    paths, pages = paths_and_pages(names)
    keys = {k for k in pages if k.startswith('releases/')}
    require({k for k in names if k.startswith('releases/') and k.endswith('.tex')} ==
            {k[:-3]+'tex' for k in keys}, 'TeX files')
    require(sum(pages[k] for k in keys) == 4415, 'total pages')
    rows = table('paper-systems')
    system_table(keys, rows, pages)
    paper_sources(keys, paths, pages)
    reject('pages in use', system_table, keys, [dict(rows[0], pages='0')]+rows[1:], pages)
    reject('paper keys', system_table, keys, rows[:-1] + [rows[-2]], pages)
    reject('application', system_table, keys, [dict(rows[0], entry='absent')]+rows[1:], pages)
    print('86 current papers with 4109 pages. Two earlier editions. 88 PDF and TeX pairs, 4415 pages.')
    notes = {k for k in names if k.startswith('research/') and k.endswith('.md')}
    origin_text = text('verification/origins.md')
    links_in_register = re.findall(r'^\| \[[^\]]+\]\(\.\./(research/[^#)]+\.md)\) \|',
                                   origin_text, re.M)
    contributions = re.findall(r'^\| \[[^\]]+\]\(\.\./research/308-followup-2026-12-14\.md#([^)]+)\) \|',
                               origin_text, re.M)
    require(len(set(contributions)) == len(contributions) == 32, 'Smith-Toda contributions')
    catalogue(notes, links_in_register)
    reject('research documents', catalogue, (notes-{links_in_register[0]}) | {'research/nonexistent.md'}, links_in_register)
    print('1429 research notes and guides. 278 PDFs, 12972 pages including working and historical papers.')
    copies(table('readings'), names)
    versions = table('working-versions')
    require(len(versions) == len({r['source_sha256'] for r in versions}) == 123
            and len({r['path'] for r in versions}) == 76
            and sum(r['reading_path'].startswith('research/history/editions/versions/') for r in versions) == 99,
            'earlier working versions')
    for row in versions:
        k = row['reading_path']
        require(k in names and digest((ROOT/k).read_bytes()) == row['edition_sha256'], 'earlier working file ' + k)
    print('123 earlier working versions under 76 filenames. 99 additional readings, 24 existing copies.')
    for row in table('changes'):
        k = row['path']
        require(k in names and digest((ROOT/k).read_bytes()) == row['edition_sha256'], 'copy ' + k)
    total = links(paths, pages)
    for bad, why in [('../outside.md', 'missing destination ../outside.md'),
                     ('#no-such-heading', 'anchor README.md#no-such-heading'),
                     ('releases/v1.39.0/density.pdf#page=562', 'page range releases/v1.39.0/density.pdf'),
                     ('releases/v1.39.0/density.tex#L0', 'line range releases/v1.39.0/density.tex'),
                     (GIT+'/blob/main/README.md', 'wrong edition')]:
        reject(why, target, 'README.md', bad, paths, pages)
    print('Checked', total, 'internal Markdown links, 589 retargeted PDF links and 480 source references.')
    print('Rejected wrong totals, duplicate or missing records, missing or unpinned links and bad locations.')


if __name__ == '__main__':
    main()
