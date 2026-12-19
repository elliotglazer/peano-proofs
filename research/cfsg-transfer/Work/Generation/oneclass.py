"""Check involution fusion on a Sylow subgroup of the literal group at index 7.

Run with Python 3.10+ and Node 24. No package imports or input downloads.
The original two modules are unmodified. In a temporary directory the second
module is extended at its local access point to S, orbit, move, and first.
"""
from pathlib import Path
from hashlib import sha256
from subprocess import run
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
PREVIOUS = ROOT / "HighRank/transfer"
WORDS = ROOT / "Shared/catalogue_data/words.json"
EXPECTED = {
    "cosets.mjs": "fd3e39e2088862766b3b8357cdcc1935017a9b40dfede977ab9b1f89eebfa208",
    "janko3.mjs": "9a91f16180cca2f8c01b20aa20a2154e1a9e8e1dbad1566ce3fb72d905533431",
    "janko3.txt": "7081d1212a53ef132cf1e1107e58adb3603ded71b4f15fb452d2f73221d5887f",
    "words.json": "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198",
}


def read(path):
    data = path.read_bytes()
    if path != WORDS:
        data = data.replace(b"\r\n", b"\n")
    if sha256(data).hexdigest() != EXPECTED[path.name]:
        raise ValueError("check the input version of " + path.name)
    return data.decode("utf8")


BEFORE = "  console.log('involutions in core',invs)"
ADDED = """
  function checkFusion(orb) {
    let count=0
    for(const [x,w] of S) if(x!==first && move(x,w)===first) {
      require(orb.has(x), 'missing Sylow involution')
      require(id(orb.get(x))===x, 'incorrect orbit word')
      count++
    }
    require(count===35, 'Sylow involution count')
    return count
  }
  const all=checkFusion(orbit)
  const gap=new Map(orbit)
  gap.delete(t)
  reject(()=>checkFusion(gap))
  gap.set(t,'')
  reject(()=>checkFusion(gap))
  console.log('verified Sylow involutions',all,'one class, negative checks 2')
"""
EXTRA_LINE = "verified Sylow involutions 35 one class, negative checks 2"


def main():
    driver = read(PREVIOUS / "cosets.mjs")
    check = read(PREVIOUS / "janko3.mjs")
    if check.count(BEFORE) != 1:
        raise ValueError("scope of the additional check")
    expected = read(PREVIOUS / "janko3.txt").strip().splitlines()
    if not read(WORDS):
        raise ValueError("missing words")
    with TemporaryDirectory(prefix="oneclass-") as tmp:
        work = Path(tmp)
        (work / "cosets.mjs").write_text(driver, encoding="utf8")
        (work / "janko3.mjs").write_text(check.replace(BEFORE, BEFORE + ADDED), encoding="utf8")
        process = run(["node", "--max-old-space-size=1024", "cosets.mjs", str(WORDS), "7", "action"],
                      cwd=work, check=True, stdout=-1, text=True)
    output = process.stdout.strip().splitlines()
    if output.count(EXTRA_LINE) != 1 or [s for s in output if s != EXTRA_LINE] != expected:
        raise ValueError("unexpected result")
    print(process.stdout.strip())


if __name__ == "__main__":
    main()
