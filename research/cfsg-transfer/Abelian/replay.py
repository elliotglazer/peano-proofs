"""Part VI. Check the nine reproducible runs against the preserved outputs."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TESTS = (
    ("T01", "checks", "checks.txt"),
    ("T02", "check", None),
    ("T02", "planes", None),
    ("T02", "review", None),
    ("T03", "replay", "replay.txt"),
    ("T03", "check_model", None),
    ("T04", "replay", "replay.txt"),
    ("T04", "review_janko", "review_janko.txt"),
    ("T04", "compare_replays", "compare_replays.txt"),
)

def normal(data):
    return data.replace(b"\r\n", b"\n")

def check_table(selection):
    for row, script, expected in TESTS:
        if selection and row not in selection:
            continue
        folder = HERE.parent / "Work" / row
        filename = script + ".py"
        ref = (folder / expected if expected else
               HERE / "outputs" / (row + "-" + script + ".txt"))
        out = subprocess.check_output(
            [sys.executable, "-B", "-X", "utf8", filename], cwd=folder)
        data = normal(out)
        if not data or data != normal(ref.read_bytes()):
            raise RuntimeError("Output mismatch: " + row + "/" + filename)
        print(row + "/" + filename, sha256(data).hexdigest(), flush=True)

if __name__ == "__main__":
    selection = set(sys.argv[1:])
    if selection.difference(row for row, _, _ in TESTS):
        raise SystemExit("Optional argument(s): T01 T02 T03 T04")
    check_table(selection)
