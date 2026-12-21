# Arithmetic coefficient heights and ordinary motion

The accompanying article fragment is excess.tex. The statements use the same coefficient comparison in the numerical, generic and local calculations. The newest results concern arbitrary finite relaxed heights, common ordered approximants, the cost of the weighted principal flag and the price of computing it on all incidence nodes.

## From one graph to all competitors

The sign convention is $H=-D$ on a neutral coordinate block. For an integral map first take the saturated image $Y$ and then the torsion quotient of $Y$ by the actual image. Its degree is the difference of the target, source and kernel degrees with the signs in b20b:det. The reason one can add different primes is the surjection of this single quotient onto the sum of its bar quotients. Taking the addition map gives b19e:all, which works on the extended rational category. At rank limits recover the two inputs and use lower semicontinuity for the meet and join. Recovering a meet by taking the meet of two recovering representatives would assume too much.

For a numerical $X$ use the retained congruence rows $M$ at $s=m\log q$. On an arbitrary $Z$ consider the graph of $M$ restricted to $Z$. Its height is at most $H(Z)+s|X|-\gamma_s$. The specialized first axis contains the restriction over $X\cap Z$, whereas the generic kernel meets $X$ trivially. The one-prime bound now gives

\[
                 H(Z)\ge\gamma_s-s\Delta(Z,X).
\]

Only the graph over $X$ and the full row graph use numerical input. This also proves an explicit continuity estimate from below for all ambient competitors near $X$. A test of the whole numerical axis graph by itself would not cover the arbitrary subcuts in b12:ordinary.

For a stack $G$ with projection $T_v$ at the named durations, intersect first with $X\oplus B$ where $B$ is its stacked target. The addition excess gives the determinant upper bound. Next intersect that restricted graph with the output axis. Its projection kernel supplies the identical lower bound because the projected specialization is contained in $\bar X\cap T_v$. All inequalities must be equalities at every designated place. There is no spare loss left at longer durations or additional primes. In particular projection of a saturated restriction through this stack really does cover the intersection for arbitrary finite-height $X$.

Zero-height graphs have zero-height image and kernel and exact specialization. The generic kernel being zero alone gives no such guarantee. Multiplication by $q^K$ acts as zero through duration $\log q$ while the graph costs $\log q$ per unit rank.

## Recovering both sides at a later width

A generic approximation at error $\epsilon$ with a row or column cost of order $1/\epsilon$ does not settle the problem. If that bound is needed on the tape, the absolute error is width times the rank error. The useful estimate for an increasing cost limit $C$ is $C\delta_C\to0$.

For a representative recovering $h$ use independent short bases on both sides. Dropping the columns costing more than $C$ loses normalized rank $\delta$. The retained columns give numerical height at most $h-C\delta$. The same argument works for equations by the ordinary annihilator. The price support at a fixed $t<C$ gives the reverse bound $\gamma_t-t\delta$. Thus $(C-t)\delta\le h-\gamma_t$. The order of choice fixes $t$ to approximate $h$, then takes $C\ge2t$. No rate of convergence uniform in the arithmetic input is used.

For the congruence presentation itself apply the two deletions at $s/2$ to the complementary equation rows and the reciprocal columns. Even the coarse rank bound ensures that each of the two remaining spaces approaches the actual class. The sum of allowances on either list already tends to $h$. Hence the portions deleted cost a vanishing amount. The greedy order covers the rank failure of the undeleted equations on the original space by the number of deleted columns. This improves the distance in b12:congruence to $o(1/s)$, preserving both size bounds and the exact original dimension.

The field construction b19e:order is useful when nominal flag inclusions must hold literally on the section chart. The rational approximants after restriction of scalars could have lost field linearity. Instead start with the equation cutoff over the original field. On its kernel use the dual rows of b12:fieldbasis. Drop the long columns, keeping the matching dual rows. Applying the price support again shows that the number dropped is $o(R/C)$. This produces a bounded idempotent. For each lower cut impose all its upper inclusions by stacking the complementary upper idempotents on its parametrization. The defect rank is $o(R/C)$. The split part of b12:splits loses at most twice this defect at a fixed multiple of the current budget. Rate times lost rank still vanishes. To check the price, use just a basis of the new equations restricted to the old image. The number of independent new equations equals the rank lost.

This argument allows an arbitrary fixed order diagram. Replacing every meet or every sum by an exact identity on the approximating labels would require more. For instance the field constructions of b12:repair and b12:bidense control two directions of a matrix, but an entry budget times the rank repair need not vanish from their displayed bounds. The ordered construction makes no such claim about arbitrary matrix inverses.

## Vertical station and section calculations

Use the full aggregate over the field and its splitting over the rational basis. A normalized copy has rank $\mu$, slope of degree in width $\nu$, and degree $c+\nu w$. A bounded row map acts with the logarithmic shift on the actual vertical tape. The local station comparison follows from repeated horizontal intervals. Both the actual specialization of a coefficient kernel and the primitive lattice summand are contained in the reduced kernel. Their discrepancy is bounded by the isogeny loss on a quotient independently of horizontal duration. On a concatenation of equal intervals any positive discrepancy would add. Apply the same argument after projecting a system, using the projection loss. This is the mechanism behind b16:tsaturation and b19e:sat.

The vertical price uses the two halves of the congruence basis in opposite ways. The independent columns into the slot pay their individual width costs. The retained rows applied to the desired cut land in $q^{mK}$ times the target on the coefficient lattice. At one sufficiently long horizontal duration the resulting loss is at least $\nu sr$. The row widths cost only $\nu(sr-\gamma_s)$ after arbitrarily fine binning. This proves the reverse inequality at the actual saturation and yields

\[
                 d(X^v)=r(X)d(V)-\nu H(X).
\]

For horizontal tensor products the coefficient of $H(X)$ is $\mu$. Assuming it equals $\nu$ would give the wrong ordinary gain. The full aggregate split does not assert that every individual color projector is an integral automorphism.

For a bounded equation system let $b_i$ be a basis of its primitive kernel and $\lambda_i$ its logarithmic length parameters divided by $K$. The section length is $\lim R^{-1}\sum_i(W-\lambda_i)_+$. The small-register proof in b19e:short gives a variation on b16:skernel. Read the integer equations and rounded reciprocal coefficients on centered representatives. Reconstruction from those readings uses a function $z(Mx)$ defined by subtracting the rounded combination of basis columns from $x$. It is unchanged when $x$ is translated by a kernel lattice vector. Its additive defect takes at most $3^{d_K}$ values, regardless of the magnitudes of the basis columns. Grouping the positive widths into upper and lower meshes controls the number of distinct register widths. An estimate on the magnitudes of the additive defects would have been too strong.

A reciprocal minor identifies the clipped sum with ordinary pressure on the coefficient space. The upper and lower approximation arguments yield a useful stronger conclusion for an unrestricted class. On one tape of width $W$ the space generated by all short columns from a recovering basis has rank $\mathcal P_X(W)$ and height zero. It is the largest common lower bound of all the high preimages as the high width ranges over a cofinal family. Its difference from the preimage of any admissible single band is bounded by $W\delta_C^++\omega_X(\delta_C^+)$ for $T\ge W+C$. In the translate calculation only the image of this difference occurs. Charging the full ambient error $T\delta_C^+$ would destroy uniformity in the later high width.

The height of a single unrestricted preimage is bounded separately by $(1-r)d_B(B)+\nu_B h(X)$ at critical high width. This tends to zero at remote locations for fixed widths. The entire preimage is certified to have exactly zero height in the bounded defining equation range. The common kernel has exactly zero height for an arbitrary finite-height numerical class. These distinctions matter when imposing integral quotients in the sweep.

## A determinant budget for the selected principal flag

For $R(A)=a r(A)+\sum_j c_j r(A\cap C_j)$ choose the upper cuts of $P$ as largest maximizers after a scalar rank penalty. In a grade of score $u$ the induced cuts satisfy

\[
             \sum c_j r(A\cap C_j^{\rm gr})\le(u-a)r(A)
\]

with equality on the whole grade. An ordinary slope filtration in the grade converts this into a weighted degree inequality. One must keep equality at the bottom because the lowest slope can be negative. Summing on grades gives $\widehat{\mathfrak h}(P)\le\sum c_j\widehat a_K(C_j)$. At a gap of positive width in the limiting score distribution choose a threshold of bounded numerical height by averaging. This realizes finite-height principal cuts for a finite limiting set of principal scores without a bound on the dimensions of the underlying indecomposable blocks.

If the high and low tests have a fixed finite set of different flags, choose all the ordered presentations at cost $A C$ simultaneously and take $W,T$ of order $C$. The two inequalities of b16:oadapt then have total new error bounded by a fixed list constant times $T\delta_C$. The mesh may be made as fine as needed after that choice. Repeating a score interval which gives no change of the two center cuts gives identically zero adaptive and endpoint increments. The changes of the distinct center cuts are the only steps which incur the new allowance. The original high location is chosen afterwards with the geometric estimates of b16:osweep. This retains those estimates as inputs.

For the local version write $S_P=\sum c_j H(C_j)-\mathfrak h(P)$. Choose an arbitrary test $D_e$ on every incidence node in one disjoint list. The crucial modified degree is

\[
                       -\nu H(A)+\sum_e|\pi_e A\cap D_e|.
\]

It is supermodular because the projected excess of a single pair, summed over that entire list, costs at most the full supermodular slack of $\nu D$. This uses both subtractions in b19e:allpartners. Bounding each pair merely by the sum of the two heights would lose supermodularity. The principal weighted degree inequality works on the generated lattice by discretizing slopes with approximate maximizers. Joining an earlier near-maximizer to a later one costs no more than its earlier error. This gives nested cuts before telescoping and avoids a continuity assumption at arbitrary cuts with very small rank differences.

The resulting support inequality holds on each node simultaneously against all independent choices $D_e$, at cost $\nu S_P$ for the entire list. If the local principal flag has score range length $D$, integration against that flag gives total squared discrepancy at most $D\nu S_P$. At zero slack the projected flag itself is principal at every node. For graded tests one may also reclaim the sum of the projection defects on the generic grades, or spend those defects to interchange grading with specialization. This gives b19e:many.

For the ordinary elliptic increments the exact decomposition is

\[
 B_P=-\sum_{i,l}q_it_l\langle G_l,G_i\rangle_P-\sum_iq_i b_i-S_P
\]

with $b_i,S_P\ge0$. Thus both nonnegative costs have to be included in a proof of positive gain. The graded score comparisons and the actual common-node comparisons are separate. In particular b19e:many bounds a sum with the prescribed weights $t_l$. Multiplying selected node contributions by $1/n_l$ would change the asserted bound and would require a further argument.

In the vertical coefficient case, the centered probe $\tau(\mathbf1_C-r(C))$ costs exactly $\tau\nu H(C)$ in its own sector. Whole-sector translations which are undone cancel exactly. All simultaneous projection deficiencies in b18:agthrough vanish for the common full coefficient reads. These results cover arbitrary fixed finite-height arithmetic coefficient cuts. They do not establish that the complete elliptic velocity, auxiliary storage and mixed coefficient geometry in rank lines 30698–30760 and 42114–42172 admits those representations.

## Outstanding issues

The finite score support assumption concerns the principal filtration, independently of any finite starting flag list. Arbitrarily many numerical rank signatures can occur with growing dimension. The integrated height bound supplies cheap levels in individual intervals but does not yield a uniform $C\delta_C$ bound for a number of distinct ordered labels increasing after choosing $C$.

A genuine mixed elliptic probe can require a transported horizontal component. A proof for repeated vertical coefficient summands does not by itself certify the same low read, pairing and degree on that object. The slot identities require the compatible node maps and the given field and station data.

The target inequalities b18:agremaining or the corresponding total storage and velocity gain in b18:agrowcharge remain unproved here. In particular the nonnegative slack identity for $B_P$ cannot be reversed by ignoring the linear costs.

## An exact optimization of the ordinary term

The signed term can also be tested with the restriction integral of $J$ itself on every principal grade. Put $\sigma=d(J,P)$ and $\alpha_i=\langle J,G_i\rangle_P-\langle P,G_i\rangle$. Subtract the full-grade equality weighted by the grade score. This gives $\sum_i t_i\alpha_i\le-\sigma^2$. The corresponding $q$-weighted sum is $B_P+S_P$. If it is positive use $x_i=\alpha_i/\sigma$. The pointwise bound is $|x_i|\le\|G_i\|_2$, and the positive ordinary term is bounded by

\[
              (-t^{\mathsf T}x)_+(q^{\mathsf T}x)_+ .
\]

At fixed $t$-weighted total the $q$-weighted maximum is obtained by filling the coordinates in decreasing order of $q_i/t_i$. There is at most one partial coordinate. This is an exact bound from just the RMS caps, since two common coordinate axes with opposite signed scores, $G_i=x_iZ$ and $J=-(t^{\mathsf T}x)Z$, attain it at the zero principal flag with zero height. Equal ratios exclude any positive ordinary gain, including the nonzero center case.

The same example demonstrates why its crossings still have to be tested. There the entire score-dependent contribution is the quadratic form $\sum_{\{i,l\}}w_{il}x_i x_l-(q^{\mathsf T}x)(t^{\mathsf T}x)$ of b19e:scalarcross. The first product sum uses the actual common quotient weights. Replacing these weights by another law because it has the right individual marginals would lose precisely the difference being measured.
