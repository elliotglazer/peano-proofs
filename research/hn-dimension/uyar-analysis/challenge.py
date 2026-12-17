"""Reproducible checks of the optional refinements and the checker.
Only the standard library and check_latitude.py are used.
"""
from contextlib import redirect_stdout
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
import json
from math import comb, factorial
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

SCRIPT = Path(__file__).resolve().with_name("check_latitude.py")
EXT = runpy.run_path(str(SCRIPT))
check = EXT["check"]


def rejects(name, message, call, *args):
    try:
        with redirect_stdout(StringIO()):
            call(*args)
    except ValueError as exc:
        check(str(exc) == message, "unexpected rejection " + str(exc))
        print("rejected", name)
    else:
        raise ArithmeticError("accepted invalid case " + name)


def cli(path):
    old = sys.argv
    try:
        sys.argv = [str(SCRIPT), str(path)]
        runpy.run_path(str(SCRIPT), run_name="__main__")
    finally:
        sys.argv = old


def invalid(obj, raw):
    with TemporaryDirectory() as tmp:
        p = Path(tmp)/"record.json"
        p.write_bytes(raw+b"\n")
        rejects("wrong file hash", "data hash", cli, p)
    # These deliberately bypass the hash pin to test inner checks.
    for key, rest, value, reason in (
        ("background",(1,0,19),10**12, "chord bound"),
        ("deriv",(1,0),10**12,"chord bound"),
        ("tailV",(0,0,18),10**15,"unit Gram cross entries"),
        ("V",(0,6,1),-83,"origin"),
        ("V",(45,0,0),10**19,"square"),
        ("deriv",(40,19),10**14,"parity"),
        ("cuts",(0,0),2,"cut")
    ):
        altered = deepcopy(obj)
        target = altered[key]
        for j in rest[:-1]:
            target=target[j]
        target[rest[-1]]=value
        rejects(key+" "+str(rest),reason,EXT["data"],altered)
    altered=deepcopy(obj)
    altered["radii"]=[1]*18
    rejects("no eligible latitudes","chord bound",EXT["latitude"],altered,
            F(obj["cosine"],obj["den"]))
    rejects("negative residual","square root",EXT["upper_sqrt"],F(-1,10**40))


def exact_auxiliary():
    # Additional endpoints and Legendre degrees, in the same integer scale.
    count=0
    m=128
    L=135
    for a in (-128,-127,-32,0,17,51,127,128):
        test=EXT["scale_leg"](m,a,L)
        for l in range(L+1):
            # Rodrigues at a/m, multiplied by (2m)^L.
            z=sum((-1)**k*comb(l,k)*comb(2*l-2*k,l)*a**(l-2*k)
                  *m**(L-l+2*k)*2**(L-l) for k in range(l//2+1))
            check(test[l]==z,"Rodrigues endpoint")
            count+=1
    print("Rodrigues endpoint identities",count)
    for q in (F(0), F(2), F(1,10**40), F(9351,571), F(25,16)):
        r=EXT["upper_sqrt"](q)
        check((r-F(1,10**10))**2<=q<r*r, "rounding")
    print("outward square roots",5)


def optional():
    # The weighted-colour variant in RESEARCH.md.
    den=F(".22")-F(1,2**21)
    check((F(".22")-F("1.22")*F(".1234"))/den < F(".316")
          and 1/den < 5 and 6+5*F(".00238")<7, "tail bound")
    z=F(15,8)
    check(z < F(65,2)*F(".69")*F(".08")*F("1.048"), "short support")
    check(sum(z**i/factorial(i) for i in range(8)) > F("6.5"), "exp partial")
    check(2 < F(3,2)**2, "dyadic scale")
    p=F(1,2**63)
    bound=(F(".1241")+F(".000023")+F(".316")*F(".00238")
           +80*EXT["upper_sqrt"](p)+7*p+F(".761")*F(".088")*F(3,4)*2**54*p)
    check(bound < F(".124974")<F(1,8), "weighted contradiction")
    check(1==32*2**58*p and 14*(10+58)==952, "weighted transfer")
    print("weighted variant density ceiling in billionths", -((-bound*10**9)//1))
    print("weighted variant exponent",952)


def main(path):
    raw=path.read_bytes()
    check(sha256(raw).hexdigest()==EXT["PIN"], "wrong input")
    invalid(json.loads(raw),raw)
    exact_auxiliary()
    optional()
    print("latitude challenge checks passed")


if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("usage: python3 -I -B challenge.py PATH_TO_RECORD_JSON")
    main(Path(sys.argv[1]))
