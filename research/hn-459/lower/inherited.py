"""Independent replays of the inherited geometry rows and the Fourier certificate."""
from pathlib import Path
import csv, sys
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO
from ast import literal_eval
import refine

def main(archive):
    d=archive/'research/hn-85/proof'
    pin={'dual85.py':'9bbfaddec6b385076284695e5b8fc9a09593ebd26bbd034ba3626740ebb7ab16',
         'cases.tsv':'7d6d543701c9d838e5d3b85ce0157291b375494c7890f426ae19cc5779ac6033'}
    for name,want in pin.items():
        refine.check(sha256((d/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==want,name)
    print('Python',sys.version.split()[0],flush=True)
    g,_=refine.setup(d,4096)
    import dual85 as dual
    refine.check(Path(dual.__file__).resolve()==d/'dual85.py','old dual')
    dual.constants()
    dual.controls()
    dual.triple_test()
    for c in (0,1,2):dual.pair_test(c)
    dual.pair_test(0,True)
    with (d/'cases.tsv').open(encoding='ascii') as f:
        table={(r['candidate'],r['marked_pairs']):tuple(int(r[c]) for c in ('assignments','boxes','depth'))
               for r in csv.DictReader(f,delimiter='\t') if int(r['B'])<=1}
    observed={}
    for k in (0,1):
        stream=StringIO()
        with redirect_stdout(stream):g.run(k)
        for line in stream.getvalue().splitlines():
            if line.startswith('passed'):
                print(k,line,flush=True)
                continue
            line,a,b,c=line.rsplit(' ',3)
            idx,row=line.split(' ',1)
            pairs=literal_eval(row)
            key=idx,','.join(str(i)+'-'+str(j) for i,j in pairs) or '-'
            refine.check(key not in observed,'duplicate old case')
            observed[key]=tuple(map(int,(a,b,c)))
    refine.check(observed==table and len(table)==50,'inherited geometry cases')
    print('All 50 geometry rows agree. PASS')
if __name__=='__main__':
    main(Path(sys.argv[1]).resolve())
