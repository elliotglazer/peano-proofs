"""R32. Reassemble the argument, check the printed word, the height ranges and controls."""
from tempfile import TemporaryDirectory
from pathlib import Path
from release_text import ROOT, RELEASE, compare, digest, replay, require, run_py

G = ROOT/'research/goldbach-isigma1'
E = G/'extras'
C = E/'protocol-cloud'
W = E/'protocol-grid'
PAPER = RELEASE/'goldbach-isigma1.tex'


def main():
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/PAPER.name
        log = run_py(G/'v5','assemble.py','--output',path)
        require(log == (digest(path.read_bytes())+' '+PAPER.name+'\n').encode('ascii'),
                'source assembly')
        compare(path.read_bytes(),PAPER)
    replay(C,'checks/single.py','results/single.out',PAPER,'--controls')
    replay(C,'checks/join.py','results/join.out',PAPER)
    replay(C,'replay.py','results/covers.out')
    for prog in ('assembly','numerical','primary'):
        args = (PAPER,) if prog=='primary' else ()
        replay(W/'checks',prog+'.py',prog+'.txt',*args)
    for directory, labels in [('logic-review',('twelve','negative')),
                              ('short-review',('higher','limits'))]:
        for label in labels:
            replay(E/directory/'checks',label+'.py',label+'.out')
    replay(G/'v4/checks','replay.py','replay.txt')
    print('Both direct evaluations, compact and expanded trace, nine rows and endpoint tests passed.')
    print('These calculations check the displayed inequalities. They do not supply the ERH premise.')


if __name__ == '__main__':
    main()
