"""Generate or check the paper's source and application index, using only local files."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
PIN = 'a41915e0ff87cecea74bdae2913db9b498a39c90'
AXIOM = f'https://github.com/AxiomMath/CFSG/blob/{PIN}/CFSG/'
PAPER = ROOT.parent / 'Papers' / 'transfer.tex'
TARGET = ROOT / 'APPLICATIONS.md'


def read_source(name):
    return (ROOT / name).read_text(encoding='utf8')


def get_flat_source():
    master = read_source('transfer.tex')
    assert master.count(PIN) >= 1
    pattern = r'(?m)^\\input\{(T\d\d)/section\}$'
    order = re.findall(pattern, master)
    assert sorted(order) == [f'T{i:02}' for i in range(1, 31)]
    flat = re.sub(pattern, lambda m: read_source(m[1]+'/section.tex').rstrip('\n'), master)
    assert flat == PAPER.read_text(encoding='utf8')
    return flat, order


def link(label, ref):
    return f'[{label}]({ref})'


def extract():
    text, order = get_flat_source()
    columns = [''] * 5 + order + ['']
    sections = list(re.finditer(r'(?m)^\\section\{([^}]+)\}', text))
    assert len(sections) == len(columns)
    out = ['# Source applications in the classification paper', '',
           'The first column leads to the exact passage in the [standalone manuscript](../Papers/transfer.tex). The second leads to the proof at [AxiomMath revision '+ PIN[:8] +'](https://github.com/AxiomMath/CFSG/tree/'+ PIN +'). The last column gives the range or description printed in the paper. Additional ranges are in the linked supplements.', '',
           'These entries locate uses of the source, including comparisons, omissions and replacements. Their mathematical status is given by the surrounding argument and [inventory](INVENTORY.md). The links do not describe the full import graph.', '']
    count = 0
    references = {'ax': 0, 'supp': 0, 'suppfile': 0}
    for j, sec in enumerate(sections):
        number = j + 1
        stop = sections[j + 1].start() if number < len(sections) else text.index(r'\begin{thebibliography}')
        contents = text[sec.start():stop]
        lineno = text.count('\n', 0, sec.start()) + 1
        out += [f'## Section {number}', '', link(sec[1], f'../Papers/transfer.tex#L{lineno}'), '']
        row = columns[j]
        if row:
            out += [link('Supplement ' + row[1:], row+'.md') + ' · ' +
                    link('Application check', row+'/Reading.md'), '']
        supplemental = []
        for hit in re.finditer(r'\\supp(file)?\{(\d\d)\}\{([^}]+)\}', contents):
            key = 'suppfile' if hit[1] else 'supp'
            references[key] += 1
            file = 'T' + hit[2] + ('/' + hit[3] if hit[1] else '') + '.md'
            assert (ROOT / file).is_file()
            entry = link(hit[2] + (' ' + hit[3] if hit[1] else ''), file)
            if entry not in supplemental:
                supplemental.append(entry)
        if supplemental:
            out += ['Further notes include ' + ', '.join(supplemental) + '.', '']
        found = list(re.finditer(r'\\ax\{([^}]+)\}', contents))
        if not found:
            continue
        out += ['| Use | Proof | Passage |', '| --- | --- | --- |']
        for ordinal, hit in enumerate(found, 1):
            count += 1
            references['ax'] += 1
            name = hit[1].replace(r'\_', '_').replace('\n', '')
            start = contents.index('{', hit.end())
            end = start + 1
            depth = 1
            while depth:
                ch = contents[end]
                if contents[end-1] != '\\':
                    depth += (ch == '{') - (ch == '}')
                end += 1
            info = ' '.join(contents[start+1:end-1].split()).replace('--', '–').replace('|', '&#124;')
            rg = re.search(r'(\d+)–(\d+)', info)
            loc = f'#L{rg[1]}-L{rg[2]}' if rg else ''
            dest = f'../Papers/transfer.tex#L{lineno + contents.count(chr(10), 0, hit.start())}'
            short = name.split('/')[-1]
            a = link(f'{number}.{ordinal:02}', dest)
            b = link(short, AXIOM + name + '.lean' + loc)
            out.append(f'| {a} | {b} | {info} |')
        out.append('')
    for key, val in references.items():
        assert val == text.count('\\' + key + '{')
    print(f'{len(sections)} sections and {count} source references.')
    return '\n'.join(out).rstrip() + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Rebuild the index.')
    if not __debug__:
        raise SystemExit('Python assertions are required.')
    args = parser.parse_args()
    current = extract()
    if args.write:
        TARGET.write_text(current, encoding='utf8', newline='\n')
    if current != TARGET.read_text(encoding='utf8'):
        raise SystemExit('Index differs from the one in this directory.')
    print('Source index agrees with the paper.')
