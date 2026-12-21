# Ordinary prices, the two linear factors and the residual sign

The proofs are in [prices.tex](prices.tex), [records.tex](records.tex) and [boxes.tex](boxes.tex). These notes give the mathematical choices behind the calculations, including alternatives that do not suffice. I use \(I=\mathrm I\Sigma_1\) for the first-order theory and \(T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2\) with set parameters for the analytic constructions.

## The one-sided bound needed for ordinary means

Take the ordinary violation \(z_i\) to be geometric price minus local price summed over the specified places, less the archimedean allowance. A first approach to simultaneous comparison would make a fine net of every possible value of the violation vector and separate its convex hull from the negative orthant. The concern in weak arithmetic is a repeated choice of actual members of the net on enlarging fields. A less restrictive argument starts with just the lower bounds \(z_i\ge-L_i\) from the ordinary local upper rule. Normalizing positions and taking a product realizes every nonnegative rational normal in the ordinary inequality.

For a probability vector \(a\) choose \(r_i=\lceil Qa_i\rceil\). On the witness for that product the estimate is
\[
 a\cdot z\le Q^{-1}r\cdot z+Q^{-1}\sum L_i .
\]
Rounding down could cost an uncontrolled positive entry. For example, with \(Q=4,\ a=(1/8,7/8)\), the downward normal is \((0,3)\). The vector \((10^9,0)\) costs zero at that normal and more than \(10^8\) at \(a\), even with both lower bounds zero. The extra mass of the upward normal is harmless. After clearing the charges, the tensor power on the \(i\)-th normalized demand can be bounded by \(MQ\lambda_i\) on every field extension. The compact product of row diagrams has distinct coordinates for different normals and only one fixed geometric price. The finite rational alternative then yields a mixture supported on at most \(m+1\) tuples for \(m\) tests. The displayed bound on \(Q\) is independent of upper bounds on the violations, although closed coordinates still need their individual bounds.

The conditioning in this argument matters. If ordinary demands use two scales on a base field and are compared with a demand on an extension, at a base place \(v\) choose \((r,w)\) with probability \(\lambda_r n_w/n_v\), \(w\mid v\). This index supplies the price and place for every scale and the whole family of local comparisons there. Choosing the lift of the first factor that maximizes one price, followed by a separately chosen lift of the second, could violate a single identity with a shared coefficient. A maximizing lift, when used to prove extension of the closed diagram, applies to the entire tensor at that normal. No maximization of individual components is used.

An arbitrary local instruction after averaging is not automatically an ordinary comparison. All requests requiring a global inequality have to be placed in the finite menu before the mixture. This is why the proof uses the full tree at AH1 12435–12459, the geometric choice at 4031–4043 and the prefix corrections at 3000–3131. The subsequent deformation and local gate estimates are valid on each existing member of the list. In particular the last transfer at 2637–2640 could suggest a backward dependence on the product comparison. The precise sufficient direction is already in AH1 16828–16842. At the last spliced tap, the integral body \(U\) and the subtracted seed \(a\) agree on the two sides. Thus
\[
                    P_{\lambda,v}(U)-a\le H(U)-a.
\]
After cancellation of the independent difference windows and the zero input costs, any positive-side lower bound carries to the geometric side. No estimate on the absolute difference of those two prices is needed here. The polynomial product inequality uses the full ordinary means separately. A later deletion of small mass is justified on bounded adjusted variables only.

## How much of the analytic assertion is needed

A failure of \(\mathcal A(Z)\) includes a literal AH record in the prescribed presentation. It is insufficient to observe that two quotient factors have the same possible real part of a zero. A denominator zero can have larger multiplicity. Conversely, the MI proof that the absence of records excludes a pole must find simultaneous strict tests, including if the numerator does not vanish at all. The explicit construction in [records.tex](records.tex) first fixes the two leading coefficients and one radius, then controls translation of the entire series before approximating the shifted coefficients.

One convenient estimate is the weighted sum
\[
       \sum_{j\ge1}\frac{2H}{R^j}\big((r+\delta)^j-r^j\big)
                    \le 8H\delta/R .
\]
It works for variable orders and controls both the loss of the maximum norm of the leading coefficient and the increase in the coordinate sum norm of all other coefficients. The disk error on twice the test radius subsequently costs at most \(4E_i\) in this weighted norm. The additional \(E_i\) in AH's own test must still be paid. The precision choices in the proposition allow both costs. The radius is obtained in \(T\) from a single pair of analytic names. The purely numerical part of the construction thereafter uses the same field ordering and the same \(d\)-th roots of unity as AH. No new predicate with relaxed tolerance is substituted for the record.

The following distinction also simplifies the transfer. For a first-order counterexample to the residual implication, the field and character identification traces can be carried as part of the counterexample. Disproving the existence of that numerical trace in \(T\) needs only conservation of a universal first-order sentence. If a numerical list witnessing another failure must be returned, the statement is \(\forall b\exists w\) with a primitive recursive test and uses the \(\Pi^0_2\) version. Neither assertion quantifies over the existence of an entire analytic name in the smaller theory.

## Constructing the smaller family of masks

The product estimate contains pair correlations. At shift larger than \(3\beta\), two contributing starts are in disjoint, nonadjacent cells. In the original full product space one may use independent midpoints, bits and acceptances at every label and every cell. Only two-cell laws are needed. The following reductions are independent.

1. Use one random linear functional on the vectors \((1,v_j)\), where all \(v_j\) are different and all adjacent sums \(v_j+v_{j+1}\) are different. Then two disjoint edges yield independent uniform bit pairs. Arbitrary four columns need not be independent. Plain consecutive binary words fail, since \(0+1=2+3\) in binary vector addition. Avoiding earlier vertices and the translates of earlier edge differences costs at most \(2j+1\) exclusions at step \(j+1\).
2. Use one binary Toeplitz matrix and an offset on the binary cell indices. For two distinct indices the first nonzero bit of their difference gives a triangular system with one freely prescribed output difference per row. The independent offset fixes either output without further loss.
3. For a fixed label and cell allocate integer bins by the floors of cumulative acceptance weights. At a fixed evaluation point \(y\), the admissible starts in that cell form one consecutive range. The resulting coverage probability has an error bounded by one bin for the whole range. Rounding each separate weight down would fail for the list of \(E\) weights all equal to \(1/2\). It would occupy no bins, losing total weight \(E/2\), while the cumulative rule allocates \(\lfloor E/2\rfloor\). If one needs a common midpoint across labels, use two blocks of output bits as in the separate remark.
4. The shifted coarse starts are a subgrid of the prescribed \(2^{8m}\) grid. On this subgrid one phase \(\omega\) approximates the unit frequency at increment \(1/(16E)\). The residual shift \(1/(16D)\) costs at most \(|\gamma|/(16D)\), which is harmless since the final linear upper bound may depend on \(\gamma\). This permits the mask family to be specified before \(\gamma\) is known.
5. A crude cutoff summing every prime contribution by the largest possible weight would obscure the size of the mesh. In transformed variables the actual prime term contains \(p^{-j/2}\). Summing distinct powers gives \(2Y e^{Y/2}\) for the logarithmically weighted total up to support length \(Y\). With \(E=2^{\lceil m/8\rceil}\), \(Y=(m+1)/8\), we have \(Y e^{Y/2}/E\le 7\). The resulting first-moment error after the quadratic comparison is only linear in the support length. The band discrepancy of the product term has the same order.

For each \(m\) the smaller count is \(512m^3(E+1)E^4\), or \(512m^3(E+1)E^6\) with common starts. The number of labels represented in one mask and the cost of the graph evaluation still depend on the field. The mask count describes a sufficient family for the sign argument. The size \(m\) is unbounded in the numerical implication.

## The finite extraction and its sign

At a point of excess denominator order, the four-phase average gives \(a(c)=d\Phi(c)/2\) for the residual pair. Thus the normalized transform has
\[
 G_*(0)=\frac d4 K(i\gamma)(n_6-n_4)<0.
\]
The factor \(1/4\) uses the unnormalized character. For a general signed irreducible character of dimension \(n\) the normalized class function \(\psi/n\) instead gives \(d/(2n^3)\) as the prefactor. A reflection of the argument as well as conjugation of the value is necessary in the term \(J^\#\). Taking the real part before applying the complex Taylor formula would not give an analytic function of the argument.

In [boxes.tex](boxes.tex), a common small radius, an upper bound there and a bound on one circle centered at one give a positive integer \(N\) such that one of the first \(N\) Taylor coefficients is strictly negative. Truncating its moment at the displayed \(H_0\) gives a strict failure at some \(0<t\le H_0\). Hence only \(m\le 8H_0\) need be used in that calculation in \(T\). This last bound depends on analytic witnesses including the small radius of the germ. It is not a primitive recursive bound on possible counterexample sizes as a function of the original elliptic equation. The quarter-unit tolerance is for the final numerical box evaluation. It does not constrain the analytic precision of AH's proposed pole certificate.
