# Protocol A working notes on modularity and growth

## Start from the number test

Fix a short integral equation, \(D=6|\Delta|\), and the original coefficient test at \(4\). The constant, precision and omitted Euler factors all matter. In particular restoring five after a parabolic comparison concerns a *good* five. At \(5\mid D\) the zero coefficients on multiples of five must stay zero. RA takes
\[
 U=2^{2(k+b+3)},\qquad
 h=U(b+2U+10),\qquad
 b_{k,b}=\frac{(-1)^k}{k!}\sum_{n\le U}a_n n^{-4} L_h((n-1)/(n+1))^k.
\]
The problem at the end is a rational inequality of absolute accuracy \(2^{-b}\). No derivative or eigenfunction is an extra existential input.

ML and MI have a common sufficient conclusion, membership of the deleted Fourier series in the indicated full cusp space. ML uses a single lower shear to force decay, then finite interpolation. MI gives a rational common eigenvector on a finite list and extends its good equations. The latter is a stronger intermediate objective than needed for a single growth inequality. I tried shortening the last part without carrying a common eigenform through the entire proof.

## How much of a cusp series must agree?

The first attempt kept the full summation cutoff \(U\). It works but grows with \(k\). Instead for \(x=\log n\) the bound \(x^k/k!\le e^x=n\) costs one power uniformly in \(k\). We can afford that power when the coefficients are bounded by \(\sigma(n)\). In fact
\[
 \sum_{n>Z}\sigma(n)n^{-3}
 =\sum_{d\ge1}d^{-3}\sum_{a>Z/d}a^{-2}\le4/Z .
\]
The equality can be used only at finite cutoffs, enlarging the final positive sums. Twice this tail is \(2^{-b-1}\) at \(Z=2^{b+4}\). That leaves more than the loss from the prescribed log polynomial.

Using \(n^2\) instead of \(\sigma(n)\) here would give a harmonic majorant. Using Hasse on both series would require an independent theorem on the new cusp vector. For the elliptic series the elementary count \(|a_p|\le p\) already suffices. The good recursion has characteristic roots with product \(p\). In the real case normalized by absolute value, both lie in \([1,p]\) if the trace magnitude is at most \(p+1\). Pairing opposite monomials proves the local divisor bound. The complex case uses the geometric mean of opposite divisors. This gives the right majorant without local Galois input.

At the analytic step the same divisor bound is useful a second time. The exact rectangular sum gives \(\sum\sigma(n)e^{-ny}\le2y^{-2}\). Thus the transformed function at zero is bounded at all positive imaginary arguments. That does **not** imply its constant is zero. Here I require the actual zero average at this cusp. In the applications the input really is cuspidal after inclusion, deletion and twisting. When all one has is the lower shear for the original elliptic series, ML proves zero constant using its stronger Hasse-based estimate \(n^{15/16}\).

The single-cusp proof in AH1 is sufficient for the original constant. To retain the weighted sum of absolute Taylor coefficients it is useful to stay inside the finite polynomial ring from the beginning. Use \(s=4+z\), \(z^{k+1}=0\), norm \(\sum |h_j|r^j\). The sign in the inverted integral is negative because \(g(iw)=-w^{-2}f(i/w)\). The two tails then cost
\[
       2(R-1)!+(r-3)!c^{r-2},\qquad R=r+4.
\]
The exponent \(r-2\) is from integrating \(w^{r-3}e^{-w/c}\). A blanket estimate by a larger positive power of \(w\) would lose powers of \(D\).

## Inverse gamma bookkeeping

Bounding \(m^{-s}\) and every factor of \(G_m=s m^{-s}\prod_{j=1}^m(1+s/j)\) separately makes the large norm grow with \(m\). Moving all factors to the quadratic bound also loses too much. Split immediately after \(R\). The first block has product at most \(\binom{2R}R\), the remaining quadratic penalty is at most \(e^R\). In the exponential term combine \(\log(2\pi)\) before taking absolute values. The parameter lies between \(\log(2\pi/R)-1/R\) and \(\log(2\pi/R)\), so the negative sign costs just \(e(R/6)^{r-4}\). At \(r=4\) the real center cancels the cost of this factor.

Recover the coefficients on radius \(1/2\), independently of the large norm estimate. The beta polynomial is exact. The elementary difference bound has integral cost \(2!+2\cdot1!+6!+2\cdot5!=964\). Together with the small norm of the inverse and the original series it fits \(2^{33}/m\). This is where one chooses \(m\) after \(r,k\) and the final tolerance. No finite pointwise bound on the translated function is substituted for a sum of absolute coefficients.

The elementary divisibility \(N\mid6912D^2\) is sharper than \(N\mid72D^3\). At \(2\) the excess exponent after taking \(D^2\) is at most eight, at \(3\) it is at most three, and all remaining exponents are covered. The result at \(8\) has exponent twelve in \(D\), compared with nineteen in the original growth constant. The original \(K,b\) must still be retained in every reference to the RA witness.

## From a finite rank failure to a rational cusp series

A vector in the desired simultaneous kernel can have first coefficient zero. Normalizing that coefficient is not generally possible. One approach is to take a minimal nonzero coefficient and apply a Hecke operator. For a finite comparison this still gives no uniform bound at the unconstrained indices.

Use instead the rational functional \(\lambda(T)=\operatorname{tr}(T|_V)/\dim V\) on the common kernel. Direct duality on the full cusp lattice produces a single rational cusp series with coefficients \(\lambda(T_n)\) and first coefficient one. The tempting multiplicativity assertion fails. Two scalar components with \(T_{13}\) equal to \(1,-1\) have compressed trace zero there and trace \(-12\) at \(169\), whereas a trace-zero eigenform gives \(-13\). The only products that must be scalar are supported on constrained primes. This distinction makes room for different cusp vectors at different precisions.

For unconstrained indices prime to the level, each eigenvalue separately has modulus at most \(\sigma(n)\). Use the triangular representatives of \(T_n\) directly and the quantitative global bound on \(y|u(z)|\) for a cusp vector. This avoids producing a common eigenbasis in a new field depending on every index. For \(n\) meeting the level the coefficient bound is unnecessary. The final deletion takes place at \(N\), where every bad prime has exponent at least two. In particular \(U_p\) lowers to \(N/p\) before \(V_p\) raises the level back. Twisting after deletion consumes just the primitive character with squared conductor dividing \(N\).

There are two different uses of a common kernel. For the implication to one growth coefficient, a vector only on the good primes up to \(2^{b+4}\) suffices. For the switch from a companion the next argument uses the actual unrestricted deleted series or the exact rank implication already proved from it. Substituting the short list into that comparison without the good-prime extension would leave a gap.

## Pitfalls about the determinant

The ordinary integral basis is not an orthonormal basis. For example conjugating a diagonal matrix by an integral shear of determinant one gives a nonsymmetric upper triangular matrix. The positive norm belongs on the cusp space after the parabolic characteristic-polynomial square. I wrote out the trivial-deck calculation with \(W\) of rows \((p,b'),(Mp,pd)\), \(pd-Mb'=1\). Its determinant is \(p\). Both the factor \(p^{-1}\) in the transfer representatives and the determinant-normalized slash are needed to get \(T_p\), with no extra scalar.

The coefficient prime in the last action can be fixed to three. The good-prime comparison tests \(p\nmid D\), so the omitted-coefficient-prime complication for some auxiliary common lists does not occur at this last step. The companion and earlier local comparisons still have their own conditions. The reduction used in the finite span is \(A/3A\) for the actual image module \(A\). The submodule \(3(\mathbb Z/9)\) has nonzero relative reduction and zero image in the ambient reduction. Treating them as the same would invalidate the precision-independent cutoff.

There is an easy size trap. The determinant cutoff is very large, but scales with the radical in the level and with the binary length of \(D\) in the last factor. Keeping the radical fixed and scaling a short equation can make even \(2^{b_*+4}\) exceed that cutoff at the fixed threshold four. The explicit power of two example in growth-trace.tex rules out an unconditional claim that five is the only prime needing recovery at that threshold.

## Shortening the existing positive coefficient test

The estimate from RA before dropping binomial weights is \(f_4(7/4)>257/1000\). It uses the actual finite rational \(f_4\). A direct estimate of the translated tail at distance \(3/4\) from the center one wastes most of the radius four. Mapping the disk by \(L=(y-a)/(1-ay)\), \(a=3/4\), sends zero to \(-a\), and \(4+4L=1+W\) with \(W=(7/4)y/(1-ay)\). The image of \(y_0=12/37\) is \(7/4\).

The arithmetic substitute for a circle integral is the loss identity
\[
      \sum_{i\le n}(u_i^2-v_i^2)=(1-a^2)w_n^2,
 \quad w_i=u_i+a w_{i-1},\quad v_i=w_{i-1}-a w_i.
\]
It proves that every coefficient of \(L^k\) costs at most one. Saturation at early degrees is harmless. The transformed tail at \(y_0\) costs at most \(B(12/37)^m\cdot37/25\). In the prefix only the first \(m\) translated coefficients occur and their weights are nonnegative. Thus even an assumption just of upper bounds \(d_{j,4}\le1/16\) gives at most \(1/4\). The margins \(1/160\) and \(257/1000\) leave a strict difference. The stronger sign conclusion is useful because the same witness guarantees positivity after translation under growth. No adjusted threshold or change to the original \(V\) is involved.

## What the signed tests must cover

The order of implication is essential. A failed determinant at the original equation forces a failure record at the one canonical argument selected before any character or disk search. The record supplies its twist. A fixed arbitrary twist for each equation would not suffice. For the record, a single normalized class function \(\psi/2\) suffices in the smaller mask argument. One must keep the three character tests and the actual torus orbit. The opposite odd orbit has the same three tests. It fails to represent the chosen lift. At ramified primes one must use actual inertia stabilizers and corrected arithmetic returns.

I kept two numerical implications separate. The AH1 §26 record gives a witness to a strict failure on ordinary rational endpoints with a common Taylor index. The smaller mask implication instead leads to a certified graph value \(V>1\). There is no monotonicity principle converting a counterexample on the larger family to one on a subfamily. The second implication reruns the character argument on its own family. In particular its discriminant allowance and the degree of the endpoint polynomial need not equal those of the first construction.

Before excluding any interval failure, the entire implication can already be written with only first-order universal inputs and existential finite traces. After excluding the graph failures one obtains \(G\) by the numerical determinant implication. The stronger analytic assertion for arbitrary representations from the PA Artin paper plays no role in this restricted composition. The separate PA modularity proof does use that stronger analytical input. Its transfer mechanism and the weak conservation argument are distinct.

## Why the full-space character can use the smaller dimension

ML §57 uses a character on the integral algebra of good operators on the full space at a divisor of \(N\), yet the exponent in its bound is the dimension \(d\) after deletion at every level prime. Treating the character as a vector on a reduced lattice would impose relations that need not hold in the integral algebra. Taking a determinant on the full space would lose the desired exponent. Two separate facts resolve this.

For the first, if a good word \(T\) vanishes after deletion, write \(P\) for the product of the deletion projections. It preserves the coefficient of index one. For every \(f\) in the full cusp space and every \(n\),
\[
      a_n(Tf)=a_1(PTT_nf)=a_1(TPT_nf)=0 .
\]
Only commutation of \(T\) with \(P\) and \(T_n\) is used. The projection \(P\) need not commute with every bad extraction \(T_n\). Consequently every good relation on the depleted space is already a relation on the full space and on the included lower level.

For the second, a determinant in several variables gives a candidate polynomial to evaluate at the character. Its individual coefficients can have multiplicities, which would cost a factorial in a naive bound. The leading monomial is better. Successively split each remaining simultaneous kernel \(U_{i-1}\) as the next kernel and the image \(W_i=(T_{p_i}-a_{p_i})U_{i-1}\). These are rational invariant spaces, orthogonal by positivity. In a leading monomial the \(d_i=\dim W_i\) entries chosen at this step contribute the determinant of this restriction. A simpler version dispenses with the multivariate polynomial. The product of the characteristic polynomials on these image factors, each evaluated at its own operator, annihilates the full space if the final kernel is zero. Its constant term has absolute value in \([1,\prod_i(2p_i+1)^{d_i}]\), and the sum of the \(d_i\) is exactly \(d\) in the case that needs contradiction. This gives the original exponent by rational elimination and a separate eigenvalue bound at each step.

At the threshold itself divisibility by the characteristic is possible. On an abstract single scalar factor \(T=6,a=-5,p=5\) the difference is \(11=2p+1\), and reduction modulo eleven has the target scalar. This example concerns the strict algebraic size hypothesis on abstract data.

The resulting rational character comparison fits the smaller cutoff of MI §45 with \(D_0=D\), because the ML list includes every good prime through \(Y\), including a good five. The cutoff based on \(X(3^8,D)\) is obtained from the scalar-action calculation at \(3a-2\) digits. It is distinct from the additive-span cutoff \(X(3^{8N^4+4},5D)\) for an arbitrary unprojected action. One should not infer that the former dominates the latter. The resulting implication is in weak arithmetic with the numerical character as a premise. Construction of those characters by the separate ML proof still uses PA.

## Reducing the number of prescribed fields

The first finite list from the weight-one converse would retain one prime for every action of each of four letters on each coset. Counting one per group element instead is much larger. A short Schreier generating set by itself is insufficient unless its bottom entries remain within the original cyclotomic search. A spanning tree with arbitrary lifts could produce words with exponentially large entries.

Use the right action on \(\Gamma_0(C)\backslash\mathrm{SL}_2(\mathbb Z)\). On each translation orbit fix a base representative with entries bounded by \(C\). This is possible since the first bottom coordinate can be scaled by a unit modulo \(C\) to its gcd with \(C\). The normalized bottom row is already coprime over the integers. Bézout supplies a short top row. Lift the rest of this orbit by consecutive translations. Its period divides \(C\), keeping all entries within \(C^2\). The corrections on translation edges are identities except at the closing edges. At infinity the closing transformation is already known.

The \(S\)-edges have no fixed points, since reduction modulo three would force a square root of minus one. Use the orbits of \(R=ST\) as vertices and the unordered \(S\)-pairs as edges. Every three-element vertex gives a product of the six corrections along \((ST)^3\) equal to \(-I\). At a one-element vertex this relation involves a cube. Recovering an edge there by taking a cube root would not be justified. Instead make all singleton vertices roots of a forest, or choose one root when there are no singletons. Drop each non-root vertex's edge toward its parent. Recover from the leaves using the product with a unique unknown factor.

The cycle-count estimate needs only transpositions. Concatenate shortest transposition decompositions of \(S,R,T^{-1}\). The product is the identity on cosets, and the edge graph is connected by transitivity. At least \(s-1\) of the transpositions must merge cycles because they join previously disconnected components. Therefore there are at least \(2(s-1)\) transpositions. If \(t\) counts translation cycles and \(f\) counts fixed points of \(R\), this gives \(t\le s/6+2-2f/3\). The retained correction count is at most \(\lfloor s/3\rfloor+2\). The correction entry bound \(4C^4\) remains small enough for exactly the search of MI §19.

The reduced list is an input to the transformation proof. To apply it to a failure of the original test, prove first that success on the smaller family gives the specified cusp form, then use the full converse. Conservation supplies a fresh failed record on the small family. This does not preserve an arbitrary original disk, which is why the mask proof is started with the new record. The extra prime used solely to kill constants in AH1 §22 calls no signed comparison.

