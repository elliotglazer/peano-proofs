# Tame quartic reduction at three and the away types

## Why the partition level needs a fresh argument

A residual packet at level \(9N\) does not imply that the selected packet is killed by the partition norm. Nor is the rational projector \(e_X(1-L_Z/3)\) usable as an integral operator at three. The norm kernel supplied by b04:qtfree is free after the preliminary tests, with augmentation and the signed maps. These facts deal with the lattices. Finding simultaneous scalar systems with the prescribed away-prime conditions remains a separate question.

I first arrange the twist away from three and lower the residual system to prime-to-three level. In the local situation without a stable line the sole use of good reduction in the high-power and differential argument is to pick the inertia pair. The pair for the required twist is \(\theta,\theta^3\). In the situation with a stable line the twist in b04:qlmain makes the residual class a nonsplit unit extension with cyclotomic line. The inverse extension has only an unramified line and fails the semilocal test. The unit case supplies the differential. Both constructions can keep the two-adic projector E by b13l:pass. Its word is rational at three, and becomes a word in integral labels after the change of argument by sixteen. The analogous assertion about Y at this level is unnecessary.

## A multiplicity comparison valid for a whole prescribed tuple

The odd two-line and cubic conditions, or those conditions jointly with the inverted quartic projector and eigenvalue of Y, can all be chosen at the unmarked level first. Work on the finite induced selection with the extra projective labels at three. Its old-factor projection \(P\) in characteristic zero can use arbitrary denominators. The character vanishes on every group element whose order is divisible by three, by the cyclic-subgroup argument with the extra factor included. In particular \(P\) need not have order prime to three.

Let \(W=P e_{V_4} L\). As a representation of \(S_4/V_4=S_3\), write its trivial, sign and standard multiplicities as \(a,b,c\). The unmarked positive rank gives \(a>0\). The trace on a three-cycle is zero since every summand in its product with \(P e_{V_4}\) still has order divisible by three. Thus \(a+b-c=0\). The standard summands give a subspace of dimension \(c\) for the split diagonal fixed part of the partition norm kernel. In particular its dimension is at least \(a\). The proof in b13k:mark uses eigenspaces instead of the character table. This works even for the choice of a specified nontrivial eigenvalue of Y, and for pure cubic inertia at two in the cases without inverted quartic inertia.

This comparison changes the eigenform. Only its selected residue and its finite types have been retained. For odd prescribed split or nonsplit regular cubic types we can apply b13t:regular to the new form, and at a Borel line use the exponent-one comparison. For the pure types used by the separate induction we use b05:cubictransfer from the full lower lattice. Restricting the source of the latter comparison unnecessarily would cause a problem with saturation.

## Why the good-operator expression for y is still integral

In the variable where the level \(9N\) form is \(f(z/3)\), the norm is translation by \(0,1,2\) added together. In characteristic zero every coefficient \(a_{3j}(f)\) therefore vanishes exactly. This replaces the good-reduction argument that eliminates Fourier support on multiples of three. Reducing the translation formula first would give no information.

The cover has one main component with residue field \(\bar F_a^{1/3}\), and also has tails. For a Fourier valuation one only needs the extension of the generic tame valuation. The equation \(u^3=4\lambda(1-\lambda)\) and the order \(a/2\) at a zero cusp show that the residue polynomial is irreducible, although inseparable. Thus \(1,u,u^2\) is a basis on which valuation is the minimum of the three coefficient valuations, and the extension is unique. This proves invariance under the tame label changes and the projective changes at three.

Extraction of an arbitrary cube root in a 3-adic integral series is unsafe. Here \(D=e_1-e_0\) has unit constant \(-1/4\) and the discriminant gives
\[
 u^2 D^2=\mathrm{const}\,w^{1/3}\prod_{n\ge1}(1-w^n)^8.
\]
Dividing the known \(u^3\) by this \(u^2\) puts the expansion in a bounded Laurent series ring. For a weight-two form \(h\) the function \(h/(w\,d\lambda/dw)\) then belongs to the fraction field of bounded series. In this normalization one works with a characteristic-zero function. Differentiating \(\bar\lambda\) on the inseparable cover would give zero.

There remains a denominator issue even for an element of a fraction field of bounded series. For example \(1/(3-w)\) belongs to that field and its series is unbounded. For the cusp forms use the monic polynomial over all full-level cosets. Its coefficients are full-level holomorphic forms with bounded denominators. Once a constant has cleared them, there is one bounded nonzero multiplier Q making every power of the scaled form integral. It works on the first finitely many powers by the fraction-field representation and then on all powers by the monic recurrence. The first nonintegral coefficient would violate the leading coefficient bound of these products after subtracting the previous integral terms.

Every two-local matrix of the word acts by an integral determinant-one change of cusp and a substitution of 2-primary degree. The former preserves the generic valuation and the latter preserves the Fourier bound. Therefore the word acts integrally on the Fourier lattice. After deletions the good coefficients generate its dual integrally. Recover the full form by testing after extractions at all deleted primes, using the full partition subspace of the enlarged level at any prime initially missing. The resulting polynomial in good operators and diamonds can vary with the auxiliary level.

In applying the equality over characteristic-zero kernels to the finite selected modules there is a further possible lifting error. The preliminary norm kernel equals \((\delta-1)P_j\) by regular orbits. Lift a preimage in the full parabolic lattice using the invertible cusp test, then apply \((\delta-1)e_X\). This produces a kernel lift without requiring a chosen residual eigenspace to lift as a characteristic-zero eigenline.

## Arithmetic comparison

For a modular target at a different level take the base partition module before specialization and use the primitive eigenvector to factor its trace algebra map. The sum with the other operator modules is faithful for its image. All dual-number maps after specialization therefore pull back to an algebra with the required order on each representation. This addresses directions that could be invisible on the separate factors. At places away from three the simultaneous local presentation is unchanged. The element y is needed only in the initial length comparison. After that the common initial entry is a universal expression in the local trace matrices. Its scalar order on its own quotient enters the crossing test separately from the bound found on the first module.

## A direct test on short coefficients at two

The simultaneous cases at two and three should be checked on actual curves. Looking for examples by discriminant order alone loses the Frobenius condition. The useful object is the permutation representation on the four three-lines. Its quotient by the projective kernel in the inverted case acts as the two independent swaps of disjoint pairs, with inertia making both swaps. Hence it suffices to factor the abscissa quartic as two quadratic factors cutting out the two ramified fields in this biquadratic quotient.

Writing the two midpoints as \(u,-u\) forces the factors
\[
 \big((X-u)^2+A+u^2+B/u\big)
 \big((X+u)^2+A+u^2-B/u\big).
\]
For the sufficiency calculation set \(A=2a,\ B=8b,\ u=2t\). Clearing the constant coefficient gives \(12T^3+6aT^2+a^2T-3b^2=0,\ T=t^2\). The unique integral root is one modulo eight if \(a=1\bmod4\) and \(b\) is odd. Then the two parenthetical units in \(-2(a+2T\pm2b/t)\) are one and five modulo eight. This identifies the two square classes without evaluating any higher coefficients of a local root.

For necessity, the local norm in b13w:norm fixes the classes. An apparent nuisance is that the midpoint could vanish. Start with the uncentered coefficient comparison, which never divides by the midpoint. If the quadratic half-differences are \(v\sqrt{-2},w\sqrt{-10}\), the remaining equality is
\[
 (2u^2+v^2+5w^2)^2=-60v^2w^2 .
\]
The valuations of \(v,w\) must agree. After dividing all three parameters by their common normalizing power of two, write \(h,r,s\) with \(r,s\) units. The crucial identity
\[
  (r/s)^4+70(r/s)^2+25
  =((r/s)^2-1)((r/s)^2+71)+96
\]
has valuation five since the product is zero modulo 64. This forces \(v_2(h)=1\), also eliminating the zero midpoint. It gives the residues in b13i:test and the unique possible integer \(k=(v_2(A)-1)/2\). Dividing the four abscissas by \(2^k\) is a projective permutation calculation. For odd \(k\) it need not be a rational isomorphism of the curves.

The comparison with a mod-five switch is local at two. When \(j\) is integral there, a common good model gives an affine change of coordinates for each inertia element. The coefficients are integral by comparing the images of two points with distinct reduced abscissas. Its reduction is determined by its action on either torsion table, using also a pair of opposite points. This proves equality of the inertia kernels and keeps Frobenius conjugation. Negative valuation of \(j\) excludes order four on both tables by the Tate formula. Thus a switch preserving the mod-five representation cannot change this particular local obstruction.

For the two families in b13i:quartic take \(a=-3\) and vary \(b\) through the indicated progressions. The modulus \(2\cdot9\cdot7^3\) fixes all three tests, including the exact order of \(2b^2-1\) at seven. To obtain good and nodal cases at three one can instead use a cubic with a unit quadratic coefficient before passing to the short model. That gives the three rows of b13i:node. In every case one additional prime supplies a nonidentity unipotent on the cyclotomic kernel. The inertia generator at two moves its unique line, giving absolute irreducibility by two explicit matrices.
