# Paying for large powers by ordinary columns

17 December 2026 UTC. Arithmetic construction [assembled here](../checks/branch.tex), from the three sources in [branch](../branch), the common [place calculations](../modules/fields.tex) and [scalar clearing lemma](../modules/clearing.tex), with the fixed inputs itemized in [the hash list](../checks/branch-hashes.txt). This is a second conditional version, separate from [AR3-F](roots.md). It uses the same target inequality and depends on its own branch obstruction, defined in the text.

## AR3-B01. Branch count

The suggestion behind this version was to enlarge \(k\) until even the real root of an arbitrary entry has very small height, then create \(k\) independent columns instead of placing a factor of \(k\) in the row-to-column ratio. We use \(k=3^{200X}\), \(M=k!\). At each nonzero recorded integer \(v\), separately, the variable positions are
\[
      X=\eta\, v^{1/k},\quad B=\eta^k,\quad C=(M/\eta)^k,\quad E=0,
      \qquad 1\le\eta\le k.
\]
In the Witt ring and the ordinary ring the entry expression is
\(M^{-k} X^k C+E\), and the equation \(BC=M^k\) holds.
When the original record is zero use just the variable \(E\) instead. Omitting those branches is necessary because distinct values of \(\eta\) then give the same \(X\).

Give \(X\) the weight of the original entry and give the other variables weight \(k/L^2\), also at a zero record. The extra cost per occurrence in the weighted degree is at most \(k/L^2\). In the low representative calculation an \(X_0^{kP}\) block is replaced on jets by \(B(U)(v(U)-E(U))\). Since the number of such blocks is bounded by \(L\), and \(B,C,E\) have joint degree at most \(LP\) before the replacements, the new cost is bounded by \(3kP/L\). The two \(x_i\) are always nonzero records. The binary residues and the unused positive slots therefore fit in the original contact gain, with the same constants as in AR3-F.

## AR3-B02. The matrix over all parts

Use the two row lists over all variables once each. With \(l\) nonzero records there are \(k^l\) parts in the columns, all Taylor orders through \(j_0\) in every part. The polynomial \(m=M^{k(1+\sum b_\nu)}td\) has integral coefficients. Its value at every target is one and the same positive integer, and its log coefficient sum is at most \(k^3 L\). A target monomial with exponent of order \(k T\) in an \(X\) can have high archimedean cost. This cost is proportional to its weighted degree times \(H/k\) plus the harmless factor \(\log k\) per exponent. The coefficient estimates and factors depending on \(B,C\) can be estimated with \(k^6 L^2<H\). At the helper the same variables \(B,C\) are used. Its values of \(X\) are \(\eta\) times the small integer approximant and \(E\) supplies the exact residual. In particular all helper matrices are integral over the rational integers.

Distinct nonzero \(X\)-centers over each coordinate give ordinary selectors by the remainder theorem on powers of linear factors. Their product costs \(\le10QLkJ\) in weighted degree. The available surplus \(20 Q L k J\) on the row list covers this and an independent degree \(J\) Taylor polynomial in **all** coordinates, including the expensive \(B,C,E\). This proves full column rank over \(K\) and provides one inverse polynomial matrix in characteristic \(p\). At label \(\eta\) the columns of the first target part multiply to the columns of the corresponding identity block. At a helper, the two blocks coincide on the full columns, so every integer combination used for the simulated difference vanishes. This is a simultaneous matrix, with the test imposed one block of columns at a time.

The row count costs a factor \(k\) for each \(X\), and no such factor for \(B,C,E\). Thus the counts give
\[
        \log(r/d)\le100Q\log L<n,\quad
        \log r\le H',\quad [K:\mathbb Q]\le k^Q\le e^{220QX}.
\]
This last figure now affects the number of simulations. The variant takes \(\lceil e^{1500QX}\rceil\) helper primes in a narrower log range. All column parts multiplied by the number of helpers are still fewer than \(e^{2000QX}\). This supports the numerical form of the hypothesis. The geometric lower estimate and rank decomposition for transports depending on the individual parts have not been assumed from the earlier one-part argument.

## AR3-B03. Local scaling at the helper prime

At \(\ell\equiv2\bmod3\) consider an auxiliary matrix over \(K\), integral at the assigned place. Suppose its denominators at other places over \(\ell\) divide \(\ell^a\). The scalar of [the clearing lemma](../modules/clearing.tex) multiplies the whole matrix, preserves the assigned congruence, and makes it integral over \(\ell\). Its archimedean bound uses \(O(QL H)\) once, independently of \(a\), besides \(\max(a,b_{\rm sim})\log\ell\). For example if \(a\le e^X T\), \(H'>2^{X^2}\), and \(\log\ell\le e^{-799X}H'\), the total bound is smaller than \(e^{-700X}TH'\). The construction works even if several records generate the same elementary subfield. Clearing a scalar before raising it to a large power would lose this estimate.

This argument alone does not align fractional offsets with an integer mask lattice. When \(\gamma=(\alpha-u)/\ell^{s-1}\) is integral at the assigned place, the denominator lemma can help with the height of a matrix depending on \(\gamma\). It does not make \(\gamma\) an integral combination of \(1,\alpha\) on a common list of mask positions.

## AR3-B04. Caution on a Taylor modification

Let \(\beta^{rk}=v\) and \(u\) be an integer approximating \(\beta\) at a simulation prime. Put \(f=\sum_{h=0}^{s-1}\binom rh u^{r-h}(\beta-u)^h\). Then \(\beta^r-f\) has a factor \((\beta-u)^s\). On the other hand the additional residual \(\widehat v-f^k\), with rational integer \(\widehat v\), has coefficient \(-rk u^{rk-1}\) on \(\beta-u\). As a polynomial in a formal variable this is a unit at the simulation prime for \(rk,u\) units. Replacing a single entry by this truncated polynomial does not give a simultaneous factorization of all motions into \(s\) factors vanishing at that prime. A proof using the true algebraic relation \(\beta^{rk}=v\) would have to control the corresponding high-degree terms or a different set of auxiliary variables. This is an obstruction to a particular formal argument.
