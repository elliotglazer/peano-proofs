"""Read pinned mathematical definitions as data. No Lean execution or git access."""
from pathlib import Path
from hashlib import sha1, sha256
import re
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / 'Shared' / 'catalogue_data'
sys.path.insert(0, str(DATA))
import extract as e  # reviewed project parser, only the file reader is replaced here

EXPECTED = '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198'


def check(condition, message):
    if not condition:
        raise ValueError(message)


def parse_blob(data, ref):
    prefix = b'blob ' + str(len(data)).encode() + b'\0'
    check(sha1(prefix+data).hexdigest() == ref, 'Git object ID')
    return data.decode('utf8')


def read_files(folder):
    flat = not (folder/'TauCeti'/'GroupTheory').is_dir()
    result = {}
    for entry in (HERE/'tau-objects.txt').read_text('ascii').splitlines():
        ref, p = entry.split()
        path = p if flat else (e.ROOT if p.startswith('Presentation/') else e.BASE)+p
        check(p not in result, 'repeated file')
        try:
            result[p] = parse_blob((folder/path).read_bytes(),ref)
        except ValueError as err:
            raise ValueError(p) from err
    check(len(result)==29, 'source count')
    return result


def compile_data(files):
    ix = files['Index.lean'].split('inductive SporadicName where')[1].split('deriving')[0]
    check(re.findall(r'\|\s*(\w+)',ix) == e.NAMES,'selector order')
    selector = files['Sporadic/Presentation.lean'].split('def SporadicName.presentation :')[1]
    selector = selector.split('/-')[0]
    rows = re.findall(r'\| \.(\w+) => Sporadic\.([\w.]+)', selector)
    check([name for name,_ in rows] == e.NAMES, 'selector branches')
    sources = {}
    for p,v in files.items():
        if p.startswith('Sporadic/'):
            for symbol, row in e.compile_file(v,e.BASE+p):
                check(symbol not in sources,'repeated target')
                sources[symbol] = row
    check(set(sources)=={s for _,s in rows} and len(sources)==26,'literal targets')
    values = []
    for name,s in rows:
        path,line,d,words = sources[s]
        values.append(dict(name=name,generators=d,words=words,
                           source=path+'.lean#L'+str(line)))
    return {'notice':e.NOTICE,'rows':values}


def verify(data):
    raw = e.encode(data)
    check(raw == (DATA/'words.json').read_bytes(),'byte comparison')
    check(sha256(raw).hexdigest() == EXPECTED,'catalogue digest')


def reject(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise AssertionError('invalid data passed')


def main(folder):
    if not __debug__:
        raise RuntimeError('extract.py requires assertions')
    files = read_files(folder)
    data = compile_data(files)
    verify(data)
    rows = data['rows']
    print('checked Git blob IDs',len(files))
    print('byte-identical compilation',EXPECTED)
    print('rows generators relators letters',len(rows),
          sum(r['generators'] for r in rows),sum(len(r['words']) for r in rows),
          sum(len(w) for r in rows for w in r['words']))
    reject(parse_blob,b'',(HERE/'tau-objects.txt').read_text('ascii').split()[0])
    for row in rows:
        w = row['words'][0]
        first, *rest = w
        row['words'][0] = (first^1,*rest)
        reject(verify,data)
        row['words'][0] = w
        last = row['words'].pop()
        reject(verify,data)
        row['words'].append(last)
    verify(data)
    print('rejected 1 damaged source, 26 sign changes, 26 deletions')


if __name__=='__main__':
    main(Path(sys.argv[1]))
