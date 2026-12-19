"""Compare the data printed in the TeX with the archived register and word lists."""
import json
import re
from functools import lru_cache, reduce
from hashlib import sha256
from operator import xor
from pathlib import Path

if not __debug__:
    raise SystemExit("Do not use -O.")
here = Path(__file__).resolve().parent
root = here.parents[1]
src = here.parent / "T27"
def digest(path):
    return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
for line in (src / "ProofHashes.txt").read_text().splitlines():
    value, name = line.split("  ")
    assert digest(src / name) == value, name
print("Archived T27 file checks passed")
a = (here / "Binary.tex").read_text(encoding="utf8")
print("Article SHA-256 with LF", digest(here/"Binary.tex"))
labels = re.findall(r"\\label\{([^}]+)\}", a)
refs = re.findall(r"\\(?:sect|ref)\{([^}]+)\}", a)
refs += [x for pair in re.findall(r"\\srange\{([^}]+)\}\{([^}]+)\}", a) for x in pair]
assert len(labels) == len(set(labels))
assert set(refs) - set(labels) <= {"#1", "#2"}
print("Distinct labels", len(labels), "all section and theorem targets present")

I = tuple(1 << i for i in range(24))
def mul(a, b):
    return tuple(reduce(xor, (c for i, c in enumerate(a) if (v >> i) & 1), 0)
                 for v in b)
@lru_cache(None)
def inv(a):
    # Row reduction of the augmented matrix
    rows = [I[r] << 24 | sum(((a[c] >> r) & 1) << c for c in range(24))
            for r in range(24)]
    for c in range(24):
        pivot = next(r for r in range(c, 24) if rows[r] & I[c])
        rows[pivot], rows[c] = rows[c], rows[pivot]
        for r in range(24):
            if r != c and rows[r] & I[c]:
                rows[r] ^= rows[c]
    b = tuple(sum(((rows[r] >> (c + 24)) & 1) << r for r in range(24))
              for c in range(24))
    assert mul(a,b) == mul(b,a) == I
    return b
def prod(items):
    return reduce(mul, items, I)
def ev(s, base):
    return prod(inv(base[x.lower()]) if x.isupper() else base[x] for x in s)
old = json.loads((root / "B8/co1.json").read_text(encoding="utf8"))
section = a.split(r"\label{BCo1Model:1}")[1].split(r"\label{BCo1Model:2}")[0]
arrays = re.findall(r"\\begin\{array\}\{@\{\}rrrrrr@\{\}\}(.*?)\\end\{array\}",
                    section, re.S)
seed = [tuple(map(int,re.findall(r"\d+",x))) for x in arrays]
assert seed == list(map(tuple,old["mat"]))
reg = {}
for j in range(2):
    reg[j] = prod(seed[n-1] if n > 0 else inv(seed[-n-1])
                  for n in old["w" + str(j)])
for op in old["ops"]:
    if len(op) == 2:
        reg[op[1]] = inv(reg[op[0]])
    else:
        i,j,k = op
        reg[k] = mul(reg[i],reg[j])
flag = [reg[j] for j in (0,1,5,7,9,11,13,15,17,19)]
choices = [x for b in flag for x in (b,inv(b))]
aux, images = {}, {}
for label,s in re.findall(r"\$(g_\d|[a-h])\$ & \\texttt\{([a-zA-Z]+)\}",section):
    if label.startswith("g_"):
        j = int(label[2])
        assert j == len(aux)
        aux[chr(97+j)] = ev(s,dict(zip("rs",seed)) if j<2 else aux)
    else:
        assert label == chr(97+len(images))
        images[label] = ev(s,aux)
assert list(aux.values()) == flag
assert list(images.values()) == [prod(choices[i] for i in w) for w in old["images"]]
print("2 seeds,",len(old["ops"]),"register operations, 10 auxiliary and 8 final matrices matched")
assert r"r=(hcfdfgcb)^7,\qquad s=(fdfdcebc)^3." in a
assert [ev("hcfdfgcb"*7,images),ev("fdfdcebc"*3,images)] == seed
s = a.split("The superscript in the display")[1].split("A move inserts")[0]
entries = re.findall(r"(\d+) & ([a-hA-H]+|\([a-hA-H]+\)\^\{\d+\})",s)
assert len(entries)==45
letters = "aAbBcCdDeEfFgGhH"
words = [None]*45
for index,w in entries:
    i = int(index)
    assert words[i] is None
    if i==4:
        assert w=="(adefcefgh)^{39}"
        w = "adefcefgh"*39
    words[i] = [letters.index(x) for x in w]
    assert ev(w,images)==I
archive = json.loads((root/"Shared/catalogue_data/words.json").read_text(encoding="utf8"))
assert archive["rows"][15]["words"] == words
assert sum(map(len,words))==611
assert [(i,j) for i,w in enumerate(words) for j,x in enumerate(w) if x&1] == [
    (10,0),(19,0),(32,0),(33,0),(38,0)]
print("45 signed words, 611 letters, 5 inverses, both recovery words verified")
assert ev("adefcefgh"*38,images)!=I and ev("ac"*3,images)!=I
assert ev("RSRsrsRSRSRRsssrS",dict(zip("rs",seed)))!=aux["a"]
assert [letters.index(x) for x in "acfcf"]!=words[10]
print("Rejected power 38, (ac)^3, changed auxiliary word and changed initial sign")

