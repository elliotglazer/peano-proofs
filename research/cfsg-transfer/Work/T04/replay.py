"""Compare the three source objects and the four saved outputs for T04."""
from hashlib import sha1, sha256
from pathlib import Path
from subprocess import run
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def check(path, blob):
    data = path.read_bytes()
    key = b'blob ' + str(len(data)).encode() + b'\0' + data
    if sha1(key).hexdigest() != blob:
        raise ValueError(f"catalogue mismatch: {path.name}")
    print("catalogue", path.name, blob, flush=True)


def replay(script, log, *args):
    proc = run([sys.executable, "-B", "-X", "utf8", str(script), *map(str, args)],
               check=True, cwd=HERE, capture_output=True)
    data = proc.stdout.replace(b"\r\n", b"\n")
    if proc.stderr or data != log.read_bytes().replace(b"\r\n", b"\n"):
        raise ValueError(f"unexpected result: {script.name}")
    print("matched", log.name, sha256(data).hexdigest(), flush=True)


if __name__ == "__main__":
    words = ROOT / "Shared/catalogue_data/words.json"
    check(ROOT.parents[1] / "releases/cfsg-v2.0.0/cfsg.tex",
          "7d25048811c0aa79ea01f5c2bbb6818b59748e2d")
    check(ROOT / "B4/data/half-certificate.json", "ebd50206e943913a1fd7daeb019bde6ab2a5c7ae")
    check(words, "8dc145b265aa4067c1d2eb3750293a5c09ed4f3b")
    replay(HERE / "check.py", HERE / "check.txt")
    replay(ROOT / "HighRank/balance/janko_one.py", ROOT / "Abelian/janko-one.txt")
    replay(ROOT / "Abelian/seven.py", ROOT / "Abelian/seven.txt", words)
    replay(HERE / "j1_moves.py", HERE / "j1_moves.txt")
