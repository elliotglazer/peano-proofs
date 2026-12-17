"""Run the exact finite controls in this directory and check stdout."""
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
if sys.flags.optimize:
    raise RuntimeError("Run without -O and without PYTHONOPTIMIZE.")
out=[]
for name in ("addresses","graphs","contacts","time"):
    result=subprocess.run([sys.executable,str(here/(name+".py"))],check=True,text=True,capture_output=True)
    out.append(result.stdout)
observed="".join(out)
expected=(here/"expected.txt").read_text()
if observed!=expected:
    raise RuntimeError("Expected and observed stdout differ.\n"+observed)
print(observed,end="")
print("Four exact finite diagnostics reproduced.")

