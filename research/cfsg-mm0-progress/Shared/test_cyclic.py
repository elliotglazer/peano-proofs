"""Run with python -B test_cyclic.py. No external dependencies."""
from itertools import permutations, product
from math import gcd
import unittest
from cyclic import (add_table, encode, group, abelian, make_ranks, pack_input,
                    pair, unpair, split3, triple, beta, guard, produce, out0)


def relabel(p):
    n = len(p)
    return tuple(tuple(p.index((x+y)%n) for y in p) for x in p)


class Test(unittest.TestCase):
    def test_codes(self):
        for x,y in product(range(30), repeat=2):
            self.assertEqual(unpair(pair(x,y)), (x,y))
        for x in (2,3,7,-1,1.0,True):
            # 2 is a valid pair, so test the actual range 0,1,2,4,5,6,9,...
            if x == 2:
                self.assertEqual(unpair(x),(1,0))
            else:
                with self.assertRaises(ValueError):
                    unpair(x)
        v = [270,0,1,55,2,1201,2200]
        b,c = encode(v)
        self.assertEqual([beta(b,c,k) for k in range(len(v))],v)
        self.assertTrue(all(gcd(1+c*i,1+c*j)==1 for i in range(1,8) for j in range(1,i)))

    def test_permutations(self):
        tests = 0
        for n in (2,3,5,7,11,13):
            for perm in permutations(range(1,n)):
                p = (0,)+perm
                T = relabel(p)
                X = pack_input(T, make_ranks(T, unused=range(n+1,2*n+1)))
                w = produce(*X)
                self.assertTrue(out0(*X,w))
                _,B,C = split3(split3(w)[2])
                self.assertEqual([beta(B,C,i) for i in range(n)],
                                 [(a*pow(p[1],-1,n))%n for a in p])
                tests += 1
                if n > 7:
                    break
        self.assertEqual(tests, 749)

    def test_exact_ranks(self):
        # All possible entries for the used rows, including the required zeros.
        for n in (2,3):
            T = add_table(n)
            canonical = make_ranks(T)
            count = 0
            for r in product(range(n),repeat=(n-1)*n):
                rows = ((0,)*n,)+tuple(r[i:i+n] for i in range(0,len(r),n))
                self.assertEqual(guard(*pack_input(T,rows)),rows == canonical)
                count += (rows == canonical)
            self.assertEqual(count,1)

    def test_rejections(self):
        T = add_table(5)
        R = make_ranks(T)
        X = pack_input(T,R)
        w = produce(*X)
        f,p,z = split3(w)
        n,B,C = split3(z)
        for bad in (triple(1,p,z),triple(0,4,z),triple(f,p,triple(n,B,0)),
                    triple(f,p,triple(n+1,B,C)),triple(f,p,triple(n,0,C)),
                    triple(f,p,triple(n,*encode([0,1,3,2,4]))),
                    triple(f,p,triple(n,*encode([0,1,2,3,5]))),3,w+1):
            self.assertFalse(out0(*X,bad))
        self.assertFalse(guard(1,0,1))
        self.assertFalse(guard(X[0],X[1],0))
        for row in ((0,1,1,3,4),(1,1,2,3,4),(0,1,2,3,5)):
            bad = pack_input(T,(R[0],row,*R[2:]))
            self.assertFalse(guard(*bad))
            self.assertTrue(out0(*bad,w))  # Same table. Hit ignores rank errors.
            with self.assertRaises(ValueError):
                produce(*bad)
        for val in (5,1):
            V = [list(row) for row in T]
            V[2][3] = val
            Y = pack_input(V,R)
            self.assertFalse(guard(*Y))
            self.assertFalse(out0(*Y,w))
        for n in (4,6,8,9,10):
            T = add_table(n)
            self.assertTrue(group(T) and abelian(T))
            with self.assertRaisesRegex(ValueError,"normal closure"):
                make_ranks(T)
            X = pack_input(T,[range(n)]*n)
            self.assertFalse(guard(*X))
            self.assertFalse(out0(*X,triple(0,n,triple(n,*encode(range(n))))))

    def test_nonabelian(self):
        E = tuple(permutations(range(3)))
        T = tuple(tuple(E.index(tuple(a[b[i]] for i in range(3))) for b in E) for a in E)
        self.assertTrue(group(T))
        self.assertFalse(abelian(T))
        with self.assertRaises(ValueError):
            make_ranks(T)


if __name__ == "__main__":
    unittest.main(verbosity=2)
