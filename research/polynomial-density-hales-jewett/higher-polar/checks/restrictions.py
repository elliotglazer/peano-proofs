"""HP-T04. Exact checks for the three terms in the common restriction (§61)."""

from fractions import Fraction as Fr
from itertools import product


def check(condition):
    if not condition:
        raise ArithmeticError("restriction identity")


def rows(b, t, l):
    # C=Z/b, root C -> Z/t, one output coordinate. A is a uniform row.
    # All inputs are explicit integers. Test both b=4 and mixed prime powers.
    root = list(range(t))
    values = [((-1)**(i % 3))*(i+1) for i in range(b)]
    root_mean = [Fr(sum(values[i::t]), b//t) for i in root]
    true_moment = sum(m*m for m in root_mean)/t
    roots = list(product(root, repeat=l))
    xs = list(product(range(b), repeat=l))
    domain = len(xs)
    groups = {y: [] for y in roots}
    for x in xs:
        groups[tuple(i % t for i in x)].append(x)
    fiber = domain//len(roots)
    check(fiber == (b//t)**l)
    def dot(a, x):
        return sum(i*j for i,j in zip(a, x)) % b
    weighted = [Fr(0)]*3
    generated = [0]*3
    for y in roots:
        points = groups[y]
        large = [root_mean[dot(a, y) % t] for a in xs]
        if len(set(dot(a,y) % t for a in xs)) == t:
            generated[2] += 1
            check(sum(z*z for z in large) == true_moment*domain)
        weighted[2] += sum(z*z for z in large)
        columns = [[dot(a,x) for a in xs] for x in points]
        for first in columns:
            mix = sum(z*values[u] for z, u in zip(large,first))
            if len(set(first)) == b:
                generated[1] += 1
                check(mix == true_moment*domain)
            weighted[1] += mix
            for second in columns:
                sq = sum(values[i]*values[j] for i,j in zip(first,second))
                if len(set(zip(first,second))) == b*b//t:
                    generated[0] += 1
                    check(sq == true_moment*domain)
                weighted[0] += sq

    expected = [n/(domain*len(roots)*f)
                for n,f in zip(weighted,[fiber*fiber,fiber,1])]
    diff = expected[0]-2*expected[1]+expected[2]
    wrong = 0
    direct = Fr(0)
    for y in roots:
        for a in xs:
            mean = Fr(sum(values[dot(a,x)] for x in groups[y]), fiber)
            large = root_mean[dot(a,y) % t]
            direct += (mean-large)**2
            # A new row used only at the root can change that root.
            wrong += int(large != root_mean[dot(a[::-1],y) % t])
    check(diff == direct/(domain*len(roots)) > 0)
    check(bool(wrong) == (l > 1))
    # Two generating inputs, one repeated, do not generate the fiber product.
    check(b*t < b*b)
    first = [dot(a, (1,)+(0,)*(l-1)) for a in xs]
    check(len(set(first)) == len(set(zip(first, first))) == b < b*b//t)
    return generated, diff, wrong


if __name__ == "__main__":
    print("HP-T04 exact root restriction, one large coordinate")
    print("b t l | generating fiber, C, root lists | squared error | mismatched roots")
    for b,t in [(4,2),(6,2),(6,3)]:
        last = None
        for l in range(1,4):
            numbers, err, bad = rows(b,t,l)
            check(last is None or err < last)
            last = err
            print(b,t,l,"|",*numbers,"|",err,"|",bad)
