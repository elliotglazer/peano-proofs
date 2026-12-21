# Working notes on finite coefficient recovery

These are new mathematical notes for the finite coefficient draft. All arguments concern weight two unless a weight is displayed. The phase calculation at the end is separate and uses weight one.

## The two period kernels

I first tried to pass a Hecke relation on eigenforms directly to the whole Schreier table. The obstruction is visible at genus zero with several cusps. The cusp operator algebra can be zero while the rational homomorphism space has rank equal to the number of cusps minus one. The correct order of operations on functions is to apply the cusp correction first. In a product of upper triangular representatives the correction at the input matrix passes from right to left. For a product BC of matrices B and C we first correct Cg, then B times that correction. Summing the terms against a homomorphism gives the operator of C applied to the operator of B on the original record. This is precisely the same order as evaluation of the translated primitive W(BCz). The proof uses no commutation on the full homomorphism space.

The integer left inverse of the first B coefficient rows gives the exact algebra identity on the cusp lattice. Defining the individual operators on a basis already makes the first output coefficient of D_n vanish. To show D_n vanishes one only needs to pair against the first B operators T_j. This check also explains why it would be insufficient to use the later one-way period lemma in MI. That lemma has the wrong direction and omits the level primes. The full period theorem has both directions. If the floor bound is zero the lattice is zero and a zero column may be added to the empty left inverse.

A second attempted simplification was to treat every p outside the level as a scalar on the cusp records. In the standard p-list the exceptional kernel line has primitive image obtained by dividing by p. Its cusp is the inverse shift, whereas the other p images have the forward shift. Write r(v) for a period at a positive stabilizer and U(a,c)=(a,pc) on triangular orbits of primitive columns modulo N. The formula becomes

    r(T_p lambda)(v) = r(lambda)(Uv) + p r(lambda)(U^{-1}v).

The scalar claim fails whenever these shifts matter. Every shift is trivial if p is one modulo the largest integer whose square divides N. More generally if j is its order modulo that integer, the two-root power polynomial gives a scalar at j. The proof only uses the period formula, with the eigenvalue convention checked pointwise by the cycle product. For nontorsion cusp data the congruence modulus N used in the proposed paper is thus amply sufficient. The longer polynomial can lose a mod-three unit. In the central Frobenius case with p equal to one mod three, an even power makes the new eigenvalue difference zero mod three.

## Why the top boundary can be handled by chords

I initially considered discretizing the squared cosecant kernel. This introduces an unnecessary removable singularity argument, an interior cutout and a second rule for the tails. Squaring the top chord norms is enough. Let F be the cutoff polynomial and use a single fine mesh of denominator m. The period matching only needs to hold at the vertices on the vertical sides and bottom circle. The bottom region is parameterized by vertical chords from the circle to height one. Endpoints on its two halves pair under S exactly.

A quadrilateral in a copy of the image need not be simple. Its signed area is still computed by the sum of oriented brackets. The Taylor remainder from the lower left point of a cell is O(D h^2) for h=1/m, D an explicit bound depending on the cutoff. The two triangle areas therefore cost O(D^2 h^3) per cell. The domain quadrilaterals at the bottom have nonnegative area, including degenerate ones. The upper squares contribute, within the same error, the squared lengths of their bottom chords. Summing costs O(sYD^2/m). This is the only reason for a denominator that depends on the cutoff besides avoiding aliasing.

Write B(y) for m times the sum of squared horizontal chords at y, and E(y) for h times the sum of B below y and above or at height one. The matching at the sides is only in primitive values. Summing by parts costs the pointwise mismatch times total variation and endpoint values, because each difference of mismatches can be transferred to a chord of the other path. Counting individual errors without this summation by parts would lose a factor m.

For the top, pair the endpoints by traversing one T-cycle of w strips. Subtract the initial value once for the whole cycle. The horizontal edges sum to the negative of the w endpoint jumps, with modulus at most w delta. Every value differs from the initial value by at most the sum of absolute horizontal chords plus w delta. Cauchy-Schwarz gives

    (sum of absolute horizontal chords in the cycle)^2 <= w B_cycle(y).

This gives 2E(y) <= s B(y) + xi for a uniform small xi. I first expected to extract a single good height by averaging over the whole strip. The ratio of the crude energy bound to the required error is far too large for that. Instead sum over s consecutive units of height. Monotonicity gives 3E(u) <= E(u+s)+xi. Applying this 4Q^3 times reduces the terminal bound 4sYM^2 far enough. There is no need for minimization of real values. For the reverse estimate, horizontal finite differences recover the first frequency on label one by a discrete Fourier sum when m exceeds the cutoff after the operator list. The resulting lower bound is e^(-8 pi) times one quarter of the squared first coefficient. The strict gap is more than eight powers of two.

The direct first-order interpretation uses homogeneous rational precision tables. For complex evaluations on the mesh, divide the final tolerance among the operations with upper bounds for products and denominators. The pi value and the exact root-of-unity law can both be computed by the arctangent series at 1/5 and 1/239. There is no need to decide equality between two approximated complex numbers to make any choice in these finite calculations.

## Recovering the phase at one precision

The cross difference at a point t compares t f(t) and g(1/t) relative to the fixed reference u*=1/(2C). Its smallness by itself leaves a scalar lambda. Using the value at t=2C yields the exact identity

    cross(2C) = 2C |f(2C)|^2 (1 - |lambda|^2).

This only fixes the modulus. A trial comparison at s=-1 would use the reflected value at two. Reaching -1 from a disk around two costs a larger analytic region and introduces trivial zeros of the gamma reciprocal in the clearing factor. An argument at a single central value also fails because that value can vanish.

I used the two entire factors U=F4(2pi/sqrt(C))^s/Gamma(s), V=F6 and the split Mellin function J built from the provisional lambda. The difference D=V-UJ is small on the radius 1/4 disk around two by integrating the real cross difference above a small cutoff x0. Below x0 use the divisor bound 2 sqrt(n) so that t f(t) is O(t^(-1/2)). The radius 9/4 disk gives a crude bound. Cauchy estimates at the two radii give the required error on radius 7/4.

On the critical line the reflected argument equals the original argument. The primitive meromorphic equation can be cleared even at its poles. At a point on that line one obtains

    (E-lambda) conjugate(V) U
      = D conjugate(U) - lambda conjugate(D) U
        + |U|^2 (1 - |lambda|^2) I,

where I is the unsplit upper integral. This identity eliminates the need for a bound on an inverse ray function at an unspecified point. Take n0 well separated points on a short central segment. If every product UV is very small there, subtract the interpolation polynomial through them. Dividing by the disk factors of modulus one on the boundary forces the value at two below the Euler lower bound. Only one such point is needed, and the interpolation threshold is explicit. For a direct formalization, partial fractions at the distinct nodes avoid the need to construct any removable quotient.

It remains to control real cross differences near zero and at the reciprocal, and complex ones on a requested compact set. The fractional linear map centered at 3/4 sends all these to a smaller disk. Use dyadic sample points in a short interval near 3/4. Choosing their radius to be less than the target margin makes the Cauchy interpolation error contract geometrically even on the opposite side of the disk. Their separation controls the interpolation polynomial. The necessary number of bits can be very large because x0 is small. The calculation is primitive recursive.

In the twist step a target word on the tree can have entries far beyond the prime-bound parameter of MI. I therefore use a second Schreier decomposition with the polynomially bounded representatives of MI for the same level. All chosen primes then belong to the original list. The actual target shift b/q must be included until after replacing the Fricke transform by its main term. Periodicity of the input series cannot be applied inside the unknown transformation. The principal sum is obtained by the local recurrence, with the terms at u, qu and q^2u kept separately. The nonprincipal sums cancel the main term by Gauss inversion. Only the one common untwisted root number has to be retained as a name across these comparisons.

This real-test implication is distinct from the contour calculation for a passing graph. The graph calculation uses a matching of zeros on a rectangle and can give much smaller budgets. Here an input can consist only of real dyadic Fourier comparisons at one precision. The conclusion has a prescribed finite coefficient length. No success of a comparison for every curve follows.
