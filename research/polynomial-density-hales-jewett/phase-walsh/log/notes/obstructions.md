# PW5-O · Scope of the sign laws and order of erasure

Edited mathematical development note, 17 December 2026. See checks W1, W2 and W4 for exact diagnostics. Here \(W_n\) means one binary coordinate per support, including loops. Write \(\zeta=\exp(2\pi i/5)\).

## O1. Same covariance and different frequency collision mass

It is tempting to use the R38 procedure that only stabilizes the pair kernels of a sequence of table laws. The identity \(I(k)=\E\sum_{[z]}|\langle T_z,s\rangle|^4\) uses the entire fourth tensor. There is a counterexample at the target density.

Take independent signs at all words of \(W_n\) with probability \(151/500\) of a plus at each entry, initially for every \(n\). This is coherent. Change only the size-two law. Number the independent bits of its eight words as the two loops followed by the crossing edge. For a sign table \(s\), add to its probability the amount
\[
    500^{-8}\prod_{w:\,w_{12}=0}s(w).
\]
All probabilities stay positive, and the total stays one. At each specified pair of entries the signed increment sums to zero by varying any of the four displayed signs not fixed by those entries. The modified laws remain exchangeable, and their mean and covariance agree with those of the first laws exactly, so their centered kernels are still consistent. Yet the eight-word table induced from size three by any fixed prescription has independent entries. Its law on the parity of the four selected signs differs from the new size-two law by \(128/500^8\).

Expand \(I(2)\) for the list of all 12 nonzero classes modulo sign in \(\mathbb F_5^2\). Each fourth-power monomial with nonzero signed increment must use the selected four indices once each. The difference after multiplication by \(500^8\cdot 8^4\) therefore equals \(256\) times a sum of \(12\cdot24\) fifth roots. Such a sum cannot vanish because the number of terms is not divisible by five, by the relation of the primitive fifth root. Alternatively the direct calculation in W1 gives \(12288-20480(\zeta^2+\zeta^3)>0\). Thus even the total fourth-power mass, without selecting particular labels, is not a function of the two-point data. The repair is to use one full law at each scale, impose the law on every prescribed sublist of the Ramsey extraction, and only then apply the collision inequality to the restricted tables.

## O2. The first-loop condition is not symmetric

On \(W_2\), take independent fair signs \(u_{i,j}\) and put \(s(x)=u_{x_{11},x_{22}+x_{12}}\), with bits added modulo two. The covariance is one when the two displayed indices agree, zero otherwise. It vanishes at all pairs with different first loops. Each one-site restriction at any common exterior has the identity covariance, so the required condition holds also on the only proper suffix. At \(x=(0,0,0)\), \(y=(1,0,1)\) in loop-loop-edge order the original value is zero, and after swapping sites it is one. The average fails first-loop vanishing. This refutes an inference from ordered vanishing alone to the same assertion after averaging orders. It does not contradict the trace estimates on permutation-invariant spans. We apply those estimates before taking the order average, and use the full-span estimate for an arbitrary sublist by positivity.

## O3. Rank prediction and representatives

In the anisotropic binary plane choose basis \(a,b\) and use columns \(a+b,a,b\). The final two columns preserve full polar rank. Neither one represents the first in the quotient by the radical, but their sum does. In the ordered mask prediction use the sum of any later columns whose polar tests against every later coordinate agree with those of the current site. If the later restriction preserves rank on the full quotient, these linear tests determine the class there and hence the mask value when the mask vanishes on its radical. A mere search for one later site need not work. Earlier rank heuristics and adverse examples from R38 are recorded in [its findings](../../LEDGER.md).

## O4. Scaling and signs of fifth-root waves

For a near pair \(z,y\), the minimizing scalar in the projective distance need not be a sign. Scaling by 2 uses conjugation on the \(T\) waves, and the equality of the coefficient magnitudes uses reality of the input. For example, take \(z=(1,1,1,1), y=(3,3,3,4)\) in \(\mathbb F_5^4\). On keeping the first three entries, scaling by 2 produces the required agreement, whereas no sign does. The pair with \(y'=2y\) can give the same contribution after this scaling. Thus alignment of full pairs to restricted classes need not be injective. Counting at most two preimages suffices. At the retained margin \(\lceil n/10\rceil\), drawing \(k\) sites need not hit the threshold \(k/10\) with high probability. Discard the entire band below \(n/5\) in the collision lower bound using the two energy limits. All estimates use \(k\to\infty,\ kJ/n\to0\) and \(n\theta^{k/10}\to0\), simultaneously satisfied by \(k=\lfloor n^{1/8}\rfloor\), \(J=\lceil n^{3/4}\rceil\).

## O5. One common exterior and two thinning decisions

For the family requiring the crossing bit \(x_{12}\) to vanish, at the singleton support \(\{1\}\) the pair probability with the same exterior is \(1/2\), but resampling the exterior would give \(1/4\). The two completed arrays are distinct because that support is nonempty. Retention of each member independently at probability \(p\) gives joint retention factor \(p^2\), not \(p\). Therefore the modified pair probability in the common experiment is \(p^2/2\). This checks both choices underlying the finite transfer. The conditioning that compares prescribed tables can fix the entire realization of thinning, and the pair factor is applied only after averaging that realization.
