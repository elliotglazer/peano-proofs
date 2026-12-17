# Elementary line dilation and the higher-step problem

17 December 2026 UTC. Working mathematics for the conditional radical method. Use the notation and pins in [the starting record](starting-point.md), in particular [the four-level manuscript, §6](../../../four/modules/transport.tex), SHA-256 `30ebe6d8529215cee0fdbe00ba3b007138b786830efd49e35e95f55875877d8f`. The following verification covers one interpolation block on a first superdiagonal. It does not establish the required central transport.

## T3-P04. Dilation on a line

Take a number field \(K\), finitely many labels, masks over \(K\), and arbitrarily large certificate primes splitting completely in \(K\). At a chosen place above such a prime, coefficients integral there have reductions in \(W_s(\mathbf F_p)\) via the degree-one unramified quotient. Exclude the finitely many primes needed to treat any fixed list of masks, scalars and invertible matrix reductions. For an elementary move \(e(t)=I+t E_{i,i+1}\), pre-mask \(g\) and fixed \(d\in K^\times\), the packet at \(ge(dt)\) depends only on the residue of \(t\) in \(\mathbf F_p\) by right invariance. The line lemma in §6 still holds in the parameter \(t\). Indeed its test vector at variable \(T'\) is formed with \(e(d[T'])\). Each slot of weight \(p^j\) involving \(T'\) has degree at most \(p^j\), and the carry to be conjugated is \(e(d([x+u]-[x]-[u]))\) in the same subgroup of the normal form calculation. The weight calculation for a conjugated increment is unchanged. Cartier extraction of powers congruent to \(P-1\) still divides by \(P\) because the parameter is over the prime field. Thus an arbitrary packet member at a node extends to a vector polynomial of degree at most \(L_0q\) with the same aperture estimates.

Fix the interpolation parameters of §6. Write \(m\) for the number of nodes, \(\nu\) for the number of orders, and \(D=m\nu\). Let \(\Phi\) send scalar polynomials of degree below \(D\) to the list of coefficients of orders \(0\le h<\nu\) in their translations by each \(j=0,\ldots,m-1\). This map is invertible by polynomial division at the pairwise distinct nodes. For \(t\ne0\) put
\[
  S_t=\Phi\big(f(X)\mapsto f(tX)\big)\Phi^{-1}.
\]
It transports the repeated masks \(ge(dj)\) to \(ge(dtj)\) with leakage at most \(C_a\sigma\). To check this, keep \(m'=m-\lceil L_0 q/\nu\rceil\) nodes in the basis construction. For each prescribed packet basis vector multiply its polynomial extension by each cardinal polynomial at that node for the first \(m'\) nodes. The product has degree below \(D\). Its samples on the original grid lie in the packets of aperture \(a+\sigma\). The new samples at order \(h\) are \(t^h\) times the old polynomial's order-\(h\) samples at \(tj\), again in the enlarged packets. The \(m'\nu b\) inputs are independent since their evaluations on the chosen nodes are triangular with the indicated leading vectors. The two aperture losses and omitted nodes are bounded exactly as for the translation operator. The inverse uses \(S_{1/t}\).

At finite places the polynomial entries of \(S_t\) in \(t\) have common denominator dividing \((m!)^{2\nu}\) by the cardinal polynomial proof. At infinity, if \(|t|\le D'\), the sum of absolute coefficients of any row, including the coefficients in an extra increment \(Z\) of \(t\), is at most
\[
 D(m+1)^{(m+1)\nu} 4^D ((2+D')(m+1))^D.
\]
Here \(X=j+U\), and the two factors substituted in \((t+Z)(j+U)\) have coefficient sums at most \(1+D'\) and \(m\). Hence the logarithm of the row bound is at most \(12D\log(2+m+D')\), more than sufficient. Joint bounds over a block layer use that denominator once per place and the largest size among the blocks at infinity.

## T3-P05. A correction for the scalar shift

At a degree-one unramified simulation place \(\mathfrak l\mid\ell\), with \(\ell>m\), suppose \(t,t_*\) are units reducing to the same value. For \(u=0,\ldots,b_s-1\), let \(c_u\) be the least nonnegative integer representative of \((t_*-t)^u\) modulo \(\mathfrak l^{b_s}\). Such representatives exist by the degree-one identification, with \(c_0=1\). Set
\[
  \widetilde S_t=\sum_{u<b_s} c_u [Z^u]S_{t+Z}.
\]
It is congruent to \(S_{t_*}\) modulo \(\mathfrak l^{b_s}\) by Taylor's identity. It is invertible over \(K\) since its reduction at this place is invertible. For the rank loss, expand
\[
 f((t+Z)(j+U))=\sum_{l\ge0}[W^l]f(tj+W)\,(tU+Zj+ZU)^l.
\]
At order \(U^h Z^u\) only \(h\le l\le h+u\) occur. For \(l<\nu\) their rows are scalar multiples of the old order-\(l\) rows, since \(t\ne0\). Each node carries one output packet for every order. The identical row relations therefore hold on the packet discrepancy. Only the last \(b_s\) rows of each node can add to its rank. Their relative cost is at most \(C_{\rm dim} b_s/\nu\), as in the original translation repair.

The archimedean row bound before taking logs is multiplied by at most \(\ell^{b_s}\). For a rational parameter \(t\) at the helper, denominators introduced by \(t\) itself divide \(\mathrm{den}(t)^D\) even with the increment. Clear these denominators within each helper, using their product or the maximum power of a common base there. One can keep exact congruence by multiplying the clearing factor \(d_0\) by its least positive inverse modulo \(\ell^{b_s}\) when \(\ell\nmid d_0\). This costs at most \(b_s\log\ell\) besides \(\log d_0\) and only the maximum over the helpers is needed at infinity. For reciprocal parameters apply this construction to each inverse layer directly. Inverting a corrected operator by an adjugate could introduce very large extra denominators.

## T3-P06. Why a reciprocal construction is unfinished

Consider matrices on three coordinates \((x,y,z)\), with law
\((x,y,z)(u,v,w)=(x+u,y+v,z+w+xv)\).
If an algebraic number \(a\ne0\) and its reciprocal were available as independent grid directions in the first and second positions, commutation across their grid offsets would cost only rational central translations since \(a a^{-1}=1\). A first attempt was to start with \((i,j,z+ij)\), dilate the \(j\) variable by \(1/a\), then interpolate in the first direction to obtain a shift by \(a\). This fails before the second operation. The intermediate masks are
\[
                    (i,j/a,z+ij/a).
\]
Varying \(i\) through a first-step line must keep the actual last coordinate fixed. For \(j\ne0\) and irrational \(a\), an integer change in \(z\) cannot compensate \((i'-i)j/a\) for distinct integers \(i,i'\). Starting with the other dilation produces the analogous obstruction. Merely enlarging the integer box, or estimating its boundary fraction, does not correct that equality.

A further caution concerns the differential obstruction. Regard masks over a rational function field in \(t\), and set \(\eta(g)=d z-x\,d y\). For a line \(g\exp(uN)\), where \(N=U E_{12}+V E_{23}\) and \(U,V\) can depend on \(t\), one has
\[
 \eta(g\exp(uN))
   =\eta(g)+u(V\,dx-U\,dy)+\tfrac12 u^2 (V\,dU-U\,dV).
\]
This follows by substituting \((x+uU,y+uV,z+xuV+u^2UV/2)\); the terms with \(du\) cancel. If the form vanishes at three distinct parameter values it vanishes at every value, by solving the Vandermonde system over the function field. In particular exact packets organized by such lines with rational starting points and formal equalities in \(t\) continue to have zero form through any finite number of such steps. A central translation by \(t\) adds \(dt\). The observation applies to exact symbolic incidences, not to arbitrary matrix rank bounds or specializations satisfying a high-degree algebraic relation.

A related proposed workaround was to leave the first coordinate unobserved, with a public common second coordinate \(t\). One then sees the variation of \(\eta\) with the hidden first coordinate, but removing \(t\) by common left translation brings all the inputs back to rational masks. In this common gauge the same obstruction remains. These tests isolate a difficulty in obtaining higher-step moves from the line lemma, even though the lemma and the correction themselves are available.
