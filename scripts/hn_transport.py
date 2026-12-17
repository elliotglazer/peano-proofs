"""Exact planar displacement weights for Angular transport and Angular bands.

Python 3.11 or later. Direct weights apply to any positive integer u.
For u = 2**t, evaluate rational rays without first expanding u, then
optionally hash the actual signed coordinates and the integer numerator.
The column selector uses the full integer square root at the requested power.
"""
import argparse
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path


ENERGY = 386_365
POWER = ENERGY + 26
BANDS_ENERGY = 258_999
BANDS_POWER = BANDS_ENERGY + 26
PI_FACTOR = 683_565_275  # floor(2**32 / (2*pi))
BITS = 24


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integers(values):
    require(all(type(v) is int for v in values), "expected integers")


def ceil_log_ratio(a, b):
    """Least integer e with a/b <= 2**e for positive integers a,b."""
    require(a > 0 and b > 0, "log domain")
    e = a.bit_length()-b.bit_length()
    return e + int((a << max(0, -e)) > (b << max(0, e)))


def clip(x, y, denominator):
    """Integral of T_1((x+s*y)/denominator) over [-2,2] as a fraction."""
    require(denominator > 0 and len(x) == len(y) == 2, "affine input")
    integers((*x, *y, denominator))
    ticks = (abs(y[0]) or 1)*(abs(y[1]) or 1)
    end = 2*ticks
    cuts = {-end, end}
    for a, b in zip(x, y, strict=True):
        if b:
            for j in (-1, 0, 1):
                point = (j*denominator-a)*(ticks//b)
                if -end < point < end:
                    cuts.add(point)
    cuts = sorted(cuts)
    scale = ticks*denominator

    def tent(k, i):
        return max(0, scale-abs(ticks*x[i]+k*y[i]))

    total = 0
    for l, r in zip(cuts, cuts[1:]):
        a, b = tent(l, 0), tent(l, 1)
        c, d = tent(r, 0), tent(r, 1)
        total += (r-l)*((2*a+c)*b+(a+2*c)*d)
    require(0 <= total <= 24*ticks*scale*scale, "tent range")
    return total, 6*ticks*scale*scale


def trim(scaled, den):
    value = max(0, scaled//den-1)
    shift = max(0, value.bit_length()-BITS)
    return value >> shift, shift


def displacement(u, x, y, stages=(56, 112)):
    """Enclose the integral using small affine coefficients, with exact fallback."""
    integers((u, x, y))
    require(u >= 1, "nonpositive u")
    p = (1 << 25)*u*u
    if max(abs(x), abs(y)) > p:
        return 0, 0, "outside"
    q = p*p-x*x-y*y
    if (q+2)**2 > 8*p*p:
        return 0, 0, "outside"
    a = q*x, q*y
    b = -2*p*y, 2*p*x
    d = 2*p*p
    scale = u*PI_FACTOR
    for precision in stages:
        mesh = 1 << precision

        def floor_pair(v):
            return tuple((j << precision)//d for j in v)

        num, den = clip(floor_pair(a), floor_pair(b), mesh)
        low = max(0, mesh*num-16*den)
        high = min(4*mesh*den, mesh*num+16*den)
        div = (den*mesh) << 10
        left = trim(scale*low, div)
        if left == trim(scale*high, div):
            return *left, "enclosed-"+str(precision)
    num, den = clip(a, b, d)
    return *trim(scale*num, den << 10), "exact"


def direct(u, x, y):
    """Return M,s with m_(x,y) = M * 2**s."""
    return displacement(u, x, y)[:2]


def sign_at_power(e, *coeffs):
    """Sign of c_0 + c_1*p + ... at p=2**e, without expanding a huge p."""
    integers((e, *coeffs))
    require(e >= 0, "invalid exponent")
    if e > max((abs(c).bit_length() for c in coeffs), default=0):
        value = next((c for c in reversed(coeffs) if c), 0)
    else:
        value = 0
        for c in reversed(coeffs):
            value = (value << e)+c
    return (value > 0)-(value < 0)


def shell(e, a, b, q, r, s):
    """Test ((p*a+r)/q, (p*b+s)/q) at p=2**e and a*a+b*b=q*q."""
    for n, d in ((a, r), (b, s)):
        for z in (-1, 1):
            if sign_at_power(e, -z*d, q-z*n) < 0:
                return False
    t = r*r+s*s-2*q*q
    j = 2*(a*r+b*s)
    return sign_at_power(e, t*t, 2*t*j, j*j-8*q**4) <= 0


def predecessor(num, den):
    """Greatest positive 24-bit dyadic strictly below num/den."""
    l = ceil_log_ratio(num, den)-BITS
    a, b = num << max(-l, 0), den << max(l, 0)
    j = (a-1)//b
    require(j.bit_length() == BITS, "predecessor")
    first = max(2, -l, ceil_log_ratio(2*den, a-j*b) + max(-l, 0))
    return j, l, first


def stable(a, b, q, r, s):
    """Rational limit for the ray (a,b)/q and the residual vector (r,s)/q."""
    v = a*r+b*s
    i, d = clip((-v*a, -v*b), (-q*q*b, q*q*a), q**3)
    num, den = i*PI_FACTOR, d << 10
    g = gcd(num, den)
    num, den = num//g, den//g
    if num:
        j, l, first = predecessor(num, den)
    else:
        j, l, first = 0, 0, 2
    return num, den, j, l, first


def fingerprint(value):
    """The tag and bit length are separate from the unsigned magnitude hash."""
    data = abs(value).to_bytes((abs(value).bit_length()+7)//8 or 1, "big")
    return {"sign": (value > 0)-(value < 0), "bits": value.bit_length(),
            "sha256": hashlib.sha256(data).hexdigest()}


def ray(t, a, b, q, dx=0, dy=0, expand=False):
    integers((t, a, b, q, dx, dy))
    require(t >= 0, "negative power")
    require(q > 0 and q % 2 and a*a+b*b == q*q and gcd(a, b) == 1,
            "expected a primitive rational direction")
    e = 25 + 2*t
    u0 = pow(2, e, q)

    def offset(x, correction):
        rem = (-u0*x) % q
        return rem - (q if rem > q//2 else 0) + correction*q

    r, s = offset(a, dx), offset(b, dy)
    require(r*r+s*s <= 4*q*q, "ray offset exceeds two")
    keep = shell(e, a, b, q, r, s)
    result = {"direction": [a, b, q], "shift": [dx, dy],
              "residual": [r, s, q], "power": t, "log2_p": e,
              "in_shell": keep}
    if not keep:
        j, shift, how = 0, 0, "outside"
    else:
        num, den, j, l, first = stable(a, b, q, r, s)
        result.update({"B": [num, den], "valid_from_power": first})
        if t >= first:
            shift, how = (t+l if j else 0), "stabilization"
        else:
            j, shift = direct(1 << t, ((a << e)+r)//q, ((b << e)+s)//q)
            how = "direct"
    result.update({"mantissa": j, "shift_bits": shift, "method": how})
    if expand:
        x, rx = divmod((a << e)+r, q)
        y, ry = divmod((b << e)+s, q)
        require(rx == ry == 0, "nonintegral step")
        result["expanded"] = {"x": fingerprint(x), "y": fingerprint(y),
                              "m": fingerprint(j << shift)}
    return result


def entry(t, a, q, step, sign=1, swap=0, exact=False):
    """Pick the short coordinate as nearest to p*a/q, with ties upward."""
    integers((t, a, q, step, sign, swap))
    require(t >= 0 and q > 0 and 4*abs(a) <= 3*q, "invalid column")
    require(-2 <= step <= 2 and sign in (-1, 1) and swap in (0, 1), "invalid slot")
    e = 25+2*t
    x = ((a << (e+1))+q)//(2*q)
    z = (1 << (2*e))-x*x
    k = isqrt(z)
    y = k+int(z-k*k > k)+step
    unique = abs(x) < y or (abs(x) == y and not swap)
    w = (sign*y, x) if swap else (x, sign*y)
    j, shift, how = displacement(1 << t, *w, stages=() if exact else (56, 112))
    return {"power": t, "log2_p": e, "column": [a, q], "offset": step,
            "sign": sign, "swap": swap, "kept_slot": unique and how != "outside",
            "method": how, "mantissa": j, "shift_bits": shift,
            "expanded": {"x": fingerprint(w[0]), "y": fingerprint(w[1]),
                         "m": fingerprint(j << shift)}}


SAMPLE = [(1, 0, 1, 0, 0), (1, 0, 1, -1, 0), (3, 4, 5, 0, 0),
          (3, 4, 5, 1, 0), (3, 4, 5, 0, 1), (3, 4, 5, -1, 0),
          (-5, 12, 13, 0, 1), (20, -21, 29, 1, 0),
          (119, 120, 169, -1, 0), (7, 24, 25, 0, -1)]


def summarize(t=POWER, expand=False):
    integers((t,))
    require(t >= 0, "negative power")
    b = 66+4*t
    z = 41+4*b+2*(b-1).bit_length()
    result = {
        "input": "Angular transport, five labels" if t == POWER else "arithmetic example",
        "scope": "planar displacement weights on a dyadic grid",
        "log2": {"u": t, "p": 25+2*t, "D": 47+3*t, "cells": 76+4*t, "B": b},
        "log2_Z_upper": z,
        "E4_index_upper": (z-1).bit_length(),
        "entries": [ray(t, *args, expand=expand) for args in SAMPLE],
    }
    if expand:
        result["columns"] = [entry(t, 1, 2, 0), entry(t, 3, 5, 0)]
    if t == POWER:
        result["energy_exponent"] = ENERGY
    elif t == BANDS_POWER:
        result["input"] = "Angular bands, five labels"
        result["energy_exponent"] = BANDS_ENERGY
    return result


def distinct(items):
    out = dict(items)
    require(len(out) == len(items), "duplicate field")
    return out


def replay(filename, result):
    actual = json.dumps(result, sort_keys=True, allow_nan=False)
    data = json.loads(Path(filename).read_text("utf8"), object_pairs_hook=distinct)
    require(json.dumps(data, sort_keys=True, allow_nan=False) == actual,
            "record mismatch")


def cli_integer(value):
    """Hexadecimal and binary inputs bypass the decimal digit limit."""
    return int(value, 0)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--weight", nargs=3, type=cli_integer, metavar=("U", "X", "Y"))
    mode.add_argument("--ray", nargs=5, type=cli_integer, metavar=("A", "B", "Q", "DX", "DY"))
    mode.add_argument("--sample", action="store_true")
    mode.add_argument("--column", nargs=5, type=cli_integer, metavar=("A", "Q", "OFFSET", "SIGN", "SWAP"))
    p.add_argument("--exact", action="store_true", help="skip interval shortcut for --column")
    p.add_argument("--power", type=int, help="u = 2**t for ray, sample or column")
    p.add_argument("--expand", action="store_true", help="hash full integers")
    p.add_argument("--replay", metavar="JSON")
    args = p.parse_args()
    t = POWER if args.power is None else args.power
    require(not args.exact or args.column is not None, "--exact requires --column")
    if args.column is not None:
        result = entry(t, *args.column, exact=args.exact)
    elif args.weight is not None:
        require(args.power is None and not args.expand, "use --power and --expand with a ray or sample")
        j, shift = direct(*args.weight)
        result = {"mantissa": j, "shift_bits": shift}
    elif args.ray is not None:
        result = ray(t, *args.ray, expand=args.expand)
    else:
        result = summarize(t, args.expand)
    if args.replay is not None:
        replay(args.replay, result)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ArithmeticError) as exc:
        raise SystemExit(str(exc)) from exc
