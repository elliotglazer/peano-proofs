# Joint evaluation, research notes

These calculations concern the mixed-family proposition cited in the rank paper as I.9.14. The published source's internal label is st:9.7. There are three different tasks hidden in “evaluate the same diagram.”

1. One must construct the maps at the mixed widths and keep the commutation relations.
2. One must compare the lengths of solution projections, including reductions.
3. One needs degree and subspace bounds on the same objects, with all repetitions of an auxiliary direction evaluated at the same vector.

Exact identities in the first task, approximate numerical answers in the second and one-sided inequalities in the third can be proved by different arguments. Replacing all three by a generic dimension count would lose the integral outputs of the rank proof.

## Why the image presentation needs a proof

A possible first definition on the tower is to choose two diagonal sums and a presentation

\[
          P\xrightarrow b L\xrightarrow a T,\qquad
             Z_L=\operatorname{im} F(ab).
\]

For \(u:L\to M\), the natural candidate is the matrix \(F(a_M u b_L)\) applied to a lift through \(F(a_L b_L)\). Factorization of an ordinary sheaf map through the row \(b_M\) is only local, so a proof by factoring all the corresponding global matrices in the section algebra would be wrong. Equivalently the equations at the many affine charts have to be compared before applying \(F\).

The useful fact is that the local splittings only have powers of the face products as denominators. Rationally diagonalize the form of a face product with the row of a specified pencil as first axis. On this axis, for a generating pencil of degree \(h\), the map into degree \(d\) has rank \(2(d-h)-(d-2h)=d\) when \(d>2h\). A linear solution at any one common level can be pulled back. This produces an explicit identity \(su+tv=f_\alpha^n\) and thus a local contracting homotopy. No uniform effectiveness result for arbitrary ample bundles is required.

Tensor the elementary presentations after splitting the positive difference into tiny square steps. A row at width \(S\) is a grid sum. Higher rows have widths \(S-\sum H_i\) and can leave the positive domain. Only the first \(r+1\) matter on \(r\) axes. For these rows choose each marker decrement at most \(\lambda I/(2r)\) with \(S_{\rm marker}=\lambda I\). The same construction is needed recursively for the non-grid summands to bounded depth. Positivity is checked anew at each call.

The first attempted Čech argument used the same denominator power on each face and all maps at the same stage. It failed because the splittings on adjacent faces agree on the quotient line but can differ by a kernel term. Giving every map an extra stage, and projecting and lifting at the receiving face, fixes composition. The contraction then satisfies \(bc+cb=\tau^2\). It need not commute with the vertical differential. For a cycle \(x\), use \(y_1=c x,\ y_{j+1}=c\partial y_j\). At the highest degree the last entry is a cycle. Eliminate in reverse order using a boundary for the translated higher cycle, adding \(2+w_{q+j}\) transitions at each correction. The result is

\[
         w_q=4+\sum_{t=q+1}^r(2+w_t)=6\cdot2^{r-q}-2 .
\]

This bound makes the use of a colimit inessential for the stated list of lines. The last part of the mixed-pencil proof has its own uses of \(w_0\), so a total stage bound must leave room for them too.

## A smaller-width test with no numerical loss

For common \(B,C\), subtract

\[
                R=\begin{pmatrix}\delta I&B\\B^t&B^t B/\delta\end{pmatrix}
\]

simultaneously at every vertex. Every diagram arrow commutes with the resulting family of shortenings, and that family is jointly monic. This proves transfer of implications with a positive primitive premise and a conclusion consisting of equations. Each premise witness can be pushed forward. The zero conclusion is pulled back by monicity.

The direction of the implication matters. Over a field let \(X=Y=F\) with map \(f=1\), and take the subdiagram \(X'=0,Y'=Y\). The solvability of \(f x=y\) for every \(y\) is lost. The small-width method by itself cannot prove an image inclusion with an existential conclusion.

For the last rank argument it suffices to replace the existential conclusion by two equations. With \(N\) the pencil row following \(M\), check

\[
     b\in J\ \Longrightarrow NH(0,b)=0,\qquad
     b\in J,\ H(0,b)=0\ \Longrightarrow b=0 .
\]

Both descend. Koszul exactness gives the desired factorization through \(M\). This is particularly useful if the rank of the chosen subspace is much smaller than any earlier tolerance. At finite lattice scale the determinant cost of this lift is still required. Multiplying a primitive generating column by \(p^m\) preserves its generic image and can make the inverse cost \(m\log p\) per dimension. Degree additivity of the ambient terms cannot exclude this phenomenon. One must use the original fixed pencil with its bounded local solution loss or account explicitly for the scalar.

## Comparing lengths

Finite symmetric concavity with error gives

\[
        |F_1-F_0|\le F_0/N + N\sigma .
\]

Starting at the split diagram is essential because one has an initial bound there. For each row \(b_i\) of \(B\) insert \((e_i/n,n b_i)^2-(e_i/n,0)^2\). Choose \(n^2>N\max\operatorname{tr}(A^{-1})\). This corrects all cross terms without changing the final marker part. Remove the accidental pure auxiliary term by signed square steps, which are unrestricted. At each step use the symmetric progression at its actual current width. The multiplier stays the same, even for arrows whose sections depend on the final coordinate level. For length tolerance \(\eta\), the conditions \(N\ge 2L,\ N\ge4LU/\eta,\ \sigma\le\eta/(4LN)\) suffice for fewer than \(L\) changes from a value at most \(U\).

One projection requires four numbers. For a system \(T\) on \(V\) write \(V_0\) for the subspace with retained coordinates set equal to zero. The answer is
\(\ell(V)-\ell(\operatorname{im}T)-\ell(V_0)+\ell(\operatorname{im}T|_{V_0})\).
To test inclusion compare the premise to its intersection with the conclusion. This costs eight image tolerances. The formula on a nonintegral reduction uses relations and two more domain and two more indeterminacy terms. A single evaluation of a sector only detects its own measured defect.

For an actual metrized system another proof uses local exterior norms. Let the horizontal rows of the generic pencil diagram be \(u,v\) and \(w,z\), and let its vertical arrows be \(a,B,c\), with \(B=b\oplus b\). At each place split by
\(S=(u,v^\dagger),\ T=(w^\dagger,z)^t\)
where the dagger gives solutions in a local complement. Then \(TBS\) is upper triangular with diagonal \(a,c\). For
\(\Phi_t(A)=\sum_i(t+\log s_i(A))_+\)
the exterior component of bidegree \((i,h)\) has norm at least the corresponding product in the two diagonal blocks. Thus
\(\Phi_t(a)+\Phi_t(c)\le 2\Phi_t(b)+c^+(S)+c^+(T)\),
with all quantities in matching units. Truncating at zero costs at most \(c^+(B)\). Five local error allowances suffice. This proof works at infinity as well. In a Euclidean test with hidden variables, minimization of the ellipsoid's quadratic form gives a Schur complement. Its determinant is the ratio of the two full determinants and gives the same four-term rule to an explicit rounding error.

## Obtaining the degree law with a finite list

Separate affinity alone does not imply that \(p(W)\) is linear. Even on a two-dimensional diagonal, an undetected \(a b\) term is possible. For an unrestricted word, neutrality at zero and the pencil allow a cover of \(F(tI)\) by copies at zero and an embedding of \(F(-tI)\) into copies there.

A bound \(H\) on the binary diagonal gives two-sided bounds \(2^d(2t+1)^dH\) on the box and the appropriate one-sided bounds beyond it. To make \(\Delta_Sp(X)\ge-1\), move far in the negative \(S\) direction and use the upper bound. To make the mixed difference with \(T\) tiny, use this lower bound at \(X\pm NT\) with their own larger boxes. The function in the \(T\) parameter is affine, so its slope is tiny. The initial attempt to choose \(N\) from the possibly unknown \(H\) was circular. Divide for the proof by the actual maximum of one and the binary values. Running the mixed difference argument with bound one determines its tests independently of this maximum. Multiplying back adds at most \(H/4\) to the telescoping bound for the binary diagonal. It can be absorbed using only one-coordinate measurements.

To control subspaces at \(W\), tensor with the value at \(-W\). For paired rows \(x,y\) of the two copies, use
\[
 (1+e^{-1})(x-y)^2+e y^2 - (x^2-y^2)
                = e^{-1}(x-(1+e)y)^2 .
\]
Reverse the rows for negative coefficients. The left positive expression has degree predicted by \(e\) times the sum of the individual row energies with absolute weights. It receives a column from the tensor product and a covering from sums at zero. This gives a bound on every subobject of the tensor product by the whole degree of those covering targets. It gives the desired one-word upper slope after dividing by the rank of \(F(-W)\). The off-diagonal Gram on the double is indispensable. If the two unit rows had been independently orthogonal, the term \((x-y)^2/e\) would instead have energy \(2/e\).

For the mixed degree choose \(U=B^t A^{-1}B\) and the split start \((A/2)\oplus(C-2U)\). The difference has rank \(m\) and is positive. Use each half of each square summand twice to keep the reflected marker block above \(A/4\).

At a table entry the split target \((A/(T+1))\oplus(S_X-U/T)\) has slope within \(g(U)/T\) from above. The number of copies in the embedding affects the needed additive error. For the predicted degree, the formula using the bordered determinant makes the defect affine on each square progression. Reflection replaces a lower bound by a two-sided estimate with loss exponential only in the path length.

## A zero-energy pencil can be reversed without a good global inverse

For \(L\) different combinations of a pencil, the product of the other \(L-1\) entries kills the other kernels and is injective on the chosen kernel. This proves directness simultaneously at a finite list of vertices. Thus a single combination has kernel rank sum at most the total rank divided by \(L\). If one has a rank quantum fixed independently of adding these shifts, this can give injectivity. A bound of order \(1/K^m\) known only after constructing the scale is inadequate for that argument.

Here is a reason to avoid trying to make the relative error small on every later cut. On \(F^L\) take the diagonal pencil with entries \(s=\operatorname{diag}(-1,\ldots,-L)\), \(t=I\). Use the same matrices at every shift. The pencil sequences are exact. For the candidates \(s+c t\), \(1\le c\le L\), every kernel has dimension one. But every image misses the entire diagonal line spanned by \((1,\ldots,1)\) on intersection with that line. A rank bound on the target cut is vital for a preimage argument.

For the two-variable propagation one can control the image relative to a prefix in the target without defining a special inverse on that target cut. Let \(h:W\to W'\) be the auxiliary shortening and \(f:V\to W'\) a composite on the forward path. Put the origin rectangle flag on \(W\) and use joint kernels of the excluded tests as the flag on \(W'\). For each bound \(z\) on the sum of right endpoints, \(h^{-1}D'_z/D_z\) injects into the sum of the residual kernels of \(h\). Thus the penalty difference on the full bundles is at most the maximum shift times the sum of those ranks.

The tempting shortcut was to use exactly this determinant formula on the generic intersections of any subspace \(A\) with a flag. It fails already on \(\mathbb Z_p^2\) modified to \(\mathbb Z_p e_1+p^m\mathbb Z_p e_2\). The line spanned by \(e_1+p^m e_2\) has trivial intersection generically with the first coordinate, yet loses zero on restriction. Its generic grade alone would predict loss \(m\log p\).

Use the determinant comparison only on the two full objects. For \(B=f(P)\) and \(A=h^{-1}B\) one has \(W/A\hookrightarrow W'/B\) generically, with cokernel rank at most the defect of \(h\). A lower bound for degrees of quotients follows from \(W'(-M)\subseteq (W')^\flat\). Thus the full degree comparison gives a lower bound on \(d(A)-d(B)\). For \(E=A\cap H,\ C=h(E)\) one has the inequality in the other direction on \(d(E)-d(C)\), using the upper bound on the kernel of \(h\). Subtract. Now \(B/C\) receives a quotient of the high-slope prefix and \(A/E\) is beyond the output threshold. The positive slope difference pays for a small absolute rank of \(A/E\). This is the calculation of Proposition b12:reverse. It uses the unmodified bounds at \(W'\). In particular no tensor decomposition of the corrected width is needed.

## Constructing ordinary tables

The dimension argument first computes the sections as images on finitely many diagonal sums. On any specified positive list the dimension is the restriction of a multiaffine polynomial in a basis of square coordinates. An upper binary box suffices, since all paths to it add squares. Restrict this polynomial to each shear \(I+tE_{ij}\). Its degree is at most twice the number of square coordinates and it is constant at the needed integer values by an actual automorphism. Interpolate to the rational shear used in diagonalization. This proves the determinant formula even on the exceptional characteristics of the level \(D\) at good reduction. There is no division by \(D\) in the fiber.

The bad conditioning of the monomial basis in degree \(O(K)\) would enter every map. Instead generate by successively taking a degree \(h=2\lfloor\sqrt{d/8}\rfloor^2\) pair pulled back by multiplication. This takes logarithmically many steps and makes only polynomial size bounds in \(K\). Use torsion as a finite norming set. It suffices to contain strictly more points of power-of-two order than the degree in each containing high diagonal. The metric frames at these points can be defined by raising to the square of their common order and using the frame at zero. The finite testing field can depend on \(K\) while the matrix coefficient field stays fixed. At good primes a reduced basis is found from a unit minor. At a bad prime partial evaluation on a product requires the reverse coordinate estimate over extensions. A trace concentrated at one place loses at most a factor \(p[F:\mathbb Q]\). The coordinate ratios after partial evaluation lie in the tuple field, of degree bounded by the number of conjugate tuples. Consequently this costs a logarithm in \(K\), even though the full field of all torsion points could be much larger.

For a lattice basis one has a shortest-vector projection algorithm with a lower bound for each orthogonalized length. The block estimate on the first projected length uses a finite packing of a small rational grid into a triangular fundamental rectangle. Deleting a leading length reduces the mean of the logarithms by at most \(\log(8r^2)/(h-1)\) at block size \(h\). Summing gives a logarithm squared. Naive size reduction of every lower triangular entry can give exponential loss on the inverse. Split the triangular matrix into two diagonal blocks and an off-diagonal shear, round the shear by integral row operations and recurse. The logarithm of either norm is then bounded by a logarithm squared. This is small compared with \(K\) in the needed variable dimensions.

## The finite-coordinate extension

Two distinct obstacles arise when one tries to use the abelian calculation on real lattices. A projection from an integral graph may have proper domain. Also a generic splitting map can have a very large operator norm at one place. In grade \(j\) keep the quantity

\[
 c^+(f)=K^{-j-1}\sum_v n_v\sum_i(\log s_{iv})_+ .
\]

Its reciprocal counterpart \(c^-\) is the cost of the local solution on the image. The difference \(c^--c^+\) is exactly the degree of the induced image minus the degree of the metric quotient by the kernel. For maps of neutral coordinates this difference is nonpositive. The aggregate cost can therefore be small even when a single inverse singular value is enormous.

For the image presentation at a mixed line the neutral argument is unavailable because the containing sum can have nonzero auxiliary degree. Nevertheless every \(x\in\operatorname{im}F(ab)\) supplies all its stable cycles by the explicit matrices \(F(f_\alpha^n q_{\alpha,L}l_\alpha)\). The cycle proof constructs a linear preimage through the original generating row using only grid pencil solutions, never an arbitrary inverse of \(F(ab)\). At different places the choices may vary. The induced mixed arrow is unique over the field, and these choices bound its local sizes. The same proof gives both bounded singular costs for a mixed pencil. This is the part of the extension for which a merely existential proof of stable images would have been too weak.

## Independent auxiliary words

A point model with no previously assigned packets can realize any prescribed rational positive semidefinite Gram to the needed finite precision. Choose \(r\) very high integral abscissae with independent quadratic classes of \(f(x)=x^3+ax+b\). To find a new odd prime in a value use \(f(c+Nf(c)t)/f(c)\equiv1\bmod N\) with all old bad primes in \(N\). Lift the new simple root so the valuation is one. Sign changes separate the ordinates. This forces orthogonality of the directions for the absolute height pairing to bounded error by the explicit unordered-pair formula. For large heights \(H_i\), approximate the Gram square root \(B\) by \(\sqrt{H_j}c_{ij}\) with rational \(c_{ij}\). The level-\(l\) point of mark \(i\) is the sum of \([Dc_{ij}/l]P_j\). The same \(c_{ij}\) is used for every repeat of that mark.

One does not need the limiting canonical height. A bounded second-difference error gives at most \(n^2 C_E/2\) for the multiple \([n]P\). Dividing by \(D^2\), the error is small because the required \(c_{ij}^2\) are small when \(H_j\) is large. Fixed section norms on these moving fibers are bounded using the two charts of \(1,x\) and the affine graph of the fixed row combinations. Its equations and the coefficients of the auxiliary field are fixed before the final \(D\).

The model supplies the free finite pencil and semistability part of the mixed-family statement. A given horizontal family with specified Frobenius or translated cuts cannot simply be replaced by these points. The missing assertion for that application is joint realization of all the requested action, scalar, cut and local tests at the same precision. Equal numerical Gram matrices alone do not give natural transformations between these systems.

## Errors and coding

For the coordinate version the tests can be generated before the final scale, once the lower bounds on the ranks that incur division are fixed. The large-parameter tests on the unbounded auxiliary cone are chosen from the smaller tests on the binary diagonal and the measured squares. Every secondary pencil or comparison in those tests is then unfolded through the extension only. Reapplying the full slope proof to each newly introduced vertex would yield an infinite regress.

For calculations permitting rank defects the value \(\Lambda=T\,\mathrm{rank}+d\) is useful only with explicit lower bounds on discarded subquotients. A generic small rank allows arbitrarily large negative degree on a line. Torsion-only defects avoid this issue. The coordinate theorem instead assumes generic exactness and charges determinant losses directly.

The available conservation principle applies to first-order totality of finite computations. I separate construction of the requested diagram and divisibility thresholds from calculation at a supplied admissible level. A proof of a compact infinite extension or a statement with an unknown limiting threshold would require separate work. Neither is used in deriving the finite implications here.

## Exact finite reflection identity

The row reflection method for a diagonal marker suggested in the Chapter 15 work has a useful generalization. One might try to prove the exact determinant formula by subtracting \(\det(A)\rho(0)\) from the mixed rank. This misses variation of the auxiliary rank on a finite grid, where an affine nonnegative profile need not be constant.

Instead use the actual auxiliary function \(p\), and predict \(\det(A)p(S_X)\). Under a positive rank-one step with row \((x,y)\), set \(\lambda=x A^{-1}x^t\) and \(z=y-xA^{-1}B\). Then
\[
             S_{X_t}=S_X+\frac{t}{1+t\lambda}z^2 .
\]
The extra factor \(1+t\lambda\) in the determinant cancels this denominator in the affine interpolant for \(p\). This gives exact square affinity of the prediction with no assumption that \(p\) is globally linear.

For a diagonal marker and a mixed row \(b\), use the grid of shifts \(2sk e_i^2-l b^2/(2s)\). In one and four units of \(s\) the reflected midpoint has one fewer mixed row. The resulting four equations on the biaffine basis \(1,k,l,kl\) have determinant of absolute value 36. Solving by differences rather than determinant inversion gives the explicit recurrence \(B\mapsto40B+100e\) for the propagation of errors. The determinant-36 check verifies why the second choice of step length matters. Rational shears are then handled by multiaffine interpolation on the whole mixed width as in the ordinary dimension argument.

An integral shear or a sign change affects the chosen cover, but the transformed presentation can be split on the original cover by the same local unit-ideal operation on the transformed pencil rows. Thus the symmetry used for the rank formula comes from the ordinary marker system. The formula for an individual object does not apply to an arbitrary multiplier image. That comparison still uses concavity.

## Mixed actions on the realized coefficient system

The new companion fragment realization.tex separates the generic rank, coefficient degree, and local comparisons. The category of joint flags in b09:neutral supplies the field of constants, tensor product and old ranks. The action of a new elliptic function field is implemented at the torsion grid with two copies per point. On a fixed list the proportion of bad points is at most the sum of the affine pole-order bounds plus one per omitted origin, divided by the single-axis grid size. A further factorial tower uses regular matrix representations of the function fields at division levels. The matrices of every previous level repeat in blocks, which is necessary for an arbitrary bottom-field stable cut to extend. No homomorphic lifting of every torsion translation through division covers is assumed.

At a split width use ordinary marker sections and the generic auxiliary fiber. The generic auxiliary rank equals the coefficient rank at every width, so b12:reflection gives the mixed rank. An inclusion of coefficient objects is an inclusion on the ambient presentation sums. A surjection is onto on their source sums. Therefore the image presentation preserves both, and rank gives exactness. This lets an entire coefficient cut enter equations by adding the quotient variable. Comparing a mixed diagram with its simultaneous split translation gives equality of every finite positive primitive rank by b12:length. In a scalar-only system the resulting intervals are exact functors of the old coefficient objects.

The risk in using this observation directly is an extra competitor on a mixed image. A subspace outside the presented equations could change a tilted call. The nearest-flag argument only requires the sublattice generated by the data. Approximate barycenters within it already minimize to the same accuracy against arbitrary ambient flags. This proves b12:tilts and b12:allcuts. The positive differences of a decreasing score list suffice. The proof would fail for arbitrary negative weights on independent cuts.

## A finite uniform replacement for the barycenter

Sample \(i_j\) independently with the weights of the data flags. Interpolate from the accumulated flag toward the new flag by \(1/(j+1)\). If \(m\) is the infimum of mean squared distance and \(Z\) is an \(\epsilon\)-minimizer clipped to the score bound \(S\), the segment inequality gives
\[
 \Psi(B)\ge m+d(B,Z)^2-4S^2\lambda-\epsilon/\lambda .
\]
Using this inequality in the next random interpolation gives
\(\mathbb E d(B_n,Z)^2\le m/n+\epsilon+4S^2\lambda+\epsilon/\lambda\).
Score calls are Lipschitz in flag distance. The first estimate I obtained compared two systems with sampling error \(2S/\sqrt n\). An improvement comes from concavity of the pairing with a fixed indicator along every interpolation. For each competitor its charged payoff is at most the expected sampled call. Both sampling errors thus have the same sign, giving \(S/\sqrt n+2S\eta\) with normalized prefix-rank error \(\eta\). This matters for the polynomial application. The number of vanishing flags can grow with the scale while the length of a word of interpolations and the number of operations in a single rounded prefix remain bounded.

## Recovering a section cut from positive primitive equations

The polynomial extension of b09:polydegree initially appeared to require maxima over a larger coefficient system. To compare \(J_n(Y)\) for \(Y=\operatorname{pr}_A\ker(P_A,P_C)\), impose membership only at \(N\) scalar arguments and call the resulting cut \(W_N\). A test cut \(Z\) has generic evaluation excess \(e(Z)\) equal to the generic rank of the augmented matrix \((P_A E_T|_Z,P_C)\) minus that of \(P_C\). The sum of the excesses at the sample points differs from \(N e(Z)\) by at most the total generic rank deficits of the two matrices. The first deficit is bounded by the polynomial degree times the common target rank irrespective of \(Z\). The second can be made arbitrarily small by avoiding a fixed finite exceptional set for \(P_C\).

For \(W_N\) this bounds generic excess by \(D/N\). For the real \(J_n(Y)\) it bounds the loss from imposing the sample equations by the small witness deficit. These inequalities force rank convergence without assuming that a section maximizing a finite sample is generically exact. Taking the same samples in two systems transports all finite expressions in the \(J_n\)'s. The separate limits are first sample size, then section order. Polynomial local reductions are coefficient rows and are covered too. The tilted call comparison uses b09:polycall followed by b12:finitecalls on the vanishing flags and the sampled section cuts.

## Growing matrices at the same marker scale

There is no uniform passage from the preceding comparison with fixed polynomial degree to a growing polynomial matrix. The useful substitute is a presentation on both sides \(F=\operatorname{im}P(T)=\ker Q(T)\) of degree at most \(p\). The kernel gives \(J_n(F)\) by the literal stacked coefficient equations for \(Q\), since a rank-zero generic residual has coefficient rank at most \((n+p)\) times zero. The image gives bounded generation of sections. The image of the coefficient column for \(P\), of length \(p+1\), together with \((T-a)J_l(F)\), adds rank arbitrarily close to \(r(F)\) on evaluation at a suitable \(a\), for \(l\ge p\). Therefore
\[
             j_n(F)=n r(F)-h(F)\qquad(n\ge p+1).
\]
Reduction modulo any degree-\(b\) monic polynomial reaches the full specialized rank already at \(p+b+1\). This includes graphs of arbitrary rational matrices with common denominator, with no inverse cost assumption. Taking an opposite image presentation bounds the loss at the other side of \(F\), so the height degree at \(F\) is recovered with rank penalty \(p+1\).

For unrestricted subspaces, the competitor \(Y\) can have arbitrarily complicated equations. It suffices to consider nonnegative payoff, bounding \(h(Y)\le B R\) with \(B\) the sum of the weights and absolute strike and \(R\) the rank bound. The vanishing expression on \(J_n(Y)\) is at least \(-(n-1)h(Y)\) by monotonicity of the deficits. Also \(h(Y\cap F_j)\le h(Y)+h(F_j)\). These give the uniform estimate
\[
         0\le H(x)-K_n(x)/n
             \le (B^2R+\sum_j\lambda_j h(F_j))/n .
\]
Scale the weights and strike by \(K\), take \(n=MK\), use degree \(-h/K\), and normalize the coefficient rank by \(n\). The error is \(O(1/M)\) for \(p\le CK\). Approximate the vanishing score by an average over enough scalar points. After dividing scores by \(K\), the vanishing scores are bounded by \(M\) and can be rounded to a fixed mesh. A sampled prefix now involves a bounded number of Taylor kernels, each a single block arrow with \(O(K)\) copies of a bounded type. Rank normalization absorbs that factor. The comparison uses the same symmetric pencils on every copy, and b12:length does not count individual scalar entries of a block. In the presence of defects the bound is required on the whole block. An entrywise bound without a corresponding summation estimate would lose control.

The resulting polynomial comparison works alongside the original nonclassical cuts repeated on the good parameter grids. It gives a model with genuine nonzero graph heights and local polynomial intervals. Identifying those heights and those intervals with the specified moving arithmetic data, including an actual prime and the matched phase, is an additional problem.

## Section degree, attained calls and variable refinement

For the translated section system the finite-test infimum replaces an infinite intersection. If omitting finitely many tests added \(\epsilon\) rank, translate to disjoint omitted sets. Put all the finite witnesses to the full infima in one common list. A section of a line of degree two, nonvanishing at the relevant omitted points, maps each test space into one common section space. Each produces at least \(\epsilon/2\) of rank supported on its own omitted set in evaluations modulo the cut. Their sum violates the fixed total rank. This proof uses no infinite meet. The high-twist limit, the \([m]\) character calculation and the common-line rule then give b12:paths. The point algebras in b21:initial act by regular matrices on \(H^4\) copies, with a common ordering of branches across summands. Cancellation of the constant part of a torsion gauge precedes the prefix test.

A possible failure in the fair-step argument was surjectivity of the pencil row on constrained sections. For an arbitrary interval \(A\le B\), the intermediate cut \(M=A^2+i(B)\) has constrained rank between \(\tau_-(B)+2\tau(A)-\tau_-(A)\) and \(\tau_-(B)+\tau_+(A)\), where the signs shift by the common pencil line. These bounds have the same limit after removing the twist. This suffices even though the row need not be onto at finite twist. All cuts inside the two resulting intervals have the signed degree shift by applying the same calculation with one endpoint moved.

An optimization at a single positive definite degree can be handled by imposing the first \(n\) upper tests on the objective and the first \(n\) stability constraints on the cut to tolerance \(1/n\). At fixed \(n\) the supremum over numerical stage codes is arithmetic. Taking a slowly growing \(n\) gives a maximizing stable cut under all constraints. The same method on a finite chain with rational decreasing scores gives arithmetic energy. It does not prove the joint charged energy inequality for distinct degree probes.

A variable-length chain of optimizations poses an arithmetic issue. Iteration of arbitrary arithmetic definitions need not have bounded formula complexity. My solution in b12:refinements distinguishes fixed stage programs from their validation. A program is a finite list of least-code selections over numerical stage tables, with earlier selection outputs passed as numbers. Validation can use full limiting pressure inequalities on these coded programs without permitting the programs to recurse into validation. The endpoint penalty estimates compare the constrained pressure with an unrestricted penalty up to the two losses \(C_q(A)-D(A)\) and \(C_q(B)-D(B)\). Thus approximate endpoint cuts with approximate endpoint degrees certify lower bounds at sufficiently large \(q\) chosen before requesting the rank precision.

The approximate data at a node include a strike interval. Choose a unique optimizer in its interior by narrowing intervals of secant slopes of the call. Any two maximizing cuts have the same rank, and so do their meet and join by supermodularity. This gives uniqueness. A finite certificate for sufficiently close earlier inputs requires all stage near-optimal solutions, including upper-bounded candidate degree coordinates, to have small diameter in both rank and coordinates. Failure through shrinking boxes would yield two different limiting maximizers or two distinct degree lists, by diagonal selection. Strictly positive degree weights exclude the latter. The key induction is that every valid record for a prefix has arbitrarily fine refinements. For the successor step choose an arithmetic branch for the shorter prefix by least validated refinements. The simultaneous limit of that branch gives true earlier inputs, allowing construction of the last certificate. This is induction on one numerical predicate. A prescribed strike with ties remains acceptable as a final operation.

For a fixed list of positive definite rational probes choose rank-one generators spanning the matrix coordinates, with all weights strictly positive for every probe. Add the pairwise sums and differences of a diagonalizing basis, then add the remaining generators with tiny coefficients by solving rational linear equations in the spanning family. This is why the degree entries of each earlier interval can be read when a new positive definite test is requested.

## Failed shortcuts for the initial law and the signed packet

Suppose the first degree is a sum of positive matrix charges at invariant cuts plus a central term. Each charge produces a positive semidefinite matrix of second-degree moments on its graded images, up to the explicit section semistability losses. The covariance tensor is then a sum of tensor products of positive semidefinite matrices with this correction. In particular
\[
 |R_{12,12}|^2\le (R_{11,22}+B_{11})(R_{22,11}+B_{22})
\]
with the correction matrix \(B\) in b12:chargebarrier. Fitting the three specified values of the target \(\alpha\operatorname{diag}(1,1,1/2)\) to error \(\delta\) requires \(4\delta+\operatorname{tr}B\ge\alpha\). Additivity across different initial summands forces every nonzero positive charge cut to split across them. Isotropy then implies vanishing second degree on these invariant cuts, even when the matrix lines differ. The approximate version charges the trace of the failure of additivity times a bound on the second entries.

A different shortcut would filter copies of one common algebraic line by matrix lines and read both laws on two planes of the same random quotient matrix. Pulling back to a surface and twisting by \(mI\) gives \(\mathbb E\det(mI+P^tWP)=m^2\) by additivity of dimensions at large twists. Polarization of the constant term forces full symmetry of the four-linear second moment. This gives the same forbidden inequality with zero correction. The result concerns these specific constructions. It does not rule out using an arithmetic degree whose charged cuts lack the stated invariance, or other realizations outside the hypotheses.

Finally a fixed neutral positive primitive diagram shifted simultaneously in all its widths has unchanged calls by b12:allcuts. Even after adding separate functions of the two axes, its alternating rectangular difference is zero. In the matched pair the desired difference is \(2ac\int\nu\,d\kappa\), positive for positive mass. This quantifies a missing input in b27r:phase and explains why a new coupled measurement is essential for the sign.

## Last-layer approximation for projected witnesses

A further improvement covers generic projections \(F=\pi X\) of a polynomial kernel \(X=\ker P\), without a second presentation for \(F\). The projection of finite coefficient sections of \(X\) lies in \(J_m(F)\), with rank deficit at most \(H=p\,r(B)\) where \(p\) is the matrix degree and \(B\) its target. Indeed its rank is \(j_m(X)-j_m(X\cap\ker\pi)\ge m r(F)-h(X)\). In charged calls this suffices because the ranks are divided by \(m=MK\) and \(H=O(K)\).

The same direct projection fails locally. For \(x=Ty\) the generic projection to \(x\) is full, but projection modulo \(T\) is zero. Instead use \(I_L=\pi X_{R^L}\) and take its last layer, the preimage of this image under multiplication by \(R^{L-1}\) on residues modulo \(R\). The total loss in \(I_L\) compared with \(F_{R^L}\) is at most \(H\) by the same bound on sections before reduction. These last layers increase with \(L\) and their deficits telescope by surjective reduction. The final-layer loss is therefore at most \(H/L\). Using literal section kernels at length \(m>L\deg R\) instead of \(X_{R^L}\) adds at most \(L(\deg R)H/(m-L\deg R)\) by concavity of the section deficits. First choose \(L\), then \(M\) for \(m=MK\), and compare the resulting bounded block formulas.

For individual normalized heights this argument cannot justify a fixed ratio \(m/K\). A kernel with \(s+1\) coordinates of mass \(1/s\), equations \(y_{i+1}=T^K y_i\), and \(s=K\), has rank \(1/K\) but normalized height one. At length \(m=MK\) the normalized deficit is only \(M/K\). The stronger generation hypothesis remains useful for height and for the interval penalty.

## Specialization and the short tangent estimate

The reason for revisiting this was the difference between actual elementary divisors over a number field and the polynomial measurement on the nonclassical flags. A rank argument using finitely many fixed minors leaves an order of quantifiers problem. Matrix dimensions already grow when one tries to test a fixed duration at a fixed prime. Even a block kernel for a bounded family of arrows can involve minors of unbounded degrees. The new fragment specialization.tex gives two types of simultaneous local estimates.

The first preliminary result b12:subspace is an arithmetic simultaneous forms bound using the short vectors of the PA Vojta paper. A direct iteration of the choice of rational germs could be problematic through a nonstandard sequence of length n. Instead I take the largest possible number of independent integral rows satisfying explicit absolute-value inequalities at the archimedean place and valuation inequalities at every prime. The jth row may lose j−1 orders and a corresponding small archimedean allowance. This is a numerical condition on one matrix. Take the germ of the maximizing matrix once. Every short tangent vector differentiates each of its rows to a candidate for the next slot. Integrality holds because the derivative of an integer is integral, including at a divisor of that integer where one order can be lost. Hence every derivative lies in the row span. In an echelon chart differentiation therefore kills the normalized matrix. Its entries are algebraic over the lower rationals and are rational there by the rational root bound. For a first row independent over the lower rationals this forces full rank. Taking the determinant and using only finitely many of the valuation inequalities gives the desired product bound. This imports the actual short vector and search theorems, including the paired-sort induction hypothesis of that source in its own proof.

A direct consequence for a list of S-units with distinct archimedean rates is sharp control of p-adic cancellation for small integer multipliers. To test the order of a sum, replace one coordinate by the sum at p. Use coordinate forms at the remaining primes and at infinity. The S-unit factors cancel, leaving at most the product of the coefficient absolute values upstairs. A large p-adic cancellation would yield a bounded relation. The archimedean rate separation excludes the relation. For tied rates the profile argument of b09:cancel supplies this exclusion.

## Counting in layers with growing dimensions

For one active power p^m, the symbolic truncated multiplication by P(X,Y) at X=Z^B modulo Z^J has rank equal to the sum of the positive parts J−Bθ_i. Here θ_i are the formal Smith orders over the rational function field in the other variables Y. Write m=BD+ρ, replacing Z^B by p^ρ Z^B. First choose an exterior monomial box of size N large enough that the inner box shrunk by the entry degree still has relative size near one. For each independent column of the symbolic truncated matrix place an independent polynomial on the inner box with integer coefficients of about D/N base-p digits. Two distinct inputs differ on some output, and its earliest nonzero layer has order below D by the simultaneous forms estimate. Therefore the arithmetic outputs are distinct after specialization modulo p^{JD}. Choose B large after the box so that the digits are within its uniform valuation estimate. The upper bound follows from divisibility of the original minors. This handles every bounded duration by a floor at the layer width D. The argument needs logarithms of the dimensions and entry coefficient sizes small compared to K, independently of the number of such input choices.

For several powers at one prime I use disjoint translates of the finite boxes from b09:ratepack. The mesh spacing δ can be small enough for the digit estimate on the exterior variables. Write the exponent vector as W a + r where W is the integer layer width. The inner position j=c+a·v uses the small extra exponent E+r·v. A monomial with exponent ν reaches the outer position j+a·ν with exactly the extra exponent E+r·(v+ν). This is well-defined even where multiple products contribute to that position, because the outer translated boxes are disjoint and each box is injective. A single translation of the periodic packing gives the required density throughout the finite depth by averaging. For formal matrix rank use each interior digit index in place of E to split off disjoint copies of the same truncated block matrix. In the polynomial system with extra scalar multipliers, multiplication by λ^ν on each transition is exactly a row factor λ^{v+ν} and column factor λ^{−v}, so the same block rank applies.

Exterior variables at the same prime create another issue. Their substitutions are powers of a single indeterminate. A growing minor can have ties even though the fixed monomial boxes do not. For the simpler polynomial realization I first group the powers before choosing centers. Independent columns over the symbolic field applied to inputs in the inner monomial box give an independent family over the constant field even after grouping, since only the fixed output box has to retain its distinct monomials. The projected column space after grouping injects into some R′ coordinate rows. The constant-field dimension of these particular outputs on those rows is at most R′ times the outer box size. Counting gives rank preservation up to relative boundary loss. One can allow an auxiliary polynomial scale unrelated to the arithmetic dimension bounds.

## Saturated cuts and old labels

At the generic level projection can introduce denominators on witnesses. For the projected integral kernel of (P_A,P_C) the torsion of the resulting quotient embeds into the torsion of coker P_C. Recovering the projected generic cut on the last h positions of a depth Lh interval loses at most c(P_C)/L by elementary divisors. Conversely mere modular solutions can be false solutions to the generic equations. A lift with b extra orders limits the false component to at most Lh c(P)/b. The two errors have different sources and are adjusted separately. Their normalized costs are uniformly bounded by using the arithmetic determinant estimate and polynomial entry degree bounds. Enlarged tests become ordinary block images under a common larger modulus. In the elliptic case denominators from the moving point can require a small local clearance. A whole row block of congruences changes by no more than the number of rows times the added precision. Multiplying an individual arrow in a relation can change its meaning, so the rational map is introduced by a saturated graph.

The numerical comparison on arbitrary old spectator factors is intrinsic to the category. When old labels used in a test lie in a finite distributive lattice, each scalar positive primitive operation is computed on the allowed coordinates at each irreducible cell, and the result is weighted by the ranks of the old lower quotients. Membership uses a cut and needs no old complement. Actual projection uses a splitting, which commuting idempotents provide. A pair of old flags always has such a chart via lower ideals of their product grid. Disjoint tests can use different charts in the same polynomial system, and all keep the original old labels. This does not give an ordinary simultaneous lattice realization of the nonclassical comparison tensors. For E-valued scalar subspaces the reduction in the chart is obtained by applying the branch projections to the underlying two-copy formula.

## Curves and price

The obstruction b09:polyfailure is a genuine problem on a purely rational unit. A nonconstant point on y²=x³−2 can be represented over the quadratic function field. I checked a direct proof by restriction of scalars using the basis 1,Y and compared it with b09:curveextension, which also treats more general finite covers. The calculation b12:balance has a numerical finite-stage error bound. For a cut invariant under Y, let L_j be the possible leading coefficients of sections of pole order at most j, using weight two on T and three on Y. Then L_j lies in L_{j+2} and L_{j+3}. The sum of the deficits along the even subsequence differs from half the ordinary polynomial height by at most three times the balanced rank. Multiplication sends the i,j even leading terms into the i+j term. This provides the upper product height bound. The ordinary tensor splits into the balanced product and the product with the conjugate, by a matrix of degree at most three also in the reverse direction after a scalar. Adding the two heights gives the reverse bound with final error at most fifteen times the rank product.

Even exact total rank of a specialized invariant cut at a base point would allow different lengths on the two branches. Each branch has linear dependence of its length on duration, by the exact sequences of local reductions. At duration h the sections of weight less than h inject into the h-jets on either branch, by the scalar polynomial norm. Their ranks divided by h tend to the balanced rank, giving the lower bound on each branch separately and therefore equality. The distance between reductions of any two cuts is at most h times generic distance, by the common reduction of their meet. This observation allows use of the original matrix representatives even when the graph price was obtained by relaxation.

## Relative short-digit calculation

For the moving cubic point even the exterior monomials need not be S-units. A naive application of the absolute simultaneous forms inequality would charge their full projective heights. Differentiating all terms freely is also a problem, because differentiating a cubic coefficient increases its pole order by one. Instead fix the smaller field k₀(t) generated by x and the exterior prime powers. At the measured p its nonzero elements have normalized order zero by b09:monomial. The differential basis dx/y and the logarithmic derivatives of the prime powers take values of arbitrarily small logarithmic height on the short vectors.

The maximizing integer rows now consist of coefficients c with c·f of unusually large p-order for a fixed exterior basis f. Integral combinations of short vectors annihilating the basis of differentials have multipliers of arbitrarily small logarithmic size by fixed-size minors. They still allow all independent tangent directions of the row entries over k₀(t), and kill f. The derivative rows therefore pass the same divisibility and size tests with small slack. As before normalize the maximal matrix in a pivot chart. Its entries are algebraic over k₀(t), so every nonzero product of a normalized row with f has order o(K). But inverting the pivot costs at most N times the logarithmic row bound in order times log p. A violation above this bound forces exact zero. For sufficiently small fixed logarithmic rate the latter is impossible by linear independence of f over the field of slow sequences, using least exact relations if such a rate failed to exist.

For the mixed digit count use the product of the exterior monomial box with the pole-order basis of functions of weight at most l. The input box uses l minus the fixed entry weight, so its relative size tends to one. Multiplication and reduction by the cubic equation keep the digits in the desired output box. A common p-power of order o(K) on all inputs absorbs the denominators of the fixed elliptic monomials. At the polynomial branch the pullback point is nonconstant, so all the finitely many nonzero leading coefficients of grouped symbolic minors can be kept nonzero. For one fixed center use a free translation of the parameter in the cubic. For the priced matrix system of b09:mixedmatrix use its simultaneous scalar multiplier avoidance instead. The polynomial branch and actual arithmetic local lengths are thereby compared in the same marked diagram.

The unresolved step is extension from the bounded-degree, uniformly small integer coefficient class with its common denominators to unrestricted price-bounded matrices and all nonclassical interactions needed by the original rank argument. The proof does not assert that every actual arithmetic coefficient has an elliptic and prime-power expression of this kind. It also does not provide the full analytic phase law or the simultaneous signed packet calibration.

## Direct arithmetic coordinates after the curve-replacement obstruction

The previous open unrestricted coefficient item has a different solution in unrestricted.tex. I keep arithmetic entries at the selected scales, taking the common charged diagram as input. The example b09:curvefailure prevents a general inference from curve substitutions. The new arguments never substitute a variable for a coefficient.

### First numerical choices and later coefficients

A positive budget \(c(A)\le C\) gives an actual finite matrix domain. A rational denominator \(D\) clearing every entry has \(\log D\le fCK\) for a field of degree \(f\). This denominator is convenient to enumerate matrices but generally gives a wasteful price. A balanced algebraic denominator from the simultaneous scalar calculation instead makes \(zI,zA\) integral with archimedean log sizes \(\le Kc(A)+O_F(1)\). I use the original arithmetic entries and all the auxiliary shears, keeping the wedge observations on the same lists. Finite matrix quantification can range over the whole enumeration, with a single table of truth bits per expression, even though the tensor words at moving scales must still be bounded before the inner limit.

For choices made after sampling, one witness for each observable separately would miss mixed relations. Instead retain the truth of existence of a single tuple satisfying a finite list of exact identities and rounded observations. The least such tuple is an old term. In an outer rank limit these tuples supply all the specified new labels simultaneously. Constant old labels retain degree by upper semicontinuity and retain their pressures by recovery of competitors. The argument uses the original matrix and degree hypotheses. Team 09's later b09:allcoeff and b09:latercut give the two systems of names and sample recovery jointly.

### From row wedges to a one-prime formula

An unrestricted subspace can have a very expensive last basis vector, even when its defining equations are cheap. The negative of the limit degree is the relaxed arithmetic height. Using the ordinary covolume for every projected kernel fails. For an example, the image of the columns \(e_i-2^K e_{i+1}\) in dimension \(K\) has limiting raw price \(\log 2\), while its rank class is the full space and costs zero.

I first used a projected shortest-vector basis and its reciprocal, both controlled by \(\exp(O(\log^2 d))\) after triangular reduction by halves. For a primitive integral basis matrix \(B\), the real reciprocal multiplied by a large \(Q\) can be rounded to an integer left inverse times \(Q\) by changing it in the annihilator. This is useful only when the annihilator has short independent vectors. Applying the local excess bound to the graph of the left inverse restricted to the original space then proves the lower height bound. Keeping the row wedge is essential here. The maximum entry norm times the full source rank loses the determinant.

The general argument instead uses the full lattice
\[
 L=\{c:c^t(X\cap\mathbb Z^d)\subset Q\mathbb Z\},
 \qquad Q=q^{mK},\quad s=m\log q.
\]
Its volume is \(Q^r\) for \(r=\dim X\), and it contains the short independent vectors \(Qe_i\). Order a reduced basis by increasing norm, retaining each row whose restriction to \(X\) increases rank. The sum \(\gamma\) of the rejected logarithms divided by \(KR\) has two uses. The retained rows are injective on \(X\), kill the reduction through \(s\), and cost at most \(s r/R-\gamma+o(1)\). Axis excess forces \(H(X)\ge\gamma\). The reciprocal columns corresponding to these same rows, multiplied by \(Q\), span a space of price at most \(\gamma+o(1)\) and rank distance at most \(8\gamma/s+o(1)\). Large rejected rows and small retained rows are few by their respective log budgets. Every small rejected restriction is in the span of the small retained restrictions.

For any numerical \(Z\) complete an independent set of the retained rows on \(Z\) by coordinate forms. Evaluate the determinant in a basis starting with \(X\cap Z\). Each product contains at least \(r-RD(X,Z)\) entries divisible by \(Q\), so \(a_K(Z)\ge\gamma-sD(X,Z)-o(1)\). This gives the same lower bound for the relaxed height independently of the abstract diagram. Taking successively larger fixed \(s\) proves equality, including the equality of the supremum and the limit in \(s\). Over a number field I use the integral basis for primal columns and the trace-dual basis for rows. The field spanning choice takes the first independent columns in order of cost. The \(i\)-th retained column appears no later than position \(f(i-1)+1\), which gives the required division by \(f\) in the cost without choosing the field-stable approximants separately.

### Pressure and actual local operations

I needed a bound even against competitors without numerical coordinates. For a recoverable space with small generators and equations, I pair the reduced generating columns \(b_i\) with \((e_i,q^{m_i}e_i)\), choosing \(q^{m_i}\) just below their integral coordinate norm. The common graph costs at most the original space by the wedge. Projection and submodularity show that each subcut maps to a diagonal subcut of no greater height. Grouping by \(m_i/K\), projection through the bands and axis excess give a lower height bound on every subcut. Taking the cheap columns on the numerical side realizes the corresponding pressure upper bound. This proves the ordinary pressure comparison without assuming that all nonclassical competitors come from coordinates.

For local conditions at distinct primes put \(C_i/Q_i\) in one vertical stack. Each residue matrix \(C_i\) has the desired kernel modulo \(Q_i\), with integral coordinates reduced to a fundamental box. At finite places the graph index is exactly the loss from the imposed kernel. Its archimedean change is uniformly negligible. Intersect this graph with \(X\) times the whole target. Local excess subtracts the projection kernel and the measured intersection with \(X\). This proves the full local pressure upper bound by the ordinary graph calculation, while numerical maximizers give the lower bound.

For generic flag terms a fresh prime cannot depend without bound on the inner scale. I used a fixed grid of strikes around a desired pressure. At a step replacing one \(1/N\) part of a flag reward, the old maximizing cuts on this grid have bounded original height by comparison with zero or the full space. The total local excess over unused primes on each is bounded independently of the dimension. A large finite list therefore suffices to make the error at all grid maximizers at most \(1/N^2\). The sum of second differences of the transforms has integrated bound \(O(1/N)\). Averaging over \(1/\sqrt N\) and moving to the central strike gives the result. Team 09's independent finite pool estimate uses a different strike calculation in its later sample system. Intervals require recovered endpoints. The penalty for leaving the interval can be made arbitrarily large, and submodularity shows that correcting a near-optimal space to lie between these endpoints does not cause a fixed price jump.

For a local contraction \(N_\sigma\) at infinity approximate \(2^n N_\sigma\) by an integral matrix at all embeddings, with \(n\log 2/K\to u\). The graph norm is unchanged to normalized \(o(1)\) uniformly on every numerical restriction because the error is a lower shear of polynomial norm with polynomial inverse. At width \(u\) the projection of the graph lands in \(\ker N_\sigma\). All the associated lower bounds on its projection losses add up to the exact graph price, hence equality holds by the combined excess calculation. Taking \(N_\sigma\) to be the orthogonal projection off the numerical space \(X\), restricting the graph to \(X\) costs no extra height even after relaxation. Indeed on a cut within rank \(\epsilon\) of \(X\) that projection contributes at most \(u\epsilon\). This gives the actual specialization by orthonormal columns. It also permits the numerical pressure proof with archimedean conditions and finite congruences on the same chart.

A finite lattice supported at moving prime ideals can be encoded at once. Take a common integer \(D\) of log size \(O(K)\) with \(D\mathcal O^d\subset\Lambda\subset D^{-1}\mathcal O^d\) and bounding the archimedean norm changes in both directions. Use the graph \(j(x)=(z,Cz/D^2,Pz)\), \(z=Dx\). Here \(C\) defines \(D\Lambda\) modulo \(D^2\), and \(P\) rounds \(D\) times the archimedean norm factor. The finite lattice is exact and the archimedean norms differ from the original norms times \(D^2\) by polynomial factors. The common scalar shift removes this extra \(D^2\). Both injection and defining equations now have bounded budgets. For exact short sequences the two maps give both columns and equations of the kernel, so its height is recovered. This is the extra step needed before drawing the exactness conclusion.

### Bounded entries from a bounded graph height

A small pair of column matrices \((U,V)\) representing an isomorphism does not by itself bound the entries of \(VU^{-1}\). A low rank direction can carry a pole or singular value of logarithmic size \(KR\). The following separate finite and infinite digit expansions resolve this in rank approximation.

Group all local denominator orders of the same ordinal index into an ideal \(\mathfrak d_i\). Their log sizes \(h_i=\log N\mathfrak d_i/f\) sum to the finite graph height and decrease. For \(h_i>\log B\) use Chinese remainders to lift the rank-one polar term at all finite places. Give its integral column coordinates size \(O_F(e^{h_i})\) by reducing modulo a small algebraic integer of \(\mathfrak d_i\). Expand that column in radix \(B\), reducing powers of \(B\) times the opposite polar row modulo integral rows. The resulting correction matches the polar term at every finite place. Its rank is at most \(\lceil h_i/\log B\rceil\), and its total archimedean exterior cost is at most \(h_i\) up to dimension logarithms, since the final digit uses only the remaining height.

For an archimedean singular term \(sxy^t\) with \(s>B\), choose an algebraic integer \(\beta\) of size between \(B\) and \(B+C_F\) at the indicated place, bounded at all the others. Round \(sx/\beta^j\) to \(u_j\) and \(\beta^j y\) to \(w_j\) with bounded errors, using zero targets at the other places. Form the integral correction \(\sum (u_j-\beta u_{j+1})w_j^t\) with the last \(u_k=0\). Telescoping leaves a sum of small terms whose wedge costs add to at most \(\log s\) up to dimension logarithms. At other embeddings the costs are small. Thus the combined finite and infinite corrections preserve graph height to \(o(KR)\) when \(\log B\) is a fixed positive multiple of \(K\). Their normalized rank cost decreases as this multiple increases.

An arbitrary nearby relation can be made into a graph by removing the vertical kernel with coordinate equations and adjoining zero on a coordinate complement. Both steps have no extra height cost. This gives bounded-entry approximants at the relaxed price, and also permits recovering graphs for generalized inverses.

### Exact inverses in both directions

The first repair uses \(X\subseteq\ker(I-QP)\) and factors the two complementary idempotents in bounded matrices. It gives exact inverse pairs near the two original directions. There is a genuine price issue with this estimate. If the correction has rank \(\epsilon R\) and entry budget \(1/\epsilon\), its graph price can be of order one. I therefore changed the orientation of the radix argument for the inverse of a given \(P\).

The row with the polar denominator times \(P\) is integral in an inverse Smith presentation. Reducing its radix powers modulo integral rows gives products with \(P\) that remain integral for integral \(P\). At infinity the scaled singular row times \(P\) has norm at most \(|\beta|^j/s\) before rounding, hence bounded. All the disagreement equations for the radix inverse multiplied by \(P\) therefore have size controlled just by \(P\), regardless of the radix width.

The number-field basis argument uses primitive projected lines. A shortest vector in the joint embedding norm controls the index of its free rank-one submodule by a constant of the field, by the elementary shortest-vector volume bound. This controls all coefficient ideals by a common denominator. Lift the successive ideal summands using the inverse ideals, and perform simultaneous triangular reduction in multiples of the common denominator to preserve the splitting. The dual functionals extend using the trace on a primitive integer lattice. Rounding in the span of short defining equations keeps the extended dual rows small.

Use this basis on the agreement kernel and discard any long columns, adding the corresponding dual equations. The new \(X\) has small columns and small equations. Its image \(Y=PX\) has small columns, although its equations can be larger. Apply the basis lemma to the two annihilators, giving rows \(D_X,D_Y\) and right inverse columns \(U_X,U_Y\). Both column matrices are small since both spaces have small spanning columns. The repair
\[
 M=P(I-U_XD_X)+U_YD_X,\qquad
 M^{-1}=Q(I-U_YD_Y)+U_XD_Y
\]
is exact, and the large row \(D_Y\) occurs only in the inverse. The forward perturbation now has bounded entry size independently of its rank accuracy. For a fixed forward budget \(C\) it costs \(O_F(C\delta)\) in graph price at normalized rank error \(\delta\). Counting the original graph price before clearing rational denominators gives b12:rankcost and improves the simultaneous inverse budget at final accuracy \(\epsilon\) to \(O_F((h+1)^2/\epsilon^2)\). The forward budget is \(O_F((h+1)/\epsilon)\) and both prices are at most \(h+\epsilon\).

These arguments apply to arithmetic coordinate labels and to pressures against the ambient competitors specified in the proof. They do not make an arbitrary nonclassical slot numerical. In particular I have no new construction of a phase response or a matching real Gram entry from these techniques alone.

## Comparing the charged U and W calculations

The new fragment is registration.tex. My original question was whether one could replace all hidden coefficients by ordinary coordinate matrices while preserving the actual charged calls, including competitors selected only later. The answer for the full separator is negative. A small enough diagram can still have that property. There are also ways to recognize the outputs from local and scalar tests without representing the entire domain numerically.

### What the local observation has to contain

In a neutral ambient write \(H=-d\), and write \(E_T(X)\) for the sum of the weighted local length distances to named tests. One accepts arbitrary modules as tests. A putative generating matrix might have no useful global price or may not exist on the coefficient system. Taking \(Y\) to minimize \(H+E_T/2\) to tolerance \(\eta\) yields
\[
 S\Delta(X,Y)+2H(X\cap Y)+2H(X+Y)
       \le 4H(X)+2E_T(X)+2\eta .
\]
The candidate is chosen from the ordinary pressure problem, where the comparison must be against all competitors, even ones outside the numerical coordinates. The inequality follows by adding both intersection excesses and using the triangle inequality through \(T\). In particular if \(d_*\) is the distance to the ordinary rank closure, the best possible relative local error lies between \(d_*/2-2H(X)/S\) and \(d_*\). This replaces the need to find low-price generators of proposed local modules.

For common degree recovery the coefficient \(1/2\) can be much too large. The local approximation error may be \(o(S)\) and still tend to infinity. I take \(p/S\) with \(p\to\infty\), \(p\delta\to0\) at relative error \(\delta\), and \(2p\le S\). Then one old cut works in every extension with the same objective,
\[
 H(Y)\le H(X)+p\delta+\eta,\qquad
 \Delta(X,Y)\le(B+\eta)/p+2\delta+
                       2(2B+p\delta+\eta)/S.
\]
Here \(H=U-d\), allowing a shifted ambient with subdegrees bounded by \(U\), and \(H(X)\le B\). The limit argument uses lower semicontinuity of the price or the assumed recovery of the proposed representatives. Repeating the same place is subject to the component capacity. It cannot manufacture extra duration for free.

For the active word the correct local observation is the unshifted reduction of its blank output, pulled back to the query at that occurrence. If the queried representative and blank differ by rank \(\rho\), the local difference is at most \(s\rho\), by the specialization of their common intersection. Keeping the whole comass shift in the objective avoids an unjustified error \(\sigma\rho\). There is a second order of limits, when the blank has finite original height but need not have finite queried height. At the chosen original index I choose \(S\) after \(\sigma\), ranks, price weights and blank heights, and before the innermost scale. The displayed bound b12:rbeforegap controls that procedure. A growing window cannot be introduced retrospectively after a fixed-window limit.

### The actual image, including its local defect

For an integral map \(f:A\to B\), put \(J=\ker f\). On a cut \(Y\), write \(Z=Y\cap J\) and \(\tau=d_B(fY)-d_A(Y)+d_A(Z)\), using the saturated generic image. If \(Q(Y)\) is the weighted length of the actual local images, then
\[
 S(|Y|-|Z|)-Q(Y)\le \tau .
\]
After subtracting \(kQ(Y)/S\) the degree inequality retains the nonpositive term \(-(1-k/S)\tau\). This is the reason that even a substantial failure of saturation on the original map does not break the estimate. The remaining possible advantage over the constrained objective is the uncharged call of \(B\) at \(k-L\), where \(L\) bounds one-sided growth of the other terms.

For an additional lower bound \(U=\operatorname{im}^{\rm sat}u\) with \(fu=0\), the same defect pays for two events. Enlarge \(X\) to \(X+U\). The cokernel of the induced local map into \((X+U)/X\) controls the missing local image of \(u\) and the extra image under \(f\) acquired upon enlargement. The two coefficients sum to at most the available capacity. This gives b12:rinterval, with a low tail on the source of \(u\) and a high tail on the target of \(f\). I do not replace either local object by its saturated reduction until charging the difference.

### Why all numerical substitutes cannot work at once

The two change-of-basis tests of b09:walsh bound the normalized cut displacement under transposition by \(12\delta_P+16\delta_G\) for ordinary matrix cuts. Approximating a generic cut by an ordinary one at rank distance \(r\) adds at most \(2(1+12+16)r\). Apply this separately on the open threshold steps, using no nesting of the ordinary approximants. For a flag bounded by \(B\),
\[
 \int(e_t+2H(X_t)/S_t)\,dt
 \ge (d_\tau^2/(2B)-12d_P-16d_G)_+/116 .
\]
In the neutral separator the second term inside the integral vanishes. Even unrelated arbitrary numerical modules chosen separately for each threshold cannot give sublinear local error on every level for those three copy operations. This explains why replacing a smaller diagram, or preserving the original charged comparison instead, is necessary.

### Full optimization with a nonnumerical spectator

One filterable class comes from a chain \(0\subset B_1\subset\cdots\subset B_k=B\). A decreasing row tuple \(P_i\) on \(C\) is sent to \(\sum_i P_i\otimes B_i\). Successive quotients are \(P_i\otimes G_i\), \(G_i=B_i/B_{i-1}\). The same calculation with preimages above the lower shift computes local lengths. Joins commute, so the meet calculation follows from rank or length modularity. The order of the rows is essential.

With decreasing reference rows and decreasing slope centers \(\mu_i\), modify each coordinate form by its prescribed local reference. The modified forms are still decreasing, so the same grade calculation applies. Grading an arbitrary competitor gives the upper estimate by tilted convolution. The lower estimate uses decreasing row optimizers. The monotonicity follows from increasing differences of the rewards when one reference contains the next. The absolute error is bounded by \(|C|\sum_i E_i\), where \(E_i=2H_{G_i}(\mu_i)-d(G_i)+\mu_i|G_i|\). Both extremal cuts are exact for semistable grades at their slopes. If one only wants to detect the class of the generic cut from growing-window tests, take every center zero. Then the error is a fixed finite constant divided by \(S\) in the rank estimate. The recovered row prices need a separate argument using tilted cylinders with the row itself as reference.

For several interacting predicates the useful observation is functoriality of both extremal optimizers. An integral arrow which sends all the named conditions into the corresponding ones sends each extremal optimizer into its counterpart. For answers \(P,Q\) compare \(P\cap f^{-1}Q\) and \(Q+fP\), using the induced integral generic isomorphism of their increments. I used this in two ways.

* For the balanced product \(F(M)=H\otimes_\Lambda M\), the quotient from \(H\otimes M\) gives the lower inclusion \(F(P)\subseteq P_{F(M)}\). For the reverse, coinduce by \(x\mapsto(a\mapsto ax)\). Exactness of \(F\) on the quotient \(M/P\) identifies the preimage of the coinduced \(P\) exactly. This works with the finite flatness tests of b24:calgebra.
* For a filtration with integral lifts, give each ordinary scalar pattern \(B_i\) its own row optimum \(P_i\). A single generic formula realizes these answers. Let \(H_i\subseteq T^{d_i}\) impose the equations saying that a tuple sends every relation of \(B_i\) to its named spectator relation. Intersect \(P_i\otimes T^{d_i}\) with \(A^{d_i}\otimes H_i\), sum diagonal blocks and add over \(i\). On scalar pattern \(j\) this is the sum of \(hP_i\) over the scalar pattern homomorphisms \(h:B_i\to B_j\). Functoriality bounds it above by \(P_j\) and the identity gives equality. The two copy indices are necessary. There is no bilinear equation in this construction. For a charged filtration include every filtration stage as an extra predicate. Then a nonzero map can only land at an earlier or equal stage, with no smaller linear coefficient. The argument survives the change of slopes.

For tensor words, order the tuples of steps by decreasing sum of centers, breaking ties by increasing sum of the step indices. Under permutations of equal slots add entire orbits. On a representative the stabilizer acts on the scalar labels and the multiplicity tensor separately. Apply the finite group matrix units on the multiplicity tensor alone and on the corresponding lifts. The slot relations split across these blocks even when a permutation moves a slot relation to another slot. A block of size \(b\) contributes its orbit size times \(b\) times the scalar tensor dimension, with weight the actual rank of one diagonal idempotent. Computing that last rank by a classical permutation character without measuring it would be unjustified. The first moment errors add over slots with the product of the other ranks as multiplier.

### Successive calls without measuring an invariant queried factor in coordinates

Let \(J\subseteq T\) be invariant under a fixed finite group of integral operators generating the spectator tests. Constant matrix units split \(J\subseteq T\) into copies of \(eJ\subseteq eT\). A whole projected formula on the blank then restricts by replacing \(eT\) by \(eJ\), even for local witnesses lying outside the domain. The charged objective has value \(\sum_e\int v_e(t+x)\,dK_{eJ}(x)\), using only the scalar slope laws of the actual query factors and ordinary row optimizations.

For successive optimizers a common slope mesh is needed. Greatest uncharged optimizers at the same mesh thresholds persist under refinement. The total absolute error of the resulting grade laws is at most \(h|W|+H(M)+H(-M)-M|W|-d(W)\). Repeating old rows on substeps preserves every old approximation. This gives a joint sequence for all earlier predicates and calculations. A later interval cannot simply be replaced by a rank-close interval. First impose membership in \([L,R]\) by subtracting \(p(|L:X|+|X:R|)\) at fixed \(p\), and pass to \(p\to\infty\) by the upper and lower scalar tails. For an endpoint of known degree the single reading \(h_Z(q)=\sup_X(d(X)-q\Delta(X,Z))-d(Z)\) lies between the larger and the sum of its two tails. A finite stopping certificate follows.

For a greatest optimizer at a jump, approximate the penalized values at strikes \(0,s,\sqrt s\) to \(s^2\). A near optimizer at \(s\) has total rank at least the unperturbed greatest rank minus \(2s\). Its join with that greatest optimizer is nearly optimal at zero and its rank is bounded by the right secant at \(\sqrt s\) plus an error tending to zero. These together give rank convergence. Use the opposite perturbation and the meet for the least optimizer. For a projected cut, the degree is obtained at the end by unrestricted distance penalties. Rank convergence alone need not give convergence of the degrees of projected approximants.

### A single uncharged test of the candidate domain

This is the shortest way I found to justify the domain replacement at b20r:onescale. For \(K\subseteq J\) write \(c_I(p)=\sup_{Z\subseteq I}(d(Z)+p|Z|)\). If \(K_p\) maximizes the scalar reading inside \(K\), compare a competitor \(Y\) with \(Y\cap K_p\). For \(g(Y)-g(X)\le L(|Y|-|X|)\) on inclusions, supermodularity of \(d\) gives
\[
 (d+g)(Y)+(p-L)|Y:K_p|
 \le (d+g)(Y\cap K_p)+c_J(p)-c_K(p).
\]
The loss is sharp over this entire class, witnessed by \(g=p|\cdot|\). In particular \(K=J\), \(p>L\), gives complete equality of the optimizing sets on the full domain and on the smaller scalar optimizer. This covers all fixed blank distance tests at \(p>\sigma+\sum p_b\), including after replacing the penalties by local ones. The scalar optimizer need not itself solve the charged problem. It contains all the charged optimizers.

On a smaller interval, combine this comparison with the reversed comparison for the lower endpoint. Both scalar readings at the appropriate positive and negative prices can be necessary. For an invariant part \(J_*=\bigcap_g gJ\), the scalar defect \(c_J-c_{J_*}\) is bounded by the sum of the defects against the individual translates. Supermodularity on domains makes \(c_J+c_K-2c_{J\cap K}\) a pseudometric. Testing a generating set suffices with a factor equal to the sum of word lengths. For an additional arbitrary coordinate tensor one convolves the scalar defect with the coordinate slope law, splitting the upper tail after a prescribed cutoff.

### Remote reads

A denied local image is the full local rank minus the intersection length with the preimage of the partner mask. Component capacity permits a direct repeated comparison when the total activation probability there is at most one. For collisions, a joint image gives an upper bound, exact when its greatest maximizer splits at the tested outputs. Alternatively retain \(q_r\le p_r\) summing to at most one for the optimizer alone. The omitted denied length is nondecreasing in the competing cut. On a fresh draw this makes the adaptive inequality stronger, while the endpoint error telescopes over the nested thresholds to \(T\sum_v n_v\sum_{r\mid v}(p_r-q_r)s_r\) once. The actual independent draws and the resampling estimate must keep their original probabilities. This does not prove the underlying horizontal gain or packet identifications.

### Removing price assumptions on visible domains

For a rank limit \(D\) of finite-price cuts, define \(D[s]\) by length continuity at fixed duration. This does not install a saturated bundle for an infinite-height cut. A relative local approximation with error \(\delta\), a rational \(D'\) within rank \(r\), and any competing \(Y\) of height at most \(B\) give normalized intersection error
\[
    \delta+2r+(B+H(D'))/S .
\]
One chooses \(D'\) to estimate the error, then takes \(S\) large. Its height need have no bound as \(r\to0\). Boundedness is required only on near optimizers at a fixed price, and follows by comparing with zero. This extends the numerical recognition criterion to arbitrary visible predicates in the rank closure.

For the actual selection comparison there is an even shorter method. A generic intersection reward at fixed weight can be replaced by the reward on an old rational rank approximant with uniform error. This uses no spare local capacity. After imposing the upper and lower endpoints as generic penalties, the old comparison applies before removing any penalties. For a blank \(Z\) on an old visible restriction \(J\) minimize \(H(Y)+p\Delta(Y,Z)\) on \(J\). This one old choice at tolerance \(\eta\) works against every later proposed \(X\subseteq J\) satisfying \(\Delta(X,Z)\le\delta\), \(H(X)\le B\). Its height is at most \(H(X)+p\delta+\eta\) and its rank distance to \(X\) at most \((B+\eta)/p+2\delta\). The proposed output itself need have no old description.

The remaining issue was attainment for upper and lower endpoints of infinite height, especially with graph incidences between several variables, where monotonicity of the optimizers as a penalty varies is unavailable. b12:rclosed uses that \(F-nP\) is supermodular for the nonnegative submodular defect \(P\). Let \(v_n(z)=\sup(F-nP+zr)\) and \(v=\inf_n v_n\), where \(r\) is total rank. At \(s=2^{-j}\), choose increasing penalties \(n_s\) giving values at \(0,s,\sqrt s\) within \(s^2\) of their limits. A perturbed near optimizer has rank at least \(v'_+(0)-2s\). Crucially, a later optimizer at \(t\le s\) is still almost optimal when tested at the earlier penalty \(n_s\), since \(P\ge0\). Supermodularity gives the same control on the join, so its rank is bounded by the right secant at \(\sqrt s\) with vanishing error. The two cuts are Cauchy. The limit has zero violation and is greatest by optimal rank. Use opposite signs and the meet for least. This proves the hard-constraint transfer directly from old unconstrained values and common near optimizers. The feasible finite-degree witness used for a lower bound on \(v(0)\) can live in a larger system. For a graph incidence the defect is input rank minus intersection rank with the graph on two repeated blocks. Literal incidence at individual samples still needs its own repair argument.
