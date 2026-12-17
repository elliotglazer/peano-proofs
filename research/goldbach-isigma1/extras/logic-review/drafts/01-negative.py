"""TG-LG22, negative controls on the printed rounding tolerances."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
import sys

original = Path(__file__).with_name("twelve.py").read_bytes()
assert sha256(original).hexdigest() == "05c4bdfc9bf10896e15c7c3b90d2a2af65fa7c6d83ac44bb6f818036a830877a"
def verify(data):
    return run([sys.executable, "-"], input=data, capture_output=True)
ok = verify(original)
assert ok.returncode == 0 and ok.stdout == Path(__file__).with_name("twelve.out").read_bytes()
for old,new,target in [
    ("5.19","5.18","4*h < z*z"),
    (".00172",".00171","U0<v"),
    ("1.273","1.272","max(vals)<D"),
    ("1.236","1.235","max(vals)<D"),
    ("8.57","8.58","all(x>y"),
    ("6.67","6.68","all(x>y"),
    ("12001","12002",")/U == score"),
]:
    data = original.decode()
    assert data.count(old)==1
    row = next(i for i,line in enumerate(data.splitlines(),1) if target in line)
    result = verify(data.replace(old,new).encode())
    assert result.returncode != 0
    assert b"AssertionError" in result.stderr and ("line "+str(row)+"\n").encode() in result.stderr
    print(old,"changed to",new,"rejected by line",row)
print("original passed, seven rejected")
