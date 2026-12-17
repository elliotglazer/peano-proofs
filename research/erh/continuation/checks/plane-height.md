# From a modular plane to the finite-place inequality

## ER-PH01. Scope and versions

17 December 2026 UTC. I checked [C2, Appendix A.3–A.5](../history/c2/erh.tex#L13015-L13739) against the actual [PS v1.23.0 argument](../../../../releases/v1.23.0/schanuel.tex#L2376-L3115), its use in [§8](../history/c2/erh.tex#L3917-L4035), and the revised modules below. I also checked the input from [specialization and copying](../history/c2/erh.tex#L4376-L4450). The assertions used by `pc:finite` follow with the qualifications made explicit in ER-PH02 and ER-PH05. The revised text supplies them. I find no unresolved premise in this passage given the upstream rational modular plane. This is a mathematical check of a paper proof. The upstream program calculation and the later tensor applications have separate checks.

SHA-256 digests follow. I matched the C2 modules byte for byte, starting at lines 3671, 12554 and 13328, respectively.

| Source | SHA-256 |
|---|---|
| [C2](../history/c2/erh.tex) | `6fd625a115f6d1120f75362b36e11582a824b4638a0900f98ecd3e296a050727` |
| [Prices 03](../drafts/prices/prices-03.tex) | `9b0a5c4c4c26a7a64ca04bac9ef723a5a313f056f1e7b509bcc4a2566ff5b105` |
| [Plane 01](../drafts/plane/plane-01.tex) | `9c4a606b79a9cd2139c9ac8b5228033400f0cd120d5ecfcf7369d29750fb3425` |
| [Envelopes 01](../drafts/envelopes/envelopes-01.tex) | `c8906dc45bd56d798efd2fcc8daaa0cfd6009f6ebdba95e6fde9b7e9c2c3d6c7` |
| [Clarified plane](../drafts/plane/clarifications.tex#L476-L790) | `e1d4d52b033e3efbfac22460daaeaf3b2177c5b21a92b78a317249a233d9447a` |
| [Envelopes 02](../drafts/envelopes/envelopes-02.tex) | `5f72c5633ffdba2bc694e359766bf7bf8b0aadc8c78fe2e91115e0c6e6d28502` |
| [PS](../../../../releases/v1.23.0/schanuel.tex) | `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1` |

For longer derivations see the [earlier plane check, S07–S15](seed-plane.md#L144-L357) and [envelope review](seed-envelopes.md). All references below to the earlier price argument are to intermediate proofs. No truth assumption on either paper's final arithmetic sentence enters this review.

## ER-PH02. The range of minimization

[C2 13015–13080](../history/c2/erh.tex#L13015-L13080), [PS 1186–1386](../../../../releases/v1.23.0/schanuel.tex#L1186-L1386) and [PS 3720–3771](../../../../releases/v1.23.0/schanuel.tex#L3720-L3771). A blocked test has integral representatives and expresses the target power as a sum of transformed copies of the supply power plus **two additive errors**. One is in $2^{cn}\mathcal O_K$, the other is bounded by $2^{-cn}$ at every infinite embedding. Each term has its own dyadic scalar of linear bit bounds. The order is
$$
 \forall(c,\epsilon,b)\ \exists(B,\mathcal M,n_0)\
 \forall(n\ge n_0,\text{ partitions into seeds of sizes }\le b)\
 \exists\text{ term and error data}.
$$
Here $B$ includes size and height constants, $\mathcal M$ is a finite list of integral maps and each term uses a bounded coarsening of the given partition. Rate tests can use rational powers of two with slack. The scalar and high part are number data and their residual gives the low error, checked by algebraic inequalities. This is one arithmetic predicate for every degree and tensor format.

For descent to a rational comparison, $1$ is primitive in the integral lattice because rational algebraic integers are integers. Expand the **whole** map at each site in an integral basis starting with $1$. This costs at most $[K:\mathbf Q]^s$ terms for $s$ sites, after absorbing the scalar. Projection of basis products preserves rational targets and high divisibility and changes the low bound by at most a fixed basis constant. The exponents have slack before this descent. A missing rational spectral point would be separated from the compact image on finitely many coordinates. Clearing the arithmetic approximations to finite maxima and minima of log evaluations produces a comparison that cannot descend. Taking the union of each finite list of tests thus permits simultaneous realization of the prescribed rational plane over $K$.

There are two stages. First extend that fixed point. Next minimize over **all** homogeneous blocked diagrams at the prescribed Euclidean distances. C2's “such diagrams” could be read as retaining the initial rational evaluations. The [clarified version, lines 515–529](../drafts/plane/clarifications.tex#L515-L529) removes that ambiguity. Indeed $h(T;rx)/r$ decreases as $r\downarrow0$ by convexity and value zero at coincidence. Its limit is homogeneous with the same distances, but need not retain the previous values on rational arrays. Weighted minimization with positive weights $2^{-i-1}/(1+B_i)$ is a compact test with a geometric tail. A dominated blocked diagram with a strict deficit would keep it after shrinking, contradicting this minimum. The deficit diagram in ER-PH04 can be nonhomogeneous and need only reproduce the Euclidean distances. The width of a Euclidean plane is the half-perimeter by [PS 1754–1801](../../../../releases/v1.23.0/schanuel.tex#L1754-L1801), giving retained square width two.

## ER-PH03. Exact quantifiers in the square argument

[C2 13082–13197](../history/c2/erh.tex#L13082-L13197) and [PS 2395–2717](../../../../releases/v1.23.0/schanuel.tex#L2395-L2717). Fix $K,H,T_0,\delta,\Sigma,(a_v)$ before seeking simultaneous decompositions of a common power $m$. Each $E_v,Z_v$ can depend on its place. Moving the original positions by at most $\epsilon$ costs at most $\epsilon\sum_i\log r_i$ per copy, both on $T_0$ and on the grouped power format for $Z_v$. Choose this once with twice that loss smaller than $\delta/2$. Translate and dilate to integral offsets $S$ including zero. If all sites coincide, the strict drop forces all $Z_v=0$ and the product formula on a nonzero entry already contradicts the negative weighted bound.

Set $b_v=-a_v-2\eta$ with $2\eta=-\sum n_v a_v/\sum n_v>0$. The fractional ideal with lower orders within one of $-m e_v b_v/\log p$ has log covolume equal to $-[K:\mathbf Q]m\sum_{v\text{ finite}}n_v b_v+O(1)$. The archimedean box has the same linear term. Increasing the constant gives one nonzero multiplier integral off $\Sigma$ with the required upper bounds. The new $\log F_v(E_v)\le-\eta m$ and $\log F_v(Z_v)\le C m$ for fixed $C\ge0$. Choose a rational $\alpha>0$ with $\alpha(C+\eta)<\eta/2$, then one sufficiently large witness $m$. The log norm mean is at most $-\eta m/2$ for proportions $t\le\alpha$ of $Z_v$. For $t\ge\alpha$ the price mean is at most $H(T)+W(S)\log 2-\alpha\delta' m$ with $\delta'>0$ the transported gap. These give both constants in (P.5), treating zero factors separately.

Fix the tile and all its terms. There are **one** alphabet size $q>1$, retained mesh $B$, neighborhood $\mathcal U$ and threshold $J_0$ such that for all $J\ge J_0$ both assertions hold, with all positive-width retained restrictions normalized to width two.

* For every **ordinary retained point** $p\in\mathcal U$ there exists **one ordinary extension** preserving all retained evaluations, satisfying the label and width upper bounds and the mean bound for the maximum over all nonzero $E_v,Z_v$. One can then test every product of closures at any one place against it.
* For **every blocked full point** with retained restriction in $\mathcal U$, the value of $G_J$ is at least $(N-1)J$. No choice of a particularly favorable extension suffices here. This bound supplies the comparison $D^J\preceq R$ on the full set of sites.

These are arithmetic alternatives. A success in the first test or a violation in the second bounds distances to the retained anchors by $J\max(2A+1,N-1)/A$ via piece diameters. Pair bounds and a tree bound all coordinates. Upper success is closed, with every retained equality included, and has a compact projection. Failure is detected by a closed rational cylinder in the neighborhood meeting the retained spectrum and disjoint from this projection. A strict lower violation is tested with a positive rational slack and a cylinder inside the neighborhood. All tests can be read from the same bounded diagram predicates. This order permits selecting sequences of failures without a fresh set-existence operation for every mesh.

## ER-PH04. Common mesh and the two directions of comparison

[PS 2554–2717](../../../../releases/v1.23.0/schanuel.tex#L2554-L2717). The smoothing estimate must give a multiplicative Lipschitz error, since the later offsets have size $1/J$. For the radial tent kernel couple common density identically and reflect the residual across the perpendicular bisector. At translates separated by $h$ the residual displacements are parallel with one sign and mean length $|h|$. The residual density is $O(|h|)$ at fixed kernel radius. Thus mesh errors and the integral of the step-map distance to its nearest anchor add $o(1)|h|$. Barycenter contraction and Jensen with a common draw follow from the sampled geodesic means with squared error $\le D^2/n$ on diameter $D$, [PS 1954–1975](../../../../releases/v1.23.0/schanuel.tex#L1954-L1975).

For a fixed small box about $b$ put $f(x)=d(g_J(x),g_J(b+\delta w))$, $D(x)=J(f(x)-f(x+w/J))$. The integral cancels on overlap leaving boundary area $O(1/J)$, so uniform macroscopic convergence suffices. On boxes small relative to $\delta |w|$ the mean approaches $|w|$ up to arbitrarily small error, with pointwise upper bound $(1+o(1))|w|$. For $t=1/(J\delta)$, squared interpolation bounds the scaled squared displacement from the $t$-point towards the target by
$$
 (1-t)(1+o(1))|w|^2-2f(x)D(x)/\delta
       +tD(x)^2+f(x)^2/\delta^2 .
$$
The mean is arbitrarily small. Moving the legs and applying joint convexity gives the positive-part estimate. For blocked diagrams only, a persistent negative part on one tensor would give positive frequency of a fixed deficit. Testing increasingly many rational configurations with small total positive errors and distance discrepancies retains a point with that deficit by a continuous cutoff. The rescaled simultaneous limit contradicts ER-PH02.

At fixed $A=\log q$, the ordinary construction first contracts by $r<1$ close enough to one. Apply the microscopic estimate after dividing by $r$, then return to the original prices. One common shift in a grid cell bounds the expected mean maximum by $J^2/K_J$ times the sum of the finitely many positive-part integrals. Each line costs at most $A(r(1+o(1))+\sqrt2(1-r)+o(1))$ including both endpoint jumps. This proves the upper assertion with mesh and neighborhood arbitrarily fine.

A failure of common choices now gives $A\to\infty$ with mesh and additive endpoint errors $o(1/A)$ and blocked violations for arbitrarily large $J$. The mean excess of the sum of piece diameters over endpoint distance tends to zero by $A\sum\operatorname{diam}\le h(G_J)<(2A+H(T)-1)J$. A point's triangle excess costs at most that line excess plus its piece diameter, the latter averaging $O(J^{-1/2})$ times the mean line sum. Squared interpolation gives proximity to both segments outside a vanishing fraction. In the limiting square their intersection is the prescribed point. A constant plus the line excess dominates the distance to the anchor, giving convergence in mean as well. For a compact interior square $Q'$ with $(1-|Q'|)H(T)<1/2$, Jensen with the same translation on all tile legs bounds the smoothed price by the convolution of the original prices. The integral weight of a cell is at most $1/J^2$ since its area is $1/J^2$ and the kernel has mass one. Integral offsets in grid units keep all legs in the corresponding cells. This gives
$$
 |Q'|H(T)+o(1)\le J^{-1}\sum_x h(T\text{ at }x+S/J).
$$
Adding $h(\Lambda_J)/J\ge2A-o(1)$ contradicts the violation.

[C2 13199–13234](../history/c2/erh.tex#L13199-L13234) and [PS 2719–2797](../../../../releases/v1.23.0/schanuel.tex#L2719-L2797). For products of closures at one $v$, nonnegative **total** weight gives aggregate fraction at least $\alpha$. The folding loss per occurrence in scaled units is at most $W_*\log 2$, and the mean excess costs at most one. The bound per $J$ times total length is at most
$$
 p(C)+m_0\big(2A+1+(K_J/J^2)(H(T)-100W_*+1+W_*\log2)\big)
 \le p(C)+m_0(N-10).
$$
Outside the neighborhood contracting hidden sites first leaves only $O(J)$ retained label legs per copy. For the cutoff pair the lower bound on $(p(Y)-p(C))/m_0$ is $N-5-1/4$ inside and $M+1-1/4$ outside. Both strictly beat the respective closure bounds. The upper bound on $(p(D)-p(C))/m_0$ is $N-2+1/4$ inside and $-1+1/4$ outside. The universal blocked estimate supplies $D^J\preceq R$ inside and $C^J$ suffices outside. At collapsed retained width the target has price zero. At the reference the gap $H(D)-H(Y)$ is at least $(3-1/2)m_0$. The choices of $C,D,Y,m_0$ all precede $J$.

## ER-PH05. What is sampled once

[C2 13236–13325](../history/c2/erh.tex#L13236-L13325), [clarified lines 699–790](../drafts/plane/clarifications.tex#L699-L790) and [PS 2799–2911](../../../../releases/v1.23.0/schanuel.tex#L2799-L2911). Fix $h=(c+4)J$, taking $J$ large with $J^2>100h$ and $J^2>100\sum\log\dim(D^J)$. After the seed bound, use rate $\tau=\epsilon/100$ and accuracy $2h$. Group the blocks of each term of $P$ into chunks of lengths $l\in[d,3d]$. The whole site matrices on a chunk have sizes and entry bounds $\exp(O(l))$ with constants independent of the final chunk threshold $d$. The initial constants determine $\theta,\delta'$ with $C'\theta+(s+1)\delta'<J^2$, then a sufficiently large $B'$, then an extension of degree $r$ with $(r-1)\delta'>B'$. Only then fix $d$ sufficiently large. Adjoining a root of $X^a-2$ has degree over $K$ at least $a/[K:\mathbf Q]$ by Eisenstein over $\mathbf Q$.

For each matrix entry and for the scalar of each original term, prescribe a tuple on the extension with the original value at each distinguished lift, zero at the others and conjugate values on opposite orientations. The mean log radius per length is $((r-1)\delta'-B')/r>0$. The sublattice basis from [PS 2473–2485](../../../../releases/v1.23.0/schanuel.tex#L2473-L2485) gives exponential slack. Independent mean-preserving rounding of real basis coordinates to neighboring integers gives one algebraic integer with the required simultaneous bounds. Sample separately for each entry of each whole site matrix of each chunk and for the scalar at length $n$, before expanding the term. Then keep that choice throughout the expansion. The [clarified lines 720–732](../drafts/plane/clarifications.tex#L720-L732) specify the two different requirements.

Two failure modes illustrate why both are needed.

* A row of $N$ equal entries acting on $N$ unit coefficients, if all entries reused the same centered lift $Z$, would give second moment $N^2\mathbf E|Z|^2$. Independent centered lifts give the required $N\mathbf E|Z|^2$.
* Resampling in the algebraic expansion could break exact cancellation even for $k$ original scalar maps equal to one. If the lifted factors use $1+u$ and the subtracted lifts in the differences use $1-u$, the full expansion gives $(1+2u)^k$. Even retaining only the terms with few differences leaves at least $(1+u)^k$ for $u>0$. A small fixed error per chunk is insufficient for the required exponentially small error on the total length.

With the same lift, write each original chunk product as the lifted product plus its difference. Dropping terms with differences on total length above $\theta n$ gains $\exp(-B'\theta n)$ at distinguished lifts, absorbing the original exponential bounds. Expanding the retained differences back costs $3^{n/d}$, giving at most $\exp(2\tau n)$ terms. The negative-weight sum $\mathcal F_v$ is independent of the chunking and has norm at most $\exp(-10J^2 n)$ since $\log 2$ per word choice and $O(AJ^{3/2})+O(J)$ per copy fit the first tile margin.

At each other lift contract the unlifted part first, losing at most $\exp(C'\theta n)$. For one output row, two distinct residual input multi-indices differ at some independent centered matrix entry occurring once in their cross term. Only the diagonal remains, costing at most $\exp(2(s+1)\delta'n)$ on the squared coefficient norm. For the sum of expanded terms the root mean square is thus at most $\exp((-9J^2+2\tau)n)$ by the triangle inequality. Neither different summands nor different embeddings need be independent. At threshold $\exp(-3J^2n)$, the union bound is
$$
 r|\Sigma|\exp((-12J^2+4\tau+J^2/100)n)<1
$$
eventually. A successful finite choice gives one expression with trace $U$ over $K$, without division by $r$.

Integrality gives $|U-V_v|_v\le e^{-10J^2n}$ at finite members of $\Sigma$, and $U=P+A_v+O(2^{-hn})$ at infinity. For positive-weight or zero-weight words the type and field expansions cost at most $(3d+1)^{m_0K_J n/d}$ and $r^{sn/d}$, each $\le e^{\tau n}$. The nonnegative weight cone on the resulting finite list has integral generators up to bounded integral remainders by balancing positive and negative axes and rounding down coefficients. Batching the ordinary comparisons on generators preserves whole chunks. Their finite maps have fixed denominators, clearable into the scalar, and rate cost at most a fixed multiple of $e^{\tau n}$. Chinese remaindering the scalar coefficients to the prescribed $V_v$ and imposing integrality elsewhere uses moduli dividing a fixed integer to $O(n)$. Thus $V$ has at most exponential sizes and $U-V\in2^{hn}\mathcal O_K$ entrywise, using all places over two and integrality of the original input off $\Sigma$. At infinity round $V-A_v$ simultaneously in a sufficiently fine dyadic lattice, retaining that same high error. The old and new low errors total $2^{-2hn}+O(2^{-hn})\le2^{-(c+1)Jn}$ eventually. Batch equal-sized seeds in groups of $J$ as in [PS 1351–1360](../../../../releases/v1.23.0/schanuel.tex#L1351-L1360). For the bounded remainder, tensor the test with its exact integral target. After bounding the main expression's exponential size, replace any fixed scalar division in the residual simulation by a dyadic approximation. The high part then multiplies only by the integral remainder. The spare precision absorbs the low loss. This contradicts $H(D)>H(Y)$ and supplies (P.4) for the single fixed $H$.

## ER-PH06. Attainment by integer multiplicities

[C2 13341–13533](../history/c2/erh.tex#L13341-L13533) and [PS 2914–3045](../../../../releases/v1.23.0/schanuel.tex#L2914-L3045). In ambient $B$ put $a_B=W(B)+1$. Since $a_B\ge1$, nonnegativity and the triangle inequality give $\log F_w\le r_B\le c_w$. Multiplying decompositions proves subadditivity. Division by any fixed power length plus bounded remainder gives the limit and infimum. In a powered decomposition of fixed length $k$, the $M$ words of a type have equal costs. Folding their sum costs at most $W(B)\log M$ in geometry and $\log M$ in log norm. This is absorbed exactly by the original soft sum. With $l$ terms at length $k$, at most $(1+\lfloor n/k\rfloor)^l$ types remain. Thus for every $\epsilon>0$ the short decomposition exists for **all** large $n$. Conversely the count costs at most $a_B\epsilon n$ in the soft sum, permitting the same criterion on a subsequence. Extra trivial sites do not alter it. A strict upper cut is witnessed by a finite power and a finite decomposition over the fixed field with exact equality of coefficients.

For the ordinary sum with spectator $Y$, the type with $j$ copies of $A$ is obtained by summing $\binom nj$ permutations on the selected factors of $D$, fixing all $Y$ slots. Vectorizing this operation gives a sum of local products with price at most $W(D)\log\binom nj$. The operator norm contributes at most $\log\binom nj$. This estimate applies to arbitrary decomposition terms by contracting the vectorization at the selected sites. For $Z=YA,YA'$ use $r_B(Z^k)\le kb_w(Z)+k\eta+C_\eta$ including $k=0$. The binomial theorem then gives the ordinary soft inequality with $a_D$, since the combination of all $n+1$ types costs only $a_B\log(n+1)$. This proves the correct charge on a smaller support.

At a finite place put $f(x)=b_w(\prod_i A_i^{x_i})$ on the nonnegative integer lattice. Coordinate increments are bounded by $C$ by projection of a maximum entry and product subadditivity. Forward differences $L_i$ at one common $x$ satisfy all scalar, integral-map and ordinary sum tests exactly by the spectator argument. The second differences $g_i\ge0$ by $f(2x)=2f(x)$ and subadditivity. On $K e_*+\{1,\ldots,N\}^d$ the mean of $\sum_i g_i$ is at most $2dC/N<\eta$. Use a point with this small sum. For $A_c=A_a A_b$, the difference $f(2x+e_c)-2f(x)$ lies in both intervals
$$
 [L_c-g_c,L_c],\qquad [L_a+L_b-g_a-g_b,L_a+L_b].
$$
This follows by splitting at $x$ for the upper bounds and filling to $3x$ or $4x$ for the lower ones. It controls error by $2\eta$ even when $a=b$. With $m=\sum x_i$ the identity $(m+1)x=\sum x_i(x+e_i)$ implies $f(x)\le\sum x_iL_i$. Thus $K(b_w(A_*)-L_*)\le2CdN$, enough for the specified attainment since $K>2CdN/\eta$. Compact boxes at all nonzero arrays supply exact simultaneous tests, including an arbitrary specified tensor. Every such function is bounded by $b_w$ by applying its sum test to each power decomposition. Vanishing terms are omitted. This finite-grid proof avoids any need for a differentiability selection in variable dimensions.

If the unstrengthened sum were negative, choose $\delta>0$ leaving it negative after adding $3\delta$ inside. Include the places over two, since added integral finite places contribute nonpositively. Choose a common large power at all the finitely many places with $\epsilon(2+W(B))<\delta$. The terms of price below $n(H_E(X)-2\delta)$ fold to price at most $n(H_E(X)-\delta)$. The rest sum to log norm at most $n(b_w(X)-H_E(X)+3\delta)$. This violates (P.4) in exactly its simultaneous form.

## ER-PH07. The one-sided code inequality

[C2 13536–13617](../history/c2/erh.tex#L13536-L13617) only needs the lower direction of [PS (P.8)](../../../../releases/v1.23.0/schanuel.tex#L3289-L3404). The code is the **binary linear space** $C\le\mathbf F_2^J$. Its tensor is the zero-one indicator with entries in the characteristic-zero field $E$. No coefficient-field reduction is used. For an ordered list of coordinates, the kernel from a longer prefix image to the preceding one has size one or two. In the second case the new bit is free for every preceding prefix. In the first it is uniquely determined. Thus the marked bits themselves are independent readers and determine the whole word. Permanent projection ties can be settled by index.

The use of `pc:read` here is independent of `pc:finite`. At fixed reader word length $n$ choose a grid of size $D=2^n$ and a larger grid of size $(1+|T|)D$ in $E$. With $x$ the decoded word at the readers, Lagrange interpolation at $u+x/z$ substitutes this value of $y$ into the other factors because their coordinate degree is at most $(|T|-1)(D-1)$. They give $v(u)$ at other readers and $v(x+zu)$ at new targets. The inverse small-grid Vandermonde maps give the old-reader diagonal and copied word at the constant coefficient. For each fixed $n$, taking an auxiliary power $m$ first lets Laurent extraction cost at most $(2Cm+1)^l$ images on $l$ sites by grouping maps before expanding. Folding costs $o(m)$. Thus the coefficient inequality is exact at that $n$. Only then send $n$ to infinity to obtain the copying bound. This uses geometric restriction, diagonal values and folding already available on $H_E$.

In the symmetric rational zonotope with directions all nonzero differences and both axes, a chamber fixes a unique exposed vertex. Different chambers change an endpoint choice and strictly decrease support in the first chamber. Choose the scale so $h_Z>\max_i|u_i|$. Duplicating every coordinate throughout $x_i+tV$ costs at most $H_E(T_C)+tW(V)\log|C|$ in total by placement subadditivity. This upper estimate alone is enough. For each vertex send its marked bits to $(t+1)v$. Off its chamber the excess integrand eventually vanishes away from arbitrarily short boundary arcs. Everywhere it is bounded by $|v|+|x_i|$. On its chamber the value is $h_Z-u_i$. The newly decoded diagonal has price $(t+1)W(V)\log|C|$. Canceling the support terms leaves
$$
 H_E(T_C)\ge\int\sum_i a_i(\theta)u_i\,d\mu(\theta).
$$
Prefix counts give the stated height integral on each direction. Opposite directions cancel the endpoint terms against $\log|C|$, leaving the factor $1/2$ in front of the cut ratio integral. Since $d\mu=d\theta/2$, the coefficient against ordinary angle is $1/4$, equal to $\sqrt{\pi/2}\,\mathbf E|G|/(2\pi)$ in PS. This step uses neither the reverse code inequality nor an extension by characters.

## ER-PH08. The exact parity output

[C2 13619–13739](../history/c2/erh.tex#L13619-L13739). Fix $X=T\prod_{\ell=1}^jD_{S_\ell}(2)$. Each label and every lattice point $p\in Q+\{e_x:x\in S_\ell\}$ specify a distinct check. Its $s=|S_\ell|$ slots have kinds $x\in S_\ell$. An internal slot comes from the unique copy $p-e_x\in Q$ and an external slot gives a new output coordinate. Their planar sites agree by $\phi(p-e_x)+x=\phi(p)$. Keeping the lattice addresses separate is essential when $\phi$ is noninjective. For a single label the output code consists exactly of external bit assignments for which copy bits can be supplied to satisfy all checks. The untouched $T$ factors remain tensor factors.

In descending generic height, solve for the slot of the highest kind. An internal bit has its pivot at the highest check of that copy. Every internal nonpivot value is already determined because the highest check of its copy occurs strictly earlier. External nonpivots are free. Equal-height checks create no dependency. Thus the internal assignment is unique whenever it exists, so each coefficient is zero or one. Reversing the order gives a second set of free coordinates for the same code. For $M=R^d$ there are exactly
$$
 L=R^d-R^{d-s}+sR^{d-1}
$$
checks for this label. Inside the box the missed points have every selected coordinate equal to one, and the added faces are disjoint. There are $s(L-M)$ external bits and $L-M$ external pivots, hence code dimension $(s-1)(L-M)$. The singleton gives the scalar one.

For a high cut the forward and reverse high external nonpivot counts $h_+,h_-$ give projection dimensions at least $h_+$ and $m-h_-$ on the two sides, where $m$ is the code dimension. Each high check has $s-1$ nonpivots in either direction. Subtracting shows $h_+-h_-$ is the number of high internal pivots in the first order less that number in the reverse. This counts exactly the copies spanning the cut. Integrating gives a contribution $h_S(\theta)+h_S(-\theta)$ for each copy. ER-PH07 proves the geometric lower bound $MW(S)\log2$. The checks themselves are restrictions, proving the opposite inequality, so the same output $U$ has $H_E(U)=MH_E(X)$. The check matrices are integral. No denominator is introduced, and $b_w(U)\le Mb_w(X)$ at each finite place.

For $n$ powers and fixed $R$ use independent flips and signs per **internal incidence**. The sweep solves affine equations, with the same linear part. A translation of the external bits restores the code. The total sign is $(-1)^{f(z)}$ for an affine function of the free external bits, removable by local signs and a scalar sign. Thus all choices give exactly $U^n$ after correction on the whole input. For arbitrary decomposition terms the corrections are isometric. At each fixed output, independent signs kill the cross terms of distinct internal assignments. Each check has at least one internal slot, so the flips give success probability $1/2$. Summing over its $2^{s_p-b_p}$ external addresses gives $2^{s_p-1-b_p}$. The expected squared norm multiplier is therefore
$$
 2^{n(-Mj+B_R)},\qquad
 B_R=\sum_\ell (s_\ell-1)(L_\ell-M)
   \le M R^{-1}\sum_\ell s_\ell(s_\ell-1).
$$
For each infinite place separately, Markov and a union bound over at most $e^{\epsilon n}$ short terms give one correction with squared loss at most $e^{2\epsilon n}$ per term. The log norm gain is half the log of the multiplier. The output ambient set and its width are fixed while taking the power estimate and then decreasing $\epsilon$. Apply the unstrengthened inequality to the same $U$ at all places. Since the archimedean weights sum to one, division by $M$ gives $(j-B_R/M)(\log 2)/2$. Only now increase $R$. This is exactly `pc:bit`.

## ER-PH09. Finite tests with collisions and complex coefficients

I checked the code calculations above by finite linear algebra over $\mathbf F_2$. Use the first $d$ points of $((0,0),(1,0),(0,1),(1,1))$, indexed from zero, and one label on the indicated subset $S$. The parity matrix $A$ has one column per copy bit and per external slot. Each row adds the copy variables and the external bits of that check. In every case $\operatorname{rank}A=L$ and the copy columns have rank $M$. For a set $I$ of external coordinates I computed the projected dimension as the increase in rank on appending the coordinate rows of $I$. At each distinct check height for each direction
$$
 (1,33), (1,-3),(1,2),(-4,1),(1,0),(0,1),(0,-1),(1,-1)
$$
the two projected dimensions less the code dimension exactly equaled the number of crossing copies. This included ties and many coincident sites.

| $d$ | $S$ | $R$ | $M$ | $L$ | External bits | Code dimension | Distinct planar sites | Cuts tested |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 3 | 3 | 3 | 0 | 0 | 1 | 8 |
| 2 | 0,1 | 2 | 4 | 7 | 6 | 3 | 3 | 20 |
| 3 | 0,1,2 | 2 | 8 | 19 | 33 | 22 | 8 | 44 |
| 4 | 0,3 | 2 | 16 | 28 | 24 | 12 | 10 | 54 |
| 4 | 0,1,2,3 | 2 | 16 | 47 | 124 | 93 | 14 | 66 |
| 3 | 0,1 | 3 | 27 | 42 | 30 | 15 | 12 | 58 |

In the second row index the eight internal incidences by $2q+i$ for the zero-based lexicographic copy number $q$ and kind $i=0,1$. For each flip mask, the 16 valid diagonal input assignments yield exactly eight surviving outputs. Translating by any one surviving output restores the same code. The recovered internal assignment $a$ on this code satisfies $a(x+y)+a(x)+a(y)=a(0)$ for every pair, which makes the correction work for every sign mask.

For a separate arbitrary array on **all** incidence assignments $x=0,\ldots,255$, use $Y_x=(3x-5)+i(x^2-11)$. For every flip mask $\tau$ and sign mask $\sigma$, add $(-1)^{\sigma\cdot x}Y_x$ into the external output determined by $x+\tau$ when its internal equations hold. I used both masks independently over all $256^2$ choices. The input squared norm was $217687216640$. The sum of output squared norms was $7133174714859520$, so the ratio of their mean to the input was exactly $1/2$. Here $L-2M=-1$. These checks use integer arithmetic and test selected instances of the proof.

## ER-PH10. Finite menu and downstream use

[C2 3984–4035](../history/c2/erh.tex#L3984-L4035). Fix $T,S$ over $E$ and a finite menu of $k$ binary labels with product $D$. Apply the strengthened inequality to $TD^m$. The archimedean term from those labels is at most $mk(\log 2)/2$ above the one for $T$, exactly canceling the strengthened lower bound. At each finite $w\in S$ the chosen function attains at **this one product**. Hence
$$
 0\le m\sum_{w\in S}n_w(H_E(D)-L_w(D))
 \le \sum_{w\in S}n_w(L_w(T)-H_E(T))
      +\sum_{w\mid\infty}n_w\log F_w(T).
$$
The right side is bounded above independently of $m$. Every individual defect of every label at every finite place is nonnegative. Take $m$ large compared also with the reciprocal least weight in the fixed nonempty $S$. Compactness then imposes exact equality on this menu and subsequently on all rational-site binary labels, retaining the lower test on $T$. The maximizing equality at $TD^m$ is discarded. Empty $S$ needs only the archimedean upper bounds.

Sandwich arbitrary label powers between binary powers. For a direct sum with $l$ nonzero summands its powered type projection is the standard tensor product of that type times the shared multinomial label, by locally reordering according to block tags at every site. Recombination costs at most $(W+1)l\log(n+1)$ in addition to the best type. The multinomial identity and division by $n$ give the width $W$ law, including maximum at width zero. Wire movement and simultaneous approximation of coincident sites extend the result to real positions.

In [C2 4068–4135](../history/c2/erh.tex#L4068-L4135) a finite list is placed in one field containing all referenced subfields, coefficients, maps, triple data and $\sqrt{-1}$. Thus one $H_E$ serves all triples. For each triple, retain a maximizing place above each finite base place from the complete set of witnesses of that triple. The weight identity makes its contribution at least the weighted average. The local choices may vary with the triple, while the geometric price is common. The compact construction on compatible finite-place lists uses finite-coordinate tests on a field containing the relevant entries. The later charge rescaling takes positions divided by $\lambda$ and values multiplied by $\lambda$ and does not require comparing independent choices on two sides of a local inequality.

## ER-PH11. Disposition

Relative to the C2 text of `pl:height`, the [clarified version](../drafts/plane/clarifications.tex#L476-L790) changes the scope of the minimum and the sampling convention exactly as discussed in ER-PH02 and ER-PH05. I compared the [final wording on lifts](../drafts/plane/lifts.tex#L711-L732), SHA-256 `d7298815267cbfe6fcfd90f2011ddf94846f8e6152a1eae3c22adf486aadf0c4`, with that clarified version. The only change specifies the whole site matrices on each chunk, grouped as in PS lines 2813–2816, with the global scalar lifted at length $n$. This is exactly the independence and reuse required in ER-PH05. The changes earlier in that module concern the separate diagonal calculation. The [revised envelope module](../drafts/envelopes/envelopes-02.tex) fixes the field and finite set of places explicitly, clarifies the zero convention, the soft shift with a common spectator, the cancellation of the larger support cost, the independent Laurent input and the affine correction. None changes the inequalities used in §8. The [clarified reciprocity module](../drafts/reciprocity/clarifications.tex) has its own recheck in [ER-RP11](reciprocity-price.md). No further revision is required in the reviewed implications.
