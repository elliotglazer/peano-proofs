"""Verify the arithmetic draft's file inventory, links and finite diagnostics."""
import collections
import hashlib
from pathlib import Path
import re
import subprocess
import sys

folder = Path(__file__).resolve().parent


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def verify():
    entries = {}
    for line in (folder / "SHA256SUMS").read_text("utf8").splitlines():
        key, name = line.split("  ", 1)
        require(name not in entries, "duplicate manifest entry")
        p = (folder / name).resolve()
        require(p.is_relative_to(folder) and p.is_file(), "missing file " + name)
        require(hashlib.sha256(p.read_bytes()).hexdigest() == key, "digest " + name)
        entries[name] = p
    print("Verified SHA-256 digests", len(entries), flush=True)
    for name, p in entries.items():
        if p.suffix != ".md":
            continue
        for target in re.findall(r"\]\(([^)]+)\)", p.read_text("utf8")):
            if target.startswith(("http://", "https://", "#")):
                continue
            relative = target.split("#",1)[0]
            # Ignore displayed coefficients followed by a parenthesized factor.
            if "." not in relative and relative != "SHA256SUMS":
                continue
            destination = (p.parent / relative).resolve()
            if destination.is_relative_to(folder):
                require(destination.is_file(), f"{name} links to {relative}")
    text = (folder / "erh.tex").read_text("utf8")
    labels = collections.Counter(re.findall(r"\\label\{([^}]+)\}", text))
    refs = set(re.findall(r"\\(?:eqref|pageref|ref)\{([^}]+)\}",text))
    cites = {part for key in re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}",text)
             for part in key.split(",")}
    bib = set(re.findall(r"\\bibitem(?:\[[^]]*\])?\{([^}]+)\}",text))
    require(not refs.difference(labels), "unresolved TeX reference")
    require(not cites.difference(bib), "unresolved citation")
    require(max(labels.values()) == 1, "duplicate label")
    require(not re.search(r"\\(?:input|include|includegraphics)\s*\{",text),
            "unexpected external TeX dependency")
    require((folder / "erh.pdf").read_bytes().startswith(b"%PDF"),"PDF header")
    print("TeX labels",len(labels),"distinct reference targets",len(refs),
          "cited works",len(cites),flush=True)
    require(sys.flags.optimize == 0, "use a Python interpreter with assertions enabled")
    for path, arguments in (("zero_test.py", ["--self-test"]),
                            ("notes/dwork.py", []), ("notes/crossing.py", [])):
        print("Running",path,flush=True)
        subprocess.run([sys.executable,"-B","-E","-X","utf8",str(folder/path),*arguments],
                       cwd=folder, check=True)
    print("Bounded tests and file checks completed. No proof is validated by this script.")


if __name__ == "__main__":
    verify()
