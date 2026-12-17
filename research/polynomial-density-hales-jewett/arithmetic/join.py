"""Flatten the working paired proof for comparison. Standard Python 3."""
from pathlib import Path
from hashlib import sha256
import re
import sys

here = Path(__file__).resolve().parent
rows = ["part\tstart\tstop\tsha256"]
lines = []
template = (here / "paired.tex").read_bytes()
rows.append("paired.tex\t-\t-\t" + sha256(template).hexdigest())
for line in template.decode().splitlines(keepends=True):
    m = re.fullmatch(r"\\input\{([./a-zA-Z0-9-]+)\}\n", line)
    if m:
        relative = m[1] + ".tex"
        part = (here / relative).read_bytes()
        lines.append("% ===== " + relative + " =====\n")
        start = len(lines) + 1
        lines.extend(part.decode().splitlines(keepends=True))
        if not part.endswith(b"\n"):
            raise ValueError(relative + " has no terminal newline")
        rows.append(f"{relative}\t{start}\t{len(lines)}\t{sha256(part).hexdigest()}")
    else:
        lines.append(line)
if len(rows) != 12:
    raise ValueError("wrong part count")
result = "".join(lines)
labels = re.findall(r"\\label\{([^}]+)\}", result)
refs = re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", result)
if len(labels) != len(set(labels)) or set(refs) - set(labels):
    raise ValueError("broken reference")
sys.stdout.buffer.write((("\n".join(rows)+"\n") if "--map" in sys.argv else result).encode())

