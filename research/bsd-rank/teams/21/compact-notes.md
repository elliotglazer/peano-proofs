# Compact transformations from a single graph comparison

## Where the phase is recovered

The old Fricke test eliminates the root number by a cross difference at two arguments. At a single finite precision this leaves a scalar. Trying to recover it by division would cost at least the reciprocal size of the reference value, with no further reason for the result to agree with the primitive phase at this precision. The proof of the test has a stronger intermediate conclusion. The graph comparison forces a matching of the two critical zero lists. It does so for every requested character at once. If a matching fails, Hall's deficient subset already gives the strict Poisson peak. No failed cross difference is needed in that argument.

Use the matching to correct the completed meromorphic quotient on a finite rectangle. An occurrence \(b\) of a denominator zero contributes \((s-b)/(s-a(b))\) when matched to a numerator occurrence \(a(b)\). All orders are counted, even for repeated coincident zeros. The correcting product costs at most \(2Uw/\rho\) on the edges. The integral on the left edge uses the actual primitive functional equation of the quotient. Only the boundary integrals incur an error, so the phase is exactly the one in that equation. Multiplying by \(-i\) at \(t=i/(Yz)\) gives the determinant-normalized Fricke operator. Reflection through the imaginary axis changes both off-diagonal matrix entries. It contributes a minus sign to the conjugate Fricke equation and no sign change to the diagonal character formula.

The root number is algebraic and specified by the two linear Gauss formulas with signed exponents. Its modulus is one. It need not be assumed to be a root of unity. At an extra unramified prime the multiplier is the product of \(\nu(q)\), \(\chi(C)\), and \(\tau(\chi)^2/q\). The real-parity exponent is zero. In the Gauss sum the factor \(\chi(-1)\) then comes from multiplying by the inverse character's sum, giving the required \(\chi(-C)\).

## Complex arguments and tight tolerances

The fixed shift by one in the logarithmic gamma integral loses control when \(|\arg t|\) approaches \(\pi/2\). If \(|t|\le P_0\) and \(\Re t\ge1/P_0\), the cosine of the argument is at least \(1/P_0^2\). A shift to angle \(\pi/2-1/(4P_0^2)\) costs at most \(66P_0^4\) in the absolute integral. It leaves decay at least \(\exp(-|v|/(2P_0^2))\) after multiplication by \(t^{1-s}\). The factor on the horizontal sides from the two linear functions is at most \((64/\rho)^{2R^2}\), far smaller than the available decay at \(H_1=R^8\).

My first estimate enlarged \(R\) with \(\epsilon^{-1}\). This wasted powers on the height needed to control the tails, since those already have exponential decay. The refined schedule changes just the matching distance to \(R^{-64}/Z_*\), with \(Z_*=\lceil16B_0^2XQl/\epsilon\rceil\). It uses only the binary length of \(Z_*\) in the height. In the peak proof the regular cost grows in inverse proportion to the matching distance, while the union of the intervals shrinks by exactly that factor. This keeps the strict contradiction. The Laplace moment order grows in proportion to \(x^{-1}\) times the logarithmic budget, so the resolution bound becomes \(R^{138}Z_*\). The prime range and the size of the whole matrix still grow much faster.

## Getting from the prime identities to prescribed matrices

An error at a slash-transformed argument is easiest to control in \(\sqrt{\Im z}|f(z)|\). The slash operator then acts by changing the argument, with no multiplicative loss. For each occurrence of a generator, keep the suffix following it. For an inverse occurrence include that inverse in the suffix. In the prime reduction the test argument is
\[
       w=T_{-b/q}W_C^{-1}T_{-k}Mz,\qquad
       b=c/C,\quad k=(q-d)/c .
\]
The target shift \(b/q\) can be outside the usual representatives. One must carry that exact shift when estimating the error for \(F|W_C\), since periodicity of \(F\) only gives periodicity of the Fourier series replacing this transform. All other shifts can use the standard representatives.

The principal character costs a little more care. Slashing the additive identity first gives coefficients \(q b_q,-\nu(q),-q\) on the three Fricke values at \(qw,w,q^2w\). The principal term cancels by the recurrence of \(F^*\) because \(b_q=\nu(q)\bar b_q\). This uses only the moduli of the two local roots, so a repeated root is harmless. It also works when the determinant character is nonreal. The cost in the weighted norm is at most \(2\sqrt q+1+1+q-1\), since argument multiplication by \(q\) divides the weighted error by \(\sqrt q\). The average over all characters then gives \(4qR^{-15}\) before refinement.

There are three choices for the primes.

* Choose one prime directly from each nonzero lower row. The reflected row takes the same prime. This gives length one and may extend the original bounded prime list for a large requested matrix.
* Use every elementary coset correction of GT 12.1. This keeps a list determined by the level and has polynomial bounds on the suffix norms. During the subtractive Euclidean algorithm the two contributions in either coordinate of the original first column have the same weak sign. Thus every partial row operation matrix has norm at most the original entry bound. The suffixes telescope to one representative times the ambient suffix.
* Use the shorter forest of GT 12.1. A substitution visits each descendant at most once by the cyclic relation of its three-element orbit. This gives linear length in the number of cosets per replacement. The crude bound on the intermediate norms still allows exponential growth in that number.

## Scalar normalizations

A twist by a character ramified at a bad prime can restore a local invariant line. Simply multiplying Fourier coefficients by a character extended by zero would omit it. The compact construction therefore uses the full inertia determinants after multiplying the scalar characters and reducing to their primitive product. A common mask selection can combine all these rows on separate fields. For a single specified field take the compositum with the cyclotomic field of the least common multiple of all moduli.

Two hypotheses in the graph argument survive arbitrary scalar multiplication. A commutator of lifts of anticommuting matrices acts by the central minus sign on both inducing lines and is trivial on all scalar characters. Also a product of commutators acts on the original group by the quotient of a primitive torus element and complex conjugation. Multiplying by conjugation produces a nonreal trace even after scalar twisting, since the extra value is just a sign. This verifies the vanishing unpaired correlation, independently of intersections of the cyclotomic fields.

In the rational permutation argument for the conductor, two conjugates may no longer suffice. Take the sum over all powers prime to the group order. The primitive ray conductors are unchanged under these powers, and the averaging formula for dimensions of inertia invariants is unchanged. This gives the same Hilbert rule. The codimension bound for the determinant shows that its conductor divides the resulting level. At three the element equal to minus one on the three-part and one elsewhere rules out cancellation of \(\chi_{-3}\) by a square. The additional bound \(d_\xi\mid C C_\xi\) follows by considering simultaneous triviality of \(V\) and \(V\otimes\xi\) on each ramification subgroup.

## Theta, Hecke and periods

For the original lift, local deletion is optional. The theta factor has exact weight one and character \(\chi_{-3}\). Coefficient projection sends \(x+y\eta\) to \(x+y\). The central prime can be chosen congruent to one at the working level, with Frobenius \(-I\), by the same commutator and the explicit cyclic class bound. I used the difference \((p+1)-T_p\) to retain the original residue, since \(p+1-b_p\equiv1\bmod3\). Its negative gives precisely the opposite convention.

In the period calculation the ordinary representatives have upper shifts \(Lj\), hence are identities modulo \(L\). At a parabolic \(A T^w A^{-1}\) the rightmost representatives can instead use \(wj\). The kernel correction is then congruent to a power of the parabolic itself. This gives the precise subgroup membership even when the two sets of representatives differ modulo the level. The \(p\) short increments telescope in order without any adjustment for integer translates. The long increment splits into \(p\) full periods. The error has \(p+1\) costs from the correcting matrices, \(p+1\) from moving the period arguments and one final base point change. Every cost is on a finite interior segment of length at most \(2Y\). This proves the bound \(\delta=\epsilon/(2Y(2p+3))\) with no boundary data.

## Rescaled cubic and quartic actions

For cubic inertia the column indexed by all characters at the nonsplit primes has translations given by a finite Fourier matrix. In the second basis use the inverse characters. The finite formula of ML 16.3 makes the diagonal primitive Fricke matrix equal, up to the common factor, to the finite action between these bases. Conjugation of translations removes the common factor and produces the correct lower shear. Three lower shears and four upper ones suffice by making the top left entry a unit and factoring one diagonal matrix. Thus at most six Fricke errors and one congruence correction occur. All finite changes on the columns are unitary. For the inverted quartic scalar the odd support instead gives the translation by four with sign minus one on both series. The diagonal character and the two shears give \(\beta(d)(-1)^{b/4+c/4}\) on matrices diagonal modulo four.

These local calculations apply to the central Hecke difference with exactly the same multipliers. They record the finite relations required on a chosen family of arguments. Passing from approximate period relations to a genuine class or from a finite coefficient list to an exact eigenform is a further step.
