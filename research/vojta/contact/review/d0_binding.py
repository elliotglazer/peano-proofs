"""Bind the review to the assembled D0 and its intermediate opening edit."""
from hashlib import sha256
from pathlib import Path
import re
import sys


def digest(data):
    return sha256(data).hexdigest()


base = Path(__file__).resolve().parent
source = Path(sys.argv[1]) if len(sys.argv) > 1 else base / "../../editor/build/v0/vojta.tex"
d0 = source.read_bytes()
assert digest(d0) == "839a8908ac36723dcc8e23fe04173bbc98fc259847b0660dc5050eb0ffb16f22"
print("D0", digest(d0))
parts = re.split(rb"^% ==== (.*?) ====\n", d0, flags=re.M)
assert parts[0] == b""
modules = {}
for name, content in zip(parts[1::2], parts[2::2]):
    # Between successive modules the assembler inserts one extra newline.
    modules[name.decode()] = content if name == parts[-2] else content[:-1]
expected = {}
for line in (base / "sources.sha256").read_text().splitlines():
    checksum, path = line.split(maxsplit=1)
    if path.startswith("../../base/") or path.startswith("../../../../"):
        continue
    name = "contact/contact.tex" if path == "../contact.tex" else path[6:]
    expected[name] = checksum
assert len(expected) == 11
for name, checksum in expected.items():
    actual = digest(modules[name])
    if name == "editor/opening.tex":
        assert actual == "2949c2a1f9605bd30a1cf17bfed389d30438a949000775d1c74684b891e9692b"
        print("D0 opening", actual)
    else:
        assert actual == checksum, name
        print("D0 exact match", name, actual)

opening = modules["editor/opening.tex"]
before = opening.replace(rb"\color{accent}Peano", rb"\color{accent}\sffamily Peano", 1)
assert digest(before) == "f978091c6522ca4114021fdb91edd65aee3b27c691877e85771701ae29b5b929"
after = opening.replace(b"\\begin{document}\n", b"\\begin{document}\n\\thispagestyle{plain}\n", 1)
after = after.replace(
    b"They are promises,\nnot decision problems for the algorithm. In particular the proof",
    b"The algorithm assumes these\npromises. In particular the proof",
    1,
)
assert digest(after) == expected["editor/opening.tex"]
print("Preassembly header variant", len(before), digest(before))
print("D0 opening", len(opening), digest(opening))
print("Intermediate working edit", len(after), digest(after))

