"""TG-W11. Read the typeset tables of threshold.tex.
Recheck the harmonic estimate by a log series and the cumulative
argument by summation on the other side of the finite differences.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import re


def test(x,label):
    if not x:
        raise ArithmeticError(label)


def read(text):
    groups = re.findall(r"\\begin\{array\}\{[a-z|]+\}(.*?)\\end\{array\}",text,re.S)
    test(len(groups)==3,"number of tables")
    def row(s):
        return [c.strip() for c in s.strip().split("&")]
    global_rows, bands, totals = [list(map(row, re.findall(
        r"^([^\\\n]*&.*?)\\\\",g,re.M))) for g in groups]
    # Global first column contains commands. Read it independently.
    global_rows = [row(s) for s in groups[0].splitlines() if "&" in s and r"\\" in s]
    totals = [row(s.rstrip("\\\\ ")) for s in groups[2].splitlines() if s.startswith("G_")]
    test(len(global_rows)==4 and len(bands)==12 and len(totals)==2,
         "table lengths")
    global_rows = [(r[0],*(F(a.strip("\\ ")) for a in r[1:]))
                   for r in global_rows[1:]]
    bands = [list(map(F,r)) for r in bands[1:]]
    totals = [list(map(F,r[1:])) for r in totals]
    return global_rows,bands,totals


def logbounds(x):
    # 1 <= x and 0 <= (z-1)/(z+1) <= 1/3 after dyadic scaling.
    def cell(z):
        a=(z-1)/(z+1)
        partial=sum(2*a**j/j for j in range(1,20,2))
        return partial,partial+2*a**21/(21*(1-a*a))
    x=F(x)
    test(x>=1,"log domain")
    k=x.numerator.bit_length()-x.denominator.bit_length()
    if 2**k>x:
        k-=1
    return tuple(k*u+v for u,v in zip(cell(F(2)),cell(x/2**k)))


def check(text):
    global_rows,bands,totals=read(text)
    intervals=[r[0].replace(' ','') for r in global_rows]
    test(intervals==[r'L\le21.7',r'21.7\leL\le22.5',r'22.5\leL'],"ranges")
    test([r[3] for r in global_rows]==list(map(F,["1",".975",".87"])),"D")
    test(len(bands)==11 and bands[-1][0]==16384,"last endpoint")
    # The following independently computed integer floors check the
    # cumulative signs only. They are unnecessary for the TeX proof.
    cap=16384
    unit=list(range(cap+1))
    sf=[True]*(cap+1)
    for p in range(2,cap+1):
        if unit[p]!=p:
            continue
        for m in range(p,cap+1,p):
            unit[m]-=unit[m]//p
        for m in range(p*p,cap+1,p*p):
            sf[m]=False
    floors=[0]
    for q in range(1,cap+1):
        floors.append(floors[-1]+(10**7//unit[q] if sf[q] else 0))
    prev=[F(0)]*10
    for cells in bands:
        test(len(cells)==10 and cells[0].denominator==1,"band size")
        x,H,*cols=cells
        test(x>prev[0] and H>=prev[1],"ordered endpoints")
        test(H<=logbounds(x)[0]+F("1.02")-8/x,"harmonic")
        test(floors[int(x)]>=10**7*H,"direct cumulative")
        for i,m in enumerate([F(2),F("6.4")]):
            a,E,B,d=cols[i::2]
            test(a>logbounds(m*x)[1],"log upper")
            test(d>=prev[8+i],"d order")
            k=(F(62,2148)*(a-F("2.12"))+F(".0013"))/100
            test(E>F(".0093") and (E-F(".0093"))**2>=k*k*m*x,"error")
            if prev[0]<690:
                test(d>=F(9,2)*min(F(".078"),E+F(".0001")),"major")
            possible=False
            for q in range(int(prev[0]+1),int(x+1)):
                if not sf[q]:
                    continue
                test(5*unit[q]>=q,"totient")
                if q<=690 and unit[q]>=(2 if i else 8)*F("21.48"):
                    test(B>=F(".08"),"principal at q<=Q")
                    possible=True
                if q>461:
                    test(B*(F("1.86") if i else 1)>=min(F(".233"),F(130,q)),
                         "principal at q>Q")
                    possible=True
            test(not possible or E+B<=d,"minor")
        prev=cells
    for rownum,((_,A,P,D,C),end) in enumerate(zip(global_rows,map(F,["21.7","22.5","26"]))):
        test(P**2>=A*F("2.7"),"global P")
        test(C>=F("1.001")*(1-F(".35")/end)/2,"C")
        for ratio,fee in [(F(".2"),F(".26")),(F(2),F(".022"))]:
            test((D-fee-F(".0093"))**2>F(".3113")**2*A*ratio,"global minor")
        test(D>F(".0123")+(F(".3113")-F(".6944")/end)*P,"global large X")
        # Sum the printed h increments, not the increments of scaled
        # floors. A harmonic lower bound at a later endpoint alone would
        # not permit an assertion on an individual band.
        gains=[F(0),F(0)]
        before=F(0)
        for cells in bands:
            for j in [0,1]:
                gains[j]+=(cells[1]-before)*max(0,D-cells[8+j])
            before=cells[1]
        test([totals[j][rownum] for j in [0,1]]==gains,"savings")
        result=F(".3405")-D*C+(F(".315")*gains[0]+F(".125")*gains[1])/end
        test(result>F(".0166"),"final comparison")
    return floors[-1]


src=Path(__file__).resolve().parent.parent/"threshold.tex"
blob=src.read_bytes()
text=blob.decode("utf-8")
print("source",sha256(blob).hexdigest())
print("cumulative floors at 16384",check(text))
for old,new in [("32   &4.23","32   &4.24"),("1   &.493",".998   &.493"),
                ("&.08&.17&.33","&.08&.17&.32"),
                ("16384&10.72","16385&10.72"),("8.6400","8.6401"),
                ("5.05&4.9","5.05&4.8"),("&.445&.900","&.443&.900")]:
    test(text.count(old)==1,"mutation anchor")
    try:
        check(text.replace(old,new))
    except ArithmeticError as e:
        print("rejected",new,str(e))
    else:
        raise ArithmeticError("surviving mutation "+new)
print("pass")

