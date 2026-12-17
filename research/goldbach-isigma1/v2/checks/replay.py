"""Check the second draft assembly and the finite cover. --all adds C++17 and diagnostics."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from hashlib import sha256
import sys

here = Path(__file__).resolve().parent
base = here.parent
extra = base.parent / "extras"


def check(condition, what):
    if not condition:
        raise ValueError(what)


def execute(args, cwd, expected):
    result = run(args,cwd=cwd,check=True,stdout=-1)
    check(result.stdout==(cwd/expected).read_bytes(), expected)
    print('matched',expected,sha256(result.stdout).hexdigest(),flush=True)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--all',action='store_true')
    args=parser.parse_args()
    py=[sys.executable,'-I','-B']
    with TemporaryDirectory() as td:
        work=Path(td)
        run(py+['combine.py',str(work)],cwd=base,check=True)
        for name in ['goldbach-isigma1.tex','components.json']:
            check((work/name).read_bytes()==(base/name).read_bytes(),name)
        print("source and component records match",flush=True)
        execute(py+['cover.py'],here,'cover.txt')
        if not args.all:
            return
        check((here/'cover.py').read_bytes()==(extra/'range/cover.py').read_bytes(),'two covers')
        exe=str(work/'direct-add')
        run(['c++','-std=c++17','-O3','-Wall','-Wextra','-Werror','add.cpp','-o',exe],
            cwd=here,check=True)
        execute([exe],here,'add.txt')
        for key,reason in [('lift','bad lift'),('residue','residue'),('sum','missing sum'),
                           ('join','interval gap'),('end','endpoint')]:
            r=run([exe,key],cwd=work,stdout=-1,stderr=-1)
            check(r.returncode==1 and r.stderr==('rejected: '+reason+'\n').encode(),key)
            print('expected rejection',reason,flush=True)
        for folder,stem,out in [('range/checks','range','txt'),('local/checks','cutoff','out'),
                                ('local/checks','scalars','out'),('cross','margins','out'),
                                ('cross','coefficient','out')]:
            execute(py+[stem+'.py'],extra/folder,stem+'.'+out)
        print("all checks passed")


if __name__=='__main__':
    main()
