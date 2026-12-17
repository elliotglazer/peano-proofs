"""T3H. Check the handoff as a record of progress on a still open target."""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
HANDOFF = ROOT / "research/abc-three/followup"
MANIFEST = "f5253dd53cca4c7d1a2f4c9c2b0c3cb0b523ac737fe85e156e63c6d0a9ae43e2"
SOURCE_RECORD = "54b6a8ec548496d94f6ffc06bee4ff3acf70e58c739419d13457d748da44d7bf"
PROOF_RECORD = "608e781f005fa9966b58ed08369f0e0169a3bad55d08b8fd9c93209b9d2c5744"


def require(ok, why):
    if not ok:
        raise ValueError(why)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def record(tag, receipt):
    f = ROOT / "verification/evidence" / (tag + ".json")
    require(digest(f) == receipt, tag + " receipt")
    return json.loads(f.read_bytes())


def verify(data, parent):
    table = {}
    for line in data.splitlines():
        h, sep, name = line.partition("  ")
        require(sep and re.fullmatch("[0-9a-f]{64}", h), "checksum format")
        require(name and name not in table and "\\" not in name and
                all(part not in ("", ".", "..") for part in name.split("/")),
                "path in checksum table")
        p = parent / name
        require(p.resolve() == p and p.is_file(), "regular member " + name)
        require(digest(p) == h, "file hash " + name)
        table[name] = h
    require(table, "empty list")
    return table


def replay(argv, expected, directory):
    proc = subprocess.run([sys.executable, *argv], cwd=directory, capture_output=True)
    require(proc.returncode == 0 and not proc.stderr and proc.stdout == expected,
            "replay " + str(argv[-1]))


def main():
    mf = HANDOFF / "SHA256SUMS"
    require(digest(mf) == MANIFEST, "handoff receipt")
    data = mf.read_text(encoding="utf-8")
    local = verify(data, HANDOFF)
    members = {p.relative_to(HANDOFF).as_posix() for p in HANDOFF.rglob("*")
               if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"}
    require(members == set(local) | {"SHA256SUMS"}, "handoff membership")
    checks = HANDOFF / "checks"
    pins = verify((checks / "sources.sha256").read_text(encoding="utf-8"), ROOT)
    prior = record("v1.34.0", SOURCE_RECORD)
    require(all(prior["files"].get(k) == h for k, h in pins.items()), "source edition")
    require({"releases/v1.28.0/abc4.tex", "research/abc-three/four/abc4.tex",
             "verification/four-level.md"} <= set(pins), "core historical sources")
    print("T3H. Verified", len(local), "handoff files and", len(pins),
          "sources against the v1.34.0 archive.")

    # The R32 command is also in the cumulative replay. Compare the actual bytes
    # to the tagged output, including its warning about the scope of the check.
    r32 = record("v1.28.0", PROOF_RECORD)
    old, = [x for x in r32["computations"] if x["id"] == "R32-ABC4"]
    expected = (checks / "r32.txt").read_bytes()
    options = ["-E", "-B", "-X", "utf8"]
    argv = options + ["scripts/check_four_level.py"]
    require(old["argv"] == ["python", *argv] and old["exit"] == 0
            and old["output"].encode("utf-8") == expected
            and old["output_sha256"] == sha256(expected).hexdigest(), "R32 report")
    replay(argv, expected, ROOT)
    for stem in ("read", "examples"):
        sample = (checks / (stem + ".txt")).read_bytes()
        replay(options + [stem + ".py"], sample, checks)
        print(sample.decode("utf-8"), end="")

    # No filesystem writes. Exercise both the stored-byte and the path checks.
    row = data.splitlines()[0]
    h, name = row.split("  ", 1)
    reject = [("0" if h[0] != "0" else "1") + row[1:], h + "  ../" + name,
              row + "\n" + row]
    for bad, label in zip(reject, ("file hash", "path in checksum", "path in checksum")):
        try:
            verify(bad, HANDOFF)
        except ValueError as err:
            require(str(err).startswith(label), "unexpected rejection")
        else:
            raise ValueError("accepted corrupted handoff row")
    print("T3H. Changed hash, parent path and duplicate entry rejected.")
    print("Reproduced R32-ABC4. Three exponentiations remain conditional.")


if __name__ == "__main__":
    main()
