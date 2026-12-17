# BP. Direct separation on binary orbits

17 December 2026. Scope is `root/plateau.tex` through (B13), paired with `price/hierarchy.tex` and `price/extreme.tex` as pinned in [HP](hierarchy.md). I checked the initial and amended arguments. These are exact working source hashes.

|Version|SHA-256|
|---|---|
|Draft 01|`388378b379ed63db1ef0677cf697dd5fbc4ae113851a2762945925094aea700b`|
|Draft 02|`999be34ef7c175e616ff6c414c3d5194b0ade942647734668ce9f46d82b46aa3`|
|B7 clarification|`a6c87794f78dc7e5963078622d4f013cd3e6f1642b3ae0309fa281a750b3291d`|

## BP-01. The global lower variables

For any finite interval $I$ taking the actual entry of the projected table is a projection in the full system. Internal flips leave the forced table intact and distribute the actual word uniformly. Thus orthogonality against any variable whose table is in the lower span follows by averaging over the flips. The range is closed by bounded forcing and it decreases with increasing $I$. The decrease in squared norms is the squared distance. The limit is invariant since a finite permutation fixes every sufficiently large initial interval as a set. This gives one set of limits with the restriction property on all finite sets.

For fixed $n$ the energy of a restricted Boolean table depends only on finitely many bits and translates. The upper bound $M_n$ is pointwise, since avoidance survives restriction. The lower bound in expectation is $M_*$ because, before taking the limit, energy on the first $n$ sites with a uniform exterior dominates the expected energy on the full larger chart by the comparison in (E1). This justification is explicit in draft 02. As $n$ increases these bounds squeeze the sum of squared projection norms to $M_*$. This proves (B1), with no convergence rate needed.

## BP-02. Annihilation and consistency of the waves

The detector distinguishes all types at the chosen Gauss value and additionally kills the pairing phases from every smaller group, including degenerate pairings. Indeed the frequent-label matching among $d$ prescribed rows cannot hold with fewer than $d$ distinct labels since the prescribed pairing is nondegenerate. The mismatch count in HP-04 still applies. The determinant of the labeling map is not needed. Holding the anchor loops fixed in the sum separates the arbitrary lower-space loop factor from the vanishing edge polynomial. Summing the loop settings then gives the zero identity on $V_d$ itself, also after forcing the auxiliary sites of (B9).

At forced internal word zero, the Fourier coefficient of the image of (P7) picks exactly one fresh label string on the detected event, by the finite character sum. Hence its squared norm is $\kappa d^{-n}$, where $\kappa>0$ is the mass of the event and is independent of $n$. This computes the expectation, without asserting independence of the different coefficients. The same simultaneous linear Gram identity gives (B3) for each fixed word and letter assignment. The whole coefficient vector depends only on the table forced at zero over all letters. Averaging internal flips proves independence from the internal bits, and the test letters are added independently. The detector uses a fixed finite coefficient sum, so HP-02 bounds all moments in (B4) uniformly even though the number of incident edges grows.

There is also consistency under forgetting extra fresh sites at the level of the waves and their edit tables. Hold the old sites and anchors fixed. The extra crossings prescribed by the new letters have one end off the marked sites. Finite permutations fixing the marks can move those new sites to arbitrarily many disjoint copies, so averaging normalized indicators still gives one in $L^2$. The old result applies to each bounded function of the joint list of interest, since before the new prescriptions that list is invariant off the marks. This proves the simultaneous law, without claiming literal consistency of the individual coefficient vectors.

## BP-03. Capping the marginal

With $b=\mathbb E_Jw$ and $q(x)=1-\min(1,1/b(x))$, putting $q=0$ at $b=0$ gives
\[
   0\le w-w'\le w\sum_{a} q(\tau_{J,a}x)
\]
where $\tau_{J,a}$ toggles the indicated logical cells. There are $L_m=2^{\binom{m+1}2}$ choices of $a$. Each is a measure-preserving permutation of the eligible states, leaving the weight invariant. All terms after integration thus equal $\mathbb E b q=\mathbb E(b-1)_+$. An indexing by the prescribed final word would establish equality only for the sum. This is the point clarified in the third version. The marginal of $w'$ is pointwise bounded by one since the minimum includes the current word. B8 follows from Cauchy–Schwarz twice and $\mathbb E w|g_n|^4\le2\|g_n\|_8^4$ for $\epsilon\le1$. The loss $L_m^{1/4}\epsilon^{1/4}$ is compatible with choosing $\epsilon$ after $m$. No term depends on the maximum weight or on the number of physical bits in a block.

## BP-04. Weighted residuals and limits

The initial loop pattern indicator $L$ has mean one. In (B9) the auxiliary loops are all forced to a fixed final pattern, so the actual initial pattern can be averaged out. HP-02 then restores the joint moment for $(f,V_j)$ at each fixed choice of the letters. No such averaging is being made conditionally on the weight. Instead, $L$ is orbit-invariant, $\mathbb E_J w'\le1$ and $\mathbb E L(1-\mathbb E_J w')\le2^k(1+L_m)\epsilon$. The Boolean term below is bounded by one. The residual squared term has favorable sign and costs only its unweighted integral.

Indeed on every positive orbit the restrictions of $V_j[T]$ still lie in the lower space. The part perpendicular to that space is equal for $f[T]$ and $R_j[T]$. Therefore the squared projection of the residual is bounded after summing in $j$ by
\[
  M_m-\sum_j\big(\|f[T]\|_{\rm orb}^2-\|R_j[T]\|_{\rm orb}^2\big).
\]
The first term costs at most $M_m$ for weight $w'L$. Applying the previous bounds gives (B11) by (B1). This step would have a gap if an $L^1$ marginal approximation were paired with an arbitrary unbounded nonnegative square. The cap prevents that problem. To obtain (B12), first use the exact lower order of $Z$ and then $\mathbb E w'L|Z|^2\le2^k\|Z\|_{2,w}^2$. The identical weight and test for every forced anchor assignment are essential. Summing those identities kills the $V_d$ terms by (B2). Taking the empirical loop limit at fixed $n$ is justified by boundedness of each forcing and then by the marginal cap. No uniform bound on the operator norm of forcing in $n$ is asserted.

Finally choose an $L^2$ approximant to $Y_\lambda$ at the original root before choosing $m$. The full detector error costs $C_0$ times that norm by HP-02, uniformly in $n$. For the finite combination in (B13), first choose $m_0$ to make $M_m-M_*$ small at all $m\ge m_0$, then a positive balance tolerance for each such $m$ to pay also (B8). This proves the order of choices in (B6). In particular a witness with fixed correlation and bounded norm for every prescribed $m$ and subsequent tolerance contradicts it, even if the family of admissible physical block sizes grows as the tolerance decreases. This proof never transfers a joint law to nonbinary loops.

