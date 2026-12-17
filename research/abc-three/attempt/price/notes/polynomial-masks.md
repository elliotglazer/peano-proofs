# Polynomial boxes, high roots and a local obstruction

17 December 2026 UTC. Mathematical notes complementing [the source inventory](starting-point.md) and [the line calculation](dilation.md). The following constructions yield low-leakage motions in the stated cases. The residual test below explains the remaining obstruction for a particular family of labels. The argument does not provide the full three-exponential theorem.

## T3-P07. One univariate mask for each linear summand

In the [four-level polarization calculation](../../../four/modules/polar.tex), §5, the label of a channel is a signed sum of \(f\) Witt coordinates. It is permissible to use \(f\) physically separate masks for that channel. Use a copy of the old packet for each summand with aperture \(a/f\) instead of \(a\), and take their tensor product together with the tensor product of the projections. In the decoder substitute the signed Witt sum of the central entries after undoing the separate output masks. The sum is the prescribed signed label plus the signed sum of the central increments. Slot \(j\) of this last sum has increment weight \(p^j\), and the degree estimate in any one mask is at most the old estimate by the slot homogeneity of addition. Every extraction on a good channel has total weight at most \(a qP\), so the capped weight estimate is unchanged. At bad channels the cap is charged once. The new packet dimension ratio is at most
\[
 \left(\frac{2fL_0}{a}\right)^{f W_0}.
\]
The alphabet costs in log size add across the masks, as do leakage estimates, by telescoping the product and bounding each other image by the dimension of its input. This matters when \(f\) is polynomial in \(s\). A box in \(f\) variables of total degree \(s\) would have many more than polynomially many coefficients in general.

## T3-P08. Expansion in one polynomial variable

Work with formal upper unitriangular masks over \(\mathbf Z[B]\) in size \(s+1\), and fix an algebraic integer \(\beta\) at which they will all be evaluated. Repetitions are allowed even if specialization identifies different polynomials. Take integral \(d\ge s\) and \(L\ge1\). In the box \(\mathcal X(L,d)\) use independent coefficients of absolute value \(\le e^{wL}\) at each step-\(w\) entry through degree \((w-1)d\). This includes degree zero at the first step. Put \(D=sd+1\) and \(C=s^2 D\). There are at most \(C\) scalar coordinates, with log size at most \(C(sL+\log 3)\).

Multiplication preserves the degree restrictions. If the multiplying mask has coefficients at step \(w\) bounded by \(\xi e^{wL}\), \(0<\xi<1\), then on either side the displacement of a scalar coordinate is at most \(sD\xi e^{wL}\). Indeed each product of entries contributes at most \(D\) scalar products to one coefficient and the step weights add. Thus the uniform law suffers mismatch at most \(2CsD\xi\) after pairing identical formal entries and completing the permutation. This uses no separation after evaluating at \(\beta\).

Let \(r_0=1+1/(8s)\), and take
\[
 d\le d'\le \frac{s}{s-1}d,\qquad M=\lceil e^{r_0 L}\rceil .
\]
Any \(u\in\mathcal X(r_0L,d')\) is a product of at most \(U=3s^4 2^s\) elementary first-step matrices \(e_i(P(B))\) with \(\deg P\le d\) and coefficients bounded by \(M\). First decompose into one-entry matrices in decreasing row order. For a step-\(w\) entry, the degree satisfies \((w-1)d'\le wd\). Divide the powers into blocks starting at \(i d\), \(0\le i<w\), each of length \(d\), including degree \(wd\) in the final block. Split coefficients in each block into \(w-1\) signed base-\(M\) digits and a remaining digit of absolute value at most \(M\). Thus each block is a sum of at most \(w\) expressions \(B^{id} M^j P_0(B)\) with \(j<w\), \(\deg P_0\le d\), \(\max|\mathrm{coeff}(P_0)|\le M\). Such an expression is a product of \(w\) factors of this type. Use \(P_0\), and equip the other \(w-1\) factors with \(B^d\) on \(i\) of them and with the multiplier \(M\) on \(j\) of them, allowing overlap. The elementary commutator identity in §6 of the [four-level transport](../../../four/modules/transport.tex) produces the entry in length at most \(3\cdot2^{w-1}\). This proves the assertion, including \(w=1\).

For every prefix \(F\) of such a word, entries of \(F,F^{-1}\) in step \(v\) have degree at most \(vd\) and coefficient sum at most \((UM(d+1))^v\) by expansion as ordered products. For an integer node \(0\le j<m\) on the next first-step move the nonzero entries of \(Fe_i(j)F^{-1}-1\) at step \(w\) have total polynomial degree at most \((w-1)d\). The two flanking factors have combined step \(w-1\). A bound for their coefficient sums, including \(j\), is \(m(UM(d+1))^{w-1}\). The ratio to \(e^{wL}\) is at most
\[
  \xi_0=m(2U(d+1))^s e^{-7L/8}.
\]
This allows exactly the input and output pairings of §6 for the passage from \(gF\) to \(gFe_i(P)\), with \(g\) uniform on the old box. The interpolation uses \(R_{P(\beta)}\) along nodes with integer offsets and the line estimate over a degree-one residue field. For fixed parameters the layers have leakage at most \(C_{a/f}\sigma+4CsD\xi_0\) per elementary move. Here and below estimates above one may always be replaced by one. The notation \(C_{a/f}=2+8W_0 f/a\) is from the cited interpolation bound. Passing from \(gu\) to uniform enlarged masks by conditioning on \(g\) has mismatch at most \(2C'sD'e^{-L/(8s)}\), with \(C',D'\) computed using \(d'\). The combined cost per step is therefore at most
\[
       U(C_{a/f}\sigma+4CsD\xi_0)+2C'sD'e^{-L/(8s)} .
\]
The log of the scalar shift bound at any embedding is at most \(r_0L+\log(2(d+1))+d\log^+|\beta|\). The common denominators of the interpolation blocks are the usual factorial powers, since \(P(\beta)\) is integral. Lists of masks, words, node offsets and factorizations are all constructed before choosing residue primes.

In particular, after expanding first at constant \(d=s\), one can double the polynomial range in at most \(2s\) further steps by using \(d'=d+\lfloor d/(s-1)\rfloor\). Indeed the increment is at least \(d/(2(s-1))\), and Bernoulli's inequality gives a factor at least two after \(2s\) such steps. The \(L\)-growth over these steps is at most \(e^{1/4}\). Large coefficients and many monomials require separate bounds on the log of the list size, but only polynomially many coefficients per entry are used if \(d\) is polynomial. Even at a large final degree the number of moves in each layer is independent of \(d\).

## T3-P09. A Taylor lift

Take odd \(k,r\) which are powers of three, \(v\ne0\) an integer, \(\beta^{kr}=v\), and \(\alpha=\beta^r\). At an unramified degree-one place \(\mathfrak l\) over \(\ell\) choose an integer \(0\le u<\ell^s\) congruent to \(\beta\) to order \(s\), assuming \(\ell\nmid 3v\). Set
\[
 Q(B)=\sum_{j<s}\binom rj u^{r-j}(B-u)^j,\qquad r\ge s.
\]
Then \(B^r-Q(B)=(B-u)^s H(B)\) for an integral polynomial of degree \(r-s\). In this displacement the powers and \(H\) split into \(s\) shifts divisible by \(\mathfrak l\) upon evaluation at \(\beta\), using \(B-u\) for \(s-1\) of the factors. Coefficient sums of the shifts before specialization are bounded by \((4+4u)^{r+1}\) by binomial expansion. Their individual log sizes after specialization are at most
\[
             (r+1)\log(4+4u)+k^{-1}\log^+|v|.
\]
Thus when this last number fits the price budget, and \(d\ge r\) and \(L\) fit the box budget, conjugated offsets for this word fit the same-degree estimates of T3-P08. Each shift can be corrected to the zero operator parameter modulo \(\mathfrak l^{b_{\rm sim}}\) as in the rational transport, using representatives in the prime ring for the correcting coefficients as in [T3-P05](dilation.md). At the smaller label \(Q(\beta)\), the positive log part is at most \((r+1)\log(4+4u)+(s-1)\log^+|v|/(kr)\), so taking a \(k\)th power can still keep this helper small.

## T3-P10. Where the formal construction stops

One extra coordinate in the branch method is the residual \(\widehat v-Q(\beta)^k\), with \(\widehat v\) an integer helper record. Consider the formal ideal \(\mathfrak m=(\ell,B-u)\) in \(\mathbf Z[B]\). Every member of \(\mathfrak m^2\) has derivative divisible by \(\ell\) at \(B=u\). In contrast
\[
    \left.\frac{d}{dB}(\widehat v-Q(B)^k)\right|_{B=u}
                        =-kr u^{kr-1}
\]
is an \(\ell\)-unit, even if \(\widehat v\equiv v\bmod\ell^s\). This rules out a formal decomposition of the residual into sums of products of \(s\) factors in \(\mathfrak m\), for \(s\ge2\). It remains true for degree-bounded identities after evaluation if \(\beta\) has degree larger than every polynomial degree in the proposed equality. The conclusion concerns only those identities. In particular the high relation \(B^{kr}-v=0\) itself has unit derivative and can break the obstruction.

The relevant four-coordinate encoding appears in [the arithmetic module](../../arrays/branch/gluing.tex), read at SHA-256 `3591c7cd23c58a78cc20598b57af10dd4a01d3bb4b6b2b05a4b14f6e7fab17dc`. The separate [clearing lemma](../../arrays/modules/clearing.tex), read at `bf1a50af81e5180f7f8d5ca1078ce851f7905a4472f9861533f3d9075602f6bf`, solves the other-place denominator problem for one matrix already integral at the assigned place. It gives no assertion that the offset lists of T3-P08 match on the two sides of a fractional shift. All proofs above are on finite lists and use no essential computer calculation.
