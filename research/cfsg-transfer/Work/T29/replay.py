"""Run the local fixed computations in a fixed order. No network operations."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
PROGRAMS=['controls.py','ranks.py','conway.mjs','simple.mjs','loops.mjs','sylow.py','odd.py','co3.mjs','onan.mjs','suz.mjs','held.py','fischer.mjs','rudvalis.mjs','rulower.mjs','automorphisms.mjs','hn.mjs','../../HighRank/quasithin/j4/verify.mjs','janko.mjs','small.py']


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    args=ArgumentParser()
    args.add_argument('--node',default='node',help='path to local Node.js')
    args.add_argument('--tau',type=Path,help='pinned source tree with original LF bytes')
    opts=args.parse_args()
    expected=(HERE/'results.txt').read_text(encoding='utf8')
    plans=PROGRAMS[:]
    if opts.tau:
        plans.append('sources.py')
    else:
        expected=expected.split('[sources.py]')[0]
    out=''
    for name in plans:
        cmd=[opts.node] if name.endswith('.mjs') else [sys.executable,'-B','-X','utf8']
        cmd.append(str(HERE/name))
        if name=='sources.py':
            cmd.append(str(opts.tau.resolve()))
        result=subprocess.run(cmd,cwd=HERE,check=True,stdout=subprocess.PIPE,
                              text=True,encoding='utf8')
        part='['+name+']\n'+result.stdout
        print(part,end='',flush=True)
        out+=part
        if not expected.startswith(out):
            raise ValueError('output mismatch in '+name)
    if out!=expected:
        raise ValueError('output mismatch at end')
    if not opts.tau:
        print('pinned source reread skipped, use --tau to include it')
    print('matched results.txt',len(plans),'programs')


if __name__=='__main__':
    main()
