"""Check the exact reviewed files in the development or publication tree."""
from pathlib import Path
from hashlib import sha256

root = Path(__file__).resolve().parent
rows = (root/'INPUTS.sha256').read_text(encoding='utf8').splitlines()
seen = set()
for row in rows:
    h,name = row.split('  ',1)
    if name in seen:
        raise ValueError("duplicate "+name)
    seen.add(name)
    src = root/name
    if name.startswith('../../../') and not src.is_file():
        src = root/'../../pe'/name[len('../../../'):]
    if sha256(src.read_bytes()).hexdigest() != h:
        raise ValueError("digest "+name)
print(len(seen),"input digests matched")
