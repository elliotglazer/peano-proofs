"""Local reproducibility aid for the proposal assemblies, independent of the proof."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
proof = root.parent / "proof"


def digest(data):
    return sha256(data).hexdigest()


def verify(n):
    edition = proof / "drafts" / ("oz" + str(n))
    manifest = (edition / "assembly.txt").read_text().splitlines()
    parts = []
    for line in manifest[:-1]:
        expected, name = line.split()
        if name.startswith("../bounds/"):
            choices = [root / "drafts" / ("%02d" % n) / Path(name).name]
        else:
            choices = [proof / "drafts" / ("oz" + str(old)) / name
                       for old in range(n, 0, -1)] + [proof / name]
        for file in choices:
            if file.is_file():
                data = file.read_bytes()
                if digest(data) == expected:
                    parts.append(data.rstrip() + b"\n")
                    break
        else:
            raise ValueError("input digest mismatch " + name)
    output = b"\n".join(parts)
    expected, name = manifest[-1].split()
    if digest(output) != expected or (edition / name).read_bytes() != output:
        raise ValueError("assembly mismatch " + str(n))
    source = output.decode()
    labels = Counter(re.findall(r"\\label\{([^}]+)\}", source))
    references = re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", source)
    if set(labels.values()) != {1} or set(references) - set(labels):
        raise ValueError("reference mismatch " + str(n))
    print("OZ%d" % n, expected, len(parts), "modules", len(labels),
          "labels", len(references), "direct references")


for version in [2, 3, 4]:
    verify(version)
