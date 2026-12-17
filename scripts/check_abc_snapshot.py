"""Verify the paper and research inputs of the archived source edition."""
from pathlib import Path
from hashlib import sha256
import json
root = Path(__file__).resolve().parents[1]
receipt = root/'verification/evidence/v1.34.0.json'
if sha256(receipt.read_bytes()).hexdigest() != '54b6a8ec548496d94f6ffc06bee4ff3acf70e58c739419d13457d748da44d7bf':
    raise ValueError('source record')
old = json.loads(receipt.read_bytes())['files']
for name, h in old.items():
    p = root/name
    if name in {'README.md', 'scripts/protocol_a.py'}:
        p = root/'verification/abc-handoff/previous'/(name+'.txt')
    if sha256(p.read_bytes()).hexdigest() != h:
        raise ValueError(name)
if (root/'verification/abc-handoff/entries.sha256').read_bytes() != (root/'research/abc-three/followup/SHA256SUMS').read_bytes():
    raise ValueError('manifest copy')
print(len(old), 'original file hashes verified including both archived originals.')
