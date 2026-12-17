# Arithmetical specializations and three rank tests

17 December 2026 UTC. I use the [record families](../../arrays/cyclotomic/records.tex) at 0ac0b67b34d12c20d092276217c20476f576586f0bd134b826bfc018963a18c7 and [ordinary projection calculation](../../arrays/cyclotomic/projection.tex) at 8f1c14dc101d84d0b38ed619e693281cb74a4accc92c0a39ca76f8d8d298e481. These tests concern proposed approaches to the three-exponential abc problem. They impose their own hypotheses and do not imply the proposed bound or rule out other projections.

## AR3-X01. A specialization with no additive error coordinate

For each of the three marks give all the groups in that mark one common quotient record
\[
    Y_i=M_i(x)/G_i,\qquad G_i=\prod_{\nu\text{ at }i}g_\nu^{e_\nu}.
\]
This is an integer on the original data since the grouped factors are relatively prime. Use \(\mathcal B,\lambda_i,a_\nu,\mathcal R\) and the other weights from the ordinary projection calculation. In particular \(G_i Y_i=M_i(x)\) and \(Y_i\) has nonnegative degree \(\lambda_i-\sum_{\nu\text{ at }i}e_\nu a_\nu\). Use the weight bounds of that calculation on the auxiliary records, with the truncation at zero on the small power quotients.

Now adjoin to \(\mathcal R\) independent monic relations
\[
    B_\nu^k=g_\nu,\qquad C_i^k=Y_i
\]
and, if desired, \(k\)-th roots of any of the other auxiliary records, each with just its monic relation. The \(Y_i\) may be added to \(\mathcal R\) before this operation. Adding them does not affect the estimates of the previous calculation. The remaining removed variables are still free over the fraction field of \(\mathcal B\). At the regularity step each \(Y_i\) belongs to \(\mathcal B\), and in the last section over that fraction field it has the stated degree bound. For weights on the roots, use \(a_\nu\) on \(B_\nu\), the degree of \(Y_i\) on \(C_i\), and the corresponding old weights on other roots.

Take the sheet
\[
    A_i=C_i\prod_{\nu\text{ at }i} B_\nu^{e_\nu},\qquad
    Y_{\nu,\mathrm{root}}=
             C_i\prod_{\substack{\mu\text{ at }i\\\mu\ne\nu}}
                       B_\mu^{e_\mu}.
\]
Here \(A_i^k=M_i(x)\), \(A_1^k+A_2^k=A_3^k\), and each \(Y_{\nu,\mathrm{root}}\) is a compatible \(k\)-th root of \(M_i(x)/g_\nu^{e_\nu}\). These expressions have weights at most the assigned original \(\lambda_i\) and \(\lambda_i-e_\nu a_\nu\). One can multiply each by a chosen \(k\)-th root of unity over the ground field without changing this conclusion.

Suppose an identity \(P=m_0^h Q\) holds on this ring of roots, with \(P\ne0\), \(m_0=t d\) in the original ring, \(h\) a nonnegative integer. Then
\[
             \deg_\omega P\ \ge\ kh(\lambda_2+D_g).
\]
Indeed, expand the sheet expressions, where the weighted degree has not increased. Over the original ring the monic extension has the free basis of monomials in the adjoined roots with each exponent below \(k\), by repeated division. In any coefficient each full block of \(k\) copies of a root goes to its original record. Hence each coefficient of \(P\) has a representation of original weighted degree at most \(\deg_\omega P/k\). Take a nonzero such coefficient in the identity. Since \(m_0\) belongs to the old ring, the corresponding original coefficient of \(Q\) is multiplied by \(m_0^h\). The last three steps of the [ordinary projection calculation](../../arrays/cyclotomic/projection.tex) give the claimed bound. The same argument with \(d\) alone in place of \(m_0\) gives the lower bound \(kh D_g\). If the only auxiliary records used are \(q_\nu\), one uses just their translations, the regularity argument at the \(g_\nu\) and the degree section for \(q_\nu\).

One can test such an identity on all the points on the displayed sheet over an algebraically closed field of characteristic prime to \(k\). Use parameters in the original open subset with all entries being rooted nonzero. Each specialized monic relation then has \(k\) distinct solutions and their Cartesian product detects every basis coefficient by interpolation. The original free parameters detect each coefficient since they vary over a nonempty open subset of affine space, with only finitely many rational denominators excluded. A root of an identically zero auxiliary symbol should be suppressed rather than using this distinct-root argument on it. Restricting to a particular smaller family can lose the test.

The motivation is that the multiplicative relations between the roots are then compatible with taking Teichmüller lifts. There remains the additive relation \(A_1^k+A_2^k=A_3^k\). Removing the additive error variables of the more general family does not itself remove the ordinary projection obstruction. In particular the weight gap in the previous calculation still applies with these choices.

## AR3-X02. Two Taylor coordinates cannot by themselves hide a large degree

Let \(k,T,J\) be positive integers with \(J\le T\), work in characteristic zero or characteristic \(p>kT\), and take variables \(X,Z,U\). Suppose
\[
      W(X,Z,U)-X^{kT}\ \in\ (X-Z,U-Z^k)^J.
\]
Then \(\deg_{X,Z}W\ge k(J-1)\), counting total degree in the first two variables alone. In fact give \(X,Z\) weight 1 and \(U\) weight \(k\). The homogeneous component at weight \(kT\) satisfies the same congruence because the ideal is homogeneous. At \(X=Z=1\) this component is a linear combination of \(U^{T-i}\) with \(0\le i\le\lfloor\deg_{X,Z} W/k\rfloor\), congruent to 1 modulo \((U-1)^J\). If the claimed lower bound fails there are fewer than \(J\) such powers and all have strictly positive exponent. On including the constant, their derivatives of orders \(0,\ldots,J-1\) are linearly independent. Indeed the first square minor has entries \(\binom{T-i}{a}\) for the Taylor coefficient of order \(a\) with the constant column at exponent 0. These are evaluations at distinct residues of the polynomials \(\binom{z}{a}\) of increasing degree and nonzero leading coefficient, so the determinant is nonzero.

For finite data, assuming the stronger identity of polynomials without checking the degrees can give an invalid obstruction. An explicit sufficient hypothesis is vanishing of the ordinary Taylor terms of total degree below \(J\) at every \((z,z,z^k)\) for more than \(B\) distinct \(z\), where \(B=\max(kT,\deg_{(1,1,k)} W)\). Indeed substitute \(X=Z+v,U=Z^k+w\). Each coefficient of \(v^a w^b\) with \(a+b<J\) in the difference has degree at most \(B\) in \(Z\) and has that many prescribed roots, hence vanishes identically. This gives the stated ideal membership and recovers the lower bound.

## AR3-X03. A height obstruction to compressing all phases at one site

This is the determinant argument also found independently by the price calculation. A precise one-variable form includes the following variant in two exponents. Let \(K\) contain the \(N=kT\) roots of unity and \(\alpha\ne0\), \(\alpha^k=v\) for a positive integer \(v\). Suppose \(W\) is a space of polynomial tags in \(X,B\), with basis \(P_1,\ldots,P_d\). The target points are \(X=\alpha\eta,\ B=\eta^k,\ \eta\in\mu_N\). Assume \(W\) contains \(1,X,\ldots,X^{N-1}\), that the joint log height of the coefficient matrix is at most \(h\), and the joint log height of the \(d\) by \(N\) matrix of evaluations is at most \(h_*\). Joint log height here sums positive log maximum-entry norms with the local degree weights as in the earlier calculations. Then
\[
        \frac{N(N-1)}{2k}\log v
          \ \le\ d h + N h_*+\log(d!).
\]
To prove this, select \(d\) columns of the coefficient matrix giving an invertible minor. In these columns the first \(N\) coordinate rows for the monomials \(1,\ldots,X^{N-1}\) must all be present as pivot coordinates. Otherwise a nonzero member of \(W\) would vanish in the selection, contrary to invertibility. Order those \(N\) columns first. Replace them simultaneously by the target evaluation columns, leaving the other \(d-N\) pivot columns fixed. Dividing the new determinant by the old determinant gives
\(\det((\alpha\eta)^j)_{0\le j<N,\eta\in\mu_N}\).
For instance, multiplying by the inverse pivot matrix first makes the unchanged columns the last coordinate columns, and the first \(N\) rows represent the specified monomials. The squared absolute value of the Fourier determinant is \(N^N\) by the character sum, at every embedding. The absolute value of \(\alpha\) at each embedding is \(v^{1/k}\). At finite places the denominator determinant may be arbitrarily small, so its positive log alone cannot be dropped. Instead bound the logarithmic height of the ratio by the sum of the weighted logarithms of the maximum of the two absolute determinants, using the product formula on the denominator. This is at most \(d h+N h_*+\log(d!)\) by determinant expansion. Keeping just the lower archimedean bound for the height of the ratio gives the displayed result.

One concrete proposal had \(B=\eta^k\) visible on the target, and the small target rows \(X^iB^j\) with \(0\le i<k,\ 0\le j<T\). These do give \(N\) independent evaluation rows, and the polynomial \(X^k-vB\) vanishes identically there. However reconstructing all \(X^h\) through \(N-1\) by combining those rows with further vanishing rows faces the displayed inequality. If \(h\ll T\log(v)/m\) and \(h_*\ll T\log(v)\) with small enough constants, \(d\) must be at least of order \(mN\) up to factorial terms. This test does not preclude a packet using carefully selected linear combinations of angular moments only. It also does not address a system whose coefficients are large but whose actual helper values are small.
