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
                     "aa2ae376923c73795c25daa95748e40eb21ad897defe6f2b386d7c07a92dbbf1")
lines = paper.splitlines(keepends=True)
if (lines[340].strip() != br"\begin{lemma}\label{table}" or
        lines[441].strip() != br"\end{proof}"):
    raise ValueError("section boundaries")
merged = b"".join(lines[:340]+[replacement]+lines[442:])
if sha256(merged).hexdigest() != "6e050430af7e902c44953694683d5236e1057458241c8770d0b546c0c273dd21":
    raise ValueError("assembly")
stdout.buffer.write(merged)
