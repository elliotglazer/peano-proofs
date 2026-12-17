"""Check R32 article, version, research, prior-replay and navigation records.

Run from the root with Python 3.11+. No network, Git history or third-party
library is used. Rebuilding the printed edition and rerunning all prior
versions are separate operations described in verification/r32/README.md.
"""
from collections import Counter
import csv
from functools import lru_cache
import json
from pathlib import Path
import re
from urllib.parse import unquote
from release_text import ROOT, RELEASE, digest, reject, replay, require


V = ROOT / 'verification'
R = V / 'r32'
D = R / 'history'
PRINT = R / 'print'
EVIDENCE = V / 'evidence'
THIS = EVIDENCE / 'v1.28.0.json'
PINS = '5794037d4683681a31d61ed88cb7abb1b1b2306bd275146e0dd73c23b217a6ed'
GROUPS = 'abc-three goldbach-isigma1 hn-dimension isigma1 isigma1-review odd-zeta'.split()


def text(file):
    return file.read_text(encoding='utf-8')


def sha(file):
    return digest(file.read_bytes())


def rows(file):
    return list(csv.DictReader(text(file).splitlines(), delimiter='\t'))


def names(root):
    return {f.relative_to(root).as_posix() for f in root.rglob('*') if f.is_file()
            and '__pycache__' not in f.parts and f.name != '.DS_Store'}


def history_row(entry, action, version, commit):
    require(entry['tag'] == version and entry['commit'] == commit, 'release identity')
    file = EVIDENCE / (version + '.json')
    require(sha(file) == entry['record'], 'earlier record')
    data = json.loads(text(file))
    inputs, outputs = data['files'], data['computations']
    require(not entry['unlisted'] and len(inputs) == entry['inputs'] and
            data['version'] == version and len(outputs) == entry['computations'], 'counts')
    require(sum(k.startswith('releases/') and k.endswith('.tex') for k in inputs)
            == entry['articles'], 'article count')
    for row in outputs:
        require(row['exit'] == 0 and digest(row['output'].encode('utf-8'))
                == row['output_sha256'], 'result digest')
    log = D / 'history-logs' / (version + '.txt')
    require(action == dict(entry, status=0, output=sha(log)), 'replay log')
    report = text(log).splitlines()
    require(report[0] == f'{version} matches {len(inputs)} file hashes.' and
            report[-2] == f'{len(outputs)} recorded outputs reproduced.', 'replay summary')
    require(report[1:-2] == [row['id'] + ' ' + ' '.join(row['argv']) for row in outputs],
            'command list')
    return len(inputs), len(outputs)


def history():
    require(sha(D / 'tags.txt') == PINS, 'pin list')
    versions = [s.split() for s in text(D / 'tags.txt').splitlines()]
    entries = json.loads(text(D / 'history.json'))
    actions = json.loads(text(D / 'replays.json'))
    require(len(entries) == len(actions) == len(versions) == 33 and
            {v + '.json' for v, _ in versions} ==
            {p.name for p in EVIDENCE.glob('*.json') if p != THIS}, 'versions')
    totals = [history_row(x, y, v, h)
              for x, y, (v, h) in zip(entries, actions, versions, strict=True)]
    require([sum(a) for a in zip(*totals)] == [15617, 2991], 'historical totals')
    reject('replay log', history_row, entries[0], dict(actions[0], status=1), *versions[0])
    reject('earlier record', history_row, dict(entries[0], record='0'*64), actions[0], *versions[0])
    print('33 prior editions, 15617 recorded file entries and 2991 computation records.')
    print('Checked evidence, prior replay logs and command lists. Rejected changed status and digest.')


def bundle(folder, contents):
    actual = names(folder) - {'SHA256SUMS'}
    pairs = [line.split('  ', 1) for line in contents.splitlines()]
    require(len(pairs) == len(actual) and {p for h, p in pairs} == actual, 'inventory')
    for h, p in pairs:
        require(sha(folder / p) == h, 'research file ' + p)
    return len(actual)


def research():
    n = 0
    for name in GROUPS:
        folder = ROOT / 'research' / name
        contents = text(folder / 'SHA256SUMS')
        n += bundle(folder, contents)
        reject('inventory', bundle, folder, contents + contents.splitlines()[0] + '\n')
    print('Research inventories:', len(GROUPS), 'groups,', n, 'files. Rejected repeated rows.')


def numbering(build, labels, urls, counts):
    folder = RELEASE
    require(len(build) == len({b['article'] for b in build}) == 11, 'print list')
    require({b['article'] for b in build} == {p.stem for p in folder.glob('*.tex')}, 'TeX list')
    seen = set()
    for b in build:
        a = b['article']
        src, pdf = folder / (a + '.tex'), folder / (a + '.pdf')
        require(sha(src) == b['tex'] and sha(pdf) == b['pdf'], 'print hash')
        pages = int(b['pages'])
        require(counts[pdf] == pages and min(map(int, b['margins'].split(','))) >= 12
                and re.fullmatch('[a-f0-9]{64}', b['rgb']), 'print dimensions')
        loc = [(key, str(i)) for i, line in enumerate(text(src).splitlines(), 1)
               for key in re.findall(r'\\label\{([^{}]+)\}', line)]
        require(len(loc) == len(dict(loc)) == int(b['labels']), 'duplicate label')
        sel = [row for row in labels if row['article'] == a]
        require(Counter(loc) == Counter((row['label'], row['line']) for row in sel), 'source labels')
        require(all(row['target'] and 1 <= int(row['page']) <= pages for row in sel), 'label target')
        for command in ('ref', 'eqref', 'pageref', 'autoref'):
            for label in re.findall(r'\\' + command + r'\*?\{([^{}]+)\}', text(src)):
                require(label in dict(loc), 'unresolved cross-reference ' + a + ' ' + label)
        us = [row for row in urls if row['article'] == a]
        require(len(us) == int(b['urls']) and all(1 <= int(u['page']) <= pages and
                u['url'].startswith('https://') for u in us), 'URL rows')
        for row in us:
            url = row['url']
            m = re.match(r'https://github.com/elliotglazer/peano-proofs/blob/(v[\d.]+)/([^#?]+)', url)
            if m:
                v, file = m.groups()
                require((ROOT / file).is_file(), 'Peano PDF link ' + file)
                if v != 'v1.28.0':
                    data = json.loads(text(EVIDENCE / (v + '.json')))['files']
                    require(file in data, 'missing earlier destination ' + v + ' ' + file)
        seen.add(a)
    require(all(x['article'] in seen for x in labels + urls), 'extraneous record')
    require([sum(int(b[f]) for b in build) for f in ('pages', 'labels', 'jumps', 'urls')]
            == [876, 966, 3330, 79], 'print totals')


def printed_sources(urls, lines):
    found = {}
    for line in lines:
        oid, url = line.split('\t', 1)
        require(url not in found, 'duplicate source')
        found[url] = oid
        if oid == 'current':
            prefix = 'https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0//'
            require(url.startswith(prefix) and (ROOT / url[len(prefix):]).is_file(), 'current source')
        elif oid == 'input':
            require(url.startswith('https://github.com/aliuyar1234/verified-math-bounds/') and
                    '/446dcfe64dc98fa6cf2015844a116bbc12b0162e/' in url, 'graph input')
        elif oid == 'non-Git':
            require(url.startswith(('https://doi.org/', 'https://www.andrew.cmu.edu/')), 'method')
        else:
            require(re.fullmatch('[a-f0-9]{40}', oid) and url.startswith('https://github.com/'),
                    'source object')
    require(set(found)=={row['url'] for row in urls}, 'source list')
    labels = Counter(found.values())
    require((len(found), labels['current'],labels['input'],labels['non-Git'])==(54,7,2,6),
            'source classes')


def pages():
    papers = text(V / 'papers.md').split('## Articles\n')[1].split('\n## ')[0]
    result = {}
    for row in papers.splitlines():
        if row.startswith('| ['):
            name = re.search(r'\]\(\.\./(releases/[^)]+\.pdf)\)', row).group(1)
            result[ROOT / name] = int(row.split('|')[3])
    require((len(result), sum(result.values())) == (81, 3410), 'page counts')
    build, labels, urls = [rows(PRINT / (n + '.tsv')) for n in ('build', 'labels', 'urls')]
    numbering(build, labels, urls, result)
    lines = text(PRINT/'resolved.tsv').splitlines()
    printed_sources(urls, lines)
    reject('source list',printed_sources,urls,lines[:-1])
    reject('duplicate source',printed_sources,urls,lines+lines[:1])
    print('54 distinct URL records. Rejected missing and duplicate source.')
    for previous, expected in (
            ('pre-anchors', 'fbb0b5dbbd9a8ab5b506d0150a7f238d36947d60f3790205f741e2b0eb316e52'),
            ('pre-height', '5ece10c4b5d8ac49dad114467d81ac9878f33fc3238350d8bff88e132879ed83')):
        require(sha(R/'earlier'/previous/'schanuel-isigma1.pdf')==expected, 'older review PDF')
    reject('source labels', numbering, build, [dict(labels[0], line='0')] + labels[1:], urls, result)
    print('11 editions added. Matched source labels, page counts, URL records and print hashes.')
    print('Rejected changed line reference. 81 archived article editions, 3410 pages.')
    return result


@lru_cache(None)
def headings(path):
    t = text(path)
    result = {re.sub(r'[^\w\- ]', '', s.lstrip('#').lower()).strip().replace(' ', '-')
              for s in t.splitlines() if s.startswith('#')}
    return result | set(re.findall(r'(?:id|name)="([^"]+)"', t))


def destination(doc, uri, counts):
    name, _, frag = unquote(uri).partition('#')
    target = (doc.parent / name).resolve() if name else doc
    require(target == ROOT or ROOT in target.parents, 'outside repository')
    if not target.exists():
        require(target == THIS and not frag, 'missing target')
    if not frag:
        return
    if re.fullmatch(r'L\d+(?:-L\d+)?', frag):
        lines = list(map(int, re.findall(r'\d+', frag)))
        require(1 <= lines[0] <= lines[-1] <= len(target.read_bytes().splitlines()), 'bad line')
    elif target.suffix == '.pdf':
        require(re.fullmatch(r'page=[1-9]\d*', frag) and
                int(frag[5:]) <= counts[target], 'bad page')
    else:
        require(target.suffix == '.md' and frag in headings(target), 'heading')


def links(counts):
    # Bracketed expressions applied to a variable in mathematical prose may
    # end in ](x). Only disregard these expressions if no such file exists.
    symbols = {'-1', '5', "E'", 'X', 'Z', 'n+1', 'u^{-1}y', 'v', 'x', 'y', 'z', 'z-w'}
    docs = local = fragments = skipped = 0
    for doc in sorted(ROOT.rglob('*.md')):
        if '.git' in doc.parts or '__pycache__' in doc.parts:
            continue
        docs += 1
        for i, line in enumerate(text(doc).splitlines(), 1):
            for uri in re.findall(r'\]\(([^()\s]+)\)', line):
                if uri.startswith(('https:', 'http:', 'mailto:')):
                    continue
                if uri in symbols and not (doc.parent / uri).exists():
                    skipped += 1
                    continue
                try:
                    destination(doc, uri, counts)
                except ValueError as exc:
                    raise ValueError(f'{doc.relative_to(ROOT)} {i} {uri} {exc}') from exc
                local += 1
                fragments += '#' in uri
    require(docs > 840 and local > 15000 and fragments > 1500 and skipped == 81, 'navigation')
    reject('outside repository', destination, ROOT/'README.md', '../README.md', counts)
    reject('bad line', destination, ROOT/'README.md', 'README.md#L0', counts)
    reject('heading', destination, ROOT/'README.md', 'README.md#missing-heading-r32', counts)
    print(docs, 'Markdown documents,', local, 'local destinations,', fragments, 'fragments.')
    print('Rejected out-of-tree link, invalid line number and missing heading.')


if __name__ == '__main__':
    history()
    research()
    replay(R / 'window', 'pilot.py', 'pilot.txt')
    links(pages())
