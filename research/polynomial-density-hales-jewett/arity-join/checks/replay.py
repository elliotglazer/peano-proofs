"""Check the exact provisional assembly and exercise the reference guard."""
from pathlib import Path
import hashlib
import re
import sys
import tempfile
from contextlib import redirect_stdout
from io import StringIO

base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base))
import assemble
digest=lambda s: hashlib.sha256(s).hexdigest()
frozen=base/'drafts'/'02'
for row in (frozen/'MODULES.sha256').read_text().splitlines():
    h,f=row.split()
    if h!=digest((base.parent/f).read_bytes()):
        raise ValueError('changed source '+f)
(base/"build").mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=base/'build') as work:
    target=Path(work)
    assemble.assemble(base.parent,target)
    for f in ('MODULES.lines','MODULES.sha256','arity-pa.tex','ASSEMBLY.txt'):
        if (frozen/f).read_bytes()!=(target/f).read_bytes():
            raise ValueError('changed assembly '+f)
    print('frozen assembly reproduced')
    (target/'bad.tex').write_text(r'\label{first}\label{first}\ref{absent}')
    assemble.inputs=['bad.tex']
    try:
        with redirect_stdout(StringIO()):
            assemble.assemble(target,target/'bad')
    except SystemExit as exc:
        status=(target/'bad/ASSEMBLY.txt').read_text()
        if exc.code!=1 or "undefined ['absent']" not in status or "duplicate ['first']" not in status:
            raise
    else:
        raise ValueError('bad fixture accepted')
    print('rejected duplicate and missing labels')
