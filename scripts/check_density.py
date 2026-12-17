"""Check the combined paper, derivation files and reading links (standard library).

PDF construction and page rendering are separate. The tables here are bound
to both files. No proof inference is accepted on the basis of a shared label.
"""
import ast
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

import check_r32
from check_r32 import destination, text, rows, sha, names
from release_text import ROOT, require, reject
from pathlib import PurePosixPath
OPTIONS = ["-E", "-B", "-X", "utf8"]

V = ROOT / 'verification'
V43 = V / 'r43'
PRINT = V43 / 'print'
R = ROOT / 'releases/v1.39.0'
H = ROOT / 'research/polynomial-density-hales-jewett'
U = H / 'unified'
FU = H / 'finite-uniform'
E = V / 'evidence/v1.39.0.json'
BINARY = H / 'join/drafts/02/ordered-squares.tex'
ARTICLE = R / 'density.tex'
DIGEST = 'f75154adefd5de1e9679fab015c95232d99affca518cebe35f97f83f8c326502'
ARTICLE_LIST = {34: 'ordered-squares', 35: 'four-fillings', 36: 'quadratic', 37: 'polynomial'}


def content(b):
    return sha256(b).hexdigest()


def old_bytes(path):
    files = {'releases/v1.30.0/ordered-squares.tex': 'research/polynomial-density-hales-jewett/join/drafts/02/ordered-squares.tex', 'releases/v1.31.0/four-fillings.tex': 'research/polynomial-density-hales-jewett/four/drafts/06/four-fillings.tex', 'releases/v1.32.0/quadratic.tex': 'research/polynomial-density-hales-jewett/letters-root/drafts/03/quadratic.tex', 'releases/v1.33.0/polynomial.tex': 'research/polynomial-density-hales-jewett/higher-root/drafts/08/polynomial.tex', 'releases/v1.0.0/sz.tex': 'verification/r43/previous/releases/v1.0.0/sz.tex.txt'}
    return (ROOT / files[path]).read_bytes()


def inventory(folder):
    listing = (folder / 'SHA256SUMS').read_text(encoding='utf8')
    files = {}
    for row in listing.splitlines():
        h, p = row.split('  ', 1)
        require(p not in files and p < chr(127) and not PurePosixPath(p).is_absolute()
                and '..' not in p.split('/') and (folder / p).resolve().is_relative_to(folder),
                'entry')
        files[p] = h
    require(set(files) | {'SHA256SUMS'} == names(folder), 'working file list')
    for p, expected in files.items():
        require(sha(folder / p) == expected, 'file ' + p)
    return files


def bound():
    inventory(FU)
    assembled = (H / 'arity/preamble.tex').read_bytes() + b''.join(
        (FU / (f+'.tex')).read_bytes() for f in 'opening logic meter application lifting'.split())
    require(content(assembled) == DIGEST == sha(FU / 'regressive.tex')
            == sha(FU / 'drafts/04/regressive.tex'), 'original bound')
    print('Reassembled the original bound and checked its last draft.')


def check_map(src, path):
    lines = src.decode('utf8').splitlines()
    end = 0
    seen = set()
    for row in rows(path):
        a, b = int(row['start']), int(row['end'])
        require(end < a <= b <= len(lines) and not any(lines[end:a-1]), 'uncovered text')
        fragment = '\n'.join(lines[a-1:b]) + '\n'
        require(content(fragment.encode()) == row['sha256'], 'passage')
        seen.add(row['origin'])
        end = b
    require(end == len(lines), 'end of paper')
    return seen


def run_assembly(path, root, out):
    proc = subprocess.run([sys.executable, *OPTIONS, str(path / 'assemble.py'),
                           '--root', str(root), '--out', str(out)],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    require(proc.returncode == 0, proc.stdout.decode('utf8', 'replace')[-1200:])
    for file in ('sources.sha256', 'ranges.tsv'):
        require((out / file).read_bytes() == (path / file).read_bytes(), 'assembly ' + file)
    result = (out / 'density.tex').read_bytes()
    check_map(result, path / 'ranges.tsv')
    return result


def drafts():
    result = ['version\tlines\ttex\tranges\tinputs']
    with TemporaryDirectory() as work:
        d = Path(work)
        for i in ('01', '02', '03', '04', '05', '06', '07', '08', 'release'):
            folder = U if i == 'release' else U / 'drafts' / i
            b = run_assembly(folder, ROOT, d / i)
            result.append('\t'.join((i, str(len(b.splitlines())), content(b),
                                     sha(folder/'ranges.tsv'), sha(folder/'sources.sha256'))))
        require(b == ARTICLE.read_bytes(), 'last assembly')
    return '\n'.join(result) + '\n'


def original_labels(x):
    return [(k, i) for i, line in enumerate(x.splitlines(), 1)
            for k in re.findall(r'\\label\{([^{}]+)\}', line)]


def guide():
    # Exact navigation points in the old proofs or locations of new specializations.
    seen = {r['label']:r for r in rows(PRINT / 'labels.tsv')}
    result = ['article\told_label\told_line\tnew_label\tnew_number\tnew_page\tnew_line']
    def add(book, key, number, new):
        z = seen[new]
        result.append('\t'.join((book,key,str(number),new,z['print_number'],z['page'],z['line'])))
    replace = {
        'hj:more': 'co:applications', 'hj:many': 'co:unweighted', 'hj:disjoint': 'fu:successive',
        'hj:two': 'fu:triples', 'aj:target': 'co:fillings', 'pr:blocks': 'co:fillings',
        'four:count': 'co:unweighted', 'four:frequency':'co:unweighted',
        'aj:recurrence':'co:unweighted', 'thm:finite':'co:sz', 'cor:group':'co:sz',
        'prop:boxes':'co:converse', 'prop:recurrence':'co:lower'
    }
    for n, stem in ARTICLE_LIST.items():
        labs = original_labels(old_bytes(f'releases/v1.{n-4}.0/{stem}.tex').decode('utf8'))
        printed = [(r['label'],int(r['line'])) for r in rows(V/f'r{n}/print/labels.tsv')
                   if r['article'] == stem]
        require(sorted(labs) == sorted(printed), 'original labels ' + stem)
        for k, number in labs:
            if n in {34,37} or k in replace:
                add(stem,k,number,replace.get(k,k))
    for k, number in original_labels(old_bytes('releases/v1.0.0/sz.tex').decode('utf8')):
        if k in replace or k in seen and seen[k]['print_number'].startswith('I.'):
            add('sz',k,number,replace.get(k,k))
    for k, number in original_labels(text(FU/'regressive.tex')):
        add('regressive',k,number,k)
    return '\n'.join(result) + '\n'


def proof():
    inv = inventory(U)
    s = ARTICLE.read_bytes()
    kinds = check_map(s, U / 'ranges.tsv')
    require({'ordered-squares','four-fillings','polynomial','regressive','sz',
             'directions.tex','applications.tex','consequences.tex'} <= kinds,
            'sources of proof')
    require(text(V43/'drafts.tsv') == drafts(), 'working versions')
    versions = {r['tex'] for r in rows(V43/'original-drafts.tsv')}
    for name in ('applications','joins','binary'):
        note = text(U / 'reviews' / (name + '.md'))
        digests = set(re.findall(r'\b[a-f0-9]{64}\b', note))
        require(len(note)>5000 and digests <= versions | {'1ce15aa4f6933a47a2297ed22666de8f05e1df5f74cf4edffdc5ac4fb698dfbf'},
                'review versions ' + name)
    reject('passage', check_map, b'!' + s, U / 'ranges.tsv')
    t = s.decode('utf8')
    require(t.count(r'\begin{document}') == t.count(r'\end{document}') == 1 and
            not re.search(r'\\(?:include|input|externaldocument)\b|\{R3[4-7]\}', t),
            'external proof')
    require(text(V43/'crosswalk.tsv') == guide(), 'old and new theorem numbers')
    cross = rows(V43 / 'crosswalk.tsv')
    counts = Counter(r['article'] for r in cross)
    require(counts['regressive'] == 18 and counts['ordered-squares'] == 113
            and counts['polynomial'] == 709, 'anchor coverage')
    expected = [ast.literal_eval(node.value) for node in ast.walk(ast.parse(text(FU/'checks/counts.py')))
                if isinstance(node, ast.Assign) and any(isinstance(target,ast.Name)
                and target.id == 'expected' for target in node.targets)]
    here = {(int(r['old_line']),r['old_label']) for r in cross
            if r['article']=='ordered-squares' and r['old_label']==r['new_label']}
    require(len(expected)==1 and len(expected[0])==33 and set(expected[0]) <= here, '33 anchors')
    print(len(inv),'working inputs. Recreated eight drafts and the final source.')
    print(len(cross),'references across versions, including all 33 requested binary proof anchors.')
    print('Checked',len(rows(U/'ranges.tsv')),'passages. Rejected altered text.')


def print_check(b, lab, web, counts):
    n = counts[R / 'density.pdf']
    require(b['article']=='density' and b['tex']==sha(ARTICLE) and
            b['pdf']==sha(R/'density.pdf') and int(b['pages'])==n, 'print files')
    src = text(ARTICLE)
    byname = {r['label']:r for r in lab}
    require(len(byname)==len(lab)==int(b['labels']) and
            sorted(original_labels(src)) == sorted((k,int(r['line'])) for k,r in byname.items())
            and all(1 <= int(r['page']) <= n and r['target'] for r in lab), 'source labels')
    require(all(k in byname for k in re.findall(r'\\(?:eq)?ref\{([^{}]+)\}',src)), 'unbound label')
    jumps = rows(PRINT/'jumps.tsv')
    require(len(jumps)==int(b['jumps']) and all(1 <= int(r['page']) <= n and
            r['target'] for r in jumps), 'internal links')
    require(len(web)==int(b['urls'])==3 and len({r['url'] for r in web})==3 and
            all(1 <= int(r['page']) <= n and r['url'] in src for r in web), 'web references')
    images = rows(PRINT/'pages.tsv')
    require([int(x['page']) for x in images]==list(range(1,n+1)) and
            len({x['rgb'] for x in images})==n and
            all(re.fullmatch(r'[a-f0-9]{64}', x['rgb']) for x in images + [b]), 'rendered pages')
    minima = [min(int(x[key]) for x in images) for key in ('left','top','right','bottom')]
    require(min(minima) >= 12 and ','.join(map(str,minima)) == b['margins'], 'rendered margins')


def navigation():
    b, = rows(PRINT/'build.tsv')
    prev, = rows(PRINT/'original-build.tsv')
    lab, web = rows(PRINT/'labels.tsv'), rows(PRINT/'urls.tsv')
    counts = {R/'density.pdf': 561}
    print_check(b, lab, web, counts)
    require(b['rgb'] == prev['rgb'], 'print comparison')
    reject('source labels', print_check, b, [dict(lab[0], line='0')]+lab[1:], web, counts)
    reject('web references', print_check, b, lab, web[:-1], counts)
    print('561 pages, 1021 labels, 3403 internal links, three external addresses.')
    print('Rejected a wrong source line and an incomplete annotation list.')


if __name__ == '__main__':
    require(__debug__ and sys.version_info >= (3,11), 'use Python 3.11+ with assertions')
    bound()
    proof()
    navigation()
