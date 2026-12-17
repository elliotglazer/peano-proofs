"""Reassemble the quadratic article, test its labels and map source lines.

Run with --build DIR to write the TeX, input manifest and line ranges.
Run with --check DIR to compare all three outputs to the same filenames in DIR.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[3]
PARTS = """
arity/preamble letters-root/opening
letters-arity/probability letters-geometry/ordered ramsey/translations
letters-arity/prefix letters-classes/classes letters-arity/arity
letters-activation/pair letters-activation/waves letters-root/induction
letters-root/extreme letters-activation/restore letters-root/ambient
letters-activation/split letters-classes/vertices lower-pair/select
letters-gauss/covariance diffuse-pair/gaussian diffuse-pair/edges
letters-gauss/moments letters-classes/proper letters-poisson/atom
letters-root/labels letters-poisson/poisson letters-poisson/intensity
letters-poisson/counts letters-geometry/relations letters-root/relations
letters-ray/setup letters-orbit/packing letters-ray/coherent letters-orbit/selection
letters-activation/ghost letters-orbit/reduce letters-orbit/orbit letters-root/cost
finite-field/counts lagrange/algebra lagrange/linked
letters-geometry/geometry letters-geometry/frames angular/angular
letters-geometry/profile letters-orbit/diagonal letters-geometry/shear
pair-root/mix pair-price/transport pair-price/diagram letters-geometry/freeze
lagrange/law finite-tail/tail letters-root/transfer letters-root/end
letters-root/frequency letters-root/references
""".split()


def require(value, message):
    if not value:
        raise ValueError(message)


def references(tex):
    labels = re.findall(r'\\label\{([^{}]+)\}',tex)
    require(len(labels) == len(set(labels)), 'duplicate label')
    uses = re.findall(r'\\(?:ref|eqref|autoref|pageref)\*?\{([^{}]+)\}',tex)
    missing = set(uses) - set(labels)
    require(not missing, 'unresolved ' + repr(sorted(missing)))
    sources = re.findall(r'\\bibitem\{([^{}]+)\}',tex)
    citations = re.findall(r'\\cite(?:\[[^]]*\])?\{([^{}]+)\}',tex)
    require(set(sources)==set(citations)=={'H','R34','R35'} and len(sources)==3, 'bibliography')
    for anchor in ('aj:target','am:arity','am:pair','px:pairfail','pr:flat','pr:extreme',
                   'pr:split','ga:diffuse','ap:atoms','pr:large','px:affine','cp:reduce',
                   'pr:shear','ag:criterion','lp:law','pr:mix','px:diagram','px:tags',
                   'pr:jointcounts','pr:nopure','pr:blocks','four:frequency',
                   'pr:relations','lp:freeze','ray:consistent','cp:extract','aj:recurrence'):
        require(anchor in labels and anchor in uses, anchor)
    return len(labels),len(uses),len(citations)


def assemble(base=BASE):
    files = []
    table = ['first\tlast\tpath']
    chunks = []
    row = 1
    require(len(set(PARTS))==len(PARTS),'repeated module')
    for source in PARTS:
        filename = source + '.tex'
        raw = (base/filename).read_bytes()
        files.append(sha256(raw).hexdigest()+'  '+filename)
        text = raw.decode('utf8').rstrip()
        require('\r' not in text and text,filename)
        last = row + text.count('\n')
        table.append(f'{row}\t{last}\t{filename}')
        chunks.append(text)
        row = last+2
    body = '\n\n'.join(chunks)+'\n'
    require(body.count('\n')==row-2,'line count')
    result = {
        'quadratic.tex': body,
        'INPUTS.sha256': '\n'.join(files)+'\n',
        'lines.tsv': '\n'.join(table)+'\n'
    }
    return {k:v.encode('utf8') for k,v in result.items()}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    choice=parser.add_mutually_exclusive_group(required=True)
    choice.add_argument('--build',type=Path)
    choice.add_argument('--check',type=Path)
    args=parser.parse_args()
    data=assemble()
    labels,uses,cites=references(data['quadratic.tex'].decode('utf8'))
    if args.build:
        args.build.mkdir(exist_ok=True,parents=True)
    for k,b in data.items():
        if args.build:
            (args.build/k).write_bytes(b)
        else:
            require((args.check/k).read_bytes()==b,'changed '+k)
        print(sha256(b).hexdigest(),k)
    print(f'{len(PARTS)} modules, {labels} labels, {uses} references, {cites} citations.')


if __name__=='__main__':
    main()
