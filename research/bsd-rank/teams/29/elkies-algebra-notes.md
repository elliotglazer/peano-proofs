# Algebraic part of the large trace-zero prime argument

`teams/29/elkies-algebra.tex` is a standalone subsection. The theorem labelled **belka:main** gives the characteristic-zero polynomial and odd-multiplicity implication. It was written for the route in [the supersingular-prime notes](../../working/supersingular-ideas.md). The analytic normalization and all residue-characteristic conclusions are separate.

## Product and normalization

Set \(m=(\ell-1)/2\), \(r=(\ell^2-1)/2\). For odd prime \(\ell\) the affine denominator of \(x([\ell]P)\), normalized by a monic numerator of degree \(\ell^2\), is \(\ell^2g^2\) with \(g\) monic squarefree of degree \(r\). The point at infinity is treated in the parameter \(t=-x/y\). The invariant derivative gives \(t([\ell]P)=\ell t+O(t^5)\), including the vanishing of the low terms needed to compare constants in the full torsion sum. Its nonzero derivative at each point of the kernel gives the double denominator zeros on the \(x\)-line.

For an abscissa root \(U\) the list \(u_i=x([i]P)\), \(1\le i\le m\), consists precisely of the abscissas in the cyclic subgroup off the origin. The normalized quotient has
\[
 X(x)=x+\sum_i\left(\frac{2f'(u_i)}{x-u_i}+\frac{4f(u_i)}{(x-u_i)^2}\right),
 \qquad Y=yX'(x).
\]
Setting \(c_1=\sum_i2f'(u_i)\), \(c_2=\sum_i(2u_i f'(u_i)+4f(u_i))\), the coefficients are \(A-5c_1,B-7c_2\). These constants use the normalization \(y^2=x^3+Ax+B\). The proof checks directly that there is no singular target, by the contradictory orders of \(Y^2\) and the cubic at any preimage of a multiple root.

Computing a resultant over every nonzero torsion point without accounting for repetition would multiply all multiplicities by \(\ell-1\), losing parity information. The abscissa algebra of rank \(r\) over the coefficients gives a determinant with each cyclic subgroup repeated \(m\) times. Extract its **monic \(m\)-th root** before taking the diagonal. This gives \(Q(X,Y)\) with leading coefficient one in \(Y\) and exactly \(\ell+1\) factors. The diagonal convention is \(D(X)=-Q(X,X)\).

Using \(A=3t,B=2t\), \(t=X/(1728-X)\), introduces singularities or denominators at the exceptional invariants. Work first with the two-parameter quotient. Its only divisions, apart from rational constants, use determinants nonzero at every smooth pair. The families \(E_{s,1}\) and \(E_{1,s}\) have invariant of order three at zero and difference from 1728 of order two at zero, respectively. A putative pole would persist after substitution, contradicting the regular two-parameter formula. This proves polynomiality and the product at both exceptional values. The torsion roots lift uniquely there as well. The inverse-branch argument uses only nonexceptional values.

## Double quotient and the parity issue

For a cyclic \(C\), put \(C'=V_C(E[\ell])\). Partitioning the torsion sum by cosets gives \(V_{C'}V_C=V_{E[\ell]}\). Compare the abscissa with \(\ell^2x([\ell]P)\). Translation by \(\ell\)-torsion moves every possible pole to \(O\), and the Laurent expansion cancels even the constant there. The ordinate follows by differentiation. The resulting second curve has coefficients \(\ell^4 A,\ell^6 B\).

A return at the same \(j\) pairs the subgroups at the closed point. One still needs equality of their contributions to the diagonal multiplicity. The repair uses the two-root algebra
\[
 g(U)=0,\qquad g(V)/\prod_{i=1}^m(V-R_i(U))=0.
\]
The second equation is monic of degree \(r-m\). This algebra records exactly the independent abscissas. The coordinates of the double-quotient identities reduce to zero in each smooth split fibre. Rectangular interpolation after clearing denominators gives the identities in the finite free algebra, so they can be evaluated on truncated lifts. This step is essential in the presence of nilpotents. Vanishing at residual points alone would be insufficient.

Let \(n=\operatorname{ord}_\alpha D\) be finite and positive. For every returning subgroup write \(F_C(s)=j(E^*(\alpha+s)/C_s)-\alpha\), in the ring truncated at \(s^{n+1}\). Scaling the first quotient back to the standard family at \(\alpha+F_C(s)\) uses \(d=B'A/(BA')\) on abscissas. The image of the independent abscissa is then the unique lift of a generator abscissa of the dual subgroup at the substituted input. Therefore \(F_{C^\dagger}(F_C(s))=s\). The substitutions have unit linear terms and the orders of \(F_C(s)-s\) and \(F_{C^\dagger}(s)-s\) agree. An odd total order forces a fixed subgroup.

For a fixed subgroup one gets \(\phi^2=\pm[\ell]\) since the only scalings preserving both nonzero short coefficients are signs. The positive choice would give \((d_+-d_-)^2=16\ell\) for the degrees of \(1\pm\phi\), impossible for prime \(\ell\). The degree identity follows by comparing homogeneous products of the two output abscissa pairs with the chord biquadratics. The three biquadratics have no common projective zeros, which rules out hidden cancellation.

## Exact example and author checks

`teams/29/elkies-check.py` uses the local polynomial helpers (`teams/29/check29.py`) and Python's rational arithmetic. The final run verified all 12 specializations for each of \(\ell=3,5,7\), including \(j=0,1728\). For the examples the interpolated bivariate coefficients were integral and symmetric, and the negated diagonals had degrees \(6,10,14\), leading coefficient one and the prescribed congruence modulo \(\ell\). Interpolation at degree \(\ell+1\) in this check is experimental. The polynomiality proof in the subsection uses no such degree assumption.

For \(\ell=3\), \(A=-15,B=22\), \(j=54000\), use \(P=(3,2)\) of order three. The two sums are \(c_1=24,c_2=88\), giving quotient coefficients \((-135,-594)\). With \(c^2=-1/3\), the return abscissa is
\[
 -\tfrac13 \left(x+\frac{24}{x-3}+\frac{16}{(x-3)^2}\right).
\]
Its square under composition was checked by cross-multiplying against \(x([3]P)\) as a rational function of the variable point. The ordinate multiplier for the first map is \(c\) times the derivative of its abscissa. The composed ordinate multiplier is \(-1/3\) times the derivative of the triple abscissa, hence gives the negative triple. The test also checked that \(54000\) is a simple diagonal root. Under \(B=22+s\) the lifted root \(3-3s/4\bmod s^2\) gives first quotient derivatives \(135,918\) for its two coefficients. The resulting derivative of the quotient invariant is the negative of the derivative of the original invariant, as expected for this self-dual branch.

## Dependency review

Following the [independent review](../26/review-next.md), the subsection spells out geometric surjectivity over finite extensions and the invariant-field assertion for the quotient. Translation produces distinct functions \(x(P+T)\), one for each kernel element, since their poles differ. This gives the degree lower bound for the minimal polynomial of \(x\) over the quotient field and then a basis in which invariant elements must be constant polynomials. The final paragraph now also describes the fixed-field prefix inductions and free monic extensions in the primitive-element test. The hypotheses, labels and formulas of the main result are unchanged.

The intended application is the need for arbitrarily large trace-zero primes in `rank.tex`, lines 1148–1158, 43061–43079 and 43323 onward, at the pinned source revision (`SOURCES.md`). The section reuses the elementary chord checks from the rational-points argument (`teams/02/proof.tex`), the multiplication recurrence from the rank endgame (`teams/29/proof.tex`), and the finite adjunction method from the support argument (`teams/27/proof.tex`). Their necessary details are proved again in the subsection so it can be used separately.

All field constructions use a primitive element chosen by a bounded determinant test, factor selection by divisor enumeration and interpolation, and boundedly many single-root adjunctions. The order argument uses \(n+1\) coefficients and no infinite choice. A scan checked the ten labels, their references, delimiters and environments. These are author checks on an informal \(I\Sigma_1\) proof. No formal theorem-prover verification was performed. The subsection leaves integrality via the analytic expansion, the sign of the odd factor, the auxiliary prime and reduction at a finite place to the other parts of the argument.
