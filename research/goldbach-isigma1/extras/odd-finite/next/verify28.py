"""Independent trial-division check and boundary cases. Python 3.8+."""
from math import isqrt
from pathlib import Path


def require(b, why):
    if not b:
        raise ArithmeticError(why)


def small_odd_prime(n):
    return n > 1 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n)+1, 2))


B, X, h = 31000, 268435455, 30030
odd = [p for p in range(1, B, 2) if small_odd_prime(p)]
require((len(odd), odd[38]) == (3339, 173), 'odd primes')
require(16383**2 <= X < 16384**2, 'root')
divisors = [p for p in odd if p*p <= X]
require((len(divisors), divisors[-1]) == (1899, 16381), 'small factors')
accepted = set(odd)
last = []
for k in range(6, B+1, 2):
    j = next((j for j, p in enumerate(odd[:39]) if k-p in accepted), None)
    require(j is not None, ('uncovered', k))
    if j == 38:
        last.append(k)
require(last == [7426, 12886], '38 shifts must fail')
print('odd trial primes:', len(odd), 'even targets:', (B-4)//2, 'last shift:', *last)


def prime_candidate(n):
    require(n % 2 == 1 and 16383 < n <= X-4, ('domain', n))
    for p in divisors:
        if p*p > n:
            break
        if n % p == 0:
            return False
    return True


def trial(j):
    for b in range(1, 108, 2):
        if prime_candidate(j*h+b):
            return b
    raise ArithmeticError(('no prime', j))


J,r = divmod(X,h)
require((J,r) == (8938,27315), 'row count')
choices = [trial(j) for j in range(1, J+1)]
hard = [j for j,b in enumerate(choices,1) if b > 106]
require(hard == [8909], '106 offset cutoff must fail')
require((choices[0], choices[-1]) == (17,23), 'endpoints')
offsets = [i for i in range(1,108) if all(i%p for p in (2,3,5,7,11,13))]
tests = sum(1+offsets.index(b) for b in choices)
require((len(offsets),tests)==(23,30915),'attempts')
anchors = [3]+[j*h+b for j,b in enumerate(choices,1)]
stop = 5
for q in anchors:
    require(q+4<=stop+2 and q+4<=X, ('odd gap or overshoot',q))
    stop = q+B
require(stop>=X and anchors[-2]+B<X, 'final row required')
gap, left, right = max((q-p,p,q) for p,q in zip(anchors,anchors[1:]))
require((gap,left,right)==(30136,267507241,267537377), 'maximal gap')
require(left+gap<right+2<right+4, 'gap-sized binary interval misses one odd')
print('rows needing 107:', *hard, 'first and last primes after 3:',anchors[1],anchors[-1])
print('gap, left, missed if B=gap, right:', gap,left,right+2,right)
require(68*h+1==1429**2 and 1429 in divisors and choices[67]==19,
        'omitting equality in p^2 <= n gives a false prime')
print('composite square at row 68:',1429**2,'first valid offset:',choices[67])
record = Path(__file__).with_name('cover28.txt').read_text().splitlines()
require(record == ['bits, primes, shifts, final prime: 15500 3339 39 173',
                   'rows, remainder, offsets, largest, attempts: 8938 27315 23 107 30915'],
        'output changed')
print('trial check and boundary tests passed')

