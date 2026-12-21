"""A second lower sum from physical midpoint rectangles and all six corners."""
from fractions import Fraction as Q
from math import isqrt


def require(test):
    if not test:
        raise ArithmeticError("independent area comparison failed")


def run(J=192, K=4):
    w = Q(143, 145)
    u = Q(24, 145)
    r = Q(173205080, 10**8)
    require(0 < r and r*r < 3)
    corners = [(x, y) for x in (w/2, -w/2) for y in (w/2, -w/2)]
    corners.extend([(0, w), (0, -w)])
    scale = 10**16
    total = count = 0
    # v = tan(theta/2)/sqrt(3). Both cos(theta) and sqrt(3) sin(theta)
    # now have rational endpoint values. Restrict to v in [0,1/22].
    require(3*12**2 < 22**2)
    for j in range(J):
        v, t = Q(j, 22*J), Q(j+1, 22*J)
        c = (1-3*t*t)/(1+3*t*t)
        C = (1-3*v*v)/(1+3*v*v)
        l, L = 6*v/(1+3*v*v), 6*t/(1+3*t*t)
        if (c-w)*8192 < 24*w or l <= 2*(1-w)+3*(C-w):
            continue
        for i in range(K):
            # Integrate physical delta, without the chi change of variable.
            d, D = i*(c-w)/(2*K), (i+1)*(c-w)/(2*K)
            # Direct endpoints in the two cells. Each gives a constraint
            # on the absolute value of Y shifted by half the vertical step.
            left = w+D-c/2
            right = w-d-c/2
            require(0 < left <= w/2 and 0 < right <= w/2)
            a = max(L/2-w+left, -l/2-w+right)
            b = min(l/2+w-left, -L/2+w-right)
            for z in (-1, 1):
                X0 = w/2-L/2+min(z*d, z*D)
                X1 = w/2-l/2+max(z*d, z*D)
                require(0 < X0 <= X1 < 3*w/2-1)
                offset = [3*z*(c-w)/2, 3*z*(C-w)/2]
                # All facet clearances, followed by the six unit disks.
                a = max(a, X1-3*w+2-min(offset))
                b = min(b, 3*w-2-X1-max(offset))
                for x, y in corners:
                    distance = max(abs(X0-x), abs(X1-x))
                    inside = 3*(1-distance**2)
                    require(inside >= 0)
                    h = Q(isqrt((inside*scale**2)//1), scale)
                    a = max(a, y-h-min(offset))
                    b = min(b, y+h-max(offset))
            if b > a:
                # Factor two for reflection of the whole rectangle.
                total += (2*(b-a)*(D-d)*(t-v)*2*r*scale/(1+3*t*t))//1
                count += 1
    integral = Q(total, scale)
    # Use independent, coarse endpoints for pi and arctan(1/12).
    lo, hi = Q(333, 106), Q(355, 113)
    angle = 2*sum(Q((-1)**k, (2*k+1)*12**(2*k+1)) for k in range(4))
    i1 = (Q(7, 4)*w*u+(Q(1, 4)-2*w*w)*angle
          +(2*w*w+Q(1, 2))*hi/6-r*(Q(5, 4)*w*w-Q(3, 2)*w+1))
    probability = 4*(i1-integral/2)/(lo*w*w)
    require(0 < probability < Q(5, 457))
    print("direct boxes", count, "integral lower bound", integral)
    print("direct upper bound", probability)


if __name__ == "__main__":
    run()
