# An angular parameter and a rank obstruction

17 December 2026 UTC. This note records a precise candidate family of scalar motions and two difficulties with its activation. It uses the inputs of [T3-P01](starting-point.md), the [polynomial box method](polynomial-masks.md), the [common output calculation](output-profile.md) and the [two-mask placement](two-mask.md). The scalar calculation is separate from the existence of the required activation.

## T3-P17. Scalar motion

Fix \(s\ge2\), an algebraic integer \(\alpha\), an integer \(u\), and a degree-one place over a prime \(\ell>s\) with \(\Delta=\alpha-u\) in its maximal ideal. Let
\[
  C=s!,\qquad K=C^{s-1},\qquad
  Y=C\sum_{j=2}^s E_{j,j+1},\qquad
  c_a=(-1)^a\binom{s-1}a .
\]
Write \(e_1(x)=I+xE_{12}\), \(Y(b)=\exp(bY)\) using the terminating series. For an invertible parameter \(t\) the word
\[
 \prod_{a=0}^{s-1} Y(at)\,e_1(c_a\Delta t^{1-s}/K)\,Y(-at)
                        = I+\Delta E_{1,s+1}                         \tag{1}
\]
holds over the ring with \(s!\) inverted. In fact conjugating \(E_{12}\) gives \(E_{12}Y(-at)\), and all the resulting row matrices have pairwise zero products. The coefficient of the step-\(w\) unit is proportional to \(\sum_a c_a(-a)^{w-1}\). This is zero below \(w=s\) and is \((s-1)!\) at \(w=s\), by the finite difference formula. Thus (1) has the indicated positive sign and no negative powers in its final value.

Interpolate each \(Y\)-move using nodes \(Y(j)\) and parameter \(\pm at\). For each first-row move use offsets \(e_1(jt^{-s}/K)\) and scalar parameter \(c_a\Delta t\). These are allowed first-step lines over a sufficiently large prime field, with \(t\) specialized to an \(N\)-th root of unity and the field split at the chosen certificate prime. For \(Y\) the proof of the line lemma uses
\[
 Y([x+v])=Y([x])Y([v])Y([x+v]-[x]-[v]).
\]
A step-\(w\) entry of the final factor is a scalar multiple of the \(w\)-th power of an element with zero base, hence belongs to \(I_w\). For the middle factor its slot \(j\) has order at least \(p^j\) in \(v\). Conjugation of the free increment and extraction of the exponent class \(P-1\) work as in the elementary line. The dependence on the base letter has degree at most \(L_0qP\) in that proof by step homogeneity. For a direction \(e_1(jt^{-s}/K)\) the scalar \(t^{-s}/K\) just multiplies the Witt parameter in the elementary line, again preserving that argument.

Use formal first-row entries
\[
       K^{-1}\sum_{d=-s}^{-1} t^d(a_d+b_d\,A)
\]
and ordinary integral entries in the lower block. Specialize \(A=\alpha\). Multiplication and inversion preserve this pattern. Inserting node offsets before and after a move requires matching right multiplication by \(F e(j)F^{-1}\), where \(F\) is the prefix. All those conjugates lie in this formal pattern, even though \(F\) itself can have a constant term in the first row. For an \(e_1\) offset the possible exponents in step \(w\) equal \(-s+w-1\). For a \(Y\) offset the lower matrices commute with it, and the first-row change is a sum of the previous first-row entries multiplied on the right by lower terms of positive step from \(Y(j)-I\). The previous step-\(v\) first-row exponent is \(v-s\), and \(v<w\). Hence all resulting exponents are in the list. The factors \(C\) make all the lower coefficients integral. There are no powers of \(A\) beyond one. An absolute coefficient bound for all node conjugates with \(0\le j<m\) is, for example,
\[
        (4Cs(m+1))^{4s^2}(1+|u|),
\]
using the direct conjugation formula and the binomial sums. A box large enough that this is small relative to its lower step widths admits the offset pairings with a common permutation **as \(t\) varies**, using the finite integer coefficient estimate of T3-P08. Completing an injection to a permutation is done on the formal lists. The inverse pairing on the output is exact on the matched part. The permutation may depend on \(u\).

A formal box with this same pattern at every step can also use the short expansion and contraction operations. Factor a first-row entry as a sum of its formal monomials, each scalar coefficient expanded in the usual decreasing-row construction. Use the corresponding \(t^d/K\) or \(t^d A/K\) as a fixed direction on the first simple move and ordinary integer directions on all remaining moves. The scalar interpolations use the ordinary integer digits, including on that first move. The conjugated offsets remain in the pattern by closure. Each first-row entry costs at most \(2s\) times the elementary word count for an integer entry. No power of \(A\) is formed by multiplying first-row terms. The resulting scalar matrices are independent of \(t\), with the list permutations also independent of \(t\).

For \(n\) channels, at most \(f\) such separate motions per channel and common Hermite sampling length \(m\nu\), the scalar matrix for the whole family has polynomial degree at most
\[
                     d_R=3sfn\,m\nu
\]
in \(t\). The individual interpolations in (1) have parameter linear in \(t\) and degree below \(m\nu\). Fixed address permutations do not change this count. At \(t=0\) every interpolation in (1) evaluates to the identity as a **scalar matrix**, including when conjugated by the completed permutations. This specializes no actual \(t^{-1}\) in a group mask. Any common paths before or after (1) remain in the scalar specialization. Ordinary interpolation of the scalar matrix itself works on any \(N>d_R\) distinct nonzero values. The characteristic-zero height of the matrix uses the height of \(\Delta\) multiplied by the interpolation degree. When using the family in the basic arithmetic reduction this height requires a separate check. The branch scheme with \(\log k>200X\) was proposed in part to pay this cost.

## T3-P18. Lifted packets and Fourier truncation

Represent the formal first row with \(s\) separate physical first rows sharing the lower block, in an upper block matrix with identity in the top-left \(s\) by \(s\) block. The step weight of an entry in any first row is the step of the represented entry. Lower weights are unchanged. The ordinary product and inverse formulas, the lower ideals \(I_w\) and the factorization \(g=N(g)h\) remain valid by the same triangular recursion as in §5. In particular each extra row has its own linear dependence on the row and the shared lower factor. Summing the first rows is a group homomorphism to the original group. It sends \(\mathcal U\) into the corresponding old subgroup, so normalization after summation is compatible with the left action.

The automorphism \(\Gamma_t\) multiplies row \(d\) by the Witt unit \([t]^d\), leaving the lower block unchanged. Here and below \(t\) at the residue prime denotes the ordinary reduction of the root of unity. It is permissible to identify that root with the Teichmüller element on reduction to the Witt ring, since \(p>N\) and each root of \(X^N-1\) has a unique lift. The automorphism commutes with normalization by homogeneity of pure-slot multiplication and by uniqueness of the factorization. Its dual action \(D_t\) on packets has weight \(d p^j\) on the coordinate in row \(d\), slot \(j\). On monomials the weights add. At split primes \(p\equiv1\bmod N\), these are the same as the weights \(d\) modulo \(N\).

One can retain the full alphabet of lifted low testing monomials even when a decoder only uses the active row. For a passive testing monomial \(M\), apply to a lifted functional \(v\) the map
\[
             f\longmapsto \langle v,M\, f(N(\text{sum of rows}))\rangle .
\]
Take the lifted degree cutoff large enough for these products. If \(v\) is in a lifted packet, this functional is in the old active packet, by the increment-order estimate and the product rule for coefficients. Assemble the maps for all \(M\) at once instead of adding errors over separate monomials. For that assembly one uses independent passive first rows and the active row with the shared lower block counted only once. The change of variables from lifted rows to the sum and the other rows, followed by normalization of the sum, is triangular with inverse. The missing row can be recovered by subtracting the other rows in the full group and then normalizing. For this description take the passive rows as independent rows with no duplicate lower block. In particular the ambient-to-packet dimension ratio in the assembled representation is bounded independently of \(p\) by the weighted monomial estimates. A linear map into the active packet splits through its fixed section by the projection \(\pi\). This allows the old discrepancy proof to be applied to that factor. All coefficients in these operations, and any changes of the passive test basis, must be available at the corresponding sites.

For a single \(t\) shared by the whole product let \(F\) denote the input section of both lifted packet families, and let \(D_t=\sum_{j=0}^{N-1}t^j\Pi_j\) be the total action. Then \(D_t F\) supplies the moved packets. Choose a shift of the output grading for which the total dimension in the last \(d_R\) frequency spaces is at most \(d_R\dim V/N\), with \(V\) the full ambient product. Such a shift exists by averaging over all cyclic shifts. Multiplying all sections by a scalar power \(t^a\) makes this the relevant grading. Discard the last \(d_R\) Fourier terms. The remaining polynomial has degree at most \(N-1-d_R\), so the scalar interpolation at zero is valid jointly with the tag supplying that polynomial. For any \(t\) the discarded terms map into a common space of that small dimension. The log of the potential gain in rank is at least
\[
    \log N-\log d_R-\log (\dim V/\dim\text{ input}).
\]
The tag alone costs at most \(|AL|\log N\) on the stack. A joint packet operation can transmit a coefficient on the selected test position separately by an additional \(AT_0\) wire, at most \(s_A\log N\) for each such index. For instance the row shift by \(h\) in T3-P15 can be undone on the lifted system before applying \(\Gamma_t\), by doing the decryption at \(T_0\) and using the total frequency coefficient there. It would be incorrect simply to use \(h^{-1}\) on a packet already moved by \(\Gamma_t\) if only \(h\) and no information on \(t\) were available.

For clarity about scale, a proposed use with \(s_A\log N=20e X\), \(\log d_R+\log (\dim V/\dim\text{ input})\le\log N/10\) and at most one further selected \(AT_0\) transmission can pay both tag charges within the direct sum gain. The horizontal grouping \(\log N\le\beta\lambda' X/8\) of T3-P13 must also be checked. These are budget comparisons. In a full proof one must verify the **actual** cost of the truncated error by specifying how it is issued from the four sites.

The problem is that the target after truncation uses only the frequency-zero coefficient at \(t=0\). Its image lies in a single frequency space as well. It can therefore lose a full \(s_A\log N\) in price. For roughly equidistributed weights the error from the omitted bands can be larger than that target. A bound for the error alone gives no separation in this situation.

## T3-P19. Preconditioning and a hostile aperture test

A possible refinement is to choose arbitrary input matrices \(B_w\) and use
\[
 \sum_{w=0}^{N-1} t^{-w} D_t F B_w .
\]
On the grid reduce exponents modulo \(N\). Sufficient conditions for a polynomial of degree below \(N-d_R\) with constant term \(F\) are
\[
        \Pi_w FB_w=\Pi_w F,\qquad
        \Pi_{w-j} FB_w=0\quad(1\le j\le d_R)
\]
for every \(w\). They are equivalent to trivial intersection of the row space of \(\Pi_w F\) with the sum of the indicated neighboring row spaces. Indeed one can specify the right action to fix the first space and kill the others, and extend to a basis. At a helper the resulting columns belong to the desired packets. This argument is stronger than a dimension count, since it is the position of the row spaces that matters.

There is a simple test against this condition even when \(d_R/N\) is tiny. At a nonzero first-row base coordinate of weight \(1\) or \(-1\), rescale its variable \(Z\) so its value at the chosen mask is 1. Every packet of aperture \(a<1\) kills
\[
                  (Z^P-1)^q,\qquad P=p^{s-1}.
\]
The ordinary base difference has increment order at least 1, so the order is at least \(qP\), whereas the testing degree allows \(qP\) at a first step. Each term \(Z^{iP}\) has nonzero constant evaluation. Its frequency is \(\pm i\bmod N\). Thus when \(N>d_R\ge q\), at an endpoint of this interval of frequencies the corresponding row is in the span of the \(q\) preceding frequencies. Use the endpoint with the appropriate sign. This defeats the indicated preconditioning on that example. Allowing an input aperture smaller than the helper aperture makes no difference if both are below 1. The test exploits the \(P\)-th power and survives even though \(p\) may be much larger than all scalar matrix sizes.

## T3-P20. Paired tags

For an ordinary scalar transport \(R(t)=\sum_{a=0}^{d_R}R_at^a\), attach a tag \((t^i)_{0\le i<N-d_R}\) at \(A\) and the reciprocal tag \((t^{-j})_{0\le j<N-d_R}\) at \(T_0\). Averaging their product with \(R(t)\) over the grid gives the coefficient matrix \(R_{j-i}\), understood as zero outside \(0\le j-i\le d_R\). Indeed \(a+i-j\) is strictly between \(-N\) and \(N\). This gives the full desired diagonal \(R_0\otimes I\), together with a strictly triangular part. The latter can be suppressed by a grading **if only a lower bound on this tensor is needed**. On the \(l\)-th tensor power multiply basis vectors by the corresponding powers of an indeterminate with weights \(-i\) and \(j\). On the support every term has nonnegative total weight. The constant term is the \(l\)-th power of the diagonal part. Interpolation at \(l(N-1)+1\) nonzero points suffices over characteristic zero and gives sublinear log cost. A residue-field use requires the lift argument or a suitable finite extension.

This does not yet give a common augmented stack in the coupon argument. The triangular part can depend on the arithmetic prime through the permutations of (1), even if all scalar first-row moves are congruent to the identity there. Matching its coefficients at all places by arbitrary integer representatives would introduce a new height cost. Also a grading on one inserted tensor cannot simply be applied to that factor at the two outside sites, because those sites are not yet given the inserted position. These limitations remain even when the diagonal is large.

