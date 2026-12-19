"""Assemble the paper in section order and preserve the original line endings."""
from pathlib import Path
import sys

def assemble():
    parts = sorted(Path(__file__).with_name("sections").glob("*.tex"))
    assert parts and all(p.stem.startswith(f"{i:02}-") for i, p in enumerate(parts))
    return b"\n".join(p.read_bytes() for p in parts)

if __name__ == "__main__":
    sys.stdout.buffer.write(assemble())
