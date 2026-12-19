"""Generate the fixed, length-prefixed arrays used by collapse.c and action.c.
Input is the signed catalogue. Emit rows for four small presentations and Ly.
"""
from pathlib import Path
from hashlib import sha256
import json
import sys

INPUT = '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198'
SPECS = {0:('M11', 2, 2), 1:('M12', 2, 3), 2:('M22', 2, 3),
         6:('J2', 2, 3), 22:('Ly', 6, 53)}


def require(ok, why='requirement'):
    if not ok:
        raise ValueError(why)


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise ValueError('negative test did not fail')


def read(data):
    require(sha256(data).hexdigest() == INPUT, 'signed input digest')
    return json.loads(data)['rows']


def encode(rows, i):
    name, d, n = SPECS[i]
    s = rows[i]
    w = s['words']
    require(s['name']==name and s['generators']==d and len(w)==n, 'row')
    require(all(0 < len(l) < 100 and
                all(type(x) is int and 0 <= x < 2*d for x in l)
                for l in w), 'alphabet')
    return ('static const int row%d[%d][100] = {\n' % (i, n)
            + ''.join('    {'+','.join(map(str,[len(l), *l]))+'},\n'
                      for l in w)
            + '};\n')


def main():
    require(len(sys.argv)==3, 'give paths to words.json and new rows.h')
    rows = read(Path(sys.argv[1]).read_bytes())
    reject(read, b'[]')
    test = {1:dict(rows[1],words=rows[1]['words'][1:])}
    reject(encode, test, 1)
    test[1]['words'] = [[-1], [0], [1]]
    reject(encode, test, 1)
    test[1]['words'][0] = [4]
    reject(encode, test, 1)
    header = ''.join(encode(rows,i) for i in SPECS)
    with open(sys.argv[2], 'xb') as out:
        out.write(header.encode('ascii'))
    print('header', sha256(header.encode('ascii')).hexdigest())
    print('rows', *SPECS, 'negative checks 4')


if __name__ == '__main__':
    main()
