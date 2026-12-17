"""Independent direct check of the two progression rows. Python 3.8+."""
from contextlib import redirect_stdout
from io import StringIO
from math import gcd, isqrt, prod
from pathlib import Path
import runpy


def trial(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def direct(h, limit):
    t = isqrt(limit)
    small = {p for p in range(2, t+1) if trial(p)}
    M = prod(small)
    return bytes((n in small if n <= t else gcd(n, M) == 1)
                 for n in range(1, limit+1, h))


def same(row, ref):
    if row != ref:
        raise ValueError("primality flags")


def pairs(ps, odd, bound):
    # Entry m/2 - 1 of the even list corresponds to the target m.
    # The first present complement minimizes the chosen prime.
    for m in range(6, bound+1, 2):
        if not any(m-p in odd for p in ps):
            raise ValueError("unrepresented even " + str(m))


def intervals(ps, bound, end):
    next_odd = 7
    for p in ps:
        if p+4 > next_odd:
            raise ValueError("uncovered odd " + str(next_odd))
        next_odd = p+bound+2
    if next_odd <= end:
        raise ValueError("uncovered end " + str(next_odd))


def reject(msg, check, *args):
    try:
        check(*args)
    except ValueError as exc:
        if str(exc) == msg:
            print("rejected", msg)
            return
        raise
    raise ValueError("accepted bad input " + msg)


H, X, B = 30030, 2**32-1, 10**6
source = Path(__file__).resolve().parents[1]/"checks"/"cover.py"
tables = runpy.run_path(str(source))
records = []
for h, end in [(2, B), (H, X-4)]:
    ref = direct(h, end)
    flags = tables["primes"](h, end)
    same(flags, ref)
    records.append([1+h*i for i, bit in enumerate(ref) if bit])
    print("matched", h, len(ref), sum(ref))
    flags[1] ^= 1
    reject("primality flags", same, flags, ref)

odds, progression = records
odd = set(odds)
chain = [3]+progression
pairs(odds[:98], odd, B)
intervals(chain, B, X)
ans = StringIO()
with redirect_stdout(ans):
    tables["check"]()
expected = ("500000 78497 98 523\n"
            "143023 35252 120121 4294950661 990990 16634\n")
if ans.getvalue() != expected:
    raise ValueError("primary report")
print("covered", B//2-2, "even targets and", (X-5)//2, "odd targets")
reject("unrepresented even 503222", pairs, odds[:97], odd, B)
reject("uncovered odd 7", intervals, progression, B, X)
reject("uncovered odd 3441708273", intervals, chain, 990990, X)
reject("uncovered end 4295950663", intervals, chain, B, chain[-1]+B+2)
print("primary report matched")

