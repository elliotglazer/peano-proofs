"""Reproduce the recorded evidence for the Vojta manuscript."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
RELEASE = REPO / 'releases' / 'vojta-v1.0.0'
TEX = RELEASE / 'vojta.tex'
PDF = RELEASE / 'vojta.pdf'
sys.path.insert(0, str(ROOT / 'editor'))
from history import ancestors, digest, modules, require
from assemble import assemble

PUBLIC = '6edd00c8bd8b5f804e899241593ad09293353378'
OPENAI = 'd8a83e95f2784780115951f4e26343f0de305676'
ALPOGE = '91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14'
SOURCES = {
    'elliotglazer/peano-proofs': ('P', (PUBLIC, 'public-v1.40.0')),
    'openai/math': ('V', (OPENAI,)),
    'AndrewVSutherland/alpoge-anon-claude': ('L', (ALPOGE,)),
}
MANIFEST = ROOT / 'SHA256SUMS'
PYTHON = [sys.executable, '-E', '-B', '-X', 'utf8']


def checksums(source):
    unique = set()
    for line in source.read_text(encoding='utf8').splitlines():
        parts = re.fullmatch(r'([a-f0-9]{64})  (.+)', line)
        require(parts and parts[2] not in unique, (source, line))
        unique.add(parts[2])
        yield parts[1], parts[2]


def checksum(path, expected):
    require(path.is_file() and digest(path.read_bytes()) == expected, ('sha256 mismatch', path))


def rejected(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError('a deliberate corruption was accepted')


def manifest():
    expected = {p.resolve() for root in (ROOT, RELEASE) for p in root.rglob('*')
                if p.is_file() and p != MANIFEST and '__pycache__' not in p.parts}
    checked = set()
    for value, name in checksums(MANIFEST):
        path = (ROOT / name).resolve()
        require(path in expected and path not in checked, name)
        checksum(path, value)
        checked.add(path)
    require(checked == expected, ('unrecorded files', expected - checked))
    rejected(checksum, TEX, '0' * 64)
    print('VO-X1', len(checked), 'file digests, false digest rejected')


def module_receipts():
    count = 0
    fixed = ['arithmetic', 'bridge', 'contact', 'geometry']
    records = [ROOT / name / 'SHA256SUMS' for name in fixed]
    records += [ROOT / name / 'review' / 'SHA256SUMS' for name in fixed[1:]]
    records += [ROOT / 'arithmetic/review/sources.sha256']
    for record in records:
        for value, name in checksums(record):
            checksum(record.parent / name, value)
            count += 1
    print('VO-X2', len(records), 'previous inventories,', count, 'file comparisons')


def assembled():
    data = TEX.read_bytes()
    require(assemble().encode() == data, 'section or assembly drift')
    labels = re.findall(rb'\\label\{([^}]+)\}', data)
    references = set(re.findall(rb'\\(?:eq)?ref\{([^}]+)\}', data))
    citations = set(re.findall(rb'\\cite(?:\[[^\]]*\])?\{([^}]+)\}', data))
    bib = re.findall(rb'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}', data)
    require(len(set(labels)) == len(labels) and references <= set(labels), 'labels')
    require(len(bib) == len(set(bib)) and set(bib) == citations, 'bibliography')
    require(PDF.read_bytes().startswith(b'%PDF-'), 'PDF header')
    texts = ancestors(data)
    require(digest(texts['d0']) == '839a8908ac36723dcc8e23fe04173bbc98fc259847b0660dc5050eb0ffb16f22', 'D0')
    rejected(ancestors, data + b'changed\n')
    print('VO-X3', len(modules(data)), 'modules,', len(labels), 'labels,', len(bib),
          'references,', len(texts) - 1, 'restored texts, damaged text rejected')
    return texts


def exact(program, output, *args):
    result = subprocess.run([*PYTHON, str(program), *map(str, args)],
                            cwd=program.parent, check=True, stdout=subprocess.PIPE)
    expected = output.read_bytes()
    # The archived outputs are LF. Windows text streams emit CRLF.
    if sys.platform == 'win32' and result.stdout != expected:
        expected = expected.replace(b'\n', b'\r\n')
    require(result.stdout == expected, ('different output', output.name))


def stages(temp, texts):
    for key in ('d0', 'r2', 'r3'):
        for name, data in modules(texts[key]).items():
            path = temp / key / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(data)
    for key in ('r2', 'r3'):
        for value, name in checksums(ROOT / 'contact/review' / ('sources-' + key + '.sha256')):
            if name.startswith('../../base/') or name.startswith('../../../../'):
                continue
            checksum((temp / key / 'contact/review' / name).resolve(), value)
    (temp / 'd0.tex').write_bytes(texts['d0'])
    exact(ROOT / 'contact/review/d0_binding.py', ROOT / 'contact/review/d0_binding.txt',
          temp / 'd0.tex')
    review = ROOT / 'geometry/review'
    staged = temp / 'r3/geometry/review'
    staged.mkdir(exist_ok=True)
    for name in ('SOURCES.sha256', 'counterchecks.py'):
        shutil.copyfile(review / name, staged / name)
    exact(staged / 'counterchecks.py', review / 'CHECKS.log', '--sources')
    print('VO-X4 opening variants, D0 and R2/R3 receipts, bridge checks')


def diagnostics():
    programs = ['arithmetic/checks', 'contact/counterchecks',
                'arithmetic/review/contact_checks', 'contact/review/selfchecks',
                'editor/diagnostics']
    for name in programs:
        exact(ROOT / (name + '.py'), ROOT / (name + '.txt'))
    print('VO-X5 matched', len(programs), 'additional diagnostic outputs')


def links():
    count = 0
    remote = set()
    for path in ROOT.rglob('*.md'):
        for url in re.findall(r'\]\(([^)\s]+)\)', path.read_text(encoding='utf8')):
            if url.startswith('https://'):
                remote.add(url)
                continue
            target = (path.parent / unquote(urlsplit(url).path)).resolve()
            require(target.is_relative_to(REPO) and target.exists(), ('missing link', path, url))
            count += 1
    remote.update(re.findall(r'\\href\{(https://[^}]+)\}', TEX.read_text(encoding='utf8')))
    print('VO-X6', count, 'local Markdown link paths,', len(remote), 'distinct external links inventoried')
    return remote


def readings(sources, texts, remote):
    roots = dict(zip('PVL', (p.resolve() for p in sources)))
    exact(ROOT / 'arithmetic/sources.py', ROOT / 'arithmetic/sources.tsv', *roots.values())
    count = 0
    for record in ('price-inputs.sha256', 'sources-r3.sha256'):
        for value, name in checksums(ROOT / 'contact/review' / record):
            if name == '../../editor/build/v0/vojta.tex':
                require(value == digest(texts['d0']), 'D0 source')
            elif name.startswith('../../base/'):
                checksum(roots['P'] / name.removeprefix('../../base/'), value)
            elif 'open-math/' in name:
                checksum(roots['V'] / name.split('open-math/')[1], value)
            elif record == 'price-inputs.sha256':
                checksum(ROOT / 'contact/review' / name, value)
            else:
                continue
            count += 1
    files = set()
    for link in remote:
        url = urlsplit(link)
        if url.netloc != 'github.com':
            continue
        parts = unquote(url.path).lstrip('/').split('/')
        repo = '/'.join(parts[:2])
        if repo not in SOURCES:
            continue
        key, valid = SOURCES[repo]
        require(parts[2] in ('tree', 'blob') and parts[3] in valid, 'unsupported ref: '+link)
        path = roots[key].joinpath(*parts[4:])
        require(path.exists() and path.is_file() == (parts[2] == 'blob'), 'file: '+link)
        if url.fragment and url.fragment.startswith('L'):
            m = re.fullmatch(r'L(\d+)(?:-L(\d+))?', url.fragment)
            require(m and 1 <= int(m[1]) <= int(m[2] or m[1]) <= len(path.read_bytes().splitlines()),
                    'lines: '+link)
        files.add(link)
    print('VO-X7 source table,', count, 'pinned comparisons,', len(files), 'GitHub paths and ranges')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', type=Path, nargs=3, metavar=('PEANO', 'OPENAI', 'ALPOGE'))
    args = parser.parse_args()
    require(__debug__ and sys.version_info >= (3, 11), 'use Python 3.11+ with assertions')
    manifest()
    module_receipts()
    texts = assembled()
    with TemporaryDirectory() as tmp:
        stages(Path(tmp), texts)
    diagnostics()
    remote = links()
    if args.sources:
        readings(args.sources, texts, remote)
    print('Evidence checks passed. These checks do not verify the general proof.')


if __name__ == '__main__':
    sys.stdout.reconfigure(newline='\n')
    main()
