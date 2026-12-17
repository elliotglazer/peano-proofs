"""Finite leave-two-out prediction in Gaussian rational pairs. Python 3.9+."""
from fractions import Fraction as Q
from itertools import permutations, product


def require(test):
    if not test:
        raise ArithmeticError("failed finite prediction test")


def dot(x, y):
    return x[0]*y[0] + x[1]*y[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def sq(x, y):
    w = sub(x, y)
    return dot(w, w)


def scale(a, z):
    return a*z[0], a*z[1]


palette = ((1, 0), (Q(3, 5), Q(4, 5)), (-1, 0), (Q(-3, 5), Q(-4, 5)))
candidates = tuple(permutations(palette[:3])) + tuple(permutations(palette[2:] + palette[:1]))
# Three test coordinates are the pairs of one three-site chart.
signals = ((Q(3, 4), Q(-1, 5)), (Q(1, 7), Q(2, 3)), (Q(-1, 2), Q(3, 4)))
obs = ((4, 0), (-4, 0), (0, 4), (0, -4))
probs = [[(1 + dot(w, z)*Q(1, 8))/4 for w in obs] for z in signals]


def forecast(weights, pos):
    m = tuple(sum(weight * cand[pos][i] for weight, cand in zip(weights, candidates))
              for i in (0, 1))
    best = min(range(len(palette)), key=lambda i: sq(m, palette[i]))
    return m, palette[best]


def advance(weights, pos, w, m):
    new = []
    for weight, cand in zip(weights, candidates):
        v = cand[pos]
        x = dot(sub(v, m), sub(w, m))/100
        require(abs(x) <= Q(1, 10) and 400*x*x <= sq(v, m))
        require(200*x == sq(m, w) - sq(v, w) + sq(v, m))
        new.append(weight * (1+x))
    require(sum(new) == 1 and min(new) > 0)
    return new


def main():
    for z, row in zip(signals, probs):
        require(sum(row) == 1 and min(row) >= 0)
        mean = tuple(sum(p*w[i] for p, w in zip(row, obs)) for i in (0, 1))
        require(mean == z)
        # Omitting the conjugation in the observation reverses the imaginary part.
        require((mean[0], -mean[1]) != z)
    triangular = Q()
    rounded = Q()
    leave_one = Q()
    wrong = Q()
    cases = 0
    for order in permutations(range(3)):
        for labels in product(range(4), repeat=3):
            weights = [Q(1, len(candidates))] * len(candidates)
            probability = Q(1, 6)
            for j in order:
                probability *= probs[j][labels[j]]
            for j in order:
                m, u = forecast(weights, j)
                w = obs[labels[j]]
                before = sq(m, signals[j])
                after = sq(u, signals[j])
                require(after <= 8*before + 2*sq(candidates[0][j], signals[j]))
                triangular += probability * before
                rounded += probability * after
                weights = advance(weights, j, w, m)
                wrong += probability * sq(forecast(weights, j)[1], signals[j])
                cases += 1
        # Independent calculation for a uniform held-out pair,
        # summing only prefixes of the random inspection order.
        for idx, j in enumerate(order):
            for labels in product(range(4), repeat=idx):
                probability = Q(1, 18)
                weights = [Q(1, len(candidates))] * len(candidates)
                for i, label in zip(order, labels):
                    probability *= probs[i][label]
                    weights = advance(weights, i, obs[label], forecast(weights, i)[0])
                leave_one += probability * sq(forecast(weights, j)[1], signals[j])
    require(rounded == 3*leave_one and wrong != rounded)
    print("full-order update cases", cases)
    print("mean three-step loss in millionths", int(10**6 * triangular))
    print("nearest palette three-step loss", rounded)
    print("held-out pair loss", leave_one)
    print("control if the target observation leaks", wrong)


main()
