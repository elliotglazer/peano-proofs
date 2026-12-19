"""Rebuild or check APPLICATIONS.md from the assembled TeX and a local AX Git repository."""
import argparse
import hashlib
import io
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT.parent / 'Papers' / 'transfer.tex'
INDEX = ROOT / 'APPLICATIONS.md'
PIN = 'a41915e0ff87cecea74bdae2913db9b498a39c90'
AX = 'https://github.com/AxiomMath/CFSG/'
BASE = f'{AX}blob/{PIN}/CFSG/'
TEX = '../Papers/transfer.tex#L'
INCLUDE = re.compile(r'^\\input\{(T\d\d/(?:section|edition-bib))\}$', re.M)
SECTION = re.compile(r'^\\section\{([^{}]+)\}(?:\\label\{([^{}]+)\})?', re.M)
USE = re.compile(r'\\ax\{(\w+(?:/\w+)*)\}\s*\{((?:[^{}]|\{[^{}]*\})*)\}', re.ASCII)
NOTE = re.compile(r'\\suppfile\{(\d\d)\}\{([\w/-]+)\}|\\supp\{(\d\d)\}', re.ASCII)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def assemble():
    master = (ROOT / 'transfer.tex').read_text(encoding='utf8')
    includes = INCLUDE.findall(master)
    order = [p[:3] for p in includes if p.endswith('/section')]
    require(sorted(order) == [f'T{i:02}' for i in range(1, 31)], 'Unexpected section inputs')
    text = INCLUDE.sub(lambda m: (ROOT / (m[1]+'.tex')).read_text(encoding='utf8').rstrip('\n'), master)
    require(text == PAPER.read_text(encoding='utf8'), 'Assembled TeX and standalone paper differ')
    require(r'\input' not in text and '%' not in text, 'Review TeX input or comment syntax')
    require(r'\newcommand{\ax}[2]{\href{' + BASE + '#1.lean}{#2}}' in text and
            AX+'tree/'+PIN in text, 'Wrong source macro or bibliography revision')
    return text, order


def sources(repo, paths):
    git = ['git', '--no-replace-objects', '--no-lazy-fetch', '-C', str(repo)]
    commit = subprocess.check_output(git + ['rev-parse', '--verify', PIN+'^{commit}'])
    require(commit.strip().decode() == PIN, 'Source commit unavailable')
    request = ''.join(f'{PIN}:CFSG/{name}\n' for name in paths).encode()
    stream = io.BytesIO(subprocess.check_output(git + ['cat-file', '--batch'], input=request))
    files, digest = {}, hashlib.sha256()
    for name in paths:
        fields = stream.readline().split()
        require(len(fields) == 3 and fields[1] == b'blob', f'Missing AX blob {name}')
        oid, _, size = fields
        raw = stream.read(int(size))
        require(stream.read(1) == b'\n' and hashlib.sha1(b'blob '+size+b'\0'+raw).hexdigest()
                == oid.decode(), f'Damaged AX blob {name}')
        digest.update(f'CFSG/{name}\t{hashlib.sha256(raw).hexdigest()}\n'.encode())
        require(raw.strip(), f'Empty file {name}')
        files[name] = raw.decode('utf8').removesuffix('\n').split('\n')
    require(not stream.read(), 'Unexpected extra object data')
    return files, digest.hexdigest()


def spans(info, lines, key):
    # Only numbers following "line(s)" are locations. The others include theorem numbers.
    match = re.search(r'\blines? (?=\d)', info)
    if not match:
        require(not re.search(r'\d+–\d+|\blines?\b(?! argument)', info), f'{key} unparsed {info}')
        return []
    tail = info[match.end():]
    require(re.fullmatch(r'\d+(?:–\d+)?(?:(?:, | and )\d+(?:–\d+)?)*(?: ff\.|\)| of [^\d]*)?', tail),
            f'{key} unsupported locations {tail}')
    result = []
    for start, stop in re.findall(r'(\d+)(?:–(\d+))?', tail):
        lo, hi = int(start), int(stop or start)
        require(1 <= lo <= hi <= len(lines) and any(x.strip() for x in lines[lo-1:hi]),
                f'{key} invalid or blank lines {lo}-{hi} in {len(lines)} lines')
        result.append(f'#L{lo}' + (f'-L{hi}' if stop else ''))
    return result


def generate(repo):
    text, order = assemble()
    sha = hashlib.sha256(text.encode()).hexdigest()
    body = text.split(r'\begin{document}', 1)[1]
    sections = list(SECTION.finditer(text))
    notes, uses = list(NOTE.finditer(text)), list(USE.finditer(text))
    for macro, count in [('section', len(sections)), ('ax', len(uses)), ('supp(?:file)?', len(notes))]:
        require(len(re.findall(r'\\'+macro+r'\b', body)) == count, f'Unparsed {macro} command')
    require(len(sections) == len(order)+6, 'Unexpected section count')
    files, source_sha = sources(repo, sorted({m[1]+'.lean' for m in uses}))
    out = ['# Source applications in the classification paper', '',
           'The first column leads to the exact passage in the [standalone manuscript](../Papers/transfer.tex). '
           f'The second leads to the proof at [AxiomMath revision {PIN[:8]}]({AX}tree/{PIN}). '
           'The last column gives the range or description printed in the paper. Additional ranges are in the linked supplements.', '',
           'These entries locate uses of the source, including comparisons, omissions and replacements. '
           'Their mathematical status is given by the surrounding argument and [inventory](INVENTORY.md). '
           'The links do not describe the full import graph.', '']
    line = lambda m: text.count('\n', 0, m.start()) + 1
    ranges = singles = unnumbered = nuses = nnotes = 0
    for number, sec in enumerate(sections, 1):
        end = sections[number].start() if number < len(sections) else text.index(r'\begin{thebibliography}')
        out += [f'## Section {number}', '', f'[{sec[1]}]({TEX}{line(sec)})', '']
        if 6 <= number <= 35:
            row = order[number-6]
            require(sec[2] == 's'+row[1:], f'Section {number} does not match {row}')
            out += [f'[Supplement {row[1:]}]({row}.md) · [Application check]({row}/Reading.md)', '']
        extra = []
        for hit in NOTE.finditer(text, sec.start(), end):
            nnotes += 1
            label = f'{hit[1]} {hit[2]}' if hit[1] else hit[3]
            note = f'[{label}](T{label.replace(" ", "/")}.md)'
            if note not in extra:
                extra.append(note)
        if extra:
            out += ['Further notes include '+', '.join(extra)+'.', '']
        found = list(USE.finditer(text, sec.start(), end))
        if not found:
            continue
        out += ['| Use | Proof | Passage |', '| --- | --- | --- |']
        for j, hit in enumerate(found, 1):
            key, path = f'{number}.{j:02}', hit[1]+'.lean'
            info = ' '.join(hit[2].split()).replace('--', '–').replace('|', '&#124;')
            refs = spans(info, files[path], f'{key} {path}')
            nuses += 1
            ranges += sum('-L' in r for r in refs)
            singles += sum('-L' not in r for r in refs)
            unnumbered += not refs
            short = hit[1].split('/')[-1]
            out.append(f'| [{key}]({TEX}{line(hit)}) | [{short}]({BASE}{path}{refs[0] if refs else ""}) | {info} |')
        out.append('')
    require((nuses, nnotes) == (len(uses), len(notes)), 'References outside indexed sections')

    summary = (f'{len(sections)} sections, {nuses} applications, {len(files)} distinct AX files, '
               f'{ranges} closed ranges, {singles} individual lines or starting lines and '
               f'{unnumbered} descriptions without line numbers.')
    print(summary)
    print(f'Manuscript SHA-256 (UTF-8, LF) {sha}\nSource list SHA-256 {source_sha}')
    out += ['## Index verification and changes', '',
            summary+' Where the paper specifies several locations, the link opens the first. '
            'The check covers every listed location. For “ff.” it checks the starting line only. '
            'A descriptive reference leads to the file.', '',
            'The earlier index (SHA-256 `b3dbd4296266b6268f23cabdc5fe999a21f52da1edd312e408d56eff3adbd367`) '
            'had 580 entries. At the change to the 174-page manuscript '
            '(SHA-256 `18b363691f252a233de7a4485460aaf022eac77b68d8f93c2fc63098a11d570e`), '
            'all 36 section headings moved and none of those 580 manuscript line numbers still marked a source call. '
            'Comparing paths and descriptions in order retained 573 occurrences, removed seven and added two. '
            'Ten references giving a single line or starting line now open there. '
            'The following numbers identify rows in that earlier index.', '',
            '* In [§15](#section-15), 15.04–05 on the fixed tuple and surjectivity for the last presentation '
            'gave way to the odd-core reduction and the Held argument. The new 15.04 covers '
            '`simpleBp_two_of_oddCore` and `catalogueBp_two_sporadic` with Held excluded. '
            'The new 15.05 includes the statement of `commute_oddCore_he` and the call in '
            '`footeCoreResidualInput_of_noHe`.',
            '* In [§24](#section-24), 24.12–13 on multiplier orders and cyclicity were replaced by the fixed comparisons '
            'and the cover argument in [Supplement 16](T16/Edition.md). In the subsequent edition the '
            '[normalizer argument](FixedFamilies.md) adds one reference, to the precise statement in '
            'C48SporCoverM22, lines 106–111. The justification is given here by restriction and transfer.',
            '* In [§30](#section-30), 30.06–08 on the two largest sporadic sections were replaced by the '
            '[diagram and weight calculation](BOUNDARY.md) and explicit pullbacks. The following rows moved up three places. '
            'The earlier approach using involution centralizers is retained in the [previous section](Prior/T22.tex).', '',
            'The current index is one entry longer than the 174-page version. See [the intermediate '
            'source files](Prior/README.md) for the historical references and [the source concordance](LOCATORS.md) '
            'for the line numbers of superseded assemblies.', '',
            'The earlier section-only assembler missed the bibliography inputs for Supplements 07 and 16. '
            '[The revised checker](Checks/application_index.py) expands both kinds of input and checks equality '
            'with the standalone paper before generating the index. From the transfer directory run '
            '`python -B Checks/application_index.py /path/to/CFSG.git` against a local Git repository containing '
            'the cited revision. Append `--write` to regenerate after checking the targets. '
            'The option `--self-test` also tests rejection of a missing file, a bad secondary range, '
            'a reversed interval, a blank line and an invalid starting line.', '',
            f'The manuscript SHA-256 for this index is `{sha}` (UTF-8 with LF). '
            'In increasing path order, concatenate the repository path, a tab, the lowercase SHA-256 of the raw Git blob '
            'and LF for each distinct cited file. The resulting UTF-8 list has SHA-256 '
            f'`{source_sha}`.', '']
    result = '\n'.join(out)
    local = re.findall(r'\]\(([^)#]+\.md)\)', result)
    for target in set(local) | {'Checks/application_index.py'}:
        path = ROOT
        for part in Path(target).parts:
            require(part in {item.name for item in path.iterdir()}, f'Wrong path or case in {target}')
            path = path / part
        require(path.is_file(), f'Missing local file {target}')
    print(f'{len(local)} local note links, {len(set(local))} distinct local files.')
    return result


def negative_tests(repo):
    for info in ('lines 1–2 and 3–4', 'lines 3–2', 'line 2', 'lines 4 ff.'):
        try:
            spans(info, ['a', '', 'b'], 'test')
        except ValueError:
            continue
        raise ValueError(f'Accepted {info}')
    try:
        sources(repo, ['Assembly/Reduction.lean', 'not-an-AX-path.lean'])
    except ValueError as exc:
        require(str(exc) == 'Missing AX blob not-an-AX-path.lean', 'Unexpected Git failure')
        print('All five negative tests passed.')
        return
    raise ValueError('Accepted missing source')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path, help='Local Git repository containing the AX revision')
    parser.add_argument('--write', action='store_true', help='Replace APPLICATIONS.md after validation')
    parser.add_argument('--self-test', action='store_true', help='Run five negative tests')
    args = parser.parse_args()
    current = generate(args.repo)
    if args.self_test:
        negative_tests(args.repo)
    if args.write:
        INDEX.write_text(current, encoding='utf8', newline='\n')
    require(INDEX.read_text(encoding='utf8') == current, 'Stale or altered index. Recheck, then use --write.')
    print('Application index agrees with the paper and the pinned source files.')
