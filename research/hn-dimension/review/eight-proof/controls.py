"""Adversarial checks for verify_eight.py. No input files are changed."""
from fractions import Fraction as Q
from math import factorial, prod
from pathlib import Path
import json
import runpy

base = Path(__file__).resolve().parent
verify = runpy.run_path(str(base / "verify_eight.py"))
doc = json.loads((base / "eight.json").read_bytes())
s = doc["harmonics"][0]
run = verify["blocks"]
one = verify["check"]
rho = verify["SCALE"]


def reject(name, f, expected):
    try:
        f()
    except ArithmeticError as err:
        one(expected in str(err), ("wrong reason",name,str(err)))
        print("rejected",name)
        return
    raise ValueError(("accepted bad input",name))


def trial(key, value):
    return lambda: run(dict(s,**{key:value}),{},Q(),Q())


reject("changed input digest",lambda: verify["read"](base/"controls.py"),"certificate hash")
bad = dict(doc["rows"][1], A=[-1,0,0])
reject("unpaid singleton mask",lambda:verify["rows"]([bad]),"Boolean deficit")
a = [i[:] for i in s["jointW"]["1"]]
a[-1][-1] = -1
reject("negative unit diagonal",trial("jointW",{"1":a}),"PSD pivot")
reject("zero pivot with off-diagonal",lambda:verify["psd"]([[1,1],[1,0]]),"PSD pivot")
reject("extra triangle charge",trial("triplets",s["triplets"]+[[0,0,1,10**13]]),"triangle supplies")
reject("trivial angular debit",trial("tau",[-1]*11),"mode dominance")
reject("negative multiplier",trial("w","-1"),"shell scale")
reject("radial tail claimed too small",lambda:verify["profile"]({Q(1):Q(1)},{(1,Q(1),Q(1)):Q(1)},Q(1,10**6)),"far tail")


# Compare selected fixed-point nodes with rational alternating partial sums.
# This checks both sides of the trigonometric switch, including t=1 exactly.
for x in (Q(0), Q(1,64), Q(1)-Q(1,rho), Q(1), Q(1)+Q(1,rho), Q(2), Q(11), Q(32), Q(128)):
    values=verify["multipliers"](int(x*rho),7)
    for m,value in enumerate(values):
        v=x**m/prod(range(1,2*m+2,2))
        total=v
        for j in range(1,257):
            v *= -x*x/(2*j*(2*m+2*j+1))
            total += v
        one(abs(v)<Q(1,2**100) and abs(Q(value,rho)-total)<Q(1,2**88),"direct series cross-check")
print("72 Bessel values agree with independent direct series to 88 fractional bits")
