# PO-X · Projection, fourth moment and recovery checks

17 December 2026. Additional checks of the common proof. These are independent of the ordered upper examples. Input hashes appear in [the list](../INPUTS.sha256), with scope PR-03, [pr:fourth and pr:loss](../../phase-root/cubic.tex) at 1278ba10 and [pr:recover](../../phase-root/strength.tex) at 6af92a30. Also checked the fourth-power, centered comparison and final transfer paragraphs of [the quadratic density improvement](../../phase-walsh/drafts/02-density.tex) at 3ff28ea8. The scripts [cubic.py](cubic.py) and [fourth.py](fourth.py) are diagnostics with [exact outputs](cubic.txt) and [mixture outputs](fourth.txt). They do not produce or verify an infinite kernel representation.

## PO-X1 · Ordinary and exceptional frequencies

Write \(V=\mathbb F_2^k\) and \(W_k\) for the separate support cube, one bit for each nonempty subset of size at most d. At \(d\ge2\) the masks \(q_U=1+1_{U^\perp}\) with \(\dim U=d\) are sum-free, since sums of two are supported on a fraction at most \(2^{1-d}\), strictly below \(1-2^{-d}\). The cubic vanishes by finite character orthogonality. Equality of sums is equality of subsets in V because multilinear Boolean interpolation is unique. For two distinct spaces put \(C=U\cap U'\), \(r=d-\dim C\), \(A=U^\perp\), \(A'=(U')^\perp\). In \(A\triangle A'\), points on opposite sides cannot sum back into the set. On the same side they do so precisely when their classes modulo \(A\cap A'\) differ. There are \(2^r-1\) classes on each side. When \(r\ge2\), connectedness on each side and the two spans recover the original pair. For \(r=1\) the graph is empty, and the span of the full support recovers \(C^\perp=A+A'\). Thus there is no collision across different C in this branch, but collisions within each C are possible and frequent.

For fixed C of dimension d−1, add the exceptional mask \(q_C\) to the extension family. The resulting affine mask space is \(q_C+L\), \(L=1_{C^\perp} V^*\), of size \(Q=2^{k-d+1}\), and does not contain the zero mask. Extension by \(\ell\) adds \(1_{C^\perp}\ell\) to \(q_C\). Orthogonality identifies the affine projection with multiplication by \(\chi_{q_C}\), averaging along \(L^\perp\) in the **word** cube, then multiplying again. For an indicator f this projection has sup norm at most 1/2 by first subtracting 1/2. Removing the coefficient \(a_C=\widehat f(q_C)\) bounds the projected extension part \(h_C\) by \(1/2+|a_C|\le1\).

Write \(h=Pf,\ H=\mathbb E h^2,\ H_C=\mathbb E h_C^2\), with one fixed table. Expanding the Fourier coefficients of \(h^2\) gives the exact split
\[
 \mathbb E h^4=H^2+
 4\sum_{\{U,U'\},\ r\ge2}\widehat f(q_U)^2\widehat f(q_{U'})^2+
 \sum_C(\mathbb E h_C^4-H_C^2).
\]
The middle term costs at most \(2H^2\). Each U contains \(2^d-1\) hyperplanes. Thus the final term is at most \((2^d-1)H\), as in pr:fourth. The third moment and projection identities give
\[
 -2mA=\mathbb E(s-m-h')h'(s+h'),\qquad s=2f-1,\ h'=Ps,\ A=\mathbb E(h')^2,
\]
because the term \(m\mathbb E(s-m-h')h'\) vanishes even if \(m=2b-1\) is not the actual mean. With \(B=\mathbb E(s-m-h')^2\), the tablewise estimate gives \(\mathbb E(h')^4\le(4\cdot2^d-1)A\), hence \(B\ge(4/9)\kappa^2 2^{-d} A\). The relation \(A+B\le4b(1-b)+4e\) and the displayed scalar comparison in pr:loss then give the claimed tolerance.

## PO-X2 · Falsification examples

One cannot simply treat the full-rank family as collision-free or infer \(\mathbb E h^4\le C H^2\) for fixed C independent of k. Fix one of the hyperplanes above and take
\[
 f=(1+\chi_{q_C}(2\,1_{L^\perp}-1))/2.
\]
Only the affine coefficients and the constant occur. The coefficient at \(q_C\) is removed in P. Consequently
\[
 h=\chi_{q_C}(1_{L^\perp}-1/Q),\quad
 H=(Q-1)/Q^2,\quad \|h\|_\infty=(Q-1)/Q,\quad
 \mathbb E h^4/H^2=Q-2+1/(Q-1).
\]
At \(Q=8\) this is \(43/7\). The cruder uniform linear estimate used in the article survives.

There is a separate obstruction to using squared error alone. Take f Bernoulli with mean 1/3 and \(g=f-1/3\). Independently choose \(z=(t-1)/t\) except with probability \(1/(1+t^3)\), when \(z=-(t-1)\). Set \(h=gz\). Direct averaging gives \(\mathbb E z=\mathbb E z^2\to1\), \(\mathbb E z^3=0\), \(\mathbb E z^4\to\infty\). Thus h is the orthogonal projection of g onto its own span and \(\|g-h\|_2\to0\) with vanishing cubic, yet \(\mathbb E g^3=2/27\) and the fourth moments of h are unbounded. This tests the logic of an abstract shortcut. This projection is not asserted to be a full-rank Fourier projection.

## PO-X3 · A localized Jensen calculation

Here all expectations may average over an arbitrary random table and a uniform word, using tablewise projections. For \(a=\mathbb E f\) in \((0,1/2]\), use \(g=f-a,\ h=Pg,\ H=\mathbb E h^2,\ R=a(1-a)-H,\ A_0=\mathbb E_{\mathrm{table}}\sum_C a_C^2\). The other density half follows by complementation. The auxiliary masks \(q_C\) are distinct outside the projection, and they are absent from \(h^2\) since every sum of two full-rank masks has weight strictly below \(2^{1-d}\le1-2^{1-d}\). For the strict inequality even two distinct annihilators share zero. The extension cost obeys
\[
 \mathbb E_x h_C^4-H_C^2
 \le H_C/4+(|a_C|+a_C^2)H_C-H_C^2
 \le H_C/4+9a_C^2/16.
\]
Using \(H_x=\mathbb E_x h^2\le1/4\) in each table gives
\[
 \mathbb E h^4\le C_0 H+9A_0/16,\quad C_0=(2^d+2)/4.
\]
Write \(X=\mathbb E h^2g\). Since \(\mathbb E fh=H\), Jensen on \(f=1\) gives \(X\ge H^2/a-aH=H(1-2a-R/a)\). The constant and auxiliary projections are absent in the pairing with \(h^2-H\), and the cubic is zero. Consequently
\[
 X^2\le(R-A_0)(\mathbb E h^4-H^2)\le R(C_0-H)H
 \qquad(R\le H).
\]
The last step uses \(9R/16\le(C_0-H)H\). Thus for \(\rho=R/(a(1-a))\le1/2\),
\[
 (1-\rho)[1-2a-(1-a)\rho]_+^2\le \rho(C_0-H).
\]
This is supplementary. The quadratic-density proof sharpens it by tracking where the error lies.

## PO-X4 · Sign recovery

For pr:recover the law conditional on data is a product on the supports \(I\). Multiplicative subset inversion expresses each unit \(X_I\) as a product of at most \(2^d=w\) aggregate units or conjugates. Imaginary parts telescope against the conjugate product. Squaring and summing gives the \(w^2 e\) bound on the expected deficit from the nearest sign. On a product of at most \(p=k^d\) factors the absolute difference of the real parts from the rounded product equals half the squared distance to a sign. This yields \(p^2w^2e\). Uniform subsets of the whole set or of any complement of I include the empty set, costing at most \(2^{1+d-k}\). Using the gap from pw:gap gives the stated \(\zeta\) separately on each specified set, since \(k-d\ge d\).

When only one coefficient is resampled, suppose both masks are full rank and their unchanged restrictions to the complement of I have full rank. Pick a basis of d columns in the complement. Replacing one column by any column in I leaves at least one complementary column because \(d\ge2\). The determinant of each such replacement therefore avoids reading coefficient I. These tests give identical coordinates for both representations. Other columns in the complement are read in the same way, with the basis columns already known. Hence the disputed coefficient agrees. Conditional independence both preserves the resampled law and gives \(\mathbb E\sigma_I\Re z_I=\mathbb E\sigma_I\Re X'_I\), leading to the union cost \(3\zeta\) and the factor of two on a sign change. The remaining product bound uses factors clipped only from below by \(\max(0,\sigma_I\Re z_I)\). No upper bound on \(m_I\) beyond the displayed hypotheses is needed.

Two essential hypotheses have concrete tests.

* Let \(C=\langle x_i+x_d:i<d\rangle\) on \(k\ge d+1\) sites. Extend it by \(x_{d+1}\) or \(x_{d+1}+x_d\). Both spaces have dimension d. The difference of their masks is \(1_{C^\perp}x_d=\prod_{i=1}^d x_i\), a single coefficient. On the complement of those d sites the rank is only one.
* With a random full-rank U let \(X_I=\sigma_I(U)\). Trivial conditioning fails independence. All real-product means are \(\lambda_{k,d}\) and imaginary errors zero. The probability of a negative d-set coefficient is \(\prod_{i<d} (2^d-2^i)2^{k-d}/(2^k-2^i)\) by counting invertible submatrices. This is below 1/2 at all eight tested calibrations. Thus at least one factor vanishes for every full-rank candidate when \(m_I=|z_I|\), since each candidate has some basis of d columns. The claimed lower bound would fail without conditional independence.

For a valid noisy example condition on U and multiply each sign independently by \(1,-1,\mathrm i,-\mathrm i\) with probabilities \(1-2u,u,u/2,u/2\), \(u=e/(10p)\). Each mean multiplier is \(m=1-3u\). A product of t factors has imaginary-square expectation at most \(tu\) and real expectation at most \(\lambda_{k,d}+t(1-m)\). With \(m_I=m\) the matching term is \(m^{\#I}\ge1-(\#I)(1-m)\). The diagnostic checks these rational majorants at all support sizes and the successive parameter inequalities. This review ends at pr:recover. The subsequent measurement and long-block applications are separate.

## PO-X5 · Degree-two improvement

The numerical and fourth-power paragraphs of pw:fourth, pw:centered and pw:threshold in the indicated density draft were reviewed. For \(Y=c+\chi_{q_C} h_C\) in sign normalization, \(|Y|\le1,\ \mathbb E_xY=c,\ \mathbb E_xY^2=H_C+c^2\). Expanding both sides verifies the displayed equality for \(\mathbb E_x h_C^4-H_C^2\). In particular the cost is at most \(H_C+c^2\). Distinct linear masks \(q_C\) lie outside the full-rank family and its sum set \(\mathcal D_k\). In that notation one can even replace \(6A+B\) by \(6A+B-D\), by Bessel on those auxiliary masks. Jensen applied to \(f=1\) gives \(\mathbb E h^2\xi\ge A(2u-(1+u)r)\). The constant must remain in \(\mathcal D_k\) as table-wise means can differ. Cauchy–Schwarz against \(h^2-A\) then gives pw:locate. All of this holds for mixtures of table sizes because each square has the asserted support before averaging and A is the joint second moment.

Taking the component bounds of pw:class, the real-mean estimate and pw:cut as inputs, the r≥2/5 branch gives \(11r/200\ge22/1000\). Otherwise \(A\ge3v/5>5/12\) and \(6+B/A-A\le25/4\). It follows that \(D/v\ge(12/125)[2u-(1+u)r]^2\). The quadratic lower bound in the manuscript has minimum \(59879/2788500\), exceeding \(213/10000\) by \(9679/55770000\). At \(a=81/250\) the resulting count lower value is \(80757/625000000\), strictly above \(1/10000\).

The final compact transfer uses finite probability tables on every support cube. The means at individual words and common-exterior consistency are linear closed conditions. Feasibility of every finite prefix gives a joint limit by the single simultaneous table extraction used in the article. Grouping into M-site blocks sends common exteriors to common exteriors and reads the correct multiples at the endpoints. Finite obstruction then gives a strictly separating probability vector by minimizing the squared positive parts, with room for rational weights and sufficiently small consistency errors. On the physical cube use one random thinning and a common exterior for each whole chart. The scalar and matrix versions of pr:restriction at 735c354d apply because each repeated new cell is a fixed prescription and \(o(j)\le v_0^2\). The error bound \((2^{v_0^2}/\lfloor n/v_0\rfloor)^{1/2}\) holds even conditional on the thinning. Averaging then restores the required means. Distinct endpoints have joint retention probability \((a/b)^2\), giving the proposed factor with the correct orientation. This check covers the use of the limiting class and cut estimates, and does not certify their separate proofs or the twist argument.

An auxiliary algebra test in [fourth.py](fourth.py) splits the sum set by the constant, shared-line and trivial-intersection frequencies. Their squared masses \(D_0,D_2,D_4\) are paired with costs bounded by \(A-A^2,3A+B-D,2A\), respectively. Thus
\[
 (\mathbb E h^2\xi)^2\le
 (q_0D_0+q_2D_2+q_4D_4)
 \left((A-A^2)/q_0+(3A+B-D)/q_2+2A/q_4\right)
\]
for any positive weights. This follows by orthogonal decomposition and weighted Cauchy–Schwarz. The tested rational weights are \(1.44,0.94,0.69\). This supplemental inequality needs no limiting classification and is not used for the displayed density figure.
