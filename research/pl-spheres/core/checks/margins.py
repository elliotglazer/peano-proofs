"""PL-C09. Rational diagnostics for local comparison and the interpolation step."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial

def need(test, reason):
    if not test:
        raise ValueError(reason)

def positive_tail(t, first):
    # Upper bound for all terms t^k/k!, k >= first, in steps of two.
    ratio = t*t/((first+1)*(first+2))
    need(0 <= ratio < 1, 'geometric ratio')
    return t**first/factorial(first)/(1-ratio)

def constants(path_tube, convex, min_radius):
    t = F(1)
    a = positive_tail(t,3)/t
    b = positive_tail(t,2)
    need(1-a > F(1,2) and 1+a < 2 and b < 1, 'exponential map')
    p = F(1,50)
    short = 4*p
    need(short*4 < path_tube and p+path_tube < 1, 'path buffer')
    for t in (short,convex):
        a = positive_tail(t,3)/t
        b = positive_tail(t,2)
        # ||A'(A/t)^(-1)-I|| <= (a+b)/(1-a).
        need((a+b)/(1-a)<F(1,2), 'Hessian')
    need(3*p < convex, 'convex disk')
    drift = F(1,1000)
    orbit = F(1,100)
    need(orbit + 2*drift < p and 2*orbit < 3*orbit, 'sheet comparison')
    need(min_radius-drift > drift and min_radius+2*drift < orbit, 'fixed point')
    need(drift+F(1,4) < F(1,2), 'preimages')
    need(F(2,3000) < drift, 'cycle radius')

def affine(p,q,r):
    x,y,z = p
    a,b,c = q
    h,k,l = r
    det = (a-x)*(k-y)-(h-x)*(b-y)
    need(det != 0, 'collinear')
    s = ((c-z)*(k-y)-(l-z)*(b-y))/det
    t = ((a-x)*(l-z)-(h-x)*(c-z))/det
    return s,t,z-s*x-t*y

def cutoff(width):
    need(width>0,'collapsed rectangle')
    faces = set()
    for sign in (-1,1):
        y = sign*width
        for first,last in (((0,0),(1,y)), ((1,0),(0,y))):
            middle = set(product((0,1),(0,y)))-{first,last}
            for vertex in middle:
                points = [(F(x),F(u),F(x*u)) for x,u in [first,last,vertex]]
                for order in permutations(points):
                    s,t,z = affine(*order)
                    need(abs(s)<=width and abs(t)<=1, 'cutoff slopes')
                    need(all(s*a+t*b+z==v for a,b,v in order),'values')
                    faces.add((sign,first,last,vertex))
    return len(faces)

def separation(radius):
    b=F(1)
    for t in (-b,0,b):
        x,y=(radius+t)/2,(radius-t)/2
        need(x>0 and y>0 and x-y==t and x+y==radius,'saddle tracks')

def fails(err, call, *args):
    try:
        call(*args)
    except ValueError as exc:
        need(str(exc)==err, 'wrong rejection')
        return
    raise ValueError('accepted bad input')

if __name__ == '__main__':
    C=(F('.4'),F('.1'),F('.003'))
    constants(*C)
    fails('path buffer',constants,F('.32'),C[1],C[2])
    fails('fixed point',constants,C[0],C[1],F('.002'))
    need(sum(cutoff(t) for t in (F(1,5),F(1,10**9),F(17)))==24,'triangles')
    fails('collapsed rectangle',cutoff,F(0))
    fails('collinear',affine,(0,0,0),(1,0,0),(2,0,0))
    separation(F(4))
    fails('saddle tracks',separation,F(1))
    print('PL-C09. Exponential, Hessian, sheet, center and lift margins pass.')
    print('24 cutoff triangles in six orders and three saddle levels pass.')
    print('Rejected short buffer, weak radius, zero width, collapsed triangle and corner track.')
