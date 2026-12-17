"""Print the optional analytic variant on standard output."""
from hashlib import sha256
from pathlib import Path
from sys import stdout

root = Path(__file__).resolve().parent


def checked_file(path, digest):
    raw = (root/path).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(path)
    return raw


paper = checked_file("../windows/windows.tex",
                     "177e0ff3eeb0e8274f6ea038bc567a5332d049b001e5de7cc4dfc3ac21cce84a")
replacement = checked_file("analytic.tex",
                     "bf16938e8acf6c02e2dab984dbd4eadb32c2b0fe593286b92972dcf61547a21d")
lines = paper.splitlines(keepends=True)
if (lines[340].strip() != br"\begin{lemma}\label{table}" or
        lines[441].strip() != br"\end{proof}"):
    raise ValueError("section boundaries")
merged = b"".join(lines[:340]+[replacement]+lines[442:])
if sha256(merged).hexdigest() != "6182759d9ca9a1dfac0326b281ffdbf82b5385de48c5bde53e054cd8a6119640":
    raise ValueError("assembly")
stdout.buffer.write(merged)
