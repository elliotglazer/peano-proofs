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
PREVIOUS = 'public-v1.39.0'
HN = 'releases/v1.40.0/double.pdf'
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
    if uri in (GIT, GIT+'/', GIT+'/tree/'+PREVIOUS, GIT+'/tree/'+VERSION):
        return True
    if uri.startswith((GIT+'/', RAW+'/')):
        for prefix in [GIT+'/tree/', GIT+'/blob/', RAW+'/']:
            if uri.startswith(prefix):
                tag, sep, uri = uri[len(prefix):].partition('/')
                require(sep and tag in {PREVIOUS, VERSION}, 'wrong edition')
                if tag == PREVIOUS:
                    old = posixpath.normpath(unquote(uri).partition('#')[0])
                    require(old not in additions(), 'new file on old tag')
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
    require(sum(int(r['pages']) for r in rows if r['edition'] == 'current') == 4122, 'pages in use')
    require(len(rows) == 89 and {r['path'] for r in rows} == keys, 'paper keys')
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
            {'releases/v1.21.0/double.pdf','releases/v1.23.0/schanuel.pdf',
             'releases/v1.28.0/double.pdf'}, 'earlier editions')
    require({r['path'].split('/')[-1] for r in rows if r['primary'] == 'IΣ₁'} ==
            {'erh-isigma1.pdf','schanuel-isigma1.pdf','goldbach-isigma1.pdf'}, 'induction claims')


def catalogue(keys, rows):
    require(len(rows) == len(set(rows)) == len(keys) == 1453, 'research count')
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
    require(links == 240, 'source addresses')
    print('89 TeX digests, 89 digests masking project URLs and 240 source destinations agreed.')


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
    require(len(rows) == len(pages) == 279 and sum(pages.values()) == 13008, 'print inventory')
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
    added = table('v140-links')
    require(len(added) == 19 and {r['paper'] for r in added} == {HN}, 'new web links')
    row, = [r for r in rows if r['path'] == HN]
    require((row['annotations'], row['web'], row['retargeted']) == ('194', '19', '0'), 'annotations')
    local = 0
    source = text(HN[:-3]+'tex')
    for r in added:
        u = r['target']
        require(1 <= int(r['page']) <= pages[HN] and u.startswith('https://') and
                '{'+u+'}' in source, 'article URI ' + u)
        local += target(HN, u, paths, pages)
    require(local == 13 and len({r['target'] for r in added}) == 19, 'new article addresses')
    require({r['target'].split('/'+VERSION+'/')[1] for r in added if '/'+VERSION+'/' in r['target']} ==
            {'research/hn-exponential/notes/coefficients.json', 'research/hn-exponential/RESEARCH.md'},
            'new supplement targets')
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


@lru_cache(None)
def additions():
    return {r['path'] for r in table('v140-changes') if not r['prior_sha256']} | {LOC+'v140-changes.tsv'}


def inherited(names):
    # Transport the public inventory at 17aff1f through the change table.
    rows = table('v140-changes')
    changes = {r['path']: r for r in rows}
    require(len(changes) == len(rows), 'repeated change')
    keys = names - {MANIFEST, LOC+'v140-changes.tsv'}
    require(set(changes) <= keys, 'invalid change path')
    previous = {}
    for k in sorted(keys):
        h = digest((ROOT/k).read_bytes())
        if k in changes:
            r = changes[k]
            require(h == r['edition_sha256'] and h != r['prior_sha256'], 'revised file ' + k)
            h = r['prior_sha256']
            if not h:
                continue
        previous[k] = h
    content = ''.join(h+'  '+k+'\n' for k, h in sorted(previous.items()))
    require(len(previous) == 7683 and digest(content.encode('utf8')) ==
            '3db113ad96bdb2e599d014e3bd16f9ebe2e1c816e30acee77cbc2872be3de497', 'prior public inventory')
    for row in table('changes'):
        k = row['path']
        require(previous.get(k) == row['edition_sha256'], 'earlier copy ' + k)
    print(len(previous), 'earlier file hashes linked to the present edition,',
          len(changes), 'additions and changes.')


def main():
    require(__debug__ and sys.version_info >= (3, 11), 'need Python 3.11+ with assertions')
    names = set(files())
    paths, pages = paths_and_pages(names)
    keys = {k for k in pages if k.startswith('releases/')}
    require({k for k in names if k.startswith('releases/') and k.endswith('.tex')} ==
            {k[:-3]+'tex' for k in keys}, 'TeX files')
    require(sum(pages[k] for k in keys) == 4451, 'total pages')
    rows = table('paper-systems')
    system_table(keys, rows, pages)
    paper_sources(keys, paths, pages)
    reject('pages in use', system_table, keys, [dict(rows[0], pages='0')]+rows[1:], pages)
    reject('paper keys', system_table, keys, rows[:-1] + [rows[-2]], pages)
    reject('application', system_table, keys, [dict(rows[0], entry='absent')]+rows[1:], pages)
    print('86 current papers with 4122 pages. Three earlier editions. 89 PDF and TeX pairs, 4451 pages.')
    notes = {k for k in names if k.startswith('research/') and k.endswith('.md')}
    origin_text = text('verification/origins.md')
    links_in_register = re.findall(r'^\| \[[^\]]+\]\(\.\./(research/[^#)]+\.md)\) \|',
                                   origin_text, re.M)
    contributions = re.findall(r'^\| \[[^\]]+\]\(\.\./research/308-followup-2026-12-14\.md#([^)]+)\) \|',
                               origin_text, re.M)
    require(len(set(contributions)) == len(contributions) == 32, 'Smith-Toda contributions')
    catalogue(notes, links_in_register)
    reject('research documents', catalogue, (notes-{links_in_register[0]}) | {'research/nonexistent.md'}, links_in_register)
    print('1453 research notes and guides. 279 PDFs, 13008 pages including working and historical papers.')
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
    inherited(names)
    total = links(paths, pages)
    for bad, why in [('../outside.md', 'missing destination ../outside.md'),
                     ('#no-such-heading', 'anchor README.md#no-such-heading'),
                     ('releases/v1.39.0/density.pdf#page=562', 'page range releases/v1.39.0/density.pdf'),
                     ('releases/v1.39.0/density.tex#L0', 'line range releases/v1.39.0/density.tex'),
                     (GIT+'/blob/'+PREVIOUS+'/'+HN, 'new file on old tag'),
                     (GIT+'/blob/main/README.md', 'wrong edition')]:
        reject(why, target, 'README.md', bad, paths, pages)
    print('Checked', total, 'internal Markdown links, 589 retargeted PDF links, 19 new web addresses and 480 source references.')
    print('Rejected wrong totals, duplicate or missing records, missing or unpinned links and bad locations.')


if __name__ == '__main__':
    main()
