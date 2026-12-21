"""Exact angular and midpoint integration for the improved edge weight."""
from fractions import Fraction as R
from math import isqrt


def require(value):
    if not value:
        raise ArithmeticError("angular certificate failed")


w = R(143, 145)
u = R(24, 145)
rho0 = R(1732050807568, 10**12)
rho1 = rho0+R(1, 10**12)
S = 4096
T = 10**12


def atan(z, count):
    return sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(count))


def root_floor(x):
    require(x >= 0)
    return R(isqrt((x*T*T)//1), T)


def area(J=512, K=16):
    # Quadrature by inscribed boxes. Angles have tan(theta/2) in [0,1/12].
    total = 0
    cells = 0
    for j in range(J):
        a, b = R(j, 12*J), R(j+1, 12*J)
        c0, c1 = (1-b*b)/(1+b*b), (1-a*a)/(1+a*a)
        h0, h1 = c0-w, c1-w
        l0, l1 = 2*rho0*a/(1+a*a), 2*rho1*b/(1+b*b)
        if 2*h0*S < 24*w or l0 <= 2*(1-w)+3*h1:
            continue
        # |Y+delta| <= y and |Y-delta| <= z are sufficient on this strip.
        y = (c0+l0)/2
        z = (c0-l1)/2
        for i in range(K):
            # delta=h*chi, with 0<=chi<=1/2. Reflect for negative chi.
            q0, q1 = h0*i/(2*K), h1*(i+1)/(2*K)
            p = w-l0/2
            require(0 < p-q0 <= p+q1 < 1)
            v = root_floor(3*(1-(p+q1)**2))-w/2
            t = root_floor(3*(1-(p-q0)**2))-w/2
            low = max(-y-q0, -z+q1, -v-3*h0/2, -t+3*h1/2)
            high = min(y-q1, z+q0, v-3*h1/2, t+3*h0/2)
            if low >= high:
                continue
            # dtheta/dtan(theta/2) >= 2/(1+b^2).
            total += ((high-low)*h0*2*T/(1+b*b))//1
            cells += 1
    return R(total, T*K*12*J), cells


def check():
    require(rho0**2 < 3 < rho1**2)
    require(w*w+u*u == 1 and u/(1+w) == R(1, 12))
    require(w/rho0-u < 1-w/rho0)
    require(1-w/rho1 < w/2)
    require(w+rho0*u/2 > 1 and 2*rho0*w-2*w/rho0 > 1)
    require(1+4*w*w-2*rho1*w > 4*w*w/3 and 2*w-1 > rho1*u)
    require((1/w+2/rho0)**2 < 7 and 2+2/w < 5)
    require(w/2-rho1*u/2-(1-w)/2 > R(1, 3))
    require(R(1, 2)+2*(1-w) < 1)
    p0 = 16*atan(R(1, 5), 10)-4*atan(R(1, 239), 11)
    p1 = 16*atan(R(1, 5), 11)-4*atan(R(1, 239), 10)
    require(R(333,106)<p0<p1<R(355,113))
    t0 = 2*atan(R(1, 12), 8)
    raw = (R(7, 4)*w*u+(R(1, 4)-2*w*w)*t0
           +(2*w*w+R(1, 2))*p1/6
           -rho0*(R(5, 4)*w*w-R(3, 2)*w+1))
    free, cells = area()
    upper = 4*(raw-free/2)/(p0*w*w)
    print("nonempty boxes", cells, "free integral lower bound", free)
    print("probability upper bound", upper)
    require(free == R(1449982783789,4096000000000000) and cells == 5356)
    require(0 < upper < R(1093,100000) and 457*R(1093,100000) < 5)
    print("m >= 458")


if __name__ == "__main__":
    check()
