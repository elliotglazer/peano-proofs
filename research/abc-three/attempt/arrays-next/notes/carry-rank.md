# A rank formula for polynomial digits and a divisibility check for compressed masks

17 December 2026 UTC. The experiments here are local to the proposed three-level abc argument. For Witt coordinates and weights I use the conventions of [the variable-lift calculation](../variable.tex), SHA-256 f9282f505a3bf4d0da1f6c00a20d51216e987418c8a187edb5e8202c8ae54679. For label weights by place I use the product formula there. These elementary facts check two proposed savings in the number of publicly exposed indices.

## AR3-X04. Exact dimension in a first carry

Take a nonconstant \(P(X)\in\mathbf Z[X]\) of degree \(k<p\) whose reduction modulo \(p\) still has degree \(k\), and an odd prime \(p\). In length two consider \(P([X])\) formed in the Witt ring, with ordinary integers mapped into that ring. Its second coordinate is
\[
       C(X)=\big(P(X^p)-P(X)^p\big)/p\bmod p.
\]
For this calculation first use the integer polynomial ring. The ghost coordinates of an integer are the same integer in both positions, so the two coordinates of the polynomial before reduction follow by the ghost equations. The displayed quotient has integral coefficients by the Frobenius rule modulo \(p\).

Write, uniquely,
\[
        C(X)=\sum_{a=0}^{p-1} X^a C_a(X^p).
\]
Over the ground field the span of the \(C_a(U)\), \(1\le a<p\), has dimension exactly the number \(r\) of distinct nonzero roots of \(P\) over the algebraic closure of \(\mathbf F_p\). In fact differentiate the characteristic-zero quotient first, then reduce:
\[
        C'(X)=X^{p-1}P'(X^p)-P(X)^{p-1}P'(X).
\]
Work over a splitting field. In the fraction field,
\(P'(X)/P(X)=\sum_{z}m_z/(X-z)\), where \(m_z\) is the multiplicity. Also
\[
 \frac{1}{X-z}
  =\frac{\sum_{b=0}^{p-1}X^b z^{p-1-b}}{X^p-z^p}.
\]
Since \(P\) has prime-field coefficients, \(P(X)^p=P(X^p)\). In the coefficient of residue class \(a-1\) modulo \(p\) the first summand of the derivative makes no contribution. Consequently
\[
    a C_a(U)
       =-\sum_{z\ne0}m_z z^{p-a}\frac{P(U)}{U-z^p}
               \quad(1\le a<p).
\]
The rightmost polynomials are independent by evaluation of their distinct simple poles after division by \(P(U)\). The coefficients for \(a=p-1,\ldots,p-r\) are a Vandermonde matrix times nonzero diagonal factors \(m_z z\). Thus the dimension is \(r\). Rank does not change on extending the coefficient field, by the minor test. In particular for a separable degree-\(k\) polynomial with nonzero constant, all polynomials of degree below \(k\) occur in this span. The \(a=0\) term of \(C\) is not needed.

This rules out a specific compression. If the first positive coordinate on \([X]\) is to be expressed exactly as
\[
          C(X)=\sum_{i=1}^{D} A_i(X) B_i(X^p),
               \qquad\deg A_i<p,
\]
then \(D\ge r\). It is insufficient in general to exploit the fact that powers of the one fixed polynomial \(P\), taken through any given small degree, use a small list of ordinary rows. The first carry already has the displayed larger rank. This is a polynomial identity calculation, so it does not exclude cancellation after multiplying by other factors, working on only selected label jets, or selecting \(P\) with special multiplicities.

One version of the phase proposal uses two ordinary coordinates \(X,C'\), a target branch \((X,C')=(\eta D_0,\eta^{-1})\) with \(D_0\) independent of the branch, and a digit value \(P(X C')\). There is a separate target rank limitation if the allowable test rows are linear combinations of the \(X^i(C')^j\) with \(|i-j|\le h\). On ordinary jets of total order through \(J\) at all the branches together, their row rank is at most \((2h+1)(J+1)\). Indeed each monomial equals a pure power of \(X\) or of \(C'\) with exponent at most \(h\) times \((X C')^a\). The latter can be replaced on the entire list by its expansion in the \(J+1\) powers of \(X C'-D_0\), as this expression vanishes at every branch. The argument is valid over any field and applies without a degree bound on the exponent \(a\). With \(k\) branches a desired full column rank \(k\binom{J+2}{2}\) therefore requires \(2h+1\ge k(J+2)/2\).

## AR3-X05. Local rank collapse in a common tag matrix

Let \(K\) be a number field, \(A\) a matrix of algebraic integers of characteristic-zero rank \(D\ge1\). At a finite place \(v\) over \(\ell\) let \(e_v\) denote the ramification index and \(n_v=[K_v:\mathbf Q_\ell]/[K:\mathbf Q]\) the normalized local weight. For any finite list of finite places let \(r_v\) be the rank of its reduction over the residue field there. Then
\[
      \sum_v n_v(D-r_v)\frac{\log\ell}{e_v}
           \le D \sum_{w\mid\infty} n_w
                  \log^+\|A\|_w+\log(D!).
\]
Here the norm is maximum entry. Choose a nonzero \(D\)-row square minor. Modulo the maximal ideal at any listed place the minor has rank at most \(r_v\). Integral elementary row operations over the localized integer ring with unit determinant can put its reduction in row echelon form, so at least \(D-r_v\) rows are in the maximal ideal. The determinant has valuation at least \(D-r_v\). The product formula, integrality at all other finite places and determinant expansion at infinity now give the estimate. The same proof uses \(b_v(D-r_v)\) at a place if it has a row reduction with \(D-r_v\) rows in the \(b_v\)-th ideal power. This stronger conclusion does not follow from residual rank alone.

For example, Vandermonde tags on \(D\) distinct elements \(z_i\in\mathcal O_K\) are independent in characteristic zero. Reducing them at the finite place leaves rank equal to the number of distinct residues, by Vandermonde on representatives. Even for a different tag system, if the \(D\) images are independent in characteristic zero and the tag of \(i\) depends only on the residue of \(z_i\) after reduction, the same number is an upper bound on \(r_v\). Consequently suppressing a fixed positive fraction of the dimension on many places forces the corresponding lower bound on the joint height. This concerns a single common matrix. Maps that vary with the simulation prime require a separate argument.
