"""Run the mathematical checks and their deliberately invalid instances."""

from pathlib import Path
import subprocess
import sys


def run(*args):
    command = [sys.executable, "-B", "-X", "utf8", "check.py", *args]
    result = subprocess.run(command, cwd=Path(__file__).parent, capture_output=True,
                            encoding="utf-8", check=False)
    print("$ python -B -X utf8 check.py" + "".join(" " + a for a in args))
    print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())
    print("exit", result.returncode)
    return result.returncode, result.stdout, result.stderr


def main():
    status, out, err = run()
    if status or not out.endswith("PASS\n") or err:
        raise SystemExit("positive test failed")
    for mode, message in (
        ("jacobi", "trace-zero pairing"),
        ("degree", "fixed-set degree"),
        ("shear", "unitary shear isometry"),
        ("radical", "Suzuki trace radical"),
    ):
        status, out, err = run(mode)
        if status != 1 or "PASS" in out or err != "REJECTED: " + message + "\n":
            raise SystemExit("unexpected result for " + mode)
    print("REPLAY OK")


if __name__ == "__main__":
    main()
