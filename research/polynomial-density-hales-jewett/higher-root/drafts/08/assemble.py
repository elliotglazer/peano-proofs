"""Reassemble the polynomial density article, test its labels and map source lines.

Run with --build DIR to write the TeX, input manifest and line ranges.
Run with --check DIR to compare all three outputs to the same filenames in DIR.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
PARTS = """
arity/preamble higher-root/opening higher-root/tables
higher-arity/charts higher-arity/ramsey higher-arity/classes
higher-arity/markers higher-arity/strings higher-arity/return
higher-bias/rank higher-bias/phases higher-bias/grade
higher-bias/covariance higher-bias/compare higher-bias/bands
higher-bias/filter higher-bias/fields higher-bias/pins
higher-bias/descent higher-root/dictionary higher-root/width
higher-root/mixed higher-root/primary higher-root/frame
higher-root/blocks higher-shifts/products higher-shifts/diagonal
higher-shifts/replicas higher-shifts/preparation higher-alignment/geometry
higher-alignment/fields higher-alignment/counts higher-alignment/labels
higher-alignment/poisson higher-compact/kernel higher-compact/haar
higher-compact/profiles higher-compact/graphs higher-compact/affine
higher-compact/contact higher-compact/marking higher-compact/compact
higher-gauss/ordinary higher-gauss/insertion higher-gauss/roles
higher-gauss/transport higher-gauss/rigidity higher-gauss/inverse
higher-gauss/cells higher-gauss/tests higher-gauss/sampling
higher-polar/polar higher-polar/comparison higher-polar/names
higher-polar/points higher-polar/fields higher-polar/determination
higher-polar/transfer higher-polar/exclusion higher-shifts/visible
higher-atoms/readings higher-atoms/cutoffs higher-atoms/supportlift
higher-atoms/history higher-atoms/gates higher-atoms/stochastic
higher-atoms/support higher-arity/time-front higher-atoms/fourth
higher-arity/time-back higher-arity/time higher-alignment/slopes
higher-alignment/incidence higher-alignment/symbols higher-alignment/rectangular
higher-alignment/linked higher-alignment/detector higher-atoms/proper
higher-compact/prediction higher-compact/quartets higher-atoms/vanishing
higher-atoms/relations higher-atoms/factorial higher-atoms/intensity
higher-atoms/exclude higher-root/end higher-root/frequency
higher-root/references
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
    require(set(sources)==set(citations)=={'H','R34','R35','R36'} and len(sources)==4, 'bibliography')
    sections = re.findall(r'\\section\{[^}]*\}\s*\\label\{(hg:[^{}]+)\}',tex)
    expected = ['hg:tables']+['hg:'+str(n) for n in range(1,85)]
    require(sections==expected, 'section order ' + repr(set(expected)-set(sections)))
    for anchor in ('hg:tables','hg:1.1','hg:1.2','hg:1.4','hg:1.6','hg:4.1','hg:weakfamily',
                   'hg:14.1','hg:16.3','hg:19.2','hg:20.4','hg:21.1','hg:23.1','hg:24.3',
                   'hg:25.2','hg:26.1','hg:27.1','hg:sampled','hg:29.1','hg:31.3','hg:38.3',
                   'hg:45.1','hg:eq46.1','hg:62.2','hg:68','hg:69','hg:83','hg:84.1',
                   'hg:count','hg:recurrence'):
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
        'polynomial.tex': body,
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
    labels,uses,cites=references(data['polynomial.tex'].decode('utf8'))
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
