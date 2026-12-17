"""TG-PC01–08. Run from extras/protocol-cloud in the cumulative Goldbach archive."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from sys import executable
import re

here = Path(__file__).resolve().parent
base = here.parents[1]
old = base/"extras"/"odd-finite"


def digest(b):
    return sha256(b).hexdigest()


def verify_files():
    known = set()
    data = (here/"inputs.sha256").read_bytes()
    for line in data.decode("ascii").splitlines():
        code, name = line.split("  ",1)
        if not re.fullmatch(r"[0-9a-f]{64}",code) or not name:
            raise ValueError("manifest syntax")
        p = Path(name)
        if name in known or p.is_absolute() or ".." in p.parts or p.as_posix()!=name:
            raise ValueError("manifest path "+name)
        known.add(name)
        if digest((base/p).read_bytes())!=code:
            raise ValueError("input hash mismatch "+name)
    if not known:
        raise ValueError("empty manifest")
    print("matched inputs",len(known),digest(data),flush=True)
    return known


def check(prog, ref, *args):
    if here not in prog.parents:
        for p in [prog, ref]:
            if p.relative_to(base).as_posix() not in known:
                raise ValueError("unbound program or receipt "+str(p.relative_to(base)))
    result = check_output([executable,"-I","-B",prog.name,*args],cwd=prog.parent)
    if result!=ref.read_bytes():
        raise ValueError(("result mismatch",prog.relative_to(base),digest(result)))
    print(prog.relative_to(base).as_posix(),digest(result),flush=True)


def cross_compact():
    # The two published representations of the successful offsets agree bit for bit.
    t = loads((here/"results/trace.json").read_bytes())
    compact = old/"compact"
    bits = []
    for row in t["auxiliary"]:
        for a in range(1,row[-1]+1,2):
            if a%3 and a%5 and a%7:
                bits.append(int(a in row))
    if len(bits)!=1321 or sum(bits)!=526:
        raise ValueError("low offsets")
    for c in t["rows"]:
        for a in range(1,c+1,2):
            if a%3 and a%5 and a%7 and a%11 and a%13:
                bits.append(int(a==c))
    word = int("".join(str(bit) for bit in reversed(bits)),2)
    if len(bits)!=word.bit_length() or len(bits)!=3152 or sum(bits)!=1084:
        raise ValueError("high offsets")
    s = format(word,"x")
    certificate = "".join(s[k:k+64]+"\n" for k in range(0,len(s),64)).encode("ascii")
    if certificate!=(compact/"certificate.hex").read_bytes():
        raise ValueError("compact and expanded certificates differ")
    for src in (compact/"single.tex", here/"primary.tex"):
        if src.read_bytes().count(b"\\begin{verbatim}\n"+certificate+b"\\end{verbatim}")!=1:
            raise ValueError("printed certificate differs "+src.name)
    print("matched compact and printed hit words",len(bits),sum(bits),digest(certificate))


def primary():
    checks = here/"checks"
    results = here/"results"
    check(checks/"record.py",results/"trace.json")
    check(checks/"verify.py",results/"trace.out","../results/trace.json","--controls")
    for dirname, stems, ext in [
            ("shorter/checks","cover confirm margins high","out"),
            ("compact/checks","check conductor alternative","out"),
            ("smaller/checks","cover confirm margins twelve","out"),
            ("next","cover28 verify28 lower-check","txt"),
            ("","cover verify margins","txt")]:
        for name in stems.split():
            check(old/dirname/(name+".py"),old/dirname/(name+"."+ext))
    check(old/"compact/checks/generate.py",old/"compact/certificate.hex")
    cross_compact()


def earlier():
    for folder, switches in [("checks",["--all"]),("v2/checks",["--all"]),
                             ("v3/checks",[]),("v4/checks",[])]:
        d = base/folder
        check(d/"replay.py",d/"replay.txt",*switches)


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--history",action="store_true",help="also run article I–IV checks (requires C++17)")
    args = parser.parse_args()
    known = verify_files()
    primary()
    if args.history:
        earlier()
    print("all requested comparisons passed")
