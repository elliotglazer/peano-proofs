# Review 6. Uniformity of the higher-dimensional argument

**Version and scope.** I reviewed §§10.1–10.6 of *Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions*, including the coefficient tests and the passage to first-order arithmetic. The SHA-256 of `double.tex` is `6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`. For the transfer I checked the unit-distance specialization of `releases/v1.17.0/lattice.tex`, especially §§3–5, the statement and proof of the uniform implication in §9 of `releases/v1.18.0/hopf.tex`, and AC-1 of `verification/conservation.md` at `public-v1.39.0` (commit `77ed91a7704ac9d0d551cbe6a543cce3830e9b8b`). I take the cited lattice theorem as a mathematical input. This review does not reprove the underlying circle-method estimates, the lower-dimensional constructions or §10.7.

**Assessment.** The one-sided zero count survives the endpoint test, the logarithmic quadrature gives the advertised constant, and the finite conclusions have a uniform arithmetic interpretation. An independent calculation below certifies all twenty scalar inequalities. The main point I would expand before publication is the use of Rolle's theorem a variable number of times in §10.2. A literal induction asserting existence of a list of real witnesses is stronger in form than the induction scheme being invoked. An elementary finite averaging argument below gives precisely the required bound. I also recommend making the sign of the omitted-mode bound explicit. Neither clarification changes a numerical conclusion.

## 1. The Bessel phase and its arithmetic code

Put \(a=(\nu^2-1/4)^{1/2}\) and \(Y=\sqrt{x}J_\nu(x)\). For \(0<x\le1\) the leading term dominates the alternating series for both \(Y\) and \(Y'\). In particular
\[
 Y(1)\ge\left(1-\frac1{4(\nu+1)}\right)\frac{2^{-\nu}}{\nu!}
 >c_\nu,\qquad c_\nu=\frac{1}{2^{\nu+1}\nu!}.
\]
Convexity while positive extends positivity of both quantities through \(a\). Integrating the tangent lower bound over the last \(a^{1/3}\) units before \(a\) gives
\[
 Y'(a)\ge a^{-1/3}Y(a)-\tfrac23Y'(a).
\]
With \(p=(1-a^2/x^2)^{1/2}\), \(x_0=(a^2+a^{4/3})^{1/2}\) and \(p_0=p(x_0)\), the comparison oscillator has initial slope ratio at least \(3/5\). Its phase increment is \(p_0(x_0-a)<1/2\), and \(\tan(1/2)\le4/7<3/5\). The forcing \((p_0^2-p^2)Y\) has a nonnegative cosine kernel up to a putative first zero. Thus \(Y'>0\) through \(x_0>\nu\), ruling out such a zero. In particular \(Y(x_0)>c_\nu\).

In the variable \(w=I_a(x)=\int_a^x p\), put \(t=\sqrt{x^2-a^2}\), \(V=\sqrt pY\) and \(b=a^2/(2t^3)\). Direct differentiation gives
\[
 V_w=Y'/\sqrt p+bV,\qquad
 V_{ww}=-(1+q)V,\qquad
 q=-b_w-b^2=\frac{3a^2}{2t^4}+\frac{5a^4}{4t^6}.
\]
In particular \(q>0\) and \(\int_{w_0}^{w}q\le b(w_0)=1/2\). For a quantitative check that the angle can be computed, use \(p_0>1/(2\nu)\), \(0<b\le1/2\) and
\[
 p_0^2 c_\nu^2\le Y'^2+p^2Y^2
  =p\{(V_w-bV)^2+V^2\}\le2(V_w^2+V^2).
\]
The first inequality follows by differentiation of the middle energy. This is a positive rational lower bound after replacing \(p_0\) by \(1/(2\nu)\). Define the angle by integrating
\[
 p\left(1+q\frac{V^2}{V_w^2+V^2}\right)
\]
in \(x\) from its initial angle in the first quadrant. Differentiating the normalized complex vector verifies this lift. No selection of arguments at later points is needed.

The initial cotangent exceeds \(1/2\), so the initial angle is less than \(\pi/2-1/3\). Integrating \(dw=t^2\,dt/(t^2+a^2)\) to \(t=a^{2/3}\) gives \(w_0\ge1/(3(1+a^{-2/3}))>1/4\). Consequently
\[
 \theta(I_a(s))< I_a(s)+\pi/2-1/12
              < I_\nu(s)+\pi/2\qquad(s\ge x_0).
\]
Indeed \(\partial_a I_a(s)=-\arccos(a/s)\) and \((\pi/2)(\nu-a)<1/12\). The count is the floor of the angle divided by \(\pi\). The floor **includes** a crossing at \(s\), and the strict upper bound still holds there. Before \(x_0\) the count is zero. Nonvanishing of the energy also shows that every counted zero is simple.

For uniformity take any integer upper bound on the interval in question. At derivative order \(j\), after index \(l\ge j\) the absolute term ratio for the differentiated Bessel series on \([0,H]\) is bounded by \(3^jH^2/(4(l+1)^2)\) using the coefficient majorants at \(H\). This supplies an arithmetic cutoff and a geometric tail. All remaining operations on \([x_0,2\nu]\) have bounded denominators by the energy estimate. For each candidate index \(i\), test \(i\pi\le\theta(I_a(2\nu))\) by the order relation on Cauchy codes. A single arithmetic predicate on \(i\) and rational mesh positions describes the lower cuts of every crossing. The angle increases in \(x\) with slope at least \(1/(2\nu)\). Thus one obtains one table of approximations to all the \(j_i\), with no recursion through previously computed zeros. Equality of computable reals need not be algorithmically decidable for this argument in \(\mathsf{ACA}_0\).

## 2. The quadrature and the movement of the roots

At a midpoint node the product is zero, so no real code for \(-\infty\) is needed. Otherwise the scaled singularity can be placed at \(h\in[0,1/2)\) after reflection. Extending to opposite pairs of cells increases the error since every added cell is an interval of concavity, including the improper endpoint case at \(h=0\). Relative to the error at zero the inner pair loses at least \(4h^2\), while all other pairs together gain at most
\[
 \int_1^\infty\frac{h^2}{t^2-h^2}\,dt\le\tfrac43h^2 .
\]
At zero the inner pair contributes \(2(1-\ln 2)\), the other pairs at most \(2\sum_{j\ge1}1/(24j^2)<1/6\). This proves the strict \(5/6\) bound, also when the nearest integer is an endpoint.

One can obtain the density without a change of order involving a singular integrand. For \(t>0\) set \(G(v)=v\arccos(v)-\sqrt{1-v^2}\). Then
\[
 1-F(t)=\frac{G(\min(2t,1))-G(t)}{\pi t}.
\]
Differentiation gives the stated density \(w\). Near zero rationalize its central formula to \(3/(\pi(\sqrt{1-t^2}+\sqrt{1-4t^2}))\). On the entire interval \(w(t)\ge\sqrt{1-|t|}/4\). The middle half of any subinterval of length \(h\) lies at distance at least \(h/4\) from either endpoint of \([-1,1]\). Its mass is therefore at least \(h^{3/2}/16\), giving a uniform inverse modulus for the quantiles, even at the ends. All quantile lower cuts again use a single arithmetic predicate.

The bound \(w\le9/8\) gives truncation error at most \(9\delta/4\) for the logarithmic potential. Each constituent arcsine law assigns at most \(8\sqrt r\) to an interval of length \(2r\), by scaling to \([-1,1]\) and bounding each half by the endpoint integral. Hence the corresponding error is at most \(16\sqrt\delta\), uniformly in the mixture parameter. One can first compare continuous truncated integrals, then use these bounds. The sine factorization works at the extreme point \(x=1/2,\ u=2\) as well. It gives the potential \(1-3\ln 2\).

For \(g(t)=(F(t)-F(x))/(t-x)\) the integral \(\int_0^1 w(x+v(t-x))\,dv\) handles the apparent singularity. The outer tail mass is \(\sqrt3/\pi-1/3>3/14\), giving \(g\ge3/7\) by the monotonicity of each tail. On the negative half \(g\le3/4\), since the average from zero to \(r\) has this bound on each of the three ranges in §10.3. On the other half use \(9/8\). The sign test for \(g'\) has numerator with derivative \((t-x)w'(t)\). On the two negative pieces this gives at most one peak and then one trough. On the positive half there is at most one further peak. This proves the finite-partition bound
\[
 \sum |\Delta\ln g|\le2\ln\frac{3/4}{3/7}
                 +2\ln\frac{9/8}{3/7}=2\ln(147/32).
\]
Only this bound on finite partitions is needed. Applying it after the increasing inverse change of variable costs half the variation in the midpoint sum. There is no need to construct a supremum over partitions or to differentiate the inverse at an endpoint.

At every counted zero \(j_i\le2\nu\) the strict count gives
\[
 i-\tfrac12<\nu(1-F(\nu/j_i)),\qquad r_i>\nu/j_i.
\]
There are fewer than \(m=(\nu-1)/2\) such zeros. The moved roots contribute exactly the required sign switches on \(0<s<2\nu\). Any extra roots capped at \(1/2\) only vanish at the right endpoint. For \(x=\nu/s\le1/2\) a changed \(r_i\) satisfies \(r_i\ge b_i\ge1/2\), so the absolute product can only decrease. The central node supplies \(x^{\nu-2m}=x\). Deleting radius \(1/\sqrt\nu\) about the stationary point costs \(2/\sqrt\nu\) in the integral for \(\pi J_\nu\). Both exterior intervals together cost at most \(8\sqrt\nu/s\). This yields \(|J_\nu|\le2/\sqrt\nu\) and the constant \(2e^{11/6}(147/32)<60\). Thus at \(k=2^{2\nu-6}\) the product \(kB\) is exactly \(15/16\).

## 3. A choice issue in the line estimate

The following expansion of §10.2 would make the uniformity claim easier to audit. For fixed \(v\), the occupied times on a segment are a finite union of intervals, up to endpoints. On the period box one can sort the affine times at which each nonconstant coordinate crosses a grid face. The number is bounded in terms of the mesh, the dimension, the period and \(r\). Constant coordinates use the half-open convention. On each piece of this finite polyhedral partition the occupied length is affine. The strict cutoff defining the bad set is therefore integrable, even if equality holds on an entire piece. The argument bounding its measure by \(\alpha\) only integrates in the starting point and the segment parameter for a fixed \(v\).

For a good point write \(H(t)=h(x+tv)\), with \(A=A(x)\) as in the paper. For any \(\varepsilon>0\) choose rational interior occupied times satisfying
\[
 |H(t_i)|<2A/\alpha+\varepsilon,\qquad
 |t_i-t_j|>\sigma=\alpha r/(4(\ell+1)).
\]
After at most \(\ell\) choices more than \(\alpha r/2\) occupied length remains outside the closed exclusions. If no rational interior point there worked, continuity would contradict the defining integral of \(A\). The choices can thus be made by finite searches with a common arithmetic predicate. The slack covers \(A=0\) and avoids counting the zeros of a trigonometric polynomial restricted to a real line.

The classical proof next iterates Rolle's theorem. In a uniform proof, induction on the existence of arrays of intermediate reals would involve bound set quantifiers. The following replacement uses only finite sums and a limit of real numbers with explicit approximants. For distinct nodes put
\[
 [t_0,\ldots,t_\ell]H=\sum_{i=0}^{\ell}
 \frac{H(t_i)}{\prod_{j\ne i}(t_i-t_j)} .
\]
Average \(H^{(\ell)}(\sum b_it_i/N)\) over nonnegative integer tuples with \(\sum b_i=N\), all equally weighted. The limit is \(\ell![t_0,\ldots,t_\ell]H\). To see this, for \(\sum a_i=n\) the geometric series gives
\[
 \sum_{\sum b_i=N}\prod_i\binom{b_i}{a_i}=\binom{N+\ell}{n+\ell}.
\]
Consequently the mean of \(\prod_i(b_i/N)^{a_i}\) tends to \(\ell!\prod_i a_i!/(n+\ell)!\) by expanding powers in falling factorials. For \(H(t)=t^{n+\ell}\) the claimed limit is therefore \(\ell!\sum_{\sum a_i=n}\prod_i t_i^{a_i}\), exactly the divided-difference value times \(\ell!\) by expanding \(\prod_i(1-t_i z)^{-1}\). Lower degrees give zero. These calculations are finite polynomial identities followed by limits of rational functions of \(N\). A trigonometric polynomial on the segment is approximated with its derivatives through order \(\ell\) by its exponential series, with a geometric tail after a computable cutoff. The node separation bounds the error in the divided difference, so the identity follows for \(H\).

Every argument in the finite mean lies in \([0,r]\). Hence, after sorting the nodes,
\[
 |H^{(\ell)}(0)|
 \le (2/\sigma)^\ell(2A/\alpha+\varepsilon)
     +\int_0^r |H^{(\ell+1)}(t)|\,dt .
\]
Here the \(i\)-th denominator has magnitude at least \(\sigma^\ell i!(\ell-i)!\). Letting \(\varepsilon\) decrease to zero gives exactly the line estimate after integration. No chosen node occurs in the bound being integrated. In particular there is no measurable selection over starting points or directions.

**Fourier passage.** For the class indicator the squared translation error is bounded by \(p\sum|z_i|\). At period \(T\), outside coordinate distance \(h\le T/2\) from zero the normalized Fejér kernel of order \(n\) is bounded by \(T^2/(4nh^2)\) with respect to probability measure. A union bound on the coordinates gives an explicit product-kernel cutoff. The finite projection containing its frequencies has no larger error. Averaging translates, also with a factor \(v\cdot u\) of modulus at most one in §10.5, preserves the error bound. Thus finite Parseval calculations suffice. The powers \(2m+1=\nu\) in §10.2 and \(j+1\le\beta+\gamma\) in §10.5 cover the extra derivative. In the second case of §10.5, the small band is chosen from the Fourier masses of \(X\) alone. All candidates are finite sums, and a single band works for all \(v,j\).

**Sign detail.** The operator lemma in §10.2 does not state \(B\ge0\) explicitly. Using zero as the multiplier of an omitted mode needs this inequality. One may replace \(B\) by \(\max(B,0)\) immediately, preserving \(kB\le15/16\). It also follows from the stated hypotheses, since \(\deg P(s^2)\le\nu-1\) and \(|J_\nu|\le1\) imply \(P(s^2)\phi(s)\to0\). The resulting lower bound is \(\rho^2-B(\rho-\rho^2)\ge\rho^2/16\). The two costs under \(\eta\le2^{-6D^2}\) are at most \(2^{-D^2+6D+3}\) and \(2^{1-5D/2}\), each strictly below \(2^{-2D-5}\) for \(D\ge16\).

## 4. The arithmetic conclusion and its scope

The unit-distance specialization of the lattice theorem has \(b=B=1\). At level \(\ell\), there are exactly \(\lfloor(M-1)/H_\ell\rfloor\) multiples in the update range, so the final denominator is precisely \(Q\) in §10.4. The box radius is \(2^{67}D^2u^5Q\). Only the comparison **from a finite labelling to periodic tables** is needed. In §4 of the lattice paper the choice of grid and translated origin in the finite box has finite support. Apply the agreement lower bound to every resulting table, then take its finite average. The comparison error is at most \(1/(32u)\), giving \(m_k\ge31/(32u)>0\). This route dispenses with the infimum over all tables and with any attainment claim. The comparison uses characters of a finite quotient. For the separate cut calculation in §10.5, the rotation average can use the Gaussian frame construction of §5 of the lattice paper. The probability of any residual length below \(\epsilon\) is at most \(2d\epsilon\), and the translated pair correlations are continuous by the crossing bound above. These estimates reduce the rotation integral to bounded calculations in finitely many coordinates.

For the exponential conclusion put \(D=4\lfloor d/4\rfloor\), \(u=2^{6D^2}\), \(k=2^{D-8}\). Then \(k\ge2^{d-11}\) and \(DL<D2^{27+6D^2}<2^{7d^2}\). A first-order sentence universally quantifies \(d\ge16\) and asserts existence of an integer denominator, a coded list of distinct integer \(d\)-vectors within the stated bounds, and a proper \((k+1)\)-labelling, with every \(k\)-labelling failing. Adjacency is the integer test \(\sum_i(x_i-y_i)^2=Q^2\). Deletion to an inclusion-minimal obstruction followed by reinsertion proves the exact chromatic number. No real parameter survives. The twenty fixed statements have the same coding.

AC-1 applies to this single numerical universal closure. I checked its forcing argument in particular at the implication and generalization steps. For an arithmetical implication one extends a condition \(p\) by the translated antecedent. For a universal number quantifier a fresh constant gives generalization. With arithmetical formulas as set names, comprehension has a witness by substitution and every allowed induction instance translates to PA induction. Classical reductio in that argument relies on the stated stability induction on formulas. This is a syntactic conservation argument in the metatheory. The analysis above supplies the needed uniform operations before invoking it. No claim of a machine-checked derivation is intended.

For the opening matrix implication, rational data and isolated algebraic coordinates also permit an arithmetic formulation. One may test the closed quadratic inequalities on positive rational frequencies, rational vectors of sum zero and rational simplex points, using continuity and Cauchy approximations. An arbitrary-real coefficient version of the derivative proposition would still have set parameters. The unconditional rational graph assertions are the conclusions to which conservation applies here.

## 5. Independent numerical certificate

The accompanying `06-series.py` uses the rational data alone. It neither imports the supplied verifier nor uses its enclosures. For reproduction, run from the review directory with the path to the supplementary JSON file as argument.

```text
python -I -B -X utf8 06-series.py path/to/notes/coefficients.json
```

The run used CPython 3.12.14 with assertions enabled, exit status 0. The SHA-256 of the JSON input is `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c`. The following details explain the independent error certificate.

1. **Basis conversion.** Divide the coefficient of \(s^{2i}\) by the corresponding nonzero coefficient in \(\phi_d\). Write \((x)_{\underline r}\) for a falling factorial and \(\lambda=d/2-1\). The ratios for the target even and odd terms with indices \(2r,2r+1\) are
   \[
   U_r(i)=(-4)^r(i)_{\underline r}(i+\lambda)_{\underline r},
   \qquad 2(i-r)U_r(i).
   \]
   The input ratios are \((-2/\lambda)^j(i)_{\underline j}\) for \(h_j\) and \((\lambda+i)_{\underline j}/(\lambda)_{\underline j}\) for \(\phi_{d-2j}\). These are polynomials in \(i\) of degree at most \(m\). Matching at \(i=0,\ldots,m\) is an exact identity test since the target basis has one polynomial of each degree. The checker accumulates the full ordered cut sums, tests integrality of the site numerators and cut labels, and checks all rational side conditions in §10.5.

2. **Fresh endpoint data.** For \(f_q(s)=\phi_d(\sqrt q\,s)\) at each positive integer \(c\), put \(H=\lfloor c\sqrt q/2\rfloor+1\), \(U=2^{288}\). Evaluate the series in dimensions \(d,d+2\) by backwards Horner arithmetic through index \(3H+176\) at scale \(U2^{3H+24}\). The absolute term ratio is at most \(H^2/j^2\) at step \(j\). The first omitted term at \(L=3H+177\) is at most \((eH/L)^{2L}<e^{-352}\), and the remaining alternating tail is bounded by this term. Rounding adds at most \(e^{2H}/(U2^{3H+24})\) by summing the products of successive ratios. The identity \(f_q'(c)=-qc\,\phi_{d+2}(\sqrt q\,c)/d\) costs a factor below \(2^{11}\). After reducing to scale \(U\), errors of two integer units cover both values. At zero use the exact data.

3. **Taylor enclosure.** Compute derivatives \(v_j=f_q^{(j)}(c)\) through order 64 using
   \[
   c v_{j+2}=-(j+d-1)v_{j+1}-q(cv_j+jv_{j-1}),
   \]
   with the last term zero for \(j=0\). At zero use \(v_{j+2}=-q(j+1)v_j/(j+d)\). Each division is rounded down. Error bounds use the absolute coefficients with upward rounding and one unit for the division. Convert to ordinary Taylor coefficients by dividing by \(j!\) and include their rounding errors. Since \(|f_q^{(j)}|\le2^j\) by the sphere integral, the common Taylor remainder for value and derivative on one unit interval is at most \(2^{65}/64!\). Deduct these errors multiplied by the absolute weights and by \((c+1)^j\) where applicable. No error is propagated across successive unit intervals.

4. **Polynomial positivity.** For coefficients \(b_j\) let \(S_i=\sum_{j\le i}b_j\). On \([0,1]\),
   \[
   \sum_{j=0}^n b_j t^j=(1-t)\sum_{i<n} S_i t^i+S_n t^n.
   \]
   Nonnegative prefix sums suffice. Otherwise bisect and apply the same criterion to both rescaled polynomials, using exact integer shifts. On the infinite tail use the decreasing energy from §10.6 with fresh values and derivatives at the printed \(T\), upper square roots by integer square root plus one, and check the squared polynomial by the same prefix criterion after verifying \(Z>0\). The subdivision depths here concern this different sufficient test.

The run produced the following results. Each depth is the maximum number of nested bisections in a single branch.

```text
d K T max_segment_depth tail_depth
5 24 32 3 0
6 54 64 4 0
7 110 304 5 0
8 180 32 5 0
9 357 56 5 0
10 756 432 5 0
11 1501 928 5 0
12 2819 512 5 0
13 5616 472 9 0
14 13123 968 6 0
15 24547 704 6 0
16 44827 672 5 0
17 86558 1120 10 0
18 180289 424 7 2
19 340061 96 11 4
20 696407 248 7 0
21 1485502 1416 11 0
22 3042087 624 8 2
23 5790982 392 8 2
24 10515016 112 12 4
PASS 9608 segments, 20 tails
```

Finally \(E=2^{134}\) suffices by \(k<2^{24}\), \(M=2^{54}\), \(U=2\), \(\delta\ge2^{-52}\) in the proposition's notation. The first case gives \(\log_2 u\le9852\) for even dimensions and at most \(5008\) for 7 and 11. In the other cases \(\log_2 u<2^{9822}\). Since \(dL_0<2^{32}u\), these establish both printed size bounds. All loops above have integer cutoffs or a bounded subdivision depth, so a finite accepted calculation supplies arithmetic evidence for the inequalities. It does not require a correctness axiom for a numerical library.

**Conclusion.** Subject to the cited lattice transfer, I find no obstruction to the rational graph conclusions in PA. I recommend adding the uniform line-interpolation argument and the one-sentence sign clarification before publication.
