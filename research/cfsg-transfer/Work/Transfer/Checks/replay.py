"""Replay numerical checks for the transfer paper. Use a pinned AxiomMath/CFSG repository."""
import argparse
import hashlib
import os
import platform
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

PIN = "a41915e0ff87cecea74bdae2913db9b498a39c90"
HERE = Path(__file__).resolve().parent
BASE = HERE.parent
A6 = "CFSG/CharacterTheory/SteinbergBYAlternatingSixDefs.lean"
E8 = "CFSG/LieType/Chevalley/SignStabilizerDataE8Inputs.lean"
DATA = [
    A6, E8,
    "Certificates/Data/G23RecogGlueInputs.lean",
    "Certificates/Data/G23RecogHCharInputs.lean",
    "CFSG/GH74/QTGen4/Recog/G23/P7/Leaf/HCharTableTab.lean",
    "CFSG/GH74/QTGen4/Recog/G23/P7/OpenLeaves.lean",
    "Certificates/Data/Holder255/E64Data.lean",
    "Certificates/Data/Holder272/E29Data.lean",
    "CFSG/LocalAnalysis/ComponentClassification/HSFLitGHCertCheckInputs.lean",
    "CFSG/Blueprint/Data/HSG1-f2r20B0.m1",
    "CFSG/Blueprint/Data/HSG1-f2r20B0.m2",
    "CFSG/Open/QuasithinDefs.lean",
    "CFSG/Blueprint/Data/J2G1-f5r14B0.m1",
    "CFSG/Blueprint/Data/J2G1-f5r14B0.m2",
    "CFSG/Blueprint/Data/J3G1-f2r80B0.m1",
    "CFSG/Blueprint/Data/J3G1-f2r80B0.m2",
]

def programs(repo, data):
    # The scripts reading the Git store have pinned paths or object IDs.
    return {
        "T02/check.py": [repo],
        "T03/g2_commutant.py": [],
        "T03/orbits.py": ["--git-dir", repo],
        "T03/sign_diagrams.py": [],
        "T04/a6.py": [data/A6],
        "T04/p7.py": [data],
        "T04/q9.py": [],
        "T05/janko.py": [],
        "T06/c8four.mjs": [],
        "T08/pairs.py": [repo],
        "T11/collapse.mjs": [repo],
        "T11/quaternion.mjs": [repo],
        "T11/short.mjs": [],
        "T12/coset_check.py": ["--source", data],
        "T13/pairs.py": [],
        "T14/e8.py": [data/E8],
        "T14/hs.py": [data],
        "T18/masks.py": [repo],
        "T19/compare.cjs": [data],
        "T21/stellmacher.py": [],
        "T21/inverter.py": [repo],
        "T22/check_q16.py": [repo],
        "T22/check_twins.py": [repo],
        "T23/check_rows.py": [repo],
        "T23/lines.py": [],
        "T24/unitary.py": [repo],
        "T25/columns.py": [],
        "T26/permutations.py": [],
        "T28/check_signs.py": [repo],
        "T29/hs.mjs": [repo, "--objects"],
        "T30/check.py": [],
        "T30/review.py": [],
        "T29/native.mjs": [data],
    }


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--only", action="append", help="Relative program path, can repeat.")
    parser.add_argument("--compare", type=Path, help="Directory of expected output files.")
    parser.add_argument("--record", type=Path, help="New directory for this run.")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    repo = args.repository.resolve(strict=True)
    os.environ["GIT_NO_LAZY_FETCH"] = "1"
    os.environ["PYTHONHASHSEED"] = "0"
    os.environ.pop("PYTHONOPTIMIZE", None)
    git = ["git", "--no-lazy-fetch", "-C", str(repo)]
    revision = subprocess.check_output(git + ["rev-parse", "--verify", PIN+"^{commit}"])
    assert revision.decode().strip() == PIN
    import numpy
    print("Revision", PIN)
    print("Python", platform.python_version(), "NumPy", numpy.__version__)
    print("Node", subprocess.check_output(["node", "--version"]).decode().strip())
    print(subprocess.check_output(["git", "--version"]).decode().strip())
    if args.record:
        args.record.mkdir(exist_ok=False, parents=True)
    failed = []
    with TemporaryDirectory(prefix="cfsg-replay-") as tmp:
        data = Path(tmp).resolve()
        jobs = programs(repo, data)
        if args.only:
            jobs = {s: jobs[s] for s in args.only}
        need = set(DATA)
        if "T29/native.mjs" in jobs:
            for line in (BASE/"T29/objects.tsv").read_text(encoding="utf8").splitlines():
                need.add(line.split("\t")[0])
        # Read blobs by exact tree path so line endings are independent of checkout settings.
        for name in sorted(need):
            path = (data/name).resolve()
            assert path.is_relative_to(data) and name.startswith(("CFSG/", "Certificates/"))
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(subprocess.check_output(git + ["cat-file", "blob", PIN+":"+name]))
        for job, argv in jobs.items():
            path = BASE/job
            exe = [sys.executable, "-B", "-X", "utf8"] if job.endswith(".py") else ["node"]
            print("Running", job, flush=True)
            result = subprocess.run(exe + [path.name, *argv], cwd=path.parent,
                                    stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
            if result.returncode:
                print("Failed", job, "exit", result.returncode, file=sys.stderr)
                failed.append(job)
                continue
            raw = result.stdout.replace(b"\r\n", b"\n")
            raw.decode("utf8")
            log = job.replace("/", "-")+".txt"
            if args.compare:
                wanted = (args.compare/log).read_bytes().replace(b"\r\n", b"\n")
                if wanted != raw:
                    print("Output differs", job, file=sys.stderr)
                    failed.append(job)
            if args.record:
                (args.record/log).write_bytes(raw)
            print("  Output", len(raw), "bytes, sha256", hashlib.sha256(raw).hexdigest(), flush=True)
    if failed:
        raise SystemExit("Review: " + ", ".join(failed))
    print("Passed", len(jobs))


if __name__ == "__main__":
    run()
