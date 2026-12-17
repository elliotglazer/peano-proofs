"""Independent rational checks for DG-01–07 and WR-01–05.

No logarithm, square root or floating-point operation is used.  The
comparison points off the rational intervals are justified in the notes.
"""
from fractions import Fraction as Q


def require(predicate, name):
    if not predicate:
        raise ValueError(name)


def log_bounds(x):
    y = (x - 1) / (x + 1)
    require(0 < y < 1, "logarithm domain")
    low = 2 * sum(y**(2*j + 1) / (2*j + 1) for j in range(5))
    high = low + 2*y**11 / (11*(1-y*y))
    return low, high


def check_log(x, low, high):
    a, b = log_bounds(x)
    require(Q(low) < a < b < Q(high), "bound on log(%s)" % x)


def verify():
    # DG-03, DG-04, DG-05, DG-06 and DG-07
    require(sum(Q((-1)**j, 2*j + 1) for j in range(8))
            == Q(33976, 45045) > Q(3, 4), "first pi bound")
    r = Q(27, 40)
    a, b = Q(6, 7)/r, Q(8, 7)/r
    require(1 < a == Q(80, 63) < b == Q(320, 189) < 2, "breakpoints")
    require(Q(6, 7)*(1/a-1/b)+2/b == 2*r, "constant")
    require(a*b/2 == Q(24, 49)/r**2, "log argument")
    require(3*24**4*40**8-4*49**4*27**8 == 10381283459178876,
            "strict sign")
    require(300*128+200 < 6*128**2, "graph error endpoint")
    require(49*Q(3, 5)**3 > 9, "strict gap")
    require(4*3**32-5*4**25 == 1782581221194244, "graph margin")

    # WR-02
    for x, low, high in [
        (Q(2), ".69314", ".69315"), (Q(5, 4), ".22314", ".22315"),
        (Q(9, 8), ".11778", ".11779"), (Q(4, 3), ".28768", ".28770"),
        (Q(800, 729), ".09293", ".09294"), (Q(9, 7), ".25131", ".25132"),
        (Q(675, 628), ".07217", ".073"), (Q(16, 15), ".06453", ".0646"),
        (Q(25, 24), ".04082", ".04085")
    ]:
        check_log(x, low, high)
    slow, shigh = Q(".07192"), Q(".071925")
    flow, fhigh = Q(".36417"), Q(".3642")
    require(slow == Q(".28768")/4 < shigh == Q(".28770")/4, "S")
    require(Q(800, 729) == 1/(2*r*r), "ideal logarithm")
    require(flow < 2*r-1+r*(Q(".09293")-shigh)
            < 2*r-1+r*(Q(".09294")-slow) < fhigh, "f")
    require(3*Q(".69315")+Q(".22315") < Q("2.303"), "log 10")
    require(2*Q(".69315")+Q(".11779") < Q("1.505"), "log(9/2)")
    require(sum(Q(1,j) for j in range(1,11)) == Q(7381,2520), "H_10")
    require(Q(7381,2520)-Q("2.303")-Q(1,20) > Q(".575"), "Euler")
    require(sum(Q((-1)**j,(2*j+1)*k**(2*j+1))
                for j in range(4) for k in [2,3])
            == Q(1538665,1959552) > Q(157,200), "second pi bound")
    require(Q(27,8)/(4*Q(157,200)) == Q(675,628), "arch logarithm")
    require(Q(".073")-Q(".575") == -Q(".502"), "K")

    # WR-03–05
    require(r*(Q(11,4)*Q("1.38")-Q("1.505")) > 1, "marked mass")
    require(r*(Q("1.505")-Q(3,4)*Q("1.38")) < 1, "flag mass")
    c = 3*flow-1
    require(c == Q(".09251"), "coefficient")
    require(fhigh < 4*c, "loss 1")
    require(2*(fhigh-Q(1,4)+r*shigh) < Q(".326") < Q(18,5)*c, "loss 2")
    require(3*r*Q(".11779") < Q(".239") < Q(13,5)*c, "loss 3")
    require(4*r*Q(".0646") < Q(".1745") < Q(19,10)*c, "loss 4")
    require(5*r*Q(".04085") < Q(".1379") < Q(3,2)*c, "loss 5+")
    require(-Q(".502")+shigh-Q(".125")+fhigh*Q("1.505") < 0,
            "balanced endpoint")
    require(fhigh+Q(1,7) < Q(11,2)*c, "imbalance exponent")

    print("DG arithmetic and WR logarithm, mass, loss and margin checks passed")
    # Two altered bounds should be rejected for independent reasons.
    try:
        check_log(Q(2), ".69314", ".693145")
    except ValueError as exc:
        print("rejected altered log(2) upper endpoint:", exc)
    else:
        raise ValueError("log negative test")
    try:
        require(fhigh + Q(1,7) < Q(5)*c, "bad imbalance coefficient 5")
    except ValueError as exc:
        print("rejected altered exponent:", exc)
    else:
        raise ValueError("imbalance negative test")


if __name__ == "__main__":
    verify()

