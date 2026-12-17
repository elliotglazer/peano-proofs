"""Verify the assembly and rerun the numerical evidence in a scratch directory.

Default: paper assembly and the primary finite calculation.
--all: also run the alternate C++ checkers, controls and examples.
Python 3.8+ and for --all, a C++17 compiler with unsigned __int128.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory
import json

base = Path(__file__).resolve().parents[1]


def need(ok, what):
    if not ok:
        raise ValueError(what)


def run_match(label, command, folder, expected):
    result = run(command, cwd=folder, check=True, stdout=-1)
    need(result.stdout == (folder/expected).read_bytes(), label+" output differs")
    print("matched", label, sha256(result.stdout).hexdigest(), flush=True)


def assembly(folder):
    run([executable, "-I", "-B", "combine.py", str(folder)], cwd=base, check=True)
    for filename in ["goldbach-isigma1.tex", "components.json"]:
        need((folder/filename).read_bytes() == (base/"article"/filename).read_bytes(), filename)
    for name in ["assembled-01", "assembled-02", "assembled-03"]:
        old = base/"drafts"/name
        parts = json.loads((old/"components.json").read_bytes())
        lines = (old/"goldbach-isigma1.tex").read_bytes().splitlines(keepends=True)
        for part, record in parts.items():
            lo, hi = record["lines"]
            block = b"".join(lines[lo-1:hi])
            need(sha256(block).hexdigest() == record["sha256"], name+"/"+part)
    print("matched three earlier assemblies and both final assembly files", flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    py = [executable, "-I", "-B"]
    finite, grid = base/"finite", base/"grid"/"checks"
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        assembly(tmp)
        run_match("sparse", py+["sparse.py"], finite, "receipts/sparse.txt")
        if not args.all:
            return
        for name, folder, expected in [
                ("primitive_bounds", grid, "primitive_bounds.out"),
                ("fourier", base/"cloud"/"checks", "fourier.txt"),
                ("gaps", base/"cloud"/"checks", "gaps.txt"),
                ("mediants", grid, "mediants.out"),
                ("triple", finite, "receipts/triple.txt"),
                ("sieve", finite, "receipts/sieve.txt")]:
            run_match(name, py+[name+".py"], folder, expected)
        cpp = ["c++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror"]
        for name, folder in [("segments", grid), ("replay", finite)]:
            run(cpp+[str(folder/(name+".cpp")), "-o", str(tmp/name)], check=True)
        run_match("segments", [str(tmp/"segments")], grid, "segments.out")
        for file in ("segments.cpp", "segment-controls.py", "segment-controls.out"):
            copyfile(grid/file, tmp/file)
        run_match("segment controls", py+["segment-controls.py"], tmp, "segment-controls.out")
        cert = tmp/"new.bin"
        run_match("cover", py+["cover.py", "--write", str(cert)], finite, "receipts/cover.txt")
        need(cert.read_bytes() == (finite/"independent.bin").read_bytes(), "certificate bytes")
        print("matched certificate", sha256(cert.read_bytes()).hexdigest(), flush=True)
        exe = str(tmp/"replay")
        run_match("replay", [exe, str(cert)], finite, "receipts/replay.txt")
        run_match("control", [executable, "-E", "-s", "-B", "control.py", exe, str(cert)],
                  finite, "receipts/control.txt")
        print("all checks passed")


if __name__ == "__main__":
    main()
