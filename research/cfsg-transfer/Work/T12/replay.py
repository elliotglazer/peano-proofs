"""Deterministic replay of the fixed checks used in T12. See Checks.md."""
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
EIGHTS = "../../B5/eights.json"
WORDS = "../../Shared/catalogue_data/words.json"
FILES = {
    "B5/eights.json": "5d3a69d9b29b60a8b900ad3c90763c12c2dfe394e6e8b826e1a1178e5a1ce75a",
    "Shared/catalogue_data/words.json": "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198",
    "HighRank/balance/small_images.py": "12e61adcc25baec8ab9fc668cd6154d1f6c72c3357b26e12ceed09657169f4c1",
    "HighRank/balance/field_four.py": "27074a15401897288bbc2c5116577d64323e772e0f51d33bd11430df4bef8610",
    "HighRank/balance/field_mixed.py": "90756a7eeccc8ec814677d86beca25b28eddbb555e09f39bbc866fb4040ecac5",
    "HighRank/balance/field_axis.py": "ef4834f430a324ab469cb22f55969ec7343e4aacebd499692f3d736c103227f0",
    "HighRank/balance/hs_fusion.py": "1660bd62d544ec6b96e582d8cf293e7e1d2dd61af14ed8cc25378af5e16e2a47",
    "HighRank/balance/hs_four.py": "676f11fea8e29506f6b21bb1cfe967154d9d6446d3167b872c5ee9ce7e452ca8",
    "HighRank/balance/hs_pure.py": "daad117d0715bb9f141f0a11a9d2398ad3dd608ff780cdd9d12e3d1bf01e88cc",
    "HighRank/balance/hs_image.py": "c97772ca05b9c5e0339197f3abc5bef5dbe3715cc9e2a61b262893238829c378",
    "HighRank/balance/hs_twists.py": "efba2350dd72183b624b787741b47554260ca4d64aaf358edb0e7dbccb9e36dc",
    "HighRank/balance/hs_kernel.py": "3b63687f5107c62ab4671aa866d5ddc2c61ba3b603bbee510dd77046fb7d79cf",
    "HighRank/balance/twelve.py": "fbeea0a8813563286e1f442b45d7bc413eed6193219578c3867808d7a0f45d82",
    "HighRank/transfer/hs_checks.py": "3dda5046a1fe8a9acb7f25149bad3142e1576a1b7ef0894afc62586b35903dc8",
    "HighRank/transfer/hs_glue.py": "8a9983f29d6524d910b8e86aff4e7ba899ce0c41f7b4d965606d446cf830c497",
    "HighRank/standard/line_check.py": "920797878d80180e5c413494af5dd35afb85a27563bd8eca18fe775805080c80",
    "HighRank/standard/line_four_check.py": "31eef313d6bf60faa8fc02b15787aba7a48f5075008fe95c9091b2cbfaa23b44",
    "HighRank/standard/six_check.py": "f23209b9ac3f9b296bb674b7ef2f2524ac11bd80b0bbbf04fd6ca0cc71330895",
    "HighRank/standard/shared_action.py": "3a2bb426b0aacda4222f58938313bf2465c154a692f2280835e980f45af3c1dc",
    "HighRank/standard/shared_sylow.py": "aa1987d6ba46645964e9821e6eb618e64dad411f7238b03029b734296bb8b2d8",
    "HighRank/standard/shared_glue.py": "0f3cdb7378d0d2b824b633e3c270c5a8d183907f1ee3ee9290a469a16f1b46e3",
}
ARGS = {"hs_image.py": [EIGHTS], "hs_glue.py": [WORDS]}


def validate(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError("unexpected SHA-256 for " + path.name)


def main():
    if not __debug__:
        raise RuntimeError("Python assertions required")
    for file, digest in FILES.items():
        validate(BASE / file, digest)
    try:
        validate(BASE / "B5/eights.json", "0"*64)
    except ValueError:
        pass
    else:
        raise AssertionError("wrong digest accepted")
    transcript = ["Python " + sys.version.split()[0] + "  NumPy " + np.__version__,
                  "PASS pinned digests " + str(len(FILES)) + " and one bad digest"]
    env = dict(os.environ, PYTHONHASHSEED="0", PYTHONOPTIMIZE="",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    for file in [*FILES, "Work/T12/local_tests.py"]:
        script = BASE / file
        if script.suffix != ".py" or script.name == "small_images.py":
            continue
        extra = ARGS.get(script.name, [])
        command = [sys.executable, "-B", "-X", "utf8", script.name, *extra]
        print(file, flush=True)
        process = subprocess.run(command, cwd=script.parent, env=env,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                 encoding="utf-8")
        if process.returncode or process.stderr:
            print(process.stdout, process.stderr, file=sys.stderr)
            raise RuntimeError(file + " failed")
        transcript += ["", "$ " + " ".join([file] + extra), process.stdout.rstrip()]
    transcript.append("\nPASS all checks")
    body = "\n".join(transcript) + "\n"
    out = HERE / "replay.txt"
    if sys.argv[1:] == ["--record"]:
        out.write_text(body, encoding="utf-8", newline="\n")
    elif sys.argv[1:]:
        raise ValueError("expected no arguments or --record")
    elif body != out.read_text(encoding="utf-8"):
        raise AssertionError("replay differs")
    print("PASS replay", sha256(body.encode()).hexdigest())


if __name__ == "__main__":
    main()
