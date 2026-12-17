"""Join modules without external TeX inputs, in manuscript order."""
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent
names = [
    "preamble", "front", "../bounds/target", "loops", "representation",
    "../bounds/interp", "comparison", "../bounds/scale", "../bounds/finish",
    "clarifications", "refs",
]
parts = []
for name in names:
    file = root / (name + ".tex")
    part = file.read_bytes()
    print(sha256(part).hexdigest(), name + ".tex")
    parts.append(part.rstrip() + b"\n")
result = b"\n".join(parts)
(root / "oddzeta.tex").write_bytes(result)
print(sha256(result).hexdigest(), "oddzeta.tex")

