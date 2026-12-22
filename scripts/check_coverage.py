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
TRANSFER = 'public-v1.41.0'
PART_VI = 'public-v1.42.0'
ABC_TAG = 'public-v1.43.0'
H459_TAG = 'public-v1.47.0'
H86_BASE = '20eae88614cac6b1868f13b03c220d1fc1d7207d'
H86_PAPERS = {'releases/v1.48.0/lower.pdf': 8}
H86_TAG = 'public-v1.48.0'
H87_BASE = '7e603d6b5c3e9858c183f4d88484f3473da58cf9'
H87_PAPERS = {'releases/v1.49.0/double.pdf': 33}
H85_TAG = 'public-v1.46.0'
H459_BASE = '45c891a4bf267fd772785fa68ccdea46d42c8197'
H459_PAPERS = {'releases/v1.47.0/double.pdf': 26, 'releases/v1.47.0/lower.pdf': 7}
RANK_TAG = 'public-v1.45.0'
H85_BASE = '5409cb500fb799c4cde7221d4a2931ec33024d25'
H85_PAPERS = {'releases/v1.46.0/double.pdf': 24, 'releases/v1.46.0/lower.pdf': 6}
SIX_TAG = 'public-v1.44.0'
RANK_BASE = '7dd6b6548d0dd711cee3740431a8ae97fb3fb1fb'
RANK = 'releases/bsd-rank-v1.0.0/rank-equality.pdf'
RANK_PAPERS = {
    'releases/bsd-rank-v1.0.0/axes.pdf': 14,
    'releases/bsd-rank-v1.0.0/census.pdf': 27,
    'releases/bsd-rank-v1.0.0/modularity.pdf': 8,
    'releases/bsd-rank-v1.0.0/point-rows.pdf': 30,
    'releases/bsd-rank-v1.0.0/rank-arithmetic.pdf': 2,
    'releases/bsd-rank-v1.0.0/rank-comparison.pdf': 17,
    'releases/bsd-rank-v1.0.0/rank-equality.pdf': 29,
    'releases/bsd-rank-v1.0.0/rectangles.pdf': 5,
    'releases/bsd-rank-v1.0.0/returns.pdf': 22,
    'releases/bsd-rank-v1.0.0/signed.pdf': 7,
    'releases/bsd-rank-v1.0.0/trace-zero.pdf': 2,
    'releases/bsd-rank-v1.0.0/upper.pdf': 19,
    'releases/bsd-rank-v1.0.0/vol01.pdf': 27,
    'releases/bsd-rank-v1.0.0/vol02.pdf': 25,
    'releases/bsd-rank-v1.0.0/vol03.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol04.pdf': 17,
    'releases/bsd-rank-v1.0.0/vol05.pdf': 21,
    'releases/bsd-rank-v1.0.0/vol06.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol07.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol08.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol09.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol10.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol11.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol12.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol13.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol14.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol15.pdf': 14,
    'releases/bsd-rank-v1.0.0/vol16.pdf': 14,
}
SIX_BASE = 'e945f985cb5703a533e0c36dc94038e7cdee061b'
SIX_PAPERS = {'releases/v1.44.0/double.pdf': 24, 'releases/v1.44.0/lower.pdf': 4}
ABC_BASE = 'c14ceae7bf61d1821e9f8345e06855e878e6fa06'
ABC = 'releases/abc-isigma1-v1.0.0/abc.pdf'
ABELIAN = 'releases/abelian-sylow-v1.0.0/abelian-sylow.pdf'
PREVIOUS = 'public-v1.39.0'
HN_VERSION = 'public-v1.40.0'
BASE = '6edd00c8bd8b5f804e899241593ad09293353378'
HN = 'releases/v1.40.0/double.pdf'
LINK = re.compile(r'\]\(([^()\s]+)\)')
# Instances of f[x](y) and related mathematical expressions in the papers.
VARIABLES = {"-1", "5", "E'", "X", "Z", "n+1", "u^{-1}y", "v", "x", "y", "z", "z-w", "a,a'"}

# Adjacent mathematical factors in the group theory and FLT notes.
# Match the complete expression so an unrelated link is still checked.
MATH_PRODUCTS = {
    '[G:H](h+1)',
    '[G:M](|D_M|-1)',
    "[H',H](H')",
    "[L',L](L')",
    "[P',P](P')",
    "[R',R](R')",
    "[U',U](U')",
    "[X_r',X_r](X_r')",
    '[\\delta^s=\\delta](1+[i=-j])',
    '[\\psi|_D=1]([i=0]+[j=0])',
    "[d',b'](x')",
    '[p](F)',
    '[s=-i](a_i+b_i)',
    '[s=0](b_0+p)',
    '[w](x,y,z)',
    '[y,x](F^-_x-F^+_{ij,y})',
}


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
    if uri in (GIT, GIT+'/', GIT+'/tree/'+PREVIOUS, GIT+'/tree/'+HN_VERSION,
               GIT+'/tree/'+BASE, GIT+'/tree/'+TRANSFER, GIT+'/tree/'+PART_VI,
               GIT+'/tree/'+ABC_BASE, GIT+'/tree/'+ABC_TAG,
               GIT+'/tree/'+SIX_BASE, GIT+'/tree/'+SIX_TAG, GIT+'/tree/'+RANK_BASE, GIT+'/tree/'+RANK_TAG,
               GIT+'/tree/'+H85_BASE, GIT+'/tree/'+H85_TAG,
               GIT+'/tree/'+H459_BASE, GIT+'/tree/'+H459_TAG,
               GIT+'/tree/'+H86_BASE, GIT+'/tree/'+H86_TAG,
               GIT+'/tree/'+H87_BASE, GIT+'/tree/'+VERSION):
        return True
    if uri.startswith((GIT+'/', RAW+'/')):
        for prefix in [GIT+'/tree/', GIT+'/blob/', RAW+'/']:
            if uri.startswith(prefix):
                tag, sep, uri = uri[len(prefix):].partition('/')
                require(sep and tag in {PREVIOUS, HN_VERSION, BASE, TRANSFER, PART_VI, ABC_BASE, ABC_TAG, SIX_BASE, SIX_TAG, RANK_BASE,
                                        RANK_TAG, H85_BASE, H85_TAG, H459_BASE, H459_TAG, H86_BASE, H86_TAG, H87_BASE, VERSION}, 'wrong edition')
                if tag != VERSION:
                    original_path = posixpath.normpath(unquote(uri).partition('#')[0])
                    require(original_path not in h87_paths(), 'new file on old tag')
                    if tag not in {H86_TAG, H87_BASE}:
                        require(original_path not in h86_paths(), 'new file on old tag')
                    if tag not in {H459_TAG, H86_BASE, H86_TAG, H87_BASE}:
                        require(original_path not in h459_paths(), 'new file on old tag')
                    if tag not in {H85_TAG, H459_BASE, H459_TAG, H86_BASE, H86_TAG, H87_BASE}:
                        require(original_path not in h85_paths(), 'new file on old tag')
                    if tag not in {RANK_TAG, H85_BASE, H85_TAG, H459_BASE, H459_TAG, H86_BASE, H86_TAG, H87_BASE}:
                        require(original_path not in rank_paths(), 'new file on old tag')
                    if tag not in {SIX_TAG, RANK_BASE, RANK_TAG, H85_BASE, H85_TAG, H459_BASE, H459_TAG, H86_BASE, H86_TAG, H87_BASE}:
                        require(original_path not in six_paths(), 'new file on old tag')
                    if tag not in {ABC_TAG, SIX_BASE, SIX_TAG, RANK_BASE, RANK_TAG, H85_BASE, H85_TAG, H459_BASE, H459_TAG, H86_BASE, H86_TAG, H87_BASE}:
                        require(original_path not in abc_paths(), 'new file on old tag')
                    if tag not in {PART_VI, ABC_BASE, ABC_TAG, SIX_BASE, SIX_TAG, RANK_BASE, RANK_TAG, H85_BASE, H85_TAG, H459_BASE, H459_TAG, H86_BASE, H86_TAG, H87_BASE}:
                        require(original_path not in latest_paths(), 'new file on old tag')
                        if tag != TRANSFER:
                            require(original_path not in new_paths(), 'new file on old tag')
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
    require(counts == {'IΣ₁': 22, 'PA': 39, 'PA supplement': 29, 'ACA₀': 25, 'Other': 18}, 'scope totals')
    require(sum(int(r['pages']) for r in rows if r['edition'] == 'current') == 12197, 'pages in use')
    require(len(rows) == 145 and {r['path'] for r in rows} == keys, 'paper keys')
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
            {HN, 'releases/v1.21.0/double.pdf','releases/v1.23.0/schanuel.pdf',
             'releases/v1.44.0/lower.pdf', 'releases/v1.44.0/double.pdf',
             'releases/v1.46.0/lower.pdf', 'releases/v1.46.0/double.pdf',
             'releases/v1.47.0/lower.pdf',
             'releases/v1.47.0/double.pdf', 'releases/v1.48.0/lower.pdf',
             'releases/v1.28.0/double.pdf', 'releases/cfsg-audit-v1.0.0/cfsg.pdf'}, 'earlier editions')
    induction = {
        'releases/bsd-rank-v1.0.0/trace-zero.pdf',
        ABELIAN,
        ABC,
        'releases/v1.28.0/erh-isigma1.pdf',
        'releases/v1.28.0/schanuel-isigma1.pdf',
        'releases/v1.28.0/goldbach-isigma1.pdf',
        'releases/cfsg-transfer-v1.0.0/transfer.pdf',
        'releases/graph-isomorphism-v1.0.0/graph.pdf',
        'releases/pl-three-isigma1-v1.0.0/pl-three.pdf',
        'releases/pl-four-isigma1-v1.0.0/pl-four.pdf',
        'releases/pl-high-isigma1-v1.0.0/pl-high.pdf',
        'releases/flt-isigma1-v1.0.0/flt.pdf',
        'releases/odd-zeta-isigma1-v1.0.0/odd-zeta.pdf',
        'releases/gaps156-isigma1-v1.0.0/prime-gaps.pdf',
        'releases/vojta-isigma1-v1.0.0/vojta.pdf',
        'releases/pl-low-isigma1-v1.0.0/pl-low.pdf',
        'releases/double-covers-v1.0.0/double-covers.pdf',
        'releases/low-rank-v1.0.0/low-rank.pdf',
        'releases/rank-two-v1.0.0/rank-two.pdf',
        'releases/embedding-v1.0.0/embedding.pdf',
        'releases/odd-order-v1.0.0/odd-order.pdf',
        'releases/cfsg-v2.0.0/cfsg.pdf',
    }
    require({r['path'] for r in rows if r['primary'] == 'IΣ₁' and r['edition'] == 'current'} ==
            induction, 'induction claims')


def featured(intro, rows):
    index = {r['path']: r['primary'] for r in rows if r['edition'] == 'current'}
    expected = {
        'IΣ₁': {'odd-zeta-isigma1-v1.0.0/odd-zeta.pdf', 'pl-four-isigma1-v1.0.0/pl-four.pdf',
                'flt-isigma1-v1.0.0/flt.pdf', 'gaps156-isigma1-v1.0.0/prime-gaps.pdf',
                'vojta-isigma1-v1.0.0/vojta.pdf', 'cfsg-transfer-v1.0.0/transfer.pdf',
                'graph-isomorphism-v1.0.0/graph.pdf', 'abc-isigma1-v1.0.0/abc.pdf'},
        'PA': {'bsd-rank-v1.0.0/rank-equality.pdf', 'v1.26.0/artin.pdf', 'v1.39.0/density.pdf'},
    }
    for system, papers in expected.items():
        lines = [x for x in intro.splitlines() if x.startswith('| **' + system + '** |')]
        require(len(lines) == 1, 'front table')
        links = {match[1].partition('#')[0] for match in LINK.finditer(lines[0])
                 if match[1].startswith('releases/')}
        require(links == {'releases/' + p for p in papers} and
                all(index.get(p) == system for p in links), 'featured proof system')
    require('pl-four-isigma1-v1.0.0/pl-four.pdf#page=85' in intro, 'joint PL corollary')


def catalogue(keys, rows):
    require(len(rows) == len(set(rows)) == len(keys) == 4809, 'research count')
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
            # TeX link macros substitute a relative path for #1. Check their
            # directory here and every expanded annotation in paths_and_pages.
            if uri.endswith(b'/#1') and b'\\href{' + uri + b'}{#2}' in data:
                uri = uri[:-2]
            require(target(k, uri.decode('ascii'), paths, pages), 'article target ' + k)
        links += len(found)
    require(links == 593, 'source addresses')
    print('145 TeX digests, 145 digests masking project URLs and 593 source destinations agreed.')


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
    require(len(rows) == len(pages) == 368 and sum(pages.values()) == 24244, 'print inventory')
    require(set(pages) == {k for k in names if k.endswith(('.pdf', '.pdf.gz'))}, 'PDF files')
    for r in rows:
        k = r['path']
        b = (ROOT/k).read_bytes()
        if k.endswith('.gz'):
            b = gzip.decompress(b)
        require(digest(b) == r['public_sha256'] and b.startswith(b'%PDF-'), 'print digest ' + k)
        require(re.fullmatch(r'[0-9a-f]{64}', r['rgb_sha256']), 'raster record')
    links = table('pdf-targets')
    require(len(links) == 943 and Counter(r['paper'] for r in links) ==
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
    require({r['target'].split('/'+HN_VERSION+'/')[1] for r in added if '/'+HN_VERSION+'/' in r['target']} ==
            {'research/hn-exponential/notes/coefficients.json', 'research/hn-exponential/RESEARCH.md'},
            'new supplement targets')
    web = table('v141-links')
    require(len(web) == 3538 and Counter(x['paper'] for x in web) ==
            Counter({x['path']: int(x['web']) for x in rows if x['path'] in new_paths()}),
            'transfer paper destinations')
    project = 0
    for row in web:
        dest = row['target']
        require(1 <= int(row['page']) <= pages[row['paper']] and
                dest.startswith(('https://', 'http://')), 'web link ' + dest)
        project += target(row['paper'], dest, paths, pages)
    require(project == 403, 'transfer paper project links')
    new = table('v142-links')
    row, = [r for r in rows if r['path'] == ABELIAN]
    require((row['annotations'], row['web'], row['retargeted']) == ('991', '19', '0'), 'Part VI links')
    require(len(new) == 19 and {r['paper'] for r in new} == {ABELIAN}, 'Part VI web rows')
    with (ROOT/'research/cfsg-abelian/web.tsv').open(encoding='utf8', newline='') as source_file:
        saved = list(csv.DictReader(source_file, delimiter='\t'))
    require([(r['page'], r['target']) for r in new] == [(r['page'], r['target']) for r in saved],
            'Part VI link register')
    internal = 0
    for r in new:
        require(1 <= int(r['page']) <= pages[ABELIAN] and r['target'].startswith('https://'),
                'Part VI web location')
        internal += target(ABELIAN, r['target'], paths, pages)
    require(internal == 17, 'Part VI project links')
    abc = table('v143-links')
    row, = [r for r in rows if r['path'] == ABC]
    require((row['annotations'], row['web'], row['retargeted']) == ('175', '9', '0'), 'abc links')
    require(len(abc) == 9 and {r['paper'] for r in abc} == {ABC}, 'abc web rows')
    with (ROOT/'research/abc-isigma1/web.tsv').open(encoding='utf8', newline='') as source_file:
        saved = list(csv.DictReader(source_file, delimiter='\t'))
    require([(r['page'], r['target']) for r in abc] == [(r['page'], r['target']) for r in saved],
            'abc link register')
    internal = 0
    for r in abc:
        require(1 <= int(r['page']) <= pages[ABC] and r['target'].startswith('https://'),
                'abc web location')
        internal += target(ABC, r['target'], paths, pages)
    require(internal == 5 and sum(ABC_BASE in r['target'] for r in abc) == 5, 'abc project links')
    current = table('v144-links')
    require(Counter(r['paper'] for r in current) == SIX_PAPERS, 'new paper addresses')
    require({r['path']:int(r['web']) for r in rows if r['path'] in SIX_PAPERS} ==
            SIX_PAPERS, 'address inventory')
    internal = 0
    for r in current:
        k = r['paper']
        require(1 <= int(r['page']) <= pages[k] and r['target'].startswith('https://'),
                'six-colour web location')
        internal += target(k,r['target'],paths,pages)
    require(internal == 17, 'six-colour project links')
    rank = table('v145-links')
    require(Counter(r['paper'] for r in rank) == RANK_PAPERS, 'rank paper addresses')
    require({r['path']: int(r['web']) for r in rows if r['path'] in RANK_PAPERS} ==
            RANK_PAPERS, 'rank address inventory')
    internal = 0
    for r in rank:
        k = r['paper']
        require(1 <= int(r['page']) <= pages[k] and r['target'].startswith('https://'),
                'rank web location')
        internal += target(k, r['target'], paths, pages)
    require(internal == 235, 'rank paper project links')
    revised = table('v146-links')
    require(Counter(r['paper'] for r in revised) == H85_PAPERS, 'revised six-colour addresses')
    require({r['path']: int(r['web']) for r in rows if r['path'] in H85_PAPERS} ==
            H85_PAPERS, 'revised address inventory')
    internal = 0
    for r in revised:
        k = r['paper']
        require(1 <= int(r['page']) <= pages[k] and r['target'].startswith('https://'),
                'revised six-colour web location')
        internal += target(k, r['target'], paths, pages)
    require(internal == 18, 'revised six-colour project links')
    planar = table('v147-links')
    require(Counter(r['paper'] for r in planar) == H459_PAPERS, 'planar addresses')
    require({r['path']: int(r['web']) for r in rows if r['path'] in H459_PAPERS} ==
            H459_PAPERS, 'planar address inventory')
    internal = 0
    for r in planar:
        k = r['paper']
        require(1 <= int(r['page']) <= pages[k] and r['target'].startswith('https://'),
                'planar web location')
        internal += target(k, r['target'], paths, pages)
    require(internal == 21, 'planar project links')
    angular = table('v148-links')
    require(Counter(r['paper'] for r in angular) == H86_PAPERS, 'order 86 addresses')
    require({r['path']: int(r['web']) for r in rows if r['path'] in H86_PAPERS} ==
            H86_PAPERS, 'order 86 address inventory')
    internal = 0
    for r in angular:
        k = r['paper']
        require(1 <= int(r['page']) <= pages[k] and r['target'].startswith('https://'),
                'order 86 web location')
        internal += target(k, r['target'], paths, pages)
    require(internal == 3, 'order 86 project links')
    angular = table('v149-links')
    require(Counter(r['paper'] for r in angular) == H87_PAPERS, '87 vertices addresses')
    require({r['path']: int(r['web']) for r in rows if r['path'] in H87_PAPERS} ==
            H87_PAPERS, '87 vertices address inventory')
    internal = 0
    for r in angular:
        k = r['paper']
        require(1 <= int(r['page']) <= pages[k] and r['target'].startswith('https://'),
                '87 vertices web location')
        internal += target(k, r['target'], paths, pages)
    require(internal == 22, '87 vertices project links')
    return paths, pages


def links(paths, pages):
    total = 0
    errors = []
    for k in sorted(paths):
        if not k.endswith('.md'):
            continue
        body = text(k)
        for match in LINK.finditer(body):
            uri = match[1]
            if any(body.endswith(expr, 0, match.end()) for expr in MATH_PRODUCTS if expr.endswith(match[0])):
                continue
            if uri in VARIABLES or (k.endswith('/bridge-energy/conditioning.md') and uri in ('a', "a'")):
                continue
            try:
                total += target(k, uri, paths, pages)
            except (ValueError, OSError) as e:
                errors.append((k, uri, str(e)))
    if errors:
        for entry in errors[:80]:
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


@lru_cache(None)
def new_paths():
    return ({r['path'] for r in table('v141-changes') if not r['prior_sha256']} |
            {LOC+'v141-changes.tsv'})


@lru_cache(None)
def latest_paths():
    return ({r['path'] for r in table('v142-changes') if not r['prior_sha256']} |
            {LOC+'v142-changes.tsv'})


@lru_cache(None)
def abc_paths():
    return ({r['path'] for r in table('v143-changes') if not r['prior_sha256']} |
            {LOC+'v143-changes.tsv'})


@lru_cache(None)
def six_paths():
    return ({r['path'] for r in table('v144-changes') if not r['prior_sha256']} |
            {LOC+'v144-changes.tsv'})


@lru_cache(maxsize=1)
def rank_paths():
    return ({r['path'] for r in table('v145-changes') if not r['prior_sha256']} |
            {LOC+'v145-changes.tsv'})


@lru_cache(maxsize=1)
def h85_paths():
    return ({r['path'] for r in table('v146-changes') if not r['prior_sha256']} |
            {LOC+'v146-changes.tsv'})


@lru_cache(maxsize=1)
def h459_paths():
    return ({r['path'] for r in table('v147-changes') if not r['prior_sha256']} |
            {LOC+'v147-changes.tsv'})


@lru_cache(maxsize=1)
def h86_paths():
    return ({r['path'] for r in table('v148-changes') if not r['prior_sha256']} |
            {LOC+'v148-changes.tsv'})


@lru_cache(maxsize=1)
def h87_paths():
    return ({r['path'] for r in table('v149-changes') if not r['prior_sha256']} |
            {LOC+'v149-changes.tsv'})


def inherited(names):
    # Recover the ten preceding public inventories from successive change tables.
    items = {k: digest((ROOT/k).read_bytes()) for k in names if k != MANIFEST}
    for name, size, expected in [
            ('v149-changes', 13158, '22602e49ceaddd8d674495072ed7609a82a38b6733f4793dd388b6cc1f4eba6d'),
            ('v148-changes', 13016, 'e6ec3e5f79be99cd19595ca276c7ebe069a40ea7c7af1505c87c4bf7606afec8'),
            ('v147-changes', 12923, '6bdc35eef19321459227792fd7beaeb6bbf953f12a6757bd8b2891e3276a137e'),
            ('v146-changes', 12868, '5718e2292b93c79ca417063bf6d25c83fa010b377a002554f0a3e5043e316053'),
            ('v145-changes', 12009, '80d03b24bb03e511720c06b1f4cc6434720e533cfbb1e1bd7edd7e2cac83b336'),
            ('v144-changes', 11908, '3f6d3f3ea851a98eee152116b1626199394e8178eec4d8f7eb4a81a161674f07'),
            ('v143-changes', 11884, '3bb5e2951cd80c3d1cf82451c5f69ea2596bee624600c2a40fbb88925a6ff675'),
            ('v142-changes', 11776, '1cd0c730616f99140bc345a50ce421aa0e681ffb498a075708c9deed87820e3a'),
            ('v141-changes', 7771, 'f408ccbfe094922a53337f81edaeb148400c0436185cef45ea5a877a5bdf9555'),
            ('v140-changes', 7683, '3db113ad96bdb2e599d014e3bd16f9ebe2e1c816e30acee77cbc2872be3de497')]:
        rows = table(name)
        require(len(rows) == len({r['path'] for r in rows}), 'repeated change')
        del items[LOC+name+'.tsv']
        for r in rows:
            k = r['path']
            require(k in items and items[k] == r['edition_sha256'] and
                    items[k] != r['prior_sha256'], 'revised file ' + k)
            if r['prior_sha256']:
                items[k] = r['prior_sha256']
            else:
                del items[k]
        content = ''.join(h+'  '+k+'\n' for k, h in sorted(items.items()))
        require(len(items) == size and digest(content.encode('utf8')) == expected,
                'prior public inventory ' + name)
        print(len(items), 'earlier file hashes linked through', name, len(rows), 'changes.')
    for row in table('changes'):
        k = row['path']
        require(items.get(k) == row['edition_sha256'], 'earlier copy ' + k)


def main():
    require(__debug__ and sys.version_info >= (3, 11), 'need Python 3.11+ with assertions')
    names = set(files())
    paths, pages = paths_and_pages(names)
    keys = {k for k in pages if k.startswith('releases/')}
    require({k for k in names if k.startswith('releases/') and k.endswith('.tex')} ==
            {k[:-3]+'tex' for k in keys}, 'TeX files')
    require(sum(pages[k] for k in keys) == 12814, 'total pages')
    rows = table('paper-systems')
    system_table(keys, rows, pages)
    paper_sources(keys, paths, pages)
    intro = text('README.md').split('## PA and IΣ₁ side by side', 1)[0]
    featured(intro, rows)
    reject('featured proof system', featured,
           intro.replace('flt-isigma1-v1.0.0/flt.pdf', 'v1.26.0/flt.pdf'), rows)
    reject('featured proof system', featured, intro.replace(ABC, 'releases/v1.28.0/abc4.pdf'), rows)
    reject('pages in use', system_table, keys, [dict(rows[0], pages='0')]+rows[1:], pages)
    reject('paper keys', system_table, keys, rows[:-1] + [dict(rows[-1], path=rows[-2]['path'])], pages)
    reject('application', system_table, keys, [dict(rows[0], entry='absent')]+rows[1:], pages)
    print("133 current papers with 12197 pages. Twelve earlier editions. 145 PDF and TeX pairs, 12814 pages.")
    notes = {k for k in names if k.startswith('research/') and k.endswith('.md')}
    origin_text = text('verification/origins.md')
    links_in_register = re.findall(r'^\| \[[^\]]+\]\(\.\./(research/[^#)]+\.md)\) \|',
                                   origin_text, re.M)
    for index in sorted((ROOT/LOC/'transfer/notes').glob('*.md')):
        links_in_register += re.findall(r'^\| \[[^\]]+\]\(\.\./\.\./\.\./\.\./(research/[^#)]+\.md)\) \|',
                                        index.read_text(encoding='utf8'), re.M)
    contributions = re.findall(r'^\| \[[^\]]+\]\(\.\./research/308-followup-2026-12-14\.md#([^)]+)\) \|',
                               origin_text, re.M)
    require(len(set(contributions)) == len(contributions) == 32, 'Smith-Toda contributions')
    catalogue(notes, links_in_register)
    reject('research documents', catalogue, (notes-{links_in_register[0]}) | {'research/nonexistent.md'}, links_in_register)
    print("4809 research notes and guides. 368 PDFs, 24244 pages including working and historical papers.")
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
                     (GIT+'/blob/'+H86_TAG+'/releases/v1.49.0/double.pdf', 'new file on old tag'),
                     (GIT+'/blob/'+H459_TAG+'/releases/v1.48.0/lower.pdf', 'new file on old tag'),
                     (GIT+'/blob/'+H85_TAG+'/releases/v1.47.0/lower.pdf', 'new file on old tag'),
                     (GIT+'/blob/'+RANK_TAG+'/releases/v1.46.0/lower.pdf', 'new file on old tag'),
                     (GIT+'/blob/'+SIX_TAG+'/'+RANK, 'new file on old tag'),
                     (GIT+'/blob/'+ABC_TAG+'/releases/v1.44.0/lower.pdf', 'new file on old tag'),
                     (GIT+'/blob/'+PART_VI+'/'+ABC, 'new file on old tag'),
                     (GIT+'/blob/'+ABC_BASE+'/'+ABC, 'new file on old tag'),
                     ('releases/abc-isigma1-v1.0.0/abc.pdf#page=35', 'page range '+ABC),
                     (GIT+'/blob/'+TRANSFER+'/'+ABELIAN, 'new file on old tag'),
                     (GIT+'/blob/'+HN_VERSION+'/releases/flt-isigma1-v1.0.0/flt.pdf', 'new file on old tag'),
                     (GIT+'/blob/'+PREVIOUS+'/'+HN, 'new file on old tag'),
                     (GIT+'/blob/main/README.md', 'wrong edition')]:
        reject(why, target, 'README.md', bad, paths, pages)
    print('Checked', total, 'internal Markdown links, 943 retargeted PDF links and the recorded source destinations.')
    print('Rejected a wrong featured system, wrong totals, duplicate or missing records, missing or unpinned links and bad locations.')


if __name__ == '__main__':
    main()
