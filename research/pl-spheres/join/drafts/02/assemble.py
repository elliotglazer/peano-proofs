"""Assemble the uniform PL paper. Python 3.11+, standard library."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from revisions import apply, changes

HERE = Path(__file__).resolve().parent
PL = HERE.parent
DIR = {'join': HERE, 'low': PL/'low', 'high': PL/'high',
       'core': PL/'core/drafts/04', 'five': PL/'high/five-work'}
PARTS = '''
low/preamble join/front low/statement join/goal high/moves low/easy low/four
core/coding core/evolution core/comparison core/estimates core/limits core/smoothing core/transfer
low/sweep low/tighten low/regular low/stress low/entropy low/harnack low/ancient low/positive
low/neighborhood low/distance low/standard low/cuts low/persistence low/canonical low/third
high/disks high/handles high/five five/cerf five/collar five/fixed five/level five/surgery
join/end low/references join/methods high/references five/references
'''.split()
MANIFESTS = {
    'core': 'a28bf8850a5f7bb0fa932fc3f906ec9a2ca1fe1b6ef0beddfc5d0a4367083bf8',
    'low': '0808364921a11491642f60867d001e724df7885e1361451f8e3381cfcca7e94c',
    'high':'648ba1df947d79e99fdf2d7c3bdf0d4461d9f429344a0ec52160815ab3e570a6',
    'five':'43f34a8c337e2be98189b06a5706bfa739f3a3ec865218dcefa847c630d268ad',
}

def digest(data):
    return sha256(data).hexdigest()

def require(a, msg):
    if not a:
        raise ValueError(msg)

def inputs():
    tables = {}
    for key, h in MANIFESTS.items():
        data = (DIR[key]/'SHA256SUMS').read_bytes()
        require(digest(data) == h, 'manifest '+key)
        rows = [line.split('  ',1) for line in data.decode('utf8').splitlines()]
        tables[key] = {path: oid for oid,path in rows}
        require(len(tables[key]) == len(rows),'inventory')
    result = {}
    for part in PARTS:
        key, name = part.split('/')
        raw = (DIR[key]/(name+'.tex')).read_bytes()
        if key != 'join':
            require(digest(raw)==tables[key][name+'.tex'],'source '+part)
        if key == 'low':
            require(raw == (DIR[key]/'drafts/a4'/(name+'.tex')).read_bytes(), 'A4 '+part)
        if key == 'core':
            require(raw == (PL/key/(name+'.tex')).read_bytes(), '04 '+part)
        result[part] = raw.decode('utf8')
    for name in ('statement','preamble'):
        same = (PL/'high/common'/(name+'.tex')).read_bytes()
        require(same == result['low/'+name].encode('utf8') and
                digest(same) == tables['high']['common/'+name+'.tex'], 'common '+name)
    return result

def assemble(write_map=False):
    source = inputs()
    new = apply(source)
    require(len(new)==len(PARTS)==len(set(PARTS)),'duplicate part')
    data = ''
    rows = ['part\tstart\tstop\toriginal\tedited']
    for key in PARTS:
        if key=='low/references':
            data += '\\begin{thebibliography}{99}\n'
        data += '% ===== '+key+'.tex =====\n'
        start = data.count('\n')+1
        body = new[key].rstrip('\n')+'\n'
        data += body
        rows.append('\t'.join([key,str(start),str(data.count('\n')),
                               digest(source[key].encode()),digest(body.encode())]))
        data += '\n'
    data += '\\end{thebibliography}\n\\end{document}\n'
    require(not re.search(r'\\(input|include|write18)\b',data),'external TeX input')
    labels = re.findall(r'\\label\{([^}]+)\}', data)
    refs = re.findall(r'\\(?:eqref|ref|VHigh)\{([^}]+)\}',data)
    require(len(set(labels)) == len(labels),'label collision')
    require(set(refs) <= set(labels), 'missing labels '+str(sorted(set(refs)-set(labels))))
    keys = re.findall(r'\\bibitem\{([^}]+)\}',data)
    cited = {key.strip() for cite in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',data)
             for key in cite.split(',')}
    require(len(keys)==len(set(keys)) and set(keys)==cited,
            'bibliography '+str(sorted(set(keys)^cited)))
    if write_map:
        return ('\n'.join(rows)+'\n').encode()
    return data.encode('utf8')

if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('--verify', type=Path)
    cli.add_argument('--map', action='store_true')
    opt = cli.parse_args()
    data = assemble(opt.map)
    if opt.verify:
        require(data == opt.verify.read_bytes(), 'different assembly')
        print(len(PARTS), 'parts,', len(changes), 'checked changes.', digest(data))
    else:
        sys.stdout.buffer.write(data)

