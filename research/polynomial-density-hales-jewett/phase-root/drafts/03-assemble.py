"""Reassemble the article on sharp counts, test its labels and map source lines.

Run with --build DIR to write the TeX, input manifest and line ranges.
Run with --check DIR to compare all three outputs to the same filenames in DIR.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
PARTS = """
arity/preamble phase-root/opening phase-walsh/walsh
phase-audit/window phase-audit/sign phase-root/measure
phase-root/cubic phase-root/strength phase-root/net
phase-ordered/ordered phase-ordered/interpolation phase-weighted/weighted
phase-symmetric/symmetric phase-root/deductions
phase-bias/bias phase-walsh/equality phase-gram/gram phase-gram/quadratic
phase-bias/stability phase-audit/linear phase-walsh/cut phase-walsh/density
phase-review/pattern phase-weighted/inverse phase-bias/moments
phase-root/references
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
    require(set(sources)==set(citations)=={'H','O','R34','R37'} and len(sources)==4, 'bibliography')
    sections = re.findall(r'\\section\{[^}]*\}\s*\\label\{([^{}]+)\}',tex)
    expected = """
    pw:walsh pa:window pr:window pr:cubic pr:improve pr:tests
    po:section po:interpolation pt:section ps:section pr:deductions
    pb:section pw:boundary pg:section pg:direct-section pb:stability pw:cuts pw:density pc:section
    pt:inverse-section pb:high
    """.split()
    require(sections==expected, 'section order ' + repr(sections))
    for anchor in ('pw:sharp','pa:finite','pr:distribution','pr:count','pr:fourth',
                   'pr:recover','pr:gain','pr:third','pr:net','po:ordered','po:trits',
                   'pt:weighted','pt:locked','ps:uniform','pr:half','pg:split','pb:kernel',
                   'pt:inverse','pw:threshold','pb:spread','pb:growth'):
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
        'pairs.tex': body,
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
    labels,uses,cites=references(data['pairs.tex'].decode('utf8'))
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
