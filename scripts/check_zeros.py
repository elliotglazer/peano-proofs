"""ZI-EXAMPLES. Exact arithmetic for the Gaussian major arc paper.

No zero locations or prime-interval hypotheses are checked here. Each
function compares rational bounds, or tests the indicated discrete case.
"""

from fractions import Fraction as F
from math import factorial


class CheckFailed(ValueError):
    pass


def require(condition, name):
    if not condition:
        raise CheckFailed(name)


def must_reject(name, check, **changes):
    try:
        check(**changes)
    except CheckFailed as exc:
        if exc.args != (name,):
            raise
    else:
        raise CheckFailed(f"Invalid data accepted by {name}")


def exp_bounds(t):
    """Bound exp(t) using degree six and a geometric majorant."""
    t = F(t)
    require(0 <= t <= 1, "exponential domain")
    lower = sum(t**k / factorial(k) for k in range(7))
    return lower, lower + t**7 / (factorial(7) * (1 - t / 8))


def atan_bounds(t):
    require(0 <= t <= 1, "arctangent domain")
    lower = t - t**3 / 3 + t**5 / 5 - t**7 / 7
    return lower, lower + t**9 / 9


PI_LO, PI_HI = F("3.14"), F(22, 7)
E_LO, E_HI = F("2.718"), F("2.72")
LOG10_HI = F("2.31")


def elementary_bounds():
    a, b = atan_bounds(F(1, 5))
    c, d = atan_bounds(F(1, 239))
    require(PI_LO < 16*a - 4*d < 16*b - 4*c < PI_HI, "Machin bounds")
    lo, hi = exp_bounds(1)
    require(E_LO < lo < hi < E_HI, "Euler number")
    require(exp_bounds(".4")[1] < F(3, 2), "Jensen weight")
    require(13 * (E_HI * exp_bounds(".2")[1])**2 < 144, "unit interval weight")
    require(exp_bounds(".67")[1] < 2, "shifted exponent")
    require(E_LO**2 * exp_bounds(LOG10_HI - 2)[0] > 10, "logarithm of ten")
    require(E_LO**7 * exp_bounds(".2")[0] > 1300, "logarithm of 1300")


def disks_and_sampling(slope=F("2.30")):
    require((3 - F("1.47")/4) / PI_LO < F(".84"), "disk average")
    require(F("7.2") + (6 + F(".15") - 20)/20 <= F("6.51"), "tangent bound")
    require(F("6.51") + F("2.75")*F(".15") < 7, "disk constant")
    require(F("3.87")**2 < 15, "root of fifteen")
    require(F(3, 2)*(F("3.87") - PI_HI/2 + F(1, 4)) > F("3.8"), "weight integral")
    require(PI_HI**3 < F("5.6")**2, "energy")
    require(2*PI_HI*(2 + 1/(2*E_LO)) < F("13.8"), "derivative energy")
    require(F("5.6")*F("13.8") < (F("14.4") - F("5.6"))**2, "overlap sum")
    factor = F("2.06")*F("14.4") / (F("3.8")*F("1.2"))
    require(factor < F("2.56")**2, "sampling factor")
    require(F("2.56")*F(".89") <= slope and F("2.56")*7 <= 18, "sampling slope")


def rotation(twist=1_200_000, high_exponent=74):
    v = F(".076")
    require(2*PI_HI*twist / 10**8 < v, "twist")
    require(333*300_000 < 10**8 and F(220, 333) < F(".67"), "ray angle")
    for t, c, exponent, power in [(333, F(".78"), 65, 28),
                                  (1000, F(".975"), high_exponent, 32)]:
        require(1 - F(220, t)**2/2 > c, "cosine")
        require(110 - (110*v)**2/(2*c) > exponent, "tail exponent")
        require(exponent > power*LOG10_HI, "tail decay")
    c = F(".78")
    require(110*v/c < 11 and 2*PI_HI/c < 9, "Gaussian shift")
    require(10 + 3 < 14 and 10 + 11*3 + 2/c < 50, "rotated integral")


def contour():
    log_bound = F("18.5")
    require(8*LOG10_HI < log_bound, "logarithm of height")
    require(F("2.8")*log_bound + 7 < 59, "maximum")
    require(F("2.5")*(F(".89")*log_bound + 7) < 59, "local count")
    require(F("1.15")**2 + F(1, 4) < F("1.3")**2, "rectangle radius")
    require(2*(9*60 + 2*60 + 1) + 8*PI_HI*60 < 3000, "rectangle area")
    require(F(1, 333) + F(1, 109) < F(1, 80), "geometric sum")
    require(F(2*60*28, 80) == 42 and 42 < 50, "high zeros")
    require(F(2*3000*28*40, 80) == 84_000 < 10**5, "vertical mean")
    require(59*(F(64, 9) + F(4, 3) + 10) + 2 < 1100, "central derivative")
    require(2*PI_HI*(5 + 1/(2*E_LO)) < 33, "central energy")
    require(1100**2*66 < (F("1.45")*2*PI_LO*1000)**2, "central integral")
    require(F("2.30")*log_bound + 18 + F("1.45") == 62, "low zeros and integral")
    require((62 + F(1, 2))*10**4 == 625_000, "square root coefficient")


def heights(c_even=75_000_000):
    """Work with heights multiplied by q, including both crossover values."""
    count = 0
    for q in range(2, 400_001):
        scaled = max(10**8, 200*q + (37_500_000 if q % 2 else c_even))
        if q % 2:
            require((scaled > 10**8) == (q > 312_500), "odd threshold")
        else:
            require((scaled > 10**8) == (q > 125_000), "even threshold")
            if q % 4 == 0 and scaled > 10**8:
                count += 1
    require(count == 68_750, "residual modulus count")
    q = 2**17
    require(pow(5, 2**14, q) == 1 + 2**16 and pow(5, 2**15, q) == 1, "order of 5")
    require(200*q + 37_500_000 < 10**8 < 200*q + c_even, "parity example")


def endpoints(upper=F(1, 2)):
    """Synthetic ordinates include repeated zeros at zero and both endpoints."""
    t = 3
    data = [-4, -3, -3, -2, 0, 0, 1, 1, 2, 3, 3, 3, 4]

    def weight(y):
        if y == 0:
            return F(1, 2)
        return upper if y == t else int(0 < y < t)

    both = sum(weight(y) + weight(-y) for y in data)
    closed = sum(abs(y) <= t for y in data)
    interior = sum(abs(y) < t for y in data)
    require(2*both == closed + interior, "endpoint weights")
    require(F(".298")/2 == F(".149") and F("4.358")/2 == F("2.179"), "mean error")


def prefix(width=250_000_001):
    b, m = 4*10**18, 28_314_000
    old = (b - 4)*m + 4
    require(old == 113255999999999999886744004, "original endpoint")
    require(old + 2*m == (b - 2)*m + 4 < 10**27, "improved endpoint")
    require((b - 2)*width + 4 >= 10**27, "overlap")
    require((b - 2)*width + 4 - 10**27 == b - 500_000_002 + 4, "excess")


def main():
    elementary_bounds()
    disks_and_sampling()
    rotation()
    contour()
    heights()
    endpoints()
    prefix()
    must_reject("sampling slope", disks_and_sampling, slope=F("2.20"))
    must_reject("twist", rotation, twist=1_220_000)
    must_reject("tail exponent", rotation, high_exponent=75)
    must_reject("even threshold", heights, c_even=37_500_000)
    must_reject("endpoint weights", endpoints, upper=1)
    must_reject("overlap", prefix, width=250_000_000)
    print("ZI-EXAMPLES passed: rational bounds, 399999 moduli, endpoint and prefix checks")
    print("Rejected 6 invalid controls: slope, twist, exponent, parity, weight, overlap")


if __name__ == "__main__":
    main()
