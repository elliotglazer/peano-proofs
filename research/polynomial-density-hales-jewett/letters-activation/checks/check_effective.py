"""R36 effective relation against H_0 = Z/4, p=2, tau=2.

Enumerate the self-dual isotropic relations on two sites by successive
adjunction. Compare their projections with every section extension and one
edge edit. Elements are (x1,x2,y1,y2), grouped by first coordinate x.
"""


from itertools import product


def check(condition):
    if not condition:
        raise ArithmeticError("effective relation diagnostic failed")


full = tuple(product(range(4), repeat=4))
base = tuple(product(range(2), repeat=2))
zero = (0, 0)


def pair(x, y):
    return x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1]


def relations():
    # The depth is at most four. Only totals are reported.
    frontier = {frozenset([(0, 0, 0, 0)])}
    seen = set(frontier)
    while frontier:
        R = frontier.pop()
        if len(R) == 16:
            yield R
            continue
        couriers = (y for y in full if y not in R and all(
            pair(x, y) % 4 == 0 for x in R))
        for y in couriers:
            U = frozenset(tuple((a+k*b) % 4 for a, b in zip(x, y))
                          for x in R for k in range(4))
            check(len(U) <= 16)
            if U not in seen:
                seen.add(U)
                frontier.add(U)


def shear(R, q):
    return frozenset(((a-d) % q, (b-c) % q, c, d) for a, b, c, d in R)


def project(R):
    # Identify 2 Z/4 with F_2. Mapping x to 2*x becomes parity.
    return frozenset(tuple(a % 2 for a in x) for x in R)


def domain(R):
    return {x[:2] for x in R}


def vertical(R):
    return {x[2:] for x in R if x[:2] == zero}


def ann(R):
    return {z for z in base if all((x[0]*z[0]+x[1]*z[1]) % 2 == 0
                                  for x in domain(R))}


def enlarge(R):
    return frozenset(x[:2]+((x[2]+a) % 2, (x[3]+b) % 2)
                     for x in R for a, b in ann(R))


def mv(A, z):
    return (A[0]*z[0]+A[1]*z[1]) % 2, (A[2]*z[0]+A[3]*z[1]) % 2


def rank(A):
    return len({mv(A, z) for z in base}).bit_length()-1


def cases():
    cnt = strict = loss = moved = skew = total = 0
    for R in relations():
        cnt += 1
        Q = project(R)
        S, U = domain(Q), vertical(Q)
        check(all(pair(x, y) % 2 == 0 for x in Q for y in Q))
        check(project(shear(R, 4)) == shear(Q, 2))
        codim = 2-(len(S).bit_length()-1)
        check(U <= ann(Q) and len(U) <= 2**codim <= 16//len(domain(R)))
        strict += U < ann(Q)
        # Projecting the old vertical alone can miss some verticals.
        old_u = {tuple(a % 2 for a in y) for y in vertical(R)}
        check(old_u <= U)
        loss += old_u < U
        # Enlarging the new vertical can change the domain of a subsequent shear.
        moved += domain(shear(enlarge(Q), 2)) != domain(shear(Q, 2))
        admissible = []
        for A in product(range(2), repeat=4):
            if all(x + mv(A, x) in Q for x in S):
                admissible.append(A)
                total += 1
                skew += A[1] != A[2]
                At = (A[0], A[2], A[1], A[3])
                check(rank(tuple(a ^ b for a, b in zip(A, At))) <= 2*codim)
        check(any(A[1] == A[2] for A in admissible))
        for A in admissible:
            for B in admissible:
                check(rank(tuple(a ^ b for a, b in zip(A, B))) <= 2*codim)
    check(cnt and strict and loss and moved and skew)
    print("cp:reduce and px:diagram", cnt, "isotropic relations,", total,
          "section extensions,", skew, "nonsymmetric")
    print("Strict vertical inclusion", strict,
          "vertical projection losses", loss,
          "shear errors after adjoining missing verticals", moved)


if __name__ == "__main__":
    cases()
