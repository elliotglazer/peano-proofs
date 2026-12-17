# PW-N4. Equality, isolation and a shorter route to the disk

17 December 2026 UTC. Original notes for the boundary argument. The finite-group disk estimate was obtained in the companion Bias work. Its exact identity suffices for equality. These notes also record a partial approach to a stability result and two ways of avoiding a counting-model input to the positive kernel bound.

## PW-N4.1. Equality

Normalize the phase f by f(0)=1, put t=2^{-d}, Z=E f, g_h(x)=f(x+h)bar f(x). The induction on multiplicative differences gives
\[
       |M_h-2t f(h)|\le1-2t,\qquad M_h=\mathbb E g_h.
\]
If |Z−t|=1−t, the real parts of those centered terms have mean 1−2t, the right endpoint. Thus M_h=1−2t+2t f(h) for every h. Summing gives Z real. In fact each derivative lies on the boundary for degree d−1. Thus M_h bar f(h) is real for d≥2 by the same mean argument, implying f(h) real because 1−2t>0. I first considered taking Fourier transforms to get a classification of oriented subsets of the dual. A nontrivial Fourier coefficient of f would be either zero or 2t, since autocorrelation gives |c|²=2t c. This would still require removing nonreal values of f. Applying the real-mean identity directly at the next level removes that difficulty.

For f(h)=1 the derivative has mean one and hence is the constant one. The positive level therefore equals the period subgroup. In the nonconstant case its index is 2^d by the real-mean alternatives. Additive degree excludes even a single order-four element in the quotient. On the quotient take the mod-two indicator of zero and apply three differences in that direction, obtaining the indicator of its cyclic subgroup. A next difference along a lift of any element of order two in the remaining quotient doubles the current subgroup, and doing this until exhaustion takes exactly d−2 more steps. This gives nonzero difference of total order d+1, a contradiction. In degree one all characters attain the disk boundary, including examples on the ternary cyclic group. Testing just the size of the positive level would also be insufficient, as the indicator on the cyclic group of order four demonstrates.

## PW-N4.2. Isolation

Write D=(1−t)²−|Z−t|², a=1−2t, ε_h=a−Re(M_h−2t f(h)). Then E ε_h=D. The squared deviation of M_h−2t f(h) from a and its own disk defect sum to 2a ε_h. Applying the imaginary-part estimate on the derivative therefore pays at most order ε_h/t² to control (Im f(h))². This implies f² is close to one in mean square when D≪t². To turn this into an exact assertion for D≪t⁴, use that a nonconstant phase of degree k has mean of modulus at most 1−4^{1−k}. Indeed, if all multiplicative differences are constant it is a multiple of a nontrivial character. Otherwise take a nonconstant derivative. By comparison with the phase of the original mean the derivative's deficit in modulus is at most four times the original one. Apply induction. Thus f² must actually be constant. For a sign, defects at any positive h that is not a period pay at least 4t in ε_h, by applying the degree d−1 estimate after translating a negative derivative position to zero and changing sign. The positive set is a union of period cosets, so a small enough deficit leaves only one. The exact estimates including the integer-index gap are in the companion proof of pb:stable.

## PW-N4.3. A disk bound for exchangeable products

This alternate argument only addresses the disk bound. The equality structure or explicit finite counts need separate proofs. Let a be an exchangeable array of unit phase exponents on sets of size at most d with no constant, F_a(A) its phase on a set, h_a the common weak invariant limit over Følner count laws. In particular the scalar limits of E F_a(A) equal μ=E h_a. Use hg:15.1 from the proposed R37 article for the existence of these limits. No group model of h_a is needed in what follows.

For the unsigned coupling from the proof before its final conjugation, take the lower-degree exchangeable array b, the invariant unit z′ and
\[
          \mathbb E[z'F_b(A)\mid a]=h_a\overline{F_a(A)}.
\]
The joint extension includes the invariant information of the a and b marginals. The invariant projections of marginal tests do not change in this extension, because they are limits of the same permutation averages. Thus averaging over A gives
\[
       \mathbb E[z'h_b\mid\mathcal I_a]=|h_a|^2,\qquad
       \mathbb E[z'\mid\mathcal I_a]=h_a.
\]
Indeed test against any bounded invariant function of a. On the left, that function times z′ is also invariant on the joint space, allowing its projection to the invariant field of b before using the weak limit there. On the right use the weak limit on a after conjugation. The second identity follows by taking A empty. By induction on degree, |h_b−2t|≤1−2t almost surely. The two identities give | |h_a|²−2t h_a |≤1−2t. Taking real parts gives |h_a−t|≤1−t, including the constant base case d=0. Passing to expectations yields |μ−t|≤1−t. If using number induction at variable d, use the finite comparison formulation of hg:15.1 with all marginal tests in the assertion and construct each of the lower coupling tables by that single fixed numerical procedure. No chain of great circles or change of probability measure is required.

A direct variant uses only existence in hg:15.1. Let F_N mean F_a on the first N sites. With h fixed extra sites, the lag product F_{N+h} bar F_N is a degree d−1 exchangeable phase on the first N sites with constant F_h on the extra block. Here and in the following expectations the extra block can be placed first by exchangeability. Applying the scalar disk estimate to the variable part, also after conditioning the constant on any fixed phase interval, gives
\[
     \lim_N \Re\mathbb E F_{N+h}\overline{F_N}
          \le 1-2t+2t\Re\mathbb E F_h ,
\]
with the limit over any Følner count law and d≥1. To condition, partition the circle into arcs, rotate by a fixed value on each positive-probability arc, then let the mesh shrink. Equivalently keep a bounded invariant test for the lower array throughout. The estimate also holds for h=0 exactly. Jensen bounds |μ|² by the limit of the expectation of
\[
       \left|L^{-1}\sum_{j=1}^L F_{N+j}\right|^2
\]
for every fixed L. Expand and use the lag inequalities, absorbing the finitely many translations of the count law. The weights on h are 1/L at zero and 2(L−h)/L² for 1≤h<L, which themselves form a Følner sequence. Letting L grow gives |μ|²≤1−2t+2t Re μ. This recovers the scalar disk. It was important to take the lag fixed first, since the derivative array and the angle partition depend on that lag. These arguments are alternative notes. The actual finite sampler construction can instead use the direct separated-interval calculation pa:finite.
