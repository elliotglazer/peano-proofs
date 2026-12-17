# Dwork transformations and finite activation

## ER-AP01. Scope and text

17 December 2026 UTC. I checked the [finite-place transformations](../drafts/upper/post-c2.tex#L42-L530) and the [activation inequality](../drafts/upper/post-c2.tex#L876-L1214) independently, including their use of the pressure rules and the price theorem. The price theorem is an input here. This review does not certify the proof of the spectral transfer, the prime estimates or the entire geometric construction. The formal exponentials and the limiting inequalities are justified by the paper arguments below. The finite diagnostics in ER-AP09 exercise delicate identities and failed alternatives.

| Text | SHA-256 |
| --- | --- |
| [Arithmetic bound](../drafts/upper/post-c2.tex) | `68378e455b5aa3d06ca1a7c05737d5f7e256702772f472bdfa9d7597654f2f7f` |
| [Prices](../drafts/prices/prices-03.tex) | `9b0a5c4c4c26a7a64ca04bac9ef723a5a313f056f1e7b509bcc4a2566ff5b105` |
| [Pressure](../drafts/pressure/tail.tex) | `4eb9f3e0aa064890fbbe9d6e7d24008ed9291eb07d47d3043841388ce8554ba7` |
| [Initial tests](../drafts/admissible/post-c2.tex) | `a321bd5639c4f511303aeb99660b96766868a2b795b4328de515ed2a6dd40186` |
| [Clarified tests](../drafts/admissible/unweighted.tex) | `3fd8db95db6861c689198b41266e7467563e46af6b12227af82dc0474c24eb41` |
| [Assembly](../drafts/assembly/fixed-q.tex) | `20169cd75c8d8befa1b11c19532b94337ce8a203448aa97c8776900ee35ebfb0` |
| [Finite checks](check_activation.py) | `e309d9cdf21d5222388807a3c17f731e7e6b4b60335a4069d8731bf8a9c2cd44` |

**Finding.** The original arithmetic input needs a definite coefficient convention. The [clarified statement](../drafts/admissible/unweighted.tex#L29-L39) now supplies it. ER-AP06 checks this change. I found no remaining mathematical defect within the stated scope.

## ER-AP02. Exchange and the fixed degree cap

At fixed outer data and fixed pressure scale $t$, [the pressure cut](../drafts/pressure/tail.tex#L525-L662) takes an upper limit in copy count $N$ with a fixed linear cap on all totals, then a supremum over caps. A single marked sector need not repeat. For the first exchange, each private row appears only in one mask tap. At fixed individual indices $d,r_1,\ldots,r_s$ the power of $x$ is exactly $d-r$, where $r=\sum r_i$, or the coefficient is zero if $d<r$. Hence the marker power in every surviving entry of a sector is exactly $\sum n_x(D-\sum D_i)$. The summation is over masks, even with repeated signals. Any cancellation of entries at the prescribed totals occurs with this same marker factor. Thus lowering by $n_x\beta$ and restoring $\beta/t$ per marker power recovers the original local rates. The uncharged geometric pressure is the lowered one. This forced linear degree is what permits the unmarked repetition argument here.

The signed exchange coefficient after removing the marker is $(-1)^r c_{d-r}x^{d-r}$ with $c_j=\pi^j/j!$. The multiplier $c_d/\prod_i c_{r_i}$ acts by separate diagonal maps on the tap and row legs. The dual points are unchanged and the reversed intercept signs exactly offset the role change. On a degree leg with total $D$ the absolute valuation cost of the diagonal or its inverse is bounded by
$$
  \max_{\sum d_h=D}\sum_h\frac{s_p(d_h)}{p-1}
       \le C_p N\log(1+D/N).
$$
This uses factorial valuation by counting multiples and concavity. Factoring the largest entry before applying the integral map costs at most this bound times $\lambda\log p$. The bound applies to the inverse as well. There is no extra factor from the number of entries.

For the first exchange one needs only near-maximizers **before** exchanging. Raising all new tap intercepts by a fixed $\epsilon>0$ while retaining strictness raises pressure above the starting local pressure by at most $O(\log(2+t))$, by [the mask bounds](../drafts/pressure/tail.tex#L1335-L1486) and [the radial estimate](../drafts/pressure/tail.tex#L907-L965). The original masks added nonnegative pressure. Thus $(\epsilon/tN)\sum D\le 1+O(\log(2+t))$ on sectors within one of the original optimum, and the exchanged row totals are covered too. Substituting this bound gives $O(t^{-1}\log(2+t))$ after division by $N$, uniformly in the local price. No such restriction on arbitrary later marked sectors is necessary.

## ER-AP03. Correlated phases and denominators

For a phase $e_\pi(S^a x\eta)$ the strict test is $\inf_P(L(P)+G(-P))>a\beta$. If $L=\max_i L_i$, represent $a\beta-L_i(-P)+\delta$ by minima of convex maxima and choose individual perturbations of size below $\delta/2$. With $2\delta$ below the margin, the minimum of all clauses is everywhere below $G$, and each clause separately satisfies the strict test for its corresponding $L_i$. The new mask of $\eta$ therefore adds precisely its dummy. Its summands give actual polynomial identities with private rows. This uses the full signed tester $G$, which can be negative at zero. A zero read alone need not dominate that mask. Factoring an exponential of a sum holds even for summands sharing variables. To insert an inverse phase by an actual read, the auxiliary masks may be introduced in both descriptions. The unsplit exponents use no new private variables, so both descriptions incur the same dummy.

At a pair of matched taps, a target marker degree $k$ and total $J$ on their product require source marker degree $k-aJ$. Each vector of individual degrees with this total is contracted at that one site against $\prod_h(\pm\pi)^{j_h}/j_h!$. All entries are integral at the chosen place. The gain in tap score covers $aJ\beta/t$ in either direction, including the inverse sign. Only the $1+\lfloor k/a\rfloor$ totals count as summands. Their logarithm divided by $N$ tends to zero at a fixed cap. The same computation permits $a=p$ when inserting the inverse for Frobenius. The requirement $a\le m$ controls certificates, and this auxiliary insertion uses only an actual read.

For Frobenius the tester for $\eta^p$ is $pG(P/p)$. Substituting $P/p$ in the original test and multiplying by $p$ gives exactly the margin for $M$ and exponent $p$. The leftover divisible factor has valuation at least $j$ at marker degree $pj$, sufficient since $p d_p<1$. The condition is divisibility by $p$ coefficientwise. For instance, if $p=3$ and $\pi^2=-3$, an error $-\pi$ vanishes in the residue field but $e_\pi(-\pi S^3)$ has valuation $9-v_3(9!)=5$ at marker degree 27, below the required 6. This excludes a tempting weakening of the hypothesis after ramification.

The coefficient of $Z^n$ in $e_\pi(Z-Z^p)$ is
$$
  \pi^n\sum_{r=0}^{\lfloor n/p\rfloor}\frac{1}{p^r r!(n-pr)!}.
$$
At $p=n=3$ each summand including $\pi^n$ has valuation $1/2$, below $2/3$, but the sum has valuation $3/2$. The [splitting argument](../drafts/upper/post-c2.tex#L290-L322) handles these cancellations. In its Möbius product only finitely many indices affect a fixed coefficient. Congruence modulo $p^{1+v_p(r!)}$ before taking a falling factorial suffices even after division by $r!$. Thus $E_p(\pi Z)$ gives at least $n/(p-1)$. At the remaining powers $p^j$, $j\ge2$, the excess over $p^j d_p$ per repetition is
$$
  (p^j-1)/(p-1)-j-p^j d_p .
$$
It is zero at $j=2$ and increases by $(2p-1)p^{j-2}-1$ at each step, including for $p=2$. After substitution of $Z=Sx\eta$, a product term at total marker degree $k$ has valuation at least $k d_p$ by addition. Sums over distributions and products over copies with a common marker preserve the bound by the ultrametric inequality.

## ER-AP04. The two rows and a failed sector identity

In [the two-tag construction](../drafts/upper/post-c2.tex#L324-L482) the third entry in the product rule forces $K_x(0)+(K_y*G)(0)>(a+b)\beta$. The other two entries yield both strict infimum tests and finite convolutions by regrouping the three arguments summing to zero. Hence small downward perturbations of $K_x-a\beta$ and $K_y*G-b\beta$ give $A,B$ with $A(0)+B(0)>0$ and unique top pieces at zero. At every required site, including the row sites, the original taps improve these intercepts by at least $a\beta,b\beta$. The perturbations can be taken uniformly smaller than the two infimum margins. Consequently $B$ tests the first new phase and $G*A$ the second.

Initially the fresh rows with weight $e_\pi(-uv')$ constitute an independent unmarked factor. In the exchange the coefficient of $(-u)^{d-r}$ for $r\le d$ is $d!/((d-r)!\prod r_i!)$, giving the inverse diagonal ratio $\prod c_{r_i}/c_d$. The distinguished tap intercept $-B(0)$ lies strictly below $A(0)$ and all new row intercepts. The nonzero basis minors are units, since at most one form in a basis need be other than a signed coordinate. The [linear formula](../drafts/pressure/tail.tex#L978-L1008) therefore gives equal finite pressures after exchange. Here the near-optimal sectors are taken **after** exchange. Raising all tap intercepts bounds their totals as in ER-AP02 and homogeneity bounds all row totals. Pulling back those sectors and using integrality before exchange gives precisely $0\le R_H-R_{\mathcal P}=O(t^{-1}\log(2+t))$ on this factor. This also works with no taps of $v'$.

For translation of $u$, a target row degree $d$ comes from source degree $d+j$, a tap contributing $x^j$ and the integer coefficient $(-1)^j\binom{d+j}j$. At total $J=\sum j$ the source score advantage is $J(q_x-q_u-a\beta)/t\ge0$ locally. Restoring a tap of $u$ uses $d-j,j$ with coefficient $\binom dj$ and the same intercept advantage. Opposite signs reverse both operations. At target marker $k$ all participating sources use marker $k-aJ$ and $aJ\le k$. With the extra tap supplied, if the target cap is $C$ then $2C$ suffices for all degrees in each single step, with only linearly many possible totals and one local matrix per total. The fresh shifts do not depend on either fresh row, and repetition with $v'$ works even when $x$ and $y\eta$ are correlated functions of older rows or labels. The old, already present factors are unchanged. All these statements concern coefficient identities at a fixed truncation. In particular a formal row series need only be requested through target row degree plus $k$ in a translation of that row.

An explicit test distinguishes pressure comparison from coefficient equality. Write $z=y\eta$, take $a=1,b=2$, and in each of two copies use degree one on each of the taps $u,v'$ and row extraction $[u^2(v')^2]$. The two weights before and after translation with taps restored are
$$
 e_\pi(-uv'+S^3xz),\qquad
 e_\pi(-uv'+Sxv'+S^2zu).
$$
The extracted values are $-\pi e_\pi(S^3xz)$ and $-\pi+\pi^2 S^3xz$. Taking $(x,z)=(1,1),(1,-1)$ with the same $S$ gives products $\pi^2$ and $\pi^2-\pi^4S^6$. A termwise comparison at the same row and marker indices would fail. The actual comparison sums images of source sectors with shifted totals and shifted marker indices, as required by [sector comparison](../drafts/pressure/tail.tex#L638-L662).

Only at initial insertion is the paired factor split off by pressure additivity. Its translated phases need no independence. At termination, the original weight, the unmarked paired factors, the completed divisible factors and the splitting series together meet the coefficientwise slope bound. The remaining taps are integral and marker independent. The norm penalty $-(c/t) k d_p\log p$ covers the marker charge exactly. The final geometric pressure is finite by the first exchange and addition of finite auxiliary costs. Subtracting those costs leaves the initial exchange fee and the sum of the paired fees with the sign above. The number of operations is fixed before the pressure scale grows.

## ER-AP05. Partial lowering and assignment order

In [partial lowering](../drafts/upper/post-c2.tex#L483-L529) use the plus maximum **before** adjoining zero inside the minimum with $L_{z,j}$ and $E_z^-+j\beta$. Every affine minimum after distribution is then negative at zero. Lowering one minimizing piece by $\epsilon$ and all others by $\epsilon/2$ gives a legal elementary mask below its certificate by at least $\epsilon/2$. The only possible deficit is at most $\epsilon$ where the plus envelope is positive, outside a common zero ball of finite complementary $\Lambda$-mass. The added normalized pressure after lowering is zero by envelope comparison. Individual dummies are unchanged by a common intercept shift because their private degrees balance. Sending $t$ large with these finite masks fixed works for arbitrary fixed $\epsilon>0$.

For [a strict envelope decrease](../drafts/upper/post-c2.tex#L1059-L1082), take an attaining sensor before lowering, a minimizing clause after lowering, and a maximizing facet of that clause before lowering. Then
$$
       0<W=E_z^+\le A_i\le E_z^-+ca_i(v).
$$
This forces a positive tag. Its distance from activity in value is bounded by $ca_i(v)$ and the maximizing facet belongs to the specified horizontal neighborhood once the box and $c$ are small enough. Indeed a limiting violation in the common compact interval would give an active facet outside the interior of that neighborhood. The choices are made before program cost since the neighborhoods and allowed shifts are fixed.

For a control take $f=2s-1$, $g=\max(2+\delta-s,3-\delta-2s)$ with $0<\delta<1/4$. Lower only the first facet of $g$ by $3\delta$. At $s=1$ the profile falls from $1$ to $1-\delta$. The clause minimizing before the change is $f$, whose shift is zero. The maximizing facet of the minimizing clause after the change also has zero shift. Both shortcuts miss the loss. The prescribed mixed choice uses the first facet of $g$, whose former value $1+\delta$ fits the displayed inequality. The example works with arbitrarily small $\delta$ and illustrates why a neighborhood is required.

## ER-AP06. Initial tensor, sector sizes and the dummy

The [price definition](../drafts/prices/prices-03.tex#L95-L108) gives the unweighted graph tensor and also permits larger contexts. The latter may contain arbitrary coefficient tensors in [finite read comparisons](../drafts/pressure/tail.tex#L152-L173). If a nonintegral scalar such as $1/2$ could accompany the original label, choosing only places above odd primes in the product inequality would omit a denominator. The clarification in ER-AP01 restricts the original $T$ to the unweighted graph, with additional ordinary copies still basis indices. I compared the two versions of the tests. This is the only substantive change there. The [construction](../drafts/assembly/fixed-q.tex#L279-L294) retains all share tuples at the center, as required in the finite read definition. A full tuple labels each term after adjoining the shares and carry. This is consistent with the clarified convention.

At a fixed central label, for $f$-total $a$, other tap total $b$, and row degree $e$, the sensor coefficient is $\binom a{a+b-e} z^{a+b-e}$ for $0\le a+b-e\le a$, zero otherwise. Private rows imply a product of these coefficients, regardless of dependencies among the values of $z$. Thus all entries are integral, $0\le k\le D_f$, and a common shift $u$ changes the rate by exactly $uk$. For the individual powers of one sensor the product of the binomials counts a subset of the subsets counted by $\binom{tND_f}{tNk}$. There is no independence or probability assumption. Across all embeddings the logarithm of the largest absolute entry divided by $tN$ is bounded by the sum of $k h_z+k\log(eD_f/k)$ with zero term at $k=0$.

Raising the $f$-facets by $\epsilon$ changes the positive profile and the dummy integrand together by at most $\epsilon$. Indeed $\max(f,g)+\min(f,g)=f+g$, and replacing the minimum by its positive part reduces the nonnegative change. Both increases vanish for $s\le s_0$ with the stipulated strict gaps. Hence for a sector within $1/t$ of optimum,
$$
    D_f\le \nu_t\{s>s_0\} +1/(\epsilon t)\le 1/s_0+1/(\epsilon t).
$$
Here $s$ is the signed unit projection. Raising the other non-row facets uses both tails outside a common neighborhood of zero. The row degrees are bounded by tap totals. This gives $D=O(tN)$ for each leg, uniformly in a sufficiently small box. Its logarithmic dimension is at most $N\log(e(1+D/N))$. The full Euclidean norm thus costs only $O(t^{-1}\log(2+t))$ more after division by $tN$, with fixed ordinary alphabets and number of facets, independently of $N$.

Dummy subtraction at individual shifts is essential. For $z=0$ take $f=\max(2s-1,4s-5)$ and $g=2-s$. Raise just the second facet of $f$ by $1/4$. The minimum with $g$ is unchanged everywhere. Indeed the new crossing of the two $f$-pieces is at $15/8>1$, where $g$ is already smaller. Yet the dummy integrand gains $1/4$ throughout $s\ge2$. The normalized increment is zero throughout this example. Thus the coordinate differences in [the activation proof](../drafts/upper/post-c2.tex#L970-L1011) have to use the normalized pressure. Its monotonicity and Lipschitz bound follow from envelope comparison on a compact horizontal band away from zero. A nominally inactive facet stays inactive on a small box by compactness. Changing just that coordinate cannot change the positive profile without an intermediate activity, so its normalized differences vanish.

## ER-AP07. The local comparison and the product inequality

For one place use a single vector $a(v)$ containing every assignment, including repeated inputs. The selected places form a set. A place acting on multiple facets occurs once. Write $u'=u-ca(v)$, $D(u)$ for the sum of the new dummies, $D_{\rm prog}$ for the program dummies and $R_Q(u)$ for raw pressure without programs. Denote by $\widetilde R_Q$ the corresponding pressure with programs. The fresh rows, common old reads and [program budget](../drafts/upper/post-c2.tex#L577-L584) give
$$
\begin{aligned}
 R_{\mathcal P}(u)-D(u)
 &\le \widetilde R_{\mathcal P}(u)-D_{\rm prog}-D(u)\\
 &\le \widetilde R_H(u')-D_{\rm prog}-D(u')+o_t(1)\\
 &\le R_H(u')-D(u')+\epsilon+o_t(1).
\end{aligned}
$$
The middle inequality is the normalized partial lowering at this place. Each dummy agrees for the two prices at the given shift. Subtracting $R_H(u)-D(u)$ gives the claimed $B_t(u')-B_t(u)$ on the right, with no derivative or discrete difference of an uncanceled dummy.

For each $(t,u)$ choose a single near-optimal geometric sector $A$ in the unmodified system before adjoining any programs or applying local transformations. In a common extension containing the roots $\pi$, take all places over the selected places, choosing at each an admissible price attaining the maximum **on this $A$** at $\lambda=c/t$. The [price theorem](../drafts/prices/prices-03.tex#L367-L390) supplies simultaneous choices on this coded family. The unmarked rate bound gives
$$
   (\mathcal P(A)-H(A))/N
      \le R_{\mathcal P}(u)-R_H(u)+1/t .
$$
The sector has no denominators. The local programs and diagonal inverse factors need only the stated local control, since they never become part of the tensor in the product inequality. The sum of normalized weights above $v$ is $n_v$. The infinite weights sum to one. Thus dividing by $N$ gives archimedean contribution at most $cU_t(u)$ and leaves
$$
 \sum_v n_v(B_t(u)-B_t(u-ca(v)))
        \le cU_t(u)+o_t(1)
$$
after allowing arbitrarily small total weighted program cost at fixed $c$ and fixed finite shift list. The sum $\sum_v n_v$ across several rational primes may exceed one. Its size is harmless here since the places are fixed before the budgets and the $t$ limit. Maximizers may vary across different grid points. All terms of each individual local comparison use the same witness.

## ER-AP08. Finite differences with simultaneous displacements

For a sensor $W$, shifting all its facets together preserves its dummy. Applying the rate comparison to a sector within $1/t$ before shifting gives the forward common difference at least $k_W-1/(th)$ after division by $h$. Lowering every new sensor by its own peak leaves a nonpositive mask. Its $g(0)$ stays positive since the peak occurs at a positive argument of a strictly decreasing $g$. The normalized increment vanishes by the zero read, so $B_t(u)\le P_*\sum_W k_W(u)+1/t$.

For [the grid comparison](../drafts/upper/post-c2.tex#L1125-L1206) take $c=Mh$ and $A_i(v)=\lfloor M a_i(v)\rfloor$. Rounding down decreases the left side of ER-AP07 by monotonicity. Along a path of $d=\sum_i A_i$ coordinate steps, every first difference divided by $h$ is a backward difference on a grid translated by at most $d$ steps. At most a fraction $d/L$ is outside the overlap. This works in both directions and for $d\ge L$ as a loose bound. With Lipschitz constant $C$ it costs at most $2Cd^2/L$ on summing. Writing $b_i$ for the original means and $F$ for the number of facets, restoring the unrounded coefficients costs at most $CF\sum_v n_v/M$ since $0\le b_i\le C$. The weighted path errors cost at most $2C\sum_v n_v d_v^2/(ML)$. The common forward differences for each sensor give
$$
 \sum_{i\in W} b_i\ge \langle k_W\rangle-2CF^2/L-1/(th).
$$
Inactive means vanish. Thus the left side weighted by $\gamma_i$ bounds the corresponding sum with multipliers $h_z+r$, without any independence hypothesis on the place vectors or on the chosen activations.

A control is $B(u)=1+\max(u_1,u_2,u_3)$ on a small box. Every backward coordinate difference at the origin vanishes while the forward common difference is one. On the grid a backward coordinate difference divided by $h$ is the indicator of a unique maximum at that coordinate, so
$$
 b_i=L^{-3}\sum_{j=0}^{L-1}j^2
     =\frac{(L-1)(2L-1)}{6L^2}.
$$
At $L=17$ the discrepancy $1-\sum b_i$ is $25/289$. The correlated vector $A=(2,1,1)$ gives mean backward difference $1+b_1$, again exceeding the linear approximation by $25/289$. This error disappears in the limit over grid side lengths. A pointwise linearization at the nominal intercepts could miss every unit of the common difference.

For $k>0$, apply $\log x\le x-1$ with $x=D e^{-r/2}/k$ and use the zero convention otherwise. The new terms of $\langle U_t\rangle$ are then at most
$$
 \sum_W(h_z+r/2)\langle k_W\rangle
       + e^{-r/2}\sum_W s_{0,W}^{-1}+o_t(1).
$$
The heights cancel, leaving $r/2$ times total mean activation. Monotonicity gives $B_t(0)\le\langle B_t(u)\rangle$. The peak bound yields exactly the stated multiplier $2P_*/r$ on $U+e^{-r/2}\sum_W s_{0,W}^{-1}$.

The order of choices is material. First fix outer data, finite places, assignments and a box. For a desired error choose $M$, then $L$ with the integer paths fixed, then $h$ small enough for every path and all strict neighborhoods. Choose program and approximation budgets small on the scale of this fixed $c=Mh$, then send $t$ large. In particular neither $1/(th)$ nor a local error divided by $c$ is being bounded uniformly as $h\downarrow0$. At each $t$ every pressure uses the copy-count order of ER-AP02. The simultaneous data in [the arithmetic implementation](../drafts/upper/post-c2.tex#L1548-L1608) suffice for this argument. Finite sums, integer floors, affine sign tests and maxima of threshold witnesses use numerical codes. Marker truncations require finite coefficient tables only. The number of facets, labels, program lengths and mesh cardinalities can affect the thresholds. They do not multiply the final bound beyond the displayed sums and constants.

## ER-AP09. Reproduction and limits of the tests

The [standalone checks](check_activation.py) require Python 3.9 or later and the standard library. They use exact integers and rational arithmetic, read no data files and have no random input. I ran both commands from the directory containing this record on Python 3.9.6.

```sh
python3 check_activation.py
python3 -OO check_activation.py
```

Both runs printed the following.

```text
Splitting series passed 804 coefficients. Unsummed failures 191 195 196 194
Diagonal exchanges passed 3120 coefficients.
Pair translations passed 2048 cases. Shared S^6 changed from 0 to -pi^4.
Inactive dummy and switching-clause controls passed.
Correlated displacements passed 30 grids. Deficit at L=17 is 25/289.
```

* Splitting uses the direct rational sum in ER-AP03 for $0\le n\le200$ and $p=2,3,5,7$, in that order. The reported failures count degrees where taking the minimum of the unsummed valuations would be insufficient. All combined coefficients met the bound. The weak congruence control checks the stated valuation 5 against the required 6.
* The two exchanges compare recursive polynomial multiplication with the factorial formulas for $0\le d\le9$ and lists of length zero through three with each $0\le r_i\le4$, including impossible degrees.
* The two translation directions use sparse polynomials in $S,\pi$ through marker degree 9. Direct exponential expansion is compared with translation of the full expression and restoration of the taps, with the four row and tap degrees independently in $\{0,1,2,3\}$ and $(x,z)=(1,1),(1,-1),(-2,3),(0,2)$. Products of the first two copies check the cancellation in ER-AP04.
* The dummy control tests $s=-1,-7/8,\ldots,4$ and the switching control takes $\delta=1/8,1/100,1/10000$. The arguments in ER-AP05 and ER-AP06 give the corresponding profile comparisons beyond these samples.
* The grid tests take $L=1,2,5,11,17,33$ and $M=1,4,8,11,16$. They use the three permutations of $(5,3,3)/8$ with weights $1,1/2,1/2$, including simultaneous changes in every coordinate, zero rounded paths and paths longer than the grid side. These rational vectors test the finite difference inequality independently of prime realization. Both path directions, downward rounding and the weighted error budget are checked.

These tests do not evaluate tensor prices or prove uniform estimates in degree, prime, number of labels, dimension of the grid or pressure scale. Those are the roles of the coefficient, cap, normalization and limit arguments above.

