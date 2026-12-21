# Working notes on the Artin sign and the six over four comparison

I used the fixed length bound ap:interval in the public Artin paper as the input. Everything through b07:h-number uses just integer heights and nonnegative rational starts. Restricting all starts further to dyadics still works. I kept the full rational-start predicate for direct comparison with the paper. In the auxiliary theory \(T=\mathrm{WKL}_0+\mathrm B\Sigma^0_2\) one can also apply a bound proved directly on analytic names, then descend only the negative record assertion.

## Why use two notions of zero test

The modularity comparison concerns zeros of entire completions on the open strip. Its finite failure record encloses two winding numbers to an integer. Those enclosures may use the conductors already calculated for the twist. Thus there is no need to give a discriminant-only majorant to prove the required six over four statement. In particular one can finish the modularity application before introducing a uniform disk estimate.

The Artin record in AH §4 has a different requirement. It takes a finite group and signed list, and it uses only the discriminant and degree of the normal field to choose the disk majorant. A proof that uses a winding test for some equivalent analytic names does not directly verify that specific record. I continued past the modularity argument to check the original majorant and its local lists. This also gives the converse interpretation in the same weak theory.

## Class normalization and the one-height problem

Normalize a class indicator by its size. For Frobenius \(\sigma\), fixed cosets under \(\sigma^j\) are exactly the orbits of length \(l\mid j\), with their \(l\) cosets contributing the factor in the log norm. Sum against \(\overline{\xi(g)}\) over a cyclic group containing \(g\). Each surviving coset has weight \(|U|\), and the number of group elements conjugating the given element to \(g\) is \(d/|[g]|\). Thus the coefficient is \(1/|[g]|\) with prefactor \(1/d\).

At a height \(\gamma\), the residue \(r_g\) satisfies
\[
 -d r_g=\sum_\xi \overline{\xi(g)}
        \operatorname{ord}_{1/2+i\gamma}L^S_\xi .
\]
The orders are integers at this same point. This explains the inversion rule \(r_{g^{-1}}=\bar r_g\). Conjugating the analytic series instead would also switch heights. That loses the orientation needed in the coefficient of the double frequency expression. Any finite difference between prime deletions in this calculation has a geometric tail at \(\Re s>0\).

For subgroup \(H\), fixed cosets show directly that the order for a linear character is \(-(d/|H|)\sum_{h\in H}\xi(h)r_h\). Its absolute value is at most the top multiplicity, by the cyclic estimate for each \(h\). Nonnegativity before taking a signed difference is supplied by the holomorphic ray series. This avoids another intermediate comparison of fields.

## Separated lists

After the substitution \(F=e^{-y/2}f\), the kernel \(h=e^{-u/2}1_{[0,\beta)}\) is forced. A midpoint of a \(\beta\)-cell retained by a 01 bit pattern has marginal weight \(1/(4N)\). Multiplying the height by \(4\beta e^{s/2}\) makes its contribution to the mean precisely \((\beta/N)h(y-s)u(s)\). A single bit or a deterministic alternation by cell parity would admit adjacent boxes or create correlations between distant boxes. The two-bit test prevents both defects.

At prime-power shifts the full product average factors since \(j\log p>3\beta\). In the main term the unforced discrepancy is on a diagonal strip. Its area is at most \(6\beta(T+\beta)\), the weight at most 2, and each product difference at most \(32\beta^2H^2\). This gives \(384d\beta^3 H^2(T+\beta)\). The diagonal box charge at each retained point is at most \(16\beta^2 H^2\). These bounds suffice for \(B=32(1+C)dH^2\). The number of midpoint choices can be arbitrarily large in the number model. The product spaces are finite objects, and the shift length argument uses disjoint coordinate sets, so there is no probabilistic independence axiom.

The midpoint error is simultaneous in the observation argument \(y\). Of the mesh intervals at most six meet \(T,y-\beta,y\). On the remaining intervals the integrand is Lipschitz with constant \(L+H\). The resulting uniform estimate works for the finite prime list of any fixed time horizon. To pass to a real horizon one only needs the error \(H|\Delta T|\) in the convolution, so no evaluation beyond the original data is needed.

## The two analytic terms

Four phases kill the constant times linear terms and the terms quadratic in the same phase. With \(x=j\log p\), offsets \(u,v\), and \(r=x-u+v\), the remaining factor is
\[
 dA^2+\tfrac12\Re(a(c^j)e^{-i\gamma r}).
\]
The length in the later start is \((T-r)_+\). Splitting this real part before the Laplace transform gives
\[
 \frac14\left(J(z)+\overline{J(\bar z)}\right),\qquad
 J(z)=K(z+i\gamma)D_a(1/2+z+i\gamma).
\]
Using \(\Re J(z)/2\) here would generally fail to be holomorphic. Likewise taking \(x+u-v\) for the start difference with the same labels would reverse the phase in the unsymmetrized offset calculation. The diagnostic in artin-check.py uses a complex coefficient and nonreal transform argument.

The main term becomes \(4dA^2K(1/2)(e^{T/2}+e^{-T/2}-2)\). After multiplying the transform by \(z^2\), its pole has residue \(dA^2K(1/2)\), precisely the scalar residue. The other would-be interior poles vanish by the zero sum of \(a\). At \(z=0\) the scalar term uses the rational zeta at \(1/2\). Pairing odd and even terms of the alternating series gives an explicit nonzero value there. Even when \(\gamma=0\), the factor \(K(i\gamma)\) is strictly positive.

For the positivity step the integral of \(B(1+T)-V(T)\) against \(e^{-xT}\) need not be known to converge for small \(x>0\). Compute the coefficients at one using the circle of radius \(1/4\) in the convergent half-plane. Each coefficient is a nonnegative moment. The continued analytic function now has a convergent expansion with these coefficients at every \(0<x<1\). Multiplication by \(x^3\) removes the possible boundary pole. The value at zero is \(-K(i\gamma)\Re\sum_c a(c)r_c/2\). All moment identities can be proved on a single table since the absolute tail uses \(4^{m+3}(m+2)!e^{-H_0/4}\) after the common majorant and \(m!\) normalization.

The sign extends from mean zero by the rational zeta order for constants. Apply it to all entries of a unitary matrix \(R(g)\). At fixed \(c,g\) their correlation is \(\operatorname{tr}(R(cg)R(g)^*)=\chi(c)\). This identifies the sum of signs with \(-d\operatorname{res}D_\chi\) and eliminates a need to diagonalize the class residue matrix.

## Twists and finite certificates

For the full image case take \(K=\mathbb Q(E[3])\) and \(M=K(\zeta_q)\). The restriction \(\pi\) has surjective image, regardless of intersection with the cyclotomic field. A fixed coset for the inverse image of a subgroup contributes the original value times the single scalar \(\omega(g)\). On a prime of residue degree \(l\), \(\omega\) at the relative Frobenius is \(\chi(p^l)\), the correct twist by ideal norm. It would be incorrect to use \(\chi(p)\) independently of \(l\). The two inductions have difference the character of the twisted inflated two-dimensional module, so the sum-of-entries argument gives the required sign even without assuming the twist remains irreducible.

A failure record for one twist plus one positive integer box constant implies the existence of a certified violating list. This is a single first-order \(\Pi^0_2\) theorem. In particular, taking the constant after choosing the certificate works in \(I\Sigma_1\). There is no need to choose a whole array of constants indexed by the twist primes. If the interval bound is proved only inside the auxiliary theory, apply it to the chosen field there and conserve the no-failure sentence.

## General record and continuation

The cyclic quotient for a linear character is essential for the full local factors. If the ambient cyclic extension ramifies but the character kills inertia, the prime still contributes. Two reciprocity moduli, each on the faithful quotient and avoiding the other's extra places, give a common character at their minimum. Their common ideal group consists of ideals avoiding both supports. In proving descent, the positive principal multiplier is a unit on the full union, which makes the simultaneous congruences possible. I used the relative-place version of the reciprocity construction given in the proof of b26b:ray.

A qualitative bound of order \(R^2\) in the logarithm of the ray factor would leave a constant error in the degree-two Blaschke estimate. I returned to the theta integrand one step earlier. Keep half the decay \(e^{-a\exp(2\tau/n)}\) for integration and maximize the remaining linear growth minus exponential decay at \(x=\exp(2\tau/n)\) of size \(n(R+1)/a\). The resulting log bound is \(O(R\log R)\). Retaining the harmonic sum in the reciprocal gamma estimate has the same effect.

At each chosen disk, first list only the zeros on that disk. Assign the strip zeros to bands by nearest integer. Bound each band's count by comparison to the top zeta and Jensen applied on one auxiliary circle. The band counts on the original list can be summed without collecting any of those auxiliary circles. The elementary reciprocal square sum is bounded by \(2d+35(17A_0+48(d+1))\). The integer \(2^{16}\) in the record has large slack after normalizing the exponential majorant to base two.

For the signed character test, compatible double cosets count intertwining dimensions entry by entry. A decomposition into algebraic simple summands turns its quadratic test into a sum of squares of integer signed multiplicities. Norm one leaves exactly one signed constituent. Positive degree fixes its sign. The invariant dimension test excludes the trivial representation. This part alone suffices to rule out the original rational record. The stronger entire-continuation interpretation also needs an integral decomposition for the converse. I used AH's permutation character expansion, with the recursive reduction restricted to simple algebraic modules of strictly decreasing group order. An arbitrary complex module from a table is first realized as a sum of algebraic simples by evaluating the Hom spaces from the regular representation. All required ranks are decided by one finite set of nonvanishing tests.

For global analytic names, choosing a cancellation list on every disk at once would be too strong. Instead search at each integer radius for a larger rational circle with certified denominator separation. Local zero listing at this one radius proves termination and the Cauchy coefficient formula. The total evaluation procedure refers only to the separated circles and the original products. The same pointwise approach in the converse zero test chooses a single common radius and rational height before choosing the truncation parameters. The polynomial error is amplified by at most four in the coefficient test on the concentric half-radius, so a strict margin exceeding five times the original error suffices.
