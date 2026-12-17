"""Second check of TG-LG16 using the TG-B02–05 arithmetic."""
from hashlib import sha256
from pathlib import Path
from runpy import run_path

p=Path(__file__).resolve().parents[2]/"shorter"/"checks"/"margins.py"
if sha256(p.read_bytes()).hexdigest()!="3aca46a8bb26e39758a35a83641a9ff8b7ec012e4263dc027bd0e363534588bd":
    raise ArithmeticError("Unexpected base version")
ns=run_path(str(p))
R,parse,test,sharp,up,root,lo,log=[
    ns[t] for t in ("R","parse","test","test_sharp","upper","ceil_root","floor_root","narrow_log")]
B,L,v,c,z,w=parse("3.142 17.32 .00172 .595 1.65 5.19")
test(up(z)<R(".51") and up(w)<R("1.65"),"logarithms")
test((2*up(4)+35)*w/4<35*z,"vertical")
allowance=(R("1.7")*(1+1/L)+R("3.5")+23/L+35*z/L)/5792
test(allowance<R(".00171969")<v,"combined allowance")
print("allowance",allowance)
m1=2*B/lo(3)
m0=2*B/root(3)
test(z*z<m0<m1<6 and w*8192<60000 and z*5792>9300,"caps")
for a,b,M in [(z*z,z*z,R("26.885")),(m0,m1,R("26.864"))]:
    test(B*B/a+b/4 < 6,"even companion")
    test(4*max(B*B/a+b,6+4*b-4*lo(6*a-B*B))<M<w*w,"shorter replacement")
print("even companion passed")
for row,exact in [
    ("17.55 15.61 1.273 .470 10.33 8.57 6.93 .486 1.250",R(12001,3900000)),
    ("18.03 14.67 1.236 .471 9.97 8.26 6.67 .476 1.220",R(770629,225375000))]:
    U,A,D,C,g1,g2,g4,lo1,lo2=parse(row)
    for h,M in [(R(".2"),lo1),(z,lo2)]:
        sharp(h*5792,R("1.5")*U,(c*(R(".5")-R("1.66")/U)+v)*root(h*A)+R(".010"),M)
        test(M<D,"interior minor")
    test((c*(R(".5")-R(".488")/U)+v)*root(w*A)/2+R(".00007")<D,"half list")
    out=[]
    for j,g in [(1,g1),(2,g2),(4,g4)]:
        a=max(R(4),R(5*j,2))
        # Integral of the constant-slope term after expansion.
        integral=2*(a-4)+22*log(R(11,j))[0]-2*a*up(a/j)-R(".49")*(11-a)+R("8.7")*j*j*(R(1,11)-1/a)
        weight=(D-R(".36"))*(2*log(R(64,j))[0]+R("1.51")-R("8.7")*j*j/4096)+R(".26")*integral/7
        test(weight>g,"weight")
        out.append((10**6*weight).__floor__())
    score=R(".3557")-R(".0041")-R(".0095")-D*C+(R(".314")*g1+R(".125")*g2+R(".034")*g4)/U
    test(score==exact and score>R(".003"),"score")
    print("conductor 12",*out,score)
