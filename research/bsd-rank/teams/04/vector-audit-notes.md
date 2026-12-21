# Working notes on vector periods and mixed cubic selection

## First attempts to falsify the criterion

I treated the tests on the input functions, the linear algebra on exact periods and the final reduction of a lattice as three separate implications. None of the following shortcuts works.

An individual positive determinant rational matrix does not in general act on a period homomorphism by conjugation. For the principal group of modulus two, conjugating the translation by two by diag(1,3) gives a translation by 2/3. The action is defined by the full list with corrections. Changing a left representative in that list only affects exact homomorphisms by a permutation coboundary. It can affect an approximate function. The paper uses the actual representatives in the latter calculation.

A single orbit of split basis vectors does not constrain the nonsplit transformations unless the equations are imposed on each translate. The displayed system in cubic-period.tex does so. Restriction to the principal level may be followed by averaging over the larger level only in characteristic zero. The scale of the resulting map can change under integral reduction.

The observable function of the vector problem need not be periodic. Even if one shows a small discrepancy on each of m successive translates, differentiating such an inequality is unjustified. The given moment argument integrates by parts on each strip. My replacement uses the exact summation-by-parts identity on a horizontal row. Both endpoints are retained. An error of j delta on the primitive then costs at most (2+7r/m) j delta for the entire row of chords, independently of the mesh denominator. Charging a separate error at every endpoint would destroy the estimate when the grid is refined.

## A direct numerical proof

The primitives have frequencies n/h, so the geometric estimates for the modular copies must lose one h in the argument height and allow the extra h in the primitive. Taking Q at least h covers both losses. The local quadratic estimate also allows the frequency cutoff K to vary. I use the reflected bottom mesh and the ordinary square strips of approx-mesh.tex. The pointwise norm and the quadratic bound are all those area lemmas use. They work for the whole linear combination, even when none of its terms descends to the modular quotient.

The horizontal chord sum on a T-cycle has an endpoint mismatch of at most its length times delta. Subtracting the initial primitive value before summing oriented areas leaves the square of the sum of absolute horizontal chords and the endpoint cost. By Cauchy-Schwarz and averaging over s units of height this gives 3E(y) <= E(y+s)+8sYM_0 delta. The energy at height two therefore has a square root below 2^(-Q-6). The grid used for this internal argument can be any sufficiently large even multiple of the denominator of the original observation grid. This makes the comparison to the actual tested lower-left average a finite partition identity. It also permits a second version using an exactly summable formal polynomial and finite pointwise comparisons at the internal nodes. No integral of the observable is then needed.

## A polynomial without splitting the spectrum

Initially I considered the residue projection given by a product of very large powers of the difference matrices. Such a product is a projection on the residue space but can be nonzero on the wrong summands in characteristic zero. That is insufficient for a contradiction from a period detected over a number field.

If the prescribed joint eigenvalue is absent from the residue test, we can construct an integral polynomial annihilating the whole lattice and nonzero modulo three at the requested tuple. Let the T_i commute on a lattice of rank n. Stack the matrices b_i I-T_i modulo three. In the full-column-rank case choose n independent rows and replace the scalars b_i in those rows by indeterminates X_i. The resulting determinant is nonzero at the requested tuple modulo three. It vanishes as an operator when substituting T_i. To see this with the correct transpose put the basis of the dual lattice into a column. Each block X_i I-T_i kills that column with X_i acting by precomposition. Now multiply by the adjugate of the row minor. A single block need not have a nonzero determinant even though a mixed minor does. No polynomial identity test over the finite field is involved.

The alternative is a nonzero common residue eigenvector. The ordinary favorable projection then gives a characteristic-zero nonzero vector by applying it to a lift. The projection is only used on this branch, after the rank test. Thus no Bezout coefficients, number field resultants or potentially huge conjugates of these coefficients enter the observable in the other branch.

## Identifying the correct lattice

The type W has an integer character. The split character is a sum over fixed lines, with values at a regular split element the sum of two inverse cube roots. On the nonsplit side the character formula has just the negative sum of the cubic character and its conjugate at a regular nonsplit element. Multiplying these integer characters gives the required rational operator C_W before dividing by any group order.

The image of C_W is the sum of images of maps from W. One direction uses the nonzero scalar on W. In the other direction sum rank-one maps over the group using a basis and dual basis of W. This avoids a decomposition of all other rational representations. Intersect the rational image with the integral lattice. Applying the character sum and immediately reducing modulo three may lose that entire subspace.

A further simplification is to use only the split diagonal fixed vectors. There is exactly one such line in each factor. A nonzero vector on the resulting tensor line generates W over the whole group. A Hecke polynomial commuting with the whole group therefore kills a copy of W if it kills the line. This permits a determinant on a lattice of rank equal to the multiplicity of W. The observable still uses the original vector v', which is not in general fixed by the split diagonals. Its multiplier mu_t must be retained.

The diagonal fixed lattice can be computed in ordinary cohomology at level C. The inverse image of the split diagonal residues in Gamma_0(M_1) has lower left divisible by M_1 A and upper right divisible by A. Conjugating by diag(A,1) from Gamma_0(M_1 A^2) gives exactly those conditions. The conjugates of the actual prime lists have the ordinary level condition and the correct kernels. This is a rational comparison. The residue eigenvector is obtained on a saturated ordinary lattice, and transfer to the induced one is only needed over the field.

For an independent rank calculation I used the graph character 2 times trivial plus the vertex permutation character less the three cycle permutation characters. The one dependence among the three families of cycle sums accounts for one trivial character, and the kernel of the vertex differences accounts for the other. Above a base cycle of length l the stabilizer is generated by a conjugate of its lth power. Taking maps from W gives the formula in b04:valrank. For base M_1=3 I get 6 copies of the 8-dimensional type for A=14, and 22 copies of the 32-dimensional type for A=35. These calculations are independent of the existence of curves with the given data.

## Primitive coefficients and a check on the implementation

The determinant observation has integer coefficients. Its scalar factors at the good primes use only cube roots of unity. The untwisted finite lift has traces in Q(sqrt(-2)) by its rational canonical forms. At a ramified prime take the average of the traces over inertia after the split twist to compute the trace on invariants. This still lies in Q(sqrt(-2),zeta_3), including a restored degree-one factor at a split prime. It is integral by finite order. The determinant of the surviving plane is either the full determinant or the quadratic coefficient is zero. Thus the first formal coefficient of the determinant observation is an algebraic integer in a fixed field of degree four. The four conjugates occur in pairs of equal modulus. A common upper bound H_* on them and the nonzero norm give the lower bound 1/H_* at the chosen embedding.

The toy code in cubic-checks.py gives its whole two-term recurrence a single copy of the character. That is enough to test its stated congruence after reducing the cube roots to one. For the exact twist the determinant term needs two copies. With primitive root 3 modulo seven, xi(2)=omega^2, trace 1 and kappa(2)=-1, one gets b_4=-1 by the toy code and b_4=2 omega by the actual twist of this toy recurrence. They agree modulo the chosen prime. I put an exact regression in the independent checker. The paper's displayed formula uses the correct determinant.

## Removing the extra scalar rows from the graph list

The supplied graph proof includes scalar twists ramified at the type primes. I looked for an alternative using just the original series. Directly summing translates recovers a series with Euler factors removed. Trying to reconstruct the missing factors by oldforms creates a circular cutoff. Increasing the number of dilates deepens the level, and changing a requested matrix to that deeper level can force a smaller height where the truncation is no longer valid.

Instead retain the finite Euler polynomial Q(s) on the Mellin side. For one primitive scalar eta of conductor d, the depleted series is the finite sum of translations of F by a/d. On applying the inversion S, a translation by w=C d^2 gives the original integral parabolic matrices

    g_a = (1-Cda, Ca^2, -Cd^2, 1+Cda)

in row order. Only a vertical segment on the two sides of this cusp strip needs to match. The squared cosecant kernel then bounds the derivative on its center line. Integrating to a common height X gives a number c for which tD(t)-c is O(t^4) between Y/X and one. The point is that the constant in this bound is independent of X.

The first attempt to integrate the truncated series without removing c gave an upper bound on the contour growing with X. That would couple the required smoothing height to the accuracy already chosen at the cusp. Subtract c first. The resulting Mellin integral J is bounded independently of X. Its discrepancy on the Euler half-plane differs from c/(s-1) by an explicit tail. For the primitive meromorphic representation V/U use the holomorphic expression

    (s-1)(Q V-U J)-c U.

It is small on disks centered at two by Taylor estimates on two radii. At s=1, the lower bound for the individual denominator ray factor forces c small. On the critical line U can still vanish. On every short interval one of finitely many interpolation nodes has a quantitatively nonzero U, by the Euler lower bound at the center of the disk and the boundary modulus of the disk factors. Comparing J/Q at that node and using its derivative bound gives the reflected estimate on the whole critical segment. The proof does not divide by U at an unknown zero.

I then use a symmetric Gaussian multiplier exp(alpha (s-1/2)^2) for the original and reflected vertical integrals. The line at two has an exponentially decaying gamma estimate even at the edge of the requested angular sector. Along the new rectangle the function moved to the center is J/Q, bounded independently of X and free of poles. Thus the smoothing strength and the height precede the choice of X. After reflection their central integrals match up to the prescribed error. This establishes the actual phase for each primitive twist on a compact set from the original parabolic tests alone.

The original graph list now suffices by bounded Schreier decomposition of the g_a. Alternatively a sparse subset of the original real dyadic test at one explicit precision suffices by approx-phase.tex. The extra scalar characters and their primitive ray equations are still used in the mathematical proof. This is a reduction of the tested representations, with a potentially very large cost in accuracy. It does not establish a universal sign or a passing graph for all curves.

## Row costs in the observed polynomial

The maximal minor identity also occurs in GD, descent.tex 3136-3172. Its direct use here is on the type selected before the favorable eigenvalue condition. The formal growth estimate is a weighted coefficient sum of that polynomial. A selected row belonging to prime t and having ordinary matrix row sum h contributes h+t^2+t to a product upper bound. This follows by allowing repeated columns in the absolute determinant expansion. The weight for the actual list of matrices is h+t+1. Different rows of a single block can have quite different sums.

I first considered choosing the smallest single prime at which the target eigenvalue is impossible. Two individual blocks can each be singular while their joint test has zero kernel. The correct finite procedure orders all rows and greedily accepts a row if it increases the rank modulo three. Each initial segment gives the largest possible count of independent rows in that segment. Applied to the first cost this minimizes the displayed bound on the formal coefficient. Applied to the product of the two costs it minimizes their combined product bound. This leaves the whole original list in the residue test but restricts the observation to at most n good operators plus the central difference. The degree, the height cost and the number of distinct operators are separate bounds.
