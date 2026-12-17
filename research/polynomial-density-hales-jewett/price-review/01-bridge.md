# Fresh check of binary separation and its interfaces

The [source list](01-SHA256SUMS) records the exact SHA-256 digests. Its paths are relative to the sibling [price](../price/) directory. Check with `cd ../price && shasum -a 256 -c ../price-review/01-SHA256SUMS` in the matching snapshot. This review concerns those texts. Later findings or versions can be recorded separately.

I rederived the argument from [the energy maximum](../price/extreme.tex) through [binary separation](../root/plateau.tex). I examined the actual demands of the [random Weyl case](../arrays/b-mixture.tex), [selection](../arrays/b-statement.tex), [pure profiles](../arrays/b-ray.tex) and [atom argument](../rank-recurrence/binary.tex). The claims below review their hypotheses and applications of separation. They are not an independent proof of all the estimates internal to each of the three downstream branches. The [earlier inventory](../price/checks/ledger.md) covers construction of the joint sampler, including the scalar mass and the zero-component correction. No external input or numerical experiment is used in this additional review.

## HB-01. Geometry and energy

Use positions with independent symmetric bits including loops. Equal blocks of size \(h\ge K_0\), \(M\mid h\), suffice for the initial reduction, since changing a square on their logical union changes exactly its physical square, preserving every mixed bit. For a specified \(m\)-chart compare the physical density with the conditional density on each of \(L=\lfloor N/(hm)\rfloor\) disjoint lists. The normalized indicators of prescribed words have independent centered parts of variance at most \(2^{(mh)^2}\). Cauchy–Schwarz bounds the average error by \(2^{(mh)^2/2}L^{-1/2}\), for each logical assignment. Averaging assignments and taking the finite symmetric maximum before \(N\to\infty\) preserves the original weak bound \(\delta_0\).

For a block chart with labels \(a_i\), a coefficient on a cross cell \(I,J\) is \(B(\sum_{i\in I}a_i,\sum_{i\in J}a_i)\). The entire contribution from internal entries of any one block can be folded into the arbitrary loop function. Restricting a mixed edge going to an unchosen site makes it constant. This establishes hereditary inclusion for (E1), even if the original pairing is degenerate. For \(v=\Pi u\) the variational expression \(2\Re\langle u,v\rangle-\|v\|^2\) gives exactly \(\|v\|^2\). With singleton restriction and uniform exterior, both terms average to the original inner products. Thus \(M_N\) is decreasing, bounded below by \((D-1)\delta_0^2\), and every maximizer has density at least \(\delta_0^2\).

A tempting incorrect step would substitute a projection with only an \(L^2\) bound into squared norms under a change of law small in \(L^1\). At a point of probability \(t^2\), density multiplier \(1/t\) and projection size \(1/t\) would have an \(L^1\)-small density perturbation yet amplify its square integral to \(1/t\). The actual proof uses exterior clipping. For \(R=2^{K(K+1)/2}\), \(K=\sum p_i\), and \(m=\lfloor N/K\rfloor\), define \(Z=m^{-1}\sum w_i r_i\) as in (E2). Each \(r_i\) has second moment \(\le R\). The indicator \(w_i\) is independent of \(r_i\), so that
\[
 1-\frac{R}{(m-1)\epsilon^2}\le E Z\le1,\qquad
 0\le Z\le1+\epsilon+R/m.
\]
Thus
\(
 E(Z-1)^2\le\epsilon+R/m+2R/((m-1)\epsilon^2).
\)
Only the bounded mixed moment uses this last estimate. The squared norm of the original comparison vector uses the pointwise upper cap. This yields a simultaneous choice of \(N\) for any finite menu of \(p_i\) after the sampler and \(\epsilon\) have been selected. There is no reweighting of the actual logical sampling law in (E3).

## HB-02. Passing from the energy law to the infinite tables

The analog of the named root here is a variable fixed by finite permutations. It need not be measurable in the independent bits alone. The joint law is formed by the values of Boolean translates and the bits. At finite stages a permutation acts by reindexing the uniform injection, lengths and logical bits together and hence fixes the unedited truth value. This gives the required action on every finite cylinder. Flips act by toggling the bits and reindexing translate coordinates and preserve the law.

For any finite \(I\), evaluating the projected table at the actual word is an orthogonal projection on the full space: each forced entry, as a variable, is fixed by all internal flips, and the flips average any actual-word pairing to the uniform table pairing. These closed subspaces decrease for nested sets by (E1). If \(N\ge n\), the squared distance of these projections on the initial intervals is the decrease in squared norms. For every fixed \(n\), singleton restriction of the random larger chart of size \(l\) gives
\[
 E J_l(g_l)\le E J_n(\hbox{restriction})\le M_n .
\]
This statistic involves only finitely many translates, and convergence of the cylinders thus gives lower bound \(M_*\) at every \(n\). This step is essential since (E3) does not itself identify norms of projections on growing tables in the limit system. Squeezing by \(M_n\to M_*\) proves (B1). Agreement with all finite sets and permutation invariance hold by eventually including any prescribed finite set or permutation support.

In [the hierarchy](../price/hierarchy.tex), (P1) uses distributions rescaled by the physical \(L^2\) mass. Hence the selected total weights are at most \(\delta\), also obtainable by Bessel's inequality for (P4). The trivial weight is at least \(\delta^2\), since every \(F^{s,0}\) has mean \(\delta\) and the other terms cost at most \(2^{-s}\). With \(\sum w\lambda=0\), \(\delta\ge\delta_0^2\), \(D>\delta_0^{-4}\), orders \(\ge D\) cannot cancel that weight since \(\delta/\sqrt D<\delta^2\). If \(D=2\) already, this gives the immediate contradiction. Otherwise take a positive type \(2\le d<D\). None of these bounds require real Gauss means.

## HB-03. Mixed refinements and anchored extraction

For \(q(0)=0\) with nondegenerate symmetric biadditive polar \(B\),
\[
 q(x_1+\cdots+x_r)=\sum q(x_i)+\sum_{i<j}B(x_i,x_j).
\]
Doubling the group exponent kills \(q\), by expanding \(q(tx)=0\) for \(t\) the exponent. Its Gauss mean can be complex, with squared modulus \(1/d\) by translation of the squared sum. Thus the spectral polynomial for a fixed \(\lambda\) can select all refinements with that value simultaneously, separating other orders by \(|\lambda|^2\) and all other same-order values using a finite polynomial in \(z\). In (P4) the successive differences of the approximants have \(p\)-th powers bounded by a fixed constant times \((d^p/(D'+1)^2)^n\) at auxiliary cutoff \(D'>d^{p+1}\). Hence \(Y_\lambda\) has every fixed moment. The auxiliary cutoff need not equal the energy cutoff \(D\).

The enlarged detector in (B2) can be checked independently. Use \(k\) anchors for each label of the selected group and a finite alphabet of all edge values for the order-\(d\) types and every smaller pairing, including zero. In any other labeling choose a majority label in each anchor block. If the induced majority table disagrees anywhere, at least \(k^2/(4d^2)\) distinct edges disagree for \(k\ge2d\), including a possible diagonal-block disagreement. Equal tables require all majorities distinct, since the target rows are distinct. This rules out all smaller groups. At order \(d\), equality on the majorities gives a label bijection preserving the pairings. It is a group isomorphism, as multiplication of rows realizes addition. Every one of \(l>0\) deviations from this bijection costs at least \(k/d\) different disagreeing edges to nondeviants, with each edge charged just once. If the finite alphabet has size \(D_0\ge2\), independently forbidding one nontarget value per edge leaves union probabilities bounded per type or fixed majority bijection by
\[
   d^{dk}\exp(-k^2/(4d^2D_0)),\qquad
   (1+d\exp(-k/(dD_0)))^{dk}-1 .
\]
Both vanish. Enlarge \(k\) before choosing the edge polynomial to fit one distinct loop per unwanted loop value in each block. The resulting multiaffine loop factors distinguish refinements even when two have identical pairing and Gauss mean. In contrast, the edge polynomial alone already kills every smaller pairing. For a lower generator with arbitrary loop function, sum its anchor edge monomial coefficients at each fixed loop pattern first. This avoids applying the detector as if arbitrary loops factored into a single character. Degeneracies and additional fixed exterior bits do not affect the annihilation.

The linear model (P7) is an isometry for **one common forced chart**. All leaf-letter choices \(h\), full fresh words and anchor settings use exactly the same chart. On surviving assignments the designated cross reads \(B(h_i,a_i)\) after the label isomorphism. Fourier inversion in \(h\) gives (B3) with coefficients computed at zero fresh word. Orthogonality in the model actually gives
\[
   E c_a\overline{c_b}=\kappa d^{-n}1_{a=b}.
\]
Here \(\kappa>0\) is the total detected anchor mass, independent of \(n\). Every coefficient is fixed by the fresh flips. The joint vector is therefore independent of all fresh bits by flip averaging and independent of the externally sampled letters. This argument asserts neither joint independence of the coefficients nor higher-moment transfer by the isometry.

The ordinary projection estimate (E4), though dispensable for (B6), has the same mechanism. Typical labels have count \(\ge n/(2d)\) in each class. Comparing a second labeling to its class majorities costs either \(n^2/(16d^4)\) disagreements or \(kn/(2d^2)\) for \(k\) deviations from an isometry. This gives a uniform Gram row-sum bound. The rank of the lower span at fixed loops is at most \(C_d(d-1)^n\). Hence the typical contribution is \(O_d((1-1/d)^n)\), plus at most the atypical label mass, bounded by \(4d^2/n\) by the variance of each count. This argument alone would not control an adaptively selected list.

