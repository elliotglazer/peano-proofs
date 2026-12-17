"""Exact endpoint checks for the optional count note TG-LC09--11.
Run with python3 -I -B coefficient.py. All arithmetic uses integers and fractions.
"""
from fractions import Fraction as f
from math import gcd


def check(name, ok):
    if not ok:
        raise ValueError(name)
    print("ok", name)


e0, e1 = f("2.71828"), f("2.71829")
u = f(".694")
check("height", f("2.457")**2 < 2*f("1.74")**2 and
      f("1.74")+f(".01") == f(7, 4))
check("small exceptional primes", all(
    (3*sum(gcd(q, a) == 1 for a in range(q)))**10 > q**9
    for q in range(1, 31) if 30 % q == 0))
check("other primes", 6**10 > 7**9)
check("small-X principal", 3**5 < f(".22")**5 * 27**4)
check("log thresholds", 40*f(".693")>27 and
      (40*u)**4 < f(".57")*2**20 and
      28**4 < f(".52")*e0**14 and
      30**4 < f(".25")*e0**15)
check("principal cutoffs", 100*f(".00189") < f(".2") and
      1000*f(".00189") < 2)
for c, g in ((100, ".013"), (1000, ".0023")):
    check("principal at "+str(c), 16 < c**3 * 27**2 * f(g)**4)
check("large coefficient before rounding",
      f(".32")+f("3.5")*f("2.7")/350000+f("2.2")*f(".000076") < f(".3202"))
c28 = f(".3202")-f(".64")*f("1.12")/28
c30 = f(".3202")-f(".64")*f("1.12")/30
t = ((f(".57"), (".338", "1.068", "1.241"), c28, f(".37")),
     (f(".52"), (".338", "1.068", "1.185"), c30, f(".36")),
     (f(".25"), (".224", ".708", ".822"), f(".321"), f(".30")))
for row, (k, bounds, large, b) in enumerate(t):
    for col, (cut, P, main, err) in enumerate(zip(
            (".20", "2", "2.7"), bounds, (".22", ".013", ".0023"),
            (f(".321"), f(".321"), large))):
        check("minor row %d column %d"%(row+1, col+1),
              k*f(cut) < f(P)**2 and
              f(main)+err*f(P)+f(".0016") < b)


def weight(b):
    return (f("2.60")/e1**2-f(".0012")-b*f(".507")-
            f("2.5")*f(".042")**3*f("4.2")-f(".0015"))


check("per triple",
      28+u-f("1.09") < 42*f(".658") and
      f(".035")*(30+u) < f("1.09") and
      f(".965")*u < f(".67"))
for row, ((_, _, _, b), lower, v) in enumerate(zip(t,
        (".160", ".165", ".196"), (".658", ".67", ".694"))):
    check("count row "+str(row+1),
          weight(b) > f(lower) and f(lower)*e0**2 > 4*f(v)**3)
    print("weight lower bound", weight(b))
check("negative control, ignoring the odd bit-length gain",
      weight(t[0][3])*e0**2 < 4*f(".67")**3)
check("negative control, retaining the first P bound for all rows",
      f(".321")*f("1.241")+f(".0039") > t[2][3])
check("negative control, omitting the parity gain on the middle row",
      weight(f(".321")*f("1.185")+f(".0039"))*e0**2 < 4*f(".67")**3)
