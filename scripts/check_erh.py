"""R28 article, provenance and example checks. Python 3.11+, standard library.

Use an unmodified LF checkout. No downloads. The optional source checks need
the pinned OpenAI math files and, separately, the local Peano Git objects.
This program checks finite records. It does not establish PA provability.
"""
import argparse
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
VERSION = 'v1.24.0'
REL = ROOT / 'releases' / VERSION
DOC = ROOT / 'verification/erh'
SRC = ROOT / 'research/erh'
CONT = SRC / 'continuation'
PIN = 'd8a83e95f2784780115951f4e26343f0de305676'
PE = '61c65a27139ab76a55582056ee75f876c21ca669'
PS = 'a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1'
PROGRAMS = ('zero', 'statement', 'trace', 'height', 'clock', 'activation', 'continuation')
NAMES = ('preamble front statement foundations fields analysis zero '
         'reciprocity primes prices admissible pressure upper assembly '
         'reflection digits conclusion plane envelopes bibliog').split()
OPT = ['-B', '-E', '-X', 'utf8']


def require(truth, message):
    if not truth:
        raise ValueError(message)


def invalid(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise ValueError('accepted a deliberately invalid input')


def digest(b):
    return sha256(b).hexdigest()


def read_json(path):
    return json.loads(path.read_bytes())


def safe(root, name):
    p = PurePosixPath(name)
    require(not p.is_absolute() and name and '..' not in p.parts and
            not re.search(r'[:\\\x00-\x1f]', name), 'unsafe path')
    f = root / p
    require(root.resolve() in f.resolve().parents, 'outside expected directory')
    return f


def checked(root, name, h):
    data = safe(root, name).read_bytes()
    require(digest(data) == h, 'digest ' + name)
    return data


def relpath(p):
    return p.relative_to(ROOT).as_posix()


def records():
    manifest = read_json(ROOT / 'verification/erh-files.json')
    require(manifest['version'] == VERSION and manifest['schanuel_revision'] == PE, 'edition')
    files = manifest['files']
    for p in (REL / 'erh.tex', REL / 'erh.pdf', DOC.with_suffix('.md'), SRC / 'SHA256SUMS',
              CONT / 'PROJECT.md', CONT / 'RESEARCH.md', DOC / 'sources.json',
              DOC / 'citations.json', DOC / 'components.json', DOC / 'versions.md',
              DOC / 'findings.md', DOC / 'reproduction.md', DOC / 'sources.md',
              CONT / 'history/analysis-original.md.txt', ROOT / 'scripts/check_erh.py',
              ROOT / 'scripts/check_erh_frobenius.py', DOC / 'frobenius.md',
              ROOT / 'research/erh-zero-test-frobenius-diagnostic-2026-12-17.md',
              ROOT / 'scripts/check_previous_schanuel.py', ROOT / 'verification/schanuel-files.json'):
        require(relpath(p) in files, 'manifest omits ' + p.name)
    for name, value in files.items():
        checked(ROOT, name, value)
    for folder in (DOC, SRC, REL):
        for p in folder.rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc':
                require(relpath(p) in files, 'unrecorded ' + relpath(p))
    require(files['releases/v1.23.0/schanuel.tex'] == PS, 'plane proof')
    print('Article record:', len(files), 'digests and ERH folder coverage')
    invalid(checked, ROOT, 'releases/v1.23.0/schanuel.tex', '0'*64)
    invalid(safe, ROOT, '../missing')


def texcheck(b):
    s = b.decode()
    require('\r' not in s and s.count(r'\begin{document}') == s.count(r'\end{document}') == 1,
            'article encoding or structure')
    require(not re.search(r'\\(?:input|include|includegraphics|write18)\b', s), 'outside input')
    labels = Counter(re.findall(r'\\label\{([^}]+)\}', s))
    require(labels and max(labels.values()) == 1, 'label repeated')
    require({'st:target', 'ze:exact', 'pr:target', 'pc:input', 'ad:admissible',
             'up:bound', 'as:construction', 'sec:conclusion'} <= labels.keys(), 'claim location')
    refs = re.findall(r'\\(?:eqref|ref|pageref)\{([^}]+)\}', s)
    require(set(refs) <= labels.keys(), 'label missing')
    cites = {c.strip() for line in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}', s)
             for c in line.split(',')}
    bib = re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}', s)
    require(len(set(bib)) == len(bib) and cites == set(bib), 'bibliography')
    return len(labels), len(refs), len(cites)


def pdfcheck(b):
    require(b.startswith(b'%PDF-') and b.rstrip().endswith(b'%%EOF'), 'PDF envelope')


def components(b):
    rows = read_json(DOC / 'components.json')
    require([r['file'] for r in rows] == [name + '.tex' for name in NAMES], 'section order')
    parts = []
    for row in rows:
        module = checked(CONT / 'modules', row['file'], row['sha256']).rstrip()
        first = sum(c.count(b'\n') for c in parts) + len(parts) + 2
        require(row['lines'] == [first, first + module.count(b'\n')], 'section bounds')
        parts.append(b'% ===== ' + row['file'].encode() + b' =====\n' + module + b'\n')
        if row['file'] == 'preamble.tex':
            parts.append(b'\\begin{document}\n')
    parts.append(b'\\end{document}\n')
    require(b'\n'.join(parts) == b, 'assembly')


def article():
    data = (REL / 'erh.tex').read_bytes()
    pdf = (REL / 'erh.pdf').read_bytes()
    a, b, c = texcheck(data)
    pdfcheck(pdf)
    components(data)
    print('ERH:', len(NAMES), 'modules,', a, 'labels,', b, 'references,', c, 'works')
    for example in (br'\label{st:target}', br'\ref{new-unknown}', br'\cite{new-unknown}',
                    br'\input{unapproved}'):
        invalid(texcheck, data + example)
    invalid(components, data.replace(b'Peano', b'Paeno', 1))
    invalid(pdfcheck, pdf[:128])
    # Also execute the published assembly program in a fresh directory.
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'modules').mkdir()
        for name in NAMES:
            p = 'modules/' + name + '.tex'
            (root / p).write_bytes((CONT / p).read_bytes())
        subprocess.check_output([sys.executable, *OPT, str(CONT / 'combine.py')], cwd=root)
        require((root / 'erh.tex').read_bytes() == data, 'independent assembly')
    print('Both assemblies match. Rejected 6 altered article inputs.')


def range_hash(b, tag):
    match = re.fullmatch(r'L([1-9]\d*)(?:-L([1-9]\d*))?', tag)
    require(match, 'line notation')
    a, z = int(match[1]), int(match[2] or match[1])
    lines = b.rstrip(b'\n').split(b'\n')
    require(1 <= a <= z <= len(lines) and any(x.strip() for x in lines[a-1:z]), 'range')
    return digest(b'\n'.join(lines[a-1:z]) + b'\n')


def md_targets(txt):
    # A coefficient operator followed by a factor in displayed mathematics
    # (e.g. the crossing calculation) has the same punctuation as a link.
    prose = re.sub(r'(?ms)^[ \t]*\$\$[ \t]*\n.*?^[ \t]*\$\$[ \t]*$', '', txt)
    return re.findall(r'\]\(([^ )\n]+)\)', prose)


def links():
    require(md_targets('[a](one)\n$$\n[x](y)\n$$\n[b](two)') == ['one', 'two'],
            'displayed mathematics and links')
    count = 0
    paths = [DOC.with_suffix('.md'), *DOC.glob('*.md'), *SRC.rglob('*.md'),
             ROOT / 'research/erh-zero-test-frobenius-diagnostic-2026-12-17.md']
    for p in paths:
        txt = p.read_text(encoding='utf8')
        for target in md_targets(txt):
            if target.startswith(('http:', 'https:', '#')):
                continue
            path, sep, anchor = target.partition('#')
            q = (p.parent / unquote(path)).resolve()
            require(ROOT in q.parents and q.exists(), 'link in ' + relpath(p) + ' to ' + target)
            if sep and re.match(r'L\d', anchor):
                range_hash(q.read_bytes(), anchor)
            count += 1
    print('Local ERH paths:', count, 'checked, excluding prose anchors')


def replay():
    for name in ('seed', 'old-zero', *PROGRAMS, 'frobenius'):
        if name == 'seed':
            args = [str(SRC / 'check.py')]
        elif name == 'old-zero':
            args = [str(SRC / 'zero_test.py'), '--self-test']
        elif name == 'frobenius':
            args = [str(ROOT / 'scripts/check_erh_frobenius.py')]
        else:
            args = [str(CONT / 'checks' / ('check_' + name + '.py'))]
        b = subprocess.check_output([sys.executable, *OPT, *args], cwd=ROOT)
        require(b.replace(b'\r\n', b'\n') == (DOC / 'examples' / (name + '.txt')).read_bytes(),
                'example output ' + name)
    print('Working checks and eight new diagnostic programs match all ten saved outputs.')



def location(ref):
    m = re.fullmatch(r'https://github\.com/([^/]+/[^/]+)/(tree|blob)/([a-f0-9]{40})(?:/(.+))?', ref)
    require(m, 'source URL ' + ref)
    repo, kind, version, name = m.groups()
    name = unquote(name or '')
    require(repo in {'openai/math', 'elliotglazer/peano-proofs', 'elliotglazer/protocols'},
            'source repository')
    if repo == 'openai/math':
        require(version == PIN, 'math source version')
    if name:
        require(not PurePosixPath(name).is_absolute() and '..' not in PurePosixPath(name).parts
                and re.fullmatch(r'[\w./-]+', name), 'source path')
    return repo, kind, version, name


def match_source(row, b):
    require(digest(b) == row['sha256'] and len(b) == row['bytes'], 'external digest ' + row['url'])
    require(sha1(b'blob %d\0' % len(b) + b).hexdigest() == row['oid'], 'Git object')


def sources(math, git_repo, protocol):
    rows = read_json(DOC / 'sources.json')
    idx = {r['url']: r for r in rows}
    require(idx and len(idx) == len(rows), 'source object list')
    payload = {}
    used = Counter()
    for ref, row in idx.items():
        repo, kind, rev, path = location(ref)
        require(re.fullmatch('[a-f0-9]{40}', row['oid']), 'object ID')
        require((kind == 'blob') == ('sha256' in row), 'file type')
        if kind == 'blob':
            require(re.fullmatch('[a-f0-9]{64}', row['sha256']) and row['bytes'] >= 0, 'file digest')
        data = None
        if repo == 'openai/math' and math is not None and kind == 'blob':
            data = safe(math, path).read_bytes()
        if repo == 'elliotglazer/peano-proofs':
            if git_repo is not None:
                spec = rev + ':' + path if path else rev + '^{tree}'
                cmd = ['git', '-C', str(git_repo)]
                oid = subprocess.check_output([*cmd, 'rev-parse', '--verify', spec], text=True).strip()
                require(oid == row['oid'], 'historical object ' + ref)
                if kind == 'blob':
                    data = subprocess.check_output([*cmd, 'cat-file', 'blob', oid])
            elif path and kind == 'blob':
                current = safe(ROOT, path)
                if current.is_file() and digest(current.read_bytes()) == row['sha256']:
                    data = current.read_bytes()
        if repo == 'elliotglazer/protocols' and protocol is not None:
            data = protocol.read_bytes()
        if data is not None:
            match_source(row, data)
            payload[ref] = data
            used[repo] += 1
    links = read_json(DOC / 'citations.json')
    ranges = count = 0
    require(links and len(links) == len({r['url'] for r in links}), 'citation list')
    for row in links:
        url = row['url']
        base, _, tag = url.partition('#')
        source = row['source']
        require(source in idx and base.replace('/blob/v1.23.0/', '/blob/' + PE + '/', 1) == source,
                'source lookup ' + url)
        require(row['locations'], 'source locations')
        for doc in row['locations']:
            text = safe(ROOT, doc).read_text(encoding='utf8')
            if doc.endswith('/bibliog.tex') and '/tree/' + PIN + '/preprints/' in url:
                require(('\\OpenAIPaper{' + url.rsplit('/', 1)[1] + '}') in text, 'paper directory')
            else:
                require(url in text, 'citation in ' + doc)
        require(bool(tag) == ('range_lf' in row), 'fragment type')
        if tag:
            ranges += 1
            require(re.fullmatch(r'L[1-9]\d*(?:-L[1-9]\d*)?', tag) and
                    re.fullmatch('[0-9a-f]{64}', row['range_lf']), 'fragment format')
            if source in payload:
                require(range_hash(payload[source], tag) == row['range_lf'], 'cited range ' + tag)
                count += 1
    if math is not None and git_repo is not None:
        require(count == ranges, 'not all referenced line ranges supplied')
    parts = read_json(DOC / 'excerpts.json')
    known = set(read_json(ROOT / 'verification/erh-files.json')['files'].values())
    known.update(x['sha256'] for x in idx.values() if 'sha256' in x)
    n = 0
    for part in parts:
        key = part['path']
        tag = 'L%d-L%d' % (part['first'], part['last'])
        if key.startswith('https://'):
            require(key in idx, 'external excerpt source')
            raw = payload.get(key)
        else:
            raw = safe(ROOT, key).read_bytes()
        known.add(part['sha256'])
        if raw is not None:
            require(range_hash(raw, tag) == part['sha256'], 'passage ' + key + '#' + tag)
            n += 1
    mentioned = set()
    for folder in ('history', 'notes', 'checks'):
        for f in (CONT / folder).rglob('*.md'):
            mentioned.update(re.findall(r'(?<![a-f0-9])[a-f0-9]{64}(?![a-f0-9])',
                                        f.read_text(encoding='utf8')))
    missing = mentioned - known
    require(missing == {'28ffce96696089859693a1d33a5c09af7a47e6fe42dec11181ecc236cbff4240'},
            'unexpected historical gap ' + str(sorted(missing)))
    require(missing.pop() in (DOC / 'versions.md').read_text(encoding='utf8'),
            'missing version record')
    print('Working digests:', len(mentioned), 'including 1 recorded archival gap,',
          n, 'of', len(parts), 'excerpts checked')
    print('Source index:', len(idx), 'objects,', len(links), 'citations,', ranges, 'line fragments')
    print('Available bytes checked:', sum(used.values()), 'files,', count, 'cited line ranges')
    for key in sorted(used):
        print(key, used[key])
    invalid(range_hash, b'a\nb\n', 'L1-L3')
    invalid(range_hash, b'a\nb\n', 'L2-L1')
    invalid(location, 'https://github.com/openai/math/blob/main/document')
    invalid(location, 'https://github.com/openai/math/blob/' + PIN + '/../document')
    print('Rejected 2 bad paths or digests, 2 impossible ranges and 2 invalid source URLs.')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--math', type=Path, help='pinned OpenAI math source directory')
    cli.add_argument('--peano-git', type=Path, help='Peano Git checkout with the historical objects')
    cli.add_argument('--protocol', type=Path, help='Protocol_A.md at the recorded revision')
    args = cli.parse_args()
    require(sys.version_info >= (3, 11) and sys.flags.optimize == 0,
            'use Python 3.11 or later, with assertions enabled')
    records()
    article()
    links()
    sources(args.math, args.peano_git, args.protocol)
    replay()
    print('The record checks passed. Mathematical validity requires the paper arguments.')


if __name__ == '__main__':
    main()
