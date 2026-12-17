"""Exact Gaussian-integer tests of an adaptive phase measurement on three bits.
Complex numbers here have integral real and imaginary parts. Check all operation
inputs remain below the integer precision limit of a binary64 significand.
"""
from itertools import product


def require(b):
    if not b:
        raise ArithmeticError("failed adaptive effect comparison")


def mat(a, b):
    return ((a, b), (b.conjugate(), a))


def tensor(*ops):
    rows = tuple(product((0, 1), repeat=len(ops)))
    return [[multiply(ops, i, j) for j in rows] for i in rows]


def multiply(ops, i, j):
    z = 1
    for op, a, b in zip(ops, i, j):
        z *= op[a][b]
    return z


def value(A, f):
    return sum(u.conjugate()*v*A[i][j]
               for i, u in enumerate(f) for j, v in enumerate(f))


def add(A, B):
    return [[a+b for a, b in zip(row, row2)] for row, row2 in zip(A, B)]


def total(A):
    return [[0 for _ in range(A)] for _ in range(A)]


sign = (1, -1)
xis = (1, -1j)
units = (1, -1, 1j, -1j)
words = tuple(product((0, 1), repeat=3))
all_paths, accept, reversed_basis = (total(8) for _ in range(3))
paths = controls = local = 0

for xi, yi, s, t, h in product(xis, xis, sign, sign, sign):
    # Raw effects scaled by 8,8,2 respectively. Test u is one example of
    # a deterministic function of the anchor transcript.
    u = (s*xi*t*yi).conjugate()
    A, B, C = mat(2, s*xi), mat(2, t*yi), mat(1, h*u.conjugate())
    T = tensor(A, B, C)
    paths += 1
    require(max(abs(v) for row in T for v in row) <= 4)
    all_paths = add(all_paths, T)
    if h == 1:
        accept = add(accept, T)
        reversed_basis = add(reversed_basis, tensor(A, B, mat(1, h*u)))
    for v in product(units, repeat=3):
        # In this formula v^*T v uses the upper-right coefficient, agreeing
        # with the disk notation when v=(1,z) on each bit.
        wave = [(v[0] if i else 1)*(v[1] if j else 1)*(v[2] if k else 1)
                for i, j, k in words]
        formula = ((2+(s*xi*v[0]).real)*(2+(t*yi*v[1]).real)
                   *(1+(h*u.conjugate()*v[2]).real))
        require(value(T, wave) == 8*formula)
        local += 1
    for i in range(0, 8, 2):
        for j in range(8):
            require(T[i+1][j] == h*u*T[i][j])
            controls += (T[i+1][j] != h*u.conjugate()*T[i][j])
require(all(all_paths[i][j] == 128*(i == j) for i in range(8) for j in range(8)))

changes = 0
vals = set()
for f in product(sign, repeat=8):
    a = value(accept, f)
    b = value(reversed_basis, f)
    require(a.imag == b.imag == 0 and 0 <= a.real <= 1024 and 0 <= b.real <= 1024)
    vals.add(int(a.real))
    changes += (a != b)
require(controls and changes)
print("adaptive paths", paths, "disk comparisons", local)
print("complete frame has diagonal 128 and off-diagonal 0")
print("acceptance numerators with denominator 1024", *sorted(vals))
print("controls reversing predicted phase changes", changes, "of 256 real signs")
print("controls wrong range factor detected", controls)
