"""Walk enumeration and constants for the single opposite pair argument."""
from fractions import Fraction as F
from itertools import product


def p(e):
    return F(2)**e


def walks():
    groups = [{j, (j+2) % 5} for j in range(5)]
    count = 0
    for states in product(range(5), repeat=6):
        if any(groups[j] & groups[states[k-1]] for k, j in enumerate(states)):
            continue
        count += 1
        delta = [(j-states[k-1]) % 5 for k, j in enumerate(states)]
        assert sorted(delta) == [1, 1, 1, 4, 4, 4]
        opposite = [(a, states[k-3]) for k, a in enumerate(states)]
        assert sum((a-b) % 5 in (1, 4) for a, b in opposite) >= 4
    assert count == 100
    for j in range(5):
        forced = (j+4) % 5
        assert set(range(5)) - groups[j] - groups[(j+1) % 5] == {forced}
        assert forced in groups[forced]
    assert F(4, 6*5)*(6-F(1, 64)) > F(1, 2)
    print("OP3: 100 walks and all five missing labels verified")


def bounds():
    assert 15 + 12 < 2**12
    assert 8*p(-24) < 1
    assert p(-28-16-128) < p(-6)
    assert 32*p(-24) + 2*p(-30-128) + 4*p(-6) + 5*p(-60) < F(1, 2)
    assert 2*p(-30-256) < F(1, 4)
    assert 5*p(-36) < 1
    level = 6 + 3 + 1
    assert level == 10 and level+1+4 == 15 and level+1+5 == 16
    print("OP1-OP7: common scale, angular losses, disk margin and heights")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    walks()
    bounds()
