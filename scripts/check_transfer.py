"""Reproduce selected finite checks and reading-copy comparisons for the induction papers."""
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from release_text import require, reject

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'verification/public/transfer'
GI = 'research/graph-isomorphism/Checks/'
PL = 'research/isigma-transfers/pl/'
CF = 'research/cfsg-transfer/Work/Transfer/'
PG = 'research/isigma-transfers/prime-gaps/Review/sieve/'


def rows(name):
    with (HERE / name).open(encoding='utf8', newline='') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def checksum(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def within(path):
    return not path.is_absolute() and '..' not in path.parts


def snapshots():
    docs = rows('articles.tsv')
    require(len(docs) == len({r['path'] for r in docs}) == 18, 'article list')
    images = {row['path']: row for row in rows('../page-images.tsv')}
    require(sum(int(r['page_count']) for r in docs) == 1563, 'added articles')
    principal = 0
    pages = 0
    for row in docs:
        f = row['path']
        require(within(Path(f)) and f.startswith('releases/') and f.endswith('.tex'), 'article path')
        pdf = images[f[:-3]+'pdf']
        require(checksum(f) == row['reading_sha256'] and pdf['pages'] == row['page_count'],
                'reading file ' + f)
        if (ROOT / f).with_name('README.md').exists():
            principal += 1
            pages += int(row['page_count'])
            require(row['reading_sha256'] == row['source_sha256'] and
                    pdf['source_sha256'] == pdf['public_sha256'] and
                    row['review_pages'] == row['label_edits'] == '-', 'publication difference ' + f)
    require(principal == 10 and pages == 663, 'principal papers')
    # Count each current classification paper once. Omit the superseded audit.
    parts = ['odd-order', 'embedding', 'rank-two', 'low-rank', 'double-covers']
    result = ['releases/cfsg-v2.0.0/cfsg.pdf']
    result += [f'releases/{p}-v1.0.0/{p}.pdf' for p in parts]
    result += ['releases/cfsg-transfer-v1.0.0/transfer.pdf']
    sizes = [int(images[k]['pages']) for k in result]
    require(sizes == [78, 171, 134, 114, 167, 104, 174] and sum(sizes) == 942, 'classification series')
    vi = int(images['releases/abelian-sylow-v1.0.0/abelian-sylow.pdf']['pages'])
    require(vi == 126 and sum(sizes[1:6]) + vi == 816 and sum(sizes) + vi == 1068, 'Part VI series')
    papers = 'research/cfsg-transfer/Work/Papers/'
    supplements = [int(v['pages']) for k, v in images.items()
                   if k.startswith(papers) and k != papers + 'transfer.pdf']
    draft = int(images['research/cfsg-transfer/Abelian/abelian-sylow.pdf']['pages'])
    require(draft == 126 and len(supplements) == 10 and sum(supplements) == 464, 'working papers')
    require(sum(sizes) + vi + sum(supplements) == 1532, 'working collection')
    old = rows('readings.tsv')
    require(len(old) == len({r['edition_path'] for r in old}) == 60, 'earlier texts')
    for row in old:
        k = row['edition_path']
        require(within(Path(k)) and k.startswith('verification/public/transfer/earlier/') and
                k.endswith('/'+row['source_path']) and checksum(k) == row['edition_sha256'],
                'earlier reading ' + k)
    print('Eight classification papers, 1068 pages. Parts I-VI, 816 pages. With ten supplements, 1532 pages.')
    print('Ten unchanged pairs, 663 pages. Eight supporting papers and 60 earlier files located.')


def ledgers():
    n = 0
    index = rows('ledgers.tsv')
    for record in index:
        name, base = record['ledger'], record['directory']
        require(within(Path(name)) and within(Path(base)), 'ledger name')
        seen = set()
        for row in (ROOT / name).read_text(encoding='utf8').splitlines():
            expected, entry = row.split('  ', 1)
            p = (ROOT / base / entry).resolve()
            require(p.is_relative_to(ROOT) and p not in seen and p.is_file(), 'ledger item ' + entry)
            require(sha256(p.read_bytes()).hexdigest() == expected, 'ledger hash ' + entry)
            seen.add(p)
        require(len(seen) == int(record['entries']), name)
        n += len(seen)
    require(len(index) == len({r['ledger'] for r in index}) == 43 and n == 4210, 'ledger count')
    print(len(index), 'inventories and', n, 'recorded file digests verified.')


def compare(actual, expected):
    require(actual == expected, 'output changed')


def run(script, ref, *args):
    data = subprocess.check_output([sys.executable, '-E', '-B', '-X', 'utf8',
                                    str(ROOT/script), *args], cwd=ROOT,
                                   stdin=subprocess.DEVNULL)
    text = data.decode('utf8').replace('\r\n','\n')
    expected = (ROOT / ref).read_text(encoding='utf8')
    if script == PL + 'Review/low/audit.py':
        # This first line records the name and version of the interpreter.
        for t in (text, expected):
            require(re.match(r'^\w+ 3\.[0-9]+\.[0-9]+[a-z0-9]*\n', t), 'runtime line')
        text = text.split('\n', 1)[1]
        expected = expected.split('\n', 1)[1]
    compare(text, expected)
    reject('output changed', compare, text + '0', expected)


def main():
    require(__debug__ and sys.version_info >= (3, 11), 'Python 3.11+ with assertions required')
    snapshots()
    ledgers()
    for example in ('Rev2', 'Rev3generators', 'Rev3transport', 'arithmetic', 'normalized', 'recognize'):
        run(GI + example + '.py', GI + example + '.txt')
    print('Six graph tests reproduced.')
    for name in ('L/check_trees', 'Review/low/audit'):
        run(PL + name + '.py', PL + name + '.txt')
    run(PG + 'check_prices.py', PG + 'output.txt', 'research/prime-gaps-156/data/numbers.json')
    print('Two low-dimensional PL tests and the prime-gap price check reproduced.')
    for name in ('normalize22', 'primeclasses'):
        run(CF + 'Checks/' + name + '.py', CF + 'Checks/' + name + '.txt')
    subprocess.run([sys.executable, '-E', '-B', '-X', 'utf8', CF + 'Prior/reproduce.py'],
                   cwd=ROOT, check=True)
    print('Two class and normalizer calculations and three assemblies matched.')
    print('Eleven altered output controls rejected. No external verifier or theorem check.')


if __name__ == '__main__':
    main()
