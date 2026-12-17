"""Rebuild one of the three papers, converting references to their printed numbers.

Use NAME --build DIR to write, NAME --check DIR to compare, including all indexes.
Paths in the manifests are relative to the polynomial density project.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[2]
ROOT = 'phase-root/log/'
NUMBERS = ROOT + 'pairs.tsv'
BODY = {
    'scales': """
        root/intervals audit/sign audit/powers root/tangent
        review/sum review/measurement root/rate weighted/dyadic weighted/phase
        symmetric/measurement symmetric/coding symmetric/logarithm
        weighted/dictionary symmetric/predict symmetric/lossless
        weighted/support/dictionary review/support/lower symmetric/support/predict
        symmetric/support/lossless weighted/support/physical audit/support/linear
        review/support/optimal/optimal
    """,
    'gaps': 'bias/gap bias/positive gram/direct',
    'fifths': """
        walsh/rows gram/tail walsh/charts ordered/fifth ordered/sparse root/extreme
        walsh/collision walsh/split bias/weights walsh/common
    """
}
TARGETS = {
    'scales': 'prl:tangent prl:common prl:obstacle ps:inverse ps:extended psd:less psd:order pc:mixed pal:linear',
    'gaps': 'pbg:gap pbg:positive pgd:bound',
    'fifths': 'pw5:split pbw:improved',
}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def parts(name):
    middle = ['phase-' + x.replace('/', '/log/', 1) for x in BODY[name].split()]
    return ['arity/preamble', ROOT+name+'-intro'] + middle + [ROOT+name+'-refs']


def references(name, tex):
    labels = re.findall(r'\\label\{([^{}]+)\}',tex)
    require(len(labels)==len(set(labels)), 'duplicate label')
    uses = re.findall(r'\\(?:eqref|ref|pageref|autoref)\*?\{([^{}]+)\}',tex)
    missing = set(uses)-set(labels)
    require(not missing, 'unresolved '+repr(sorted(missing)))
    targets = set(TARGETS[name].split())
    require(targets<=set(uses), 'unreferenced '+repr(targets-set(uses)))
    sources = re.findall(r'\\bibitem\{([^{}]+)\}',tex)
    cites = re.findall(r'\\cite(?:\[[^]]*\])?\{([^{}]+)\}',tex)
    require(set(sources)==set(cites) and len(set(sources))==len(sources), 'sources '+str(set(cites)))
    require(set(cites)<=set(['R37','R38','H']) and 'R38' in cites, 'bibliography')
    require(tex.count(r'\begin{document}')==tex.count(r'\end{document}')==1,'document')
    return len(labels),len(uses),len(cites)


def assemble(name, base=BASE):
    inputs = []
    table = ['first\tlast\tpath']
    readings = ['line\tlabel\tnumber\tpage\tpath']
    chunks = []
    row = 1
    def read(path):
        raw = (base/path).read_bytes()
        inputs.append(sha256(raw).hexdigest()+'  '+path)
        return raw.decode('utf8')
    numbers = {}
    for line in read(NUMBERS).splitlines()[1:]:
        paper, label, num, page, target, lineno = line.split('\t')
        require(paper=='pairs' and label not in numbers,'index '+label)
        numbers[label] = (num,page)
    def convert(match):
        line = row+text.count('\n',0,match.start())
        def replace(m):
            label = m.group()
            num,page = numbers[label]
            require(num,'unnumbered '+label)
            readings.append(f'{line}\t{label}\t{num}\t{page}\t{filename}')
            return num
        return re.sub(r'[a-z][a-z0-9]*:[a-z0-9-]+',replace,match.group())
    order = parts(name)
    require(len(set(order))==len(order),'repeated module')
    for source in order:
        filename = source+'.tex'
        text = read(filename).rstrip()
        require('\r' not in text and text,filename)
        chunk = re.sub(r'\\cite\[([^]]+)\]\{R38\}',convert,text)
        last = row+chunk.count('\n')
        table.append(f'{row}\t{last}\t{filename}')
        chunks.append(chunk)
        row = last+2
    body = '\n\n'.join(chunks)+'\n'
    require(body.count('\n')==row-2,'line count')
    result = {name+'.tex': body, 'INPUTS.sha256':'\n'.join(inputs)+'\n',
              'lines.tsv':'\n'.join(table)+'\n', 'readings.tsv':'\n'.join(readings)+'\n'}
    return {k:v.encode('utf8') for k,v in result.items()}


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('name',choices=sorted(BODY))
    choice=parser.add_mutually_exclusive_group(required=True)
    choice.add_argument('--build',type=Path)
    choice.add_argument('--check',type=Path)
    args=parser.parse_args()
    name=args.name
    data=assemble(name)
    n,u,c=references(name,data[name+'.tex'].decode('utf8'))
    if args.build:
        args.build.mkdir(exist_ok=True,parents=True)
    for k,b in data.items():
        if args.build:
            (args.build/k).write_bytes(b)
        else:
            require((args.check/k).read_bytes()==b,'changed '+k)
        print(sha256(b).hexdigest(),k)
    print(f'{name}: {len(parts(name))} modules, {n} labels, {u} references, {c} citations.')


if __name__=='__main__':
    main()
