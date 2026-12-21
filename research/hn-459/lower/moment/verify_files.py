"""Read-only hash checks and local project link checks for the last revision."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import manifest

def verify(archive):
    prior=here.parent/'SHA256SUMS'
    if manifest.digest(prior)!='59a1b67e697bf5f4d3d1a84e45cf48ad957836a3e92e026934cea27c77038ba8':
        raise ArithmeticError('wrong earlier evidence')
    manifest.main(archive)
    paths=[]
    for row in (here/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        pin,name=row.split('  ',1)
        target=(here/name).resolve()
        if target.parent!=here or target in paths or manifest.digest(target)!=pin:
            raise ArithmeticError(name)
        paths.append(target)
    print('Moment revision',len(paths),'files passed')
    manifest.links(archive,paths)
    print('Final files passed.')
if __name__=='__main__':
    verify(Path(sys.argv[1]).resolve())
