"""Compare the installed checkpoint, release amendment, PA source and consumer.

Run as python3 -B checks/compare.py from the review directory in the collection.
An optional argument can name an alternative collection root.
"""
from pathlib import Path
from hashlib import sha1, sha256
from difflib import SequenceMatcher
import sys

base = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[5]
rel = base / "releases" / "v1.28.0"
rx = base / "research"
items = [
    ("S", rx / "isigma1" / "erh-isigma1.tex",
     "f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167"),
    ("R", rel / "erh-isigma1.tex",
     "4b3771ce84bca78b2643326f93705454d5a8074c5253e03d6255412374747f63"),
    ("A", rx / "erh" / "erh.tex",
     "1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd"),
    ("G", rel / "goldbach-isigma1.tex",
     "e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524"),
]
texts = {}
for name, path, expected in items:
    raw = path.read_bytes()
    digest = sha256(raw).hexdigest()
    assert digest == expected
    print(name, digest)
    texts[name] = raw.decode("utf8").splitlines(keepends=True)
    if name == "A":
        blob = sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
        assert blob == "71150d28b816c1bbf61127aa79af385f6b254f98"
        print("A blob", blob)

changes = []
for kind, a, b, c, d in SequenceMatcher(None, texts["S"], texts["R"]).get_opcodes():
    if kind != "equal":
        assert kind == "replace"
        print("changed S %d-%d -> R %d-%d" % (a+1,b,c+1,d))
        changes.append((a+1,b,c+1,d))
assert len(changes) == 7
for name, i, j in (("arithmetic test",2005,2230), ("reflection through arithmetic conclusion",13354,16186)):
    delta = 1 if i < 4347 else 3
    assert texts["S"][i-1:j] == texts["R"][i+delta-1:j+delta]
    print("identical",name)
for a, b in ((4113,9719),(13357,16189)):
    cites = [j+1 for j in range(a-1,b) if r"\cite" in texts["R"][j]]
    print("R %d-%d citation starts" % (a,b), *cites)
