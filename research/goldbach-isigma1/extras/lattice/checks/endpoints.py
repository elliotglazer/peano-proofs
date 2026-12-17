"""TG-Y02. Integer and rational endpoints in lattice.tex.
Uses the internal powers (1.1) of threshold.tex and the named
coefficients of narrow.tex. Does not numerically evaluate a wave.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial
from pathlib import Path
import re


def check(label,x):
    if not x:
        raise ArithmeticError(label)
    print("pass",label)


def fs(s):
    return list(map(F,s.split()))


def exp_lower(t):
    return sum(F(t)**k/factorial(k) for k in range(16))


def source(p):
    base=Path(__file__).resolve().parents[1]
    data=(base/p).read_bytes()
    print(p,sha256(data).hexdigest())
    return data.decode()


def read_table(s,fields):
    data=[]
    for line in s.splitlines():
        if line.count('&')!=fields:
            continue
        if '\\\\' not in line:
            continue
        fields_in_line = [a.strip() for a in line.split('\\\\')[0].split('&')]
        if not re.fullmatch(r'[\d.]+',fields_in_line[-1]):
            continue
        data.append(fields_in_line)
    return data


parent=source('../windows/threshold.tex')
proof=source('lattice.tex')
bands=[list(map(F,r)) for r in read_table(parent,9)]
cap=[list(map(F,r[1:])) for r in read_table(proof,5)]
# Only the numeric last cell distinguishes the charge table from a
# header. Check D again against the rows in §4.
receipt=[list(map(F,r)) for r in read_table(proof,4)]
check("tables",len(cap)==3 and len(receipt)==3 and len(bands)==11 and
      bands[-1][0]==16384 and bands[-1][1]==F("10.72"))
print("caps",[[str(x) for x in row] for row in cap])
p,B,c,s=fs("3.14160 3.142 6.5 2.55")
check("frequency",p<B and (8*B)**2<15*c**2 and c<s*s and
      exp_lower(".94")>s and 2*c==13)
check("tail threshold", F("1.4")**2*F(".6932")**2*F(13,4)<F("1.7496")**2
      and F(4,2**32)<F(".0004"))
v,V,root=fs("21.48 26 46340")
k,k2=fs(".607 .64")
check("window coverage",4*F(".01")<F("2.5") and
      F("6.4")*16384<F("2.5")*root and
      7*F(".00189")<F("2.5") and F("6.4")*65536<F("2.5")*350000 and
      F("2.5")**2<c and c<F("2.7")**2)
lo,hi=fs(".000465 .000076")
check("shift and pole",32*k*lo<F(".0091") and 2*lo*(lo+1/root)<F(".000001") and
      32*k2*hi+2*hi*(hi+F(1,350000))<F(".0016"))
check("log allowances",F(".607")/2+F(".0013")==F(".3048") and
      F("2.12")-F(".94")==F("1.18") and
      F(".0091")/9+F(".000001")<F(".0011") and
      F(".0091")+F(".000001")<F(".0093"))
check("small principal", 3**5<v**4*F(".26")**5 and 1/(4*F("3.14159"))<F(".08"))
check("large X", root*F(".2")==9268 and 9268>9**4 and 9268>2*100 and
      78**10<F(".022")**10*(F(".2")*root)**9 and
      78**10<F(".003")**10*(s*root)**9)
check("binomial power argument",2**32>40**6 and 32*F(".6932")<40*F(".6") and
      2*F(".6932")<F("1.4") and F("1.415")**2>2 and
      3*F(".494")*2*F("1.415")*lo<F(".002"))
check("extra energy",F(".998")**2*F(".319")>F(".3177") and
      F(".995")**2*(F(".449")-F(".32"))>F(".1277"))
for i,((end,A,P,D,C),(d,Gi,Go,a,vv)) in enumerate(zip(cap,receipt)):
    check("parents %d"%i,[end,A,C,vv]==[
        fs("21.7 4.61 .493 .646"),
        fs("22.5 4.31 .493 .6612"),
        fs("26 3.34 .494 .665")][i])
    check("small X %d"%i,D>F(".2693") and
          F(".3048")**2*F(".2")*A<(D-F(".2693"))**2)
    h=F(".3048")-k*F("1.18")/end
    check("convex endpoints %d"%i,h>0 and A*s<P**2 and
          F(".2")*A*h*h<(D-F(".0231"))**2 and
          F(".0041")+h*P<D)
    check("model %d"%i,F("4.5")*F(".078")<D and D==d)
    # Recompute the savings from the eleven printed rows without
    # recourse to the shortcut formulas in lattice.tex.
    for j,g in enumerate([Gi,Go]):
        costs=[x[-2+j] for x in bands]
        weights=[max(0,D-z) for z in costs]+[0]
        gaps=[x-y for x,y in zip(weights,weights[1:])]
        check("credit %d %d"%(i,j),min(gaps)>=0 and
              g==sum(gap*cell[1] for gap,cell in zip(gaps,bands)))
    check("increment %d"%i,
        Gi==F("8.64")-F("10.72")*(1-D) and
        Go==F("7.5972")-F("10.72")*(1-D)+F(".7")*max(0,F(".91")-D))
    score=F(".3436")-D*C+(F(".3177")*Gi+F(".1277")*Go)/end
    check("score %d"%i,score>a and a*F("2.71828")**2>vv**3)
    print("score",score,"headroom",score-a)
    high=F(".6932")
    check("log product %d"%i,[
        (end+high-F("1.09"))/33<vv,
        end+high<34*F(".693") and high-F("1.09")/34<vv,
        high-F("1.09")/38<vv
        ][i])
check("control: denominator 6.48", (8*B)**2>15*F("6.48")**2)
check("control: larger pole fee at row 2",
      F(".003")+(F(".3048")-k*F("1.18")/F("22.5"))*F("3.317")+F(".0093")>F(".91"))
check("control: coefficient three",
      3*F(".038")*F("2.71829")**2<4*F(".646")**3)

