from pathlib import Path
from hashlib import sha1, sha256
import re, subprocess, sys

project = Path(sys.argv[1])
revision = 'a41915e0ff87cecea74bdae2913db9b498a39c90'
def read(path):
    return subprocess.check_output(
        ['git', '--no-lazy-fetch', '-C', str(project), 'show', revision + ':' + path])

def blob(b):
    return sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()

records = """
Blueprint/Catalog 217 1caa7959a9024760dae7fdb57eaa7ce43536ca69
Open/StatedDefs 101 0ce8d8d7e4067e472f0c95ce543ffacb61808d41
Open/MatrixModelCore 51 eeedd47360edfff29dad4a74a3741cd3a8d09a3f
Blueprint/NativeSporadic 189 9fe4ac739254e1a69d74409fc0ece2ed8bc96341
Blueprint/Chevalley 286 d37030297dfa89a1d00f13f5b504e74430b8297a
Milestones/FAM_classical_model_membership 46 eeb2e903ee5ede5595e59cb22c119e41774ea33e
Open/StatedAPI 376 303842f0eed1fdf37b1b468a9a31f60022953307
Assembly/LowTwoRankDefs 18 c5effd6231c9a7ea788fc95e2cf3ca29cb1177e0
Blueprint/NativeSporadicData/BRows1 4382 10df354f153e12c67c8e8a8cbe33109708c56319
Blueprint/NativeSporadicData/BRows2 4382 45f5610d2ef3cb7e873f5a90de0eb9f87e48f918
"""
for row in records.strip().splitlines():
    name, n, expected = row.split()
    data = read('CFSG/' + name + '.lean')
    part = b''.join(data.splitlines(keepends=True)[:int(n)])
    if name == 'Open/StatedDefs':
        part = part.removesuffix(b'\n')
    assert blob(part) == expected, name

text = read('CFSG/Blueprint/NativeSporadic.lean').decode()
names = sorted(re.findall(r'include_str "Data"/"([^"]+)"', text))
assert len(names) == len(set(names)) == 38
digest = sha256()
for name in names:
    path = 'CFSG/Blueprint/Data/' + name
    digest.update((path + '\t' + blob(read(path)) + '\n').encode())
assert digest.hexdigest() == '077ffd43d2ef1163b2ddc6f5c8867095529ce4cb32eaf0d9ddac3df54323e7cf'
print('10 source prefixes and 38 raw inputs agree')
