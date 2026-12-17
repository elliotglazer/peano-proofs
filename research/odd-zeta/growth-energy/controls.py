"""Finite integer controls for pressure.md, run with Python 3.9+ and no options.
They are not used as premises of the paper argument.
"""
from fractions import Fraction
from math import comb


def require(condition):
    if not condition:
        raise ArithmeticError("failed finite control")


def subset_excess():
    # Keep log2 of the subset count, never expand that count of copies.
    cases = 0
    for j in (900, 1024, 4096, 8192, 16384):
        a = (1 << j) - 1
        aa = a * a
        require(bin(aa).count("1") == j)
        for b in (1, a, 3 * a, 4 << j):
            L = a + b
            H = max(900, 1 + (16 * L * L - 1).bit_length())
            require(2 * j <= H <= 2 * j + 10)
            copies_log = j + bin(4 * b * b).count("1")
            toy_C = 8
            toy_K_log = toy_C * (2 * H - 1).bit_length()
            # The integer 8 substitutes for C only in this finite diagnostic.
            require(copies_log > toy_C * toy_K_log)
            cases += 1
    return cases


def coefficient_order():
    # In ((1+t)^d)^N, compare truncation after forming the product
    # with the product of the truncated factors.
    cases = differing = 0
    for N in (2, 4, 8, 16):
        for D in (2, 3, 4, 8):
            truncated = [comb(D, j) for j in range(D)]
            result = [1]
            for _ in range(N):
                new = [0] * (len(result) + D - 1)
                for j, c in enumerate(result):
                    for i, d in enumerate(truncated):
                        new[j+i] += c*d
                result = new
            require(result[:D] == [comb(N*D, j) for j in range(D)])
            require(len(result) - 1 == N*(D - 1))
            require(result[-1] != 0)
            require(len(result) > D)
            # Even the degree-D coefficient differs before a second truncation.
            if result[D] != comb(N*D, D):
                differing += 1
            cases += 1
    return cases, differing


def corner_edges():
    # Construct incidence lists only. Increasing first coordinate fixes order.
    count = 0
    for P in range(1, 33):
        reach = 20*(P+2)
        diagonals = {1: {(i, 1-i) for i in range(-reach, reach+1)}}
        edges = set()
        for direction in (-1, 1):
            for offset in range(1, 2*P+2):
                previous = diagonals[1 + direction*(offset-1)]
                result = set()
                for i, j in previous:
                    other = (i+1, j-1)
                    if other not in previous:
                        continue
                    output = (i, j-1) if direction < 0 else (i+1, j)
                    result.add(output)
                    for point in ((i, j), other):
                        edge = (output, point) if direction < 0 else (point, output)
                        edges.add(edge)
                diagonals[1 + direction*offset] = result
        for i in range(-P, P):
            for j in range(-P, P):
                x, a = (i, j), (i+1, j+1)
                b, c = (i, j+1), (i+1, j)
                for edge in ((x,b), (x,c), (b,a), (c,a)):
                    require(edge in edges)
                    count += 1
                # A pasted, two-level diagonal comparison is not an input edge.
                require((x,a) not in edges)
    return count


def precision_tests():
    # Check spare losses as rational inequalities. Tests use small substituted
    # integers to check coefficients, rather than numerical tower evaluations.
    count = 0
    for z in range(1, 257):
        v = 100*z**3
        aux = 200*v**3
        aux_error = Fraction(2, 100*aux*aux) + Fraction(1, 4*aux)
        require(aux_error < Fraction(1, 100*v**3))
        principal = Fraction(2, 100*v**2) + Fraction(1, 4*v)
        require(principal + Fraction(8*v, 100*v**3) < Fraction(1,z))
        # Sufficient for 2^(t^3) > 4 t^(t+1) log2(t) by exponent comparison.
        t = z + 2
        require(t**3 > 2 + (t+2) * t.bit_length())
        count += 1
    return count


if __name__ == "__main__":
    print("subset families with toy C=8", subset_excess())
    tests, controls = coefficient_order()
    print("common Taylor cutoffs", tests)
    print("rejected separate-cutoff degrees", controls)
    print("direct edge incidences", corner_edges())
    print("precision tuples", precision_tests())
