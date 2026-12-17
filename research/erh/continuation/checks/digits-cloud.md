# The high-digit construction and the successive reads

## ER-DGC01. Scope and versions

17 December 2026 UTC. I checked [C2 §14](../history/c2/erh.tex#L11217-L12473) and its use in [C2 §12](../history/c2/erh.tex#L8696-L9239) against [E §§19–20](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L9979-L11426) and [E 7069–7509](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7069-L7509). Unqualified line numbers below refer to C2. Both C2 sections agree byte for byte with the indicated drafts. Slice hashes use whole lines, including their final newlines.

| Source | SHA-256 |
| --- | --- |
| [C2](../history/c2/erh.tex) | `6fd625a115f6d1120f75362b36e11582a824b4638a0900f98ecd3e296a050727` |
| [Assembly 02](../drafts/assembly/assembly-02.tex), C2 8696–9239 | `68de7118668692f2a426f463c883a561fe33bfda99f2f240d5c7fba38df6d5a9` |
| [High digits 02](../drafts/digits/digits-02.tex), C2 11217–12473 | `fac891a0a85b43aa22433520314e0f5a4784ffbf54ff762edf361ec60caa7bba` |
| E, full manuscript at the linked revision | `7231eac3da04b6f8792231b635667fc9b011441e90845778a89990e4068f2916` |
| E 9979–11426 | `aeea6e5bca94effd5a9bc13ccd7f8c2a6f0f45c07f88506d465910e70eae6bcf` |
| E 7069–7509 | `b8bfef3d3d3ab392440e0965dd3f7117d6c7bd2082f91d0eb7120d39f8cbbd18` |

The claims checked are the implication from `rf:seed` to `as:full` at $N/2\le j<N$ and the implication from the full circuits at three positions to `as:lower`. Inputs are the regular data and balanced generators, the two geometric prices with the finite read and knowledge rules, the supplied seed and low digit estimates, and the virtual spectral algebra axioms. I checked the forms of these inputs actually used. This is a paper check of these implications, conditional on those inputs. The finite examples below test alternatives to individual steps. They give no evidence for a universal conclusion independently of the mathematical argument.

I compared the calculations with [the high digit notes](../notes/digit-audit.md), [ER-DGE](digits-energy.md), [ER-RF-D](reflection-digits.md) and [the clock diagnostics](clock-tests.md). ER-DGC04 below uses different times and a matrix with signed entries to test equality cases at both degrees. ER-DGC09–11 check how the proof of one free correction is used alongside many other reads.

## ER-DGC02. Which parts change relative to E

| E | C2 | Issue to check |
| --- | --- | --- |
| 10103–10331 | 11332–11549 | The inverse window and bit identity have to survive an order choice made before one block restriction. |
| 10332–10426 | 11551–11691 | The restricted calculation can have noncommuting letters. |
| 10486–10725 | 11253–11330, 11489–11549, 11704–11790 | E uses many speed intervals and a largest-degree choice. C2 gets all the slots from one interval by narrowing the time range. |
| 10727–10868 | 11792–11960 | In C2 the distinguished letter already uses a complete split per source in the actual integral tensor. |
| 10870–11203 | 11963–12339 | The test representation has to reproduce the restricted computation and justify clipping at all intermediate momenta. |
| 11205–11426 | 12342–12472 | E adds auxiliary splits and constructs a quotient. C2 uses a certificate of knowledge for each retained component directly. |
| 7069–7509 | 8696–9238 | The same four digit requirements suffice. The assembly uses only $v=1/100$ in E's final read. |

The quantifiers matter. Fix $0<\xi=\delta/1000<10^{-6}$ as in 2908–15. Set $N=\lfloor m^{1+2\xi}\rfloor$ as in 8708–12. One $q$ is fixed before the bands, subject to the earlier lower bounds and $q\ge10000$. Then $m\to\infty$. For the indicated high positions, $(1+\log m)^{20}\le R=(N-j+\log m)^{20}\le m^{61}$ eventually, uniformly in $j$. Constants in the seed bounds are fixed on the family. The estimate in $m$ for the correction will be much stronger than a log overhead $\operatorname{polylog}(m)$, which could be too large for the last positions. The lane count $n$ has no upper bound in terms of $m$.

## ER-DGC03. Signed order and exact slot accounting

At 11332–11425 I get the prescribed signs by acting first with the rightmost letter. A chain of composable blocks telescopes signed displacement. Total speed is the positive-degree weighted mean of the nonconstant speeds. Thus an open endpoint stays open in every positive degree of a product or the finite series for an inverse. The remainder on each pair of cells and subset of $r$ slots, after subtracting the products of already assigned lower degrees, goes in precisely one factor. This proves uniqueness and the coarsening rule by induction. In the split $E=HKS$ into high, middle and slow, $F(b)=H$, $F(a)=HK$. Hence $U_a=K^{-1}H^{-1}$ and $W=U_aF(b)=K^{-1}$ in this order.

A coefficient using a given subset has each slot exactly once in every path. Before restricting a slot, commute its factor to the far right of $E$ for the lower cutoff. Its below-$a$ part alone in that position is absorbed into $S$ by the product rule. Consequently that part contributes zero to the desired inverse-middle coefficient. The analogous calculation for $\delta\ge b$ absorbs into $H$ at the far left. This gives **two separate one-slot arguments**. Multiplication after the restriction uses a fixed order. The two-slot example at 11426–46 gives remainder $R_1-R_2$ and inverse-middle coefficient $R_2$. Applying the lower restriction to both slots gives zero. In particular the designation of $m$ test slots in a later exclusion does not authorize simultaneous restrictions on $m$ occurrences.

For 11449–88, multiply $S(a)_n=\sum_i\binom ni (U_a)_i M_0^{n-i}$ by $p_n$ and sum over $n$. The right multiplier at $i$ is $[Y^i]P(M_0+Y)$. Orthogonality of $M_0$ and $1-M_0$ and $P(1-X)=1-P(X)$ give the constant term $M_0$ and for $i>0$ give $p_i(1-(1+(-1)^i)M_0)$ with $p_i=0$ for $i<k$. This checks the sign in `dg:bit-id` without commuting $M_0$ past $U_a$. The trailing $M_0$ drops out at $2k-1$. The path degrees are at most $2k$, including the possible trailing bit. The coefficient norm is bounded by $\sum_h\binom{2k-1}h2^{2k-1-h}=3^{2k-1}$.

Take $B$ least positive with $2^B\ge m^{2\xi}$, $d_v=2^vm^{-\xi}$ for $0\le v<B$. These $B=O(1+\log m)$ dyadic intervals $[d_v,2d_v]$ cover all allowed $l$. Writing $k=4mB$, $D_0=2mB$, $a=(10qk)^{-1}$, $b=100a$, the slow block has signed displacement $<2ka=1/(5q)$. Every nonzero block of $(U_b)_h$ requires displacement at least $hb$ in positive degree. Already $D_0 b=5/q$ exceeds the **closed** clipped span $4/q$. Thus $0\le h<D_0$, so $i-h\ge D_0+1$ for $i\ge k$. We can assign exactly $2m$ slots to each of the $B$ scale intervals inside $W$ only. In a correction, $D_0$ letters have denominator $\gamma$, at least $m$ are pads and at most $D_0-m$ are lows. If the total pad count is $<m$, every interval has at least $m+1$ lows.

Regroup while all alternatives commute. The factor $\binom ih$ chooses the slots in the upper inverse. The coefficient for the remaining arrangement, with trailing exponent $0$ or $1$, contains $-p_i$ or $(1+(-1)^i)p_i$, respectively, times $\prod_v(-1)^{r_v}\binom{2m}{r_v}$. Each integer has log absolute value $O(k)$ when nonzero. There are at most $2(2k)^2(2m+1)^B$ groups. After choosing one arrangement per group, take one pad to be the separate last factor of that window product, then restrict it to $\delta\ge a$. There is no extra factor equal to the number of possible marked pads. Each correction group is realized by just one integral graph, which need not be symmetric in the actual split labels.

## ER-DGC04. A signed calculation with cutoffs attained

Here is an independent check of 11575–11629. Use three cells of times $(0,2,3)$ and the interval $[1,100)$. These are in units of $a$, with a common translation of the times allowed. Let $\pi_r$ retain entries with destination time minus source time at least $r$. Take
$$
 M=\begin{pmatrix}1&-1&1\\1&-1&1\\1&-1&1\end{pmatrix},
 \qquad K=\pi_1 M=\begin{pmatrix}0&0&0\\1&0&0\\1&-1&0\end{pmatrix}.
$$
Here $M^2=M$. Use two slots in the order $M,K$ after marking the second of two $M$ occurrences. There is no positive-degree block above the window. The $1\to 2$ entry of $K$ and the $0\to1$ entry of a degree-two fast coefficient are exactly at their respective lower thresholds.

Both degree-one fast factors are $K$. The mixed coefficient of the reciprocal product is $KM$ since the order reverses. Thus the mixed fast coefficient and inverse-middle coefficient are
$$
 F_{12}=\pi_2(MK+KK-KM),\qquad W_{12}=2KK-F_{12}.
$$
In column zero, $MK$ is zero, $KM$ is $(0,1,0)^t$ and $KK$ is $(0,0,-1)^t$. Hence $(W_{12})_{\bullet,0}=(0,1,-1)^t$. Independently, with the two unmarked slots $M,M$ one gets $2KK-\pi_2(2MK-M^2)$, giving the same column.

* Replacing the reciprocal mixed coefficient by $MK$ gives zero in entry $(1,0)$.
* Replacing $\pi_r$ in the fast recursion by the projection for **absolute** displacement, keeping the prescribed marked letter, gives $2$ in that entry. In fact the first unmarked fast factor becomes $M'=M-\operatorname{diag}(M)$. At $(1,0)$ the fast coefficient is still $-1$ since $(KM')_{10}=0$, but the inverse recursion adds $(M'K+KM')_{10}=1$.
* Comparing the degree-two cutoff to the last jump in the two degree-one products would replace $MK+KK$ by $(\pi_2 M)K+(\pi_2 K)K$ under the projection. Both new products have zero column zero. This gives $-2$ in entry $(2,0)$.

All three alternatives fail over the integers. C2 projects the coefficient in the first recursion from the starting cell of that entire call. The single-letter restriction has its own immediate source. A call inside the inverse procedure receives its own input, which might itself be the output of many letters. It is necessary to reset the starting cell at that call.

## ER-DGC05. The physical graph and two kinds of induction

The ordered word can have a noncommuting marked letter. Blocks of equal colors are contiguous and the marked letter has its own singleton color. Each subword therefore has exactly the order determined by its counts. Even after inversion, the coefficient of a particular subset of the product reciprocal is $(-1)^{|\rho|}$ times the reversed word. For a subdivision of counts $\eta$ the number of choices is $\prod_i\binom{\eta_i}{\rho_i}$. Projecting $E^{-1}F(u)=S(u)^{-1}$ gives the first recursion, since the right side has no fast block in positive degree. Inverting $F(u)$ gives the second. The fact that only the marked letter may now fail to commute does not permit dropping the reversal.

For $r$ slots the stored count vectors number at most $D_*=\prod_v(1+\eta_v^*)\le(r+1)^{2B+2}$, an upper bound valid also for calls on a smaller multidegree. For each of $J_0$ starting cells the first algorithm stores earlier results while iterating over at most $D_*^2$ pairs. A word costs at most $r$ letters per pair, with at most $J_0$ applications and $O(J_0^2)$ masking decisions for a marked letter. At most $D_*^2$ first calls suffice for the inverse computation and at most $D_*$ pairs of calls for its convolution. Thus graph size has a bound by a fixed polynomial in these quantities. The polynomial bound depends on sharing stored vectors. A path expansion suffices for the formal identities and spectral exclusions, but it cannot be substituted in the price bound without counting all its new splits.

The second induction keeps a vector of counts at every node, including components set to zero. Start a call on a previous result with that result's counts. A positive jump of size $r_1$ uses $r_1$ letters in the first recursion or one first call of degree $r_1$ in the inverse recursion. The earlier input has degree smaller by $r_1$. Jumps along a path thus sum to at most its degree at each of these two levels. Multipliers for a jump have log at most $r_1\log(2k)$, and convolution joins degrees adding to the desired degree. Thus, with a many-input sum counted at its logarithmic width cost, there are $O(k)$ operations per path, total positive log coefficient cost $O(k\log(2k))$ and log fan-in $O((1+\log m)^2)$ at any such operation. The count of marked letters is common across inputs of a sum. The same count argument applies if a routed zero is subsequently split into nonzero pieces. It bounds the number of low letters still able to affect a width and identifies which post-selection nodes admit the stronger knowledge certificate.

## ER-DGC06. One common list, uniform widths and the price of the new labels

Use the common seed bound $M$ and put $U_0=mM$, $Z=U_0^{60}$ and $V=U_0^{40}$ as in 11276–88. At 9274–9316 the first-factor sectors and holding polytopes are common to the lanes, including when a packet is used with many second factors. In 11704–90 only used first factors count, so $J_x$ is bounded by the packet count. The first four-ray split has the two boundary rays and their antipodes. A discarded piece has support at least $M^{10}\|P\|$ in its own open sector by the old holding, elsewhere by the new one. The retained $x^+$ has support at least $Z\|P\|$ off its open sector. This split and its binary expansion depend on the list entry and lane. Every integral basis coordinate has log size bounded by the log width plus $O_K(1)$ by 3618–26. Expanding positive and negative parts separately gives $\operatorname{polylog}(m)$ bits per entry, each idempotent even after reduction. Signs belong to the exterior coefficients. Each low leg then uses a single pad for the list entry, bit, lane and dyadic interval. The choice of $g$ in a given use and the number of paths using this bit incur no further pad charge.

For $S_v=[s_v,qs_v]$, $s_v=d_va/8$, the endpoints of the largest required scaled range over $d_v\le l\le2d_v$ are $2s_v$ and $6400s_v$, the latter from $2d_v\cdot4b$. These bounds include ties at the ends of the dyadic cover. They are strictly inside the band for $q\ge10000$. E 10488 and 10603 would not suffice with the same numerical comparison, since its upper endpoint there is $128s_i$ and its chosen lower bound on $q$ is $1000$. C2 increases that lower bound. The band has logarithmic length $\log q$ and its powers-of-$q$ translates cover the positive axis. As $Z>2V$, the cost in 4804–09 can arise only inside the first-factor sector. The geometric series gives $\sum_v1/s_v\le16m^\xi/a$. Multiplying by $O(m^\xi)$ for the log width, the maximum number of bits, the total sector integral at most two and the lane count gives
$$
 O\big(nm^{2\xi}\operatorname{polylog}(m)/a\big)\le nm^{1+10\xi}.
$$
This uses $1/a=O_q(m(1+\log m))$. A separate factor counting all the output packets using a given $x$ could break this inequality.

For the actual graph, the cost of a division concerns the **complete** split even if it supplies just one retained component. At 9398–9459 the number of new wall vertices per piece is logarithmic in the number of arcs. The two added points on each side of a cut give the wrong-side bound $Z\|P\|$ even at a boundary. Their overlap contribution is $O(Z^2/L_0)$ at wall length $L_0$, independently of the smallest arc. With the choices of 11811–29 the logarithm of the parameter $Q$ in `rf:fan` is $O((1+\log m)^4)$, so the width surcharge per split is $O((1+\log m)^5)$ and the vertices satisfy the QP bound. The cap $m^4$ controls wall parameters. The actual box lengths in `rf:split` use the running width $h$, which may be much smaller. Substituting the cap for $h$ in those lengths could generate a large nonzero split of zero and destroy the final width estimate.

Write $\eta=c r_0$ with $r_0=\lfloor m^\xi\rfloor$ and $c=(\log q)/d$. Every embedding $\iota$ gives $\log|\iota(\gamma)|=\eta+O_K(1)$. Charge $\eta+O_{K,q}(1)$ for each low letter and a constant for every pad or bit. The graph estimates give the first-violation bound
$$
 \operatorname{polylog}(m)+O(k\eta+k(1+\log m)^5)=o(m^4).
$$
They then give $(D_0-m)\eta+O(k(1+\log m)^5)+\operatorname{polylog}(m)$ for the final numerator. Since $r_0D_0=O(m^{1+\xi}(1+\log m))=o(N)$, the field quotient $\beta_j/\gamma^{D_0}$ is integral for $j\ge N/2$. Its log width contributes $cj-D_0\eta+O_K(1+D_0)$, by 3665–68. The remaining coefficients and sums add $O(k)+\operatorname{polylog}(m)$ even across packets. Each permutation selects one lane per output and label, so this estimate has no $\log n$ term. The log width of the correction is at most $cj-m\eta/2$ eventually. Adding to $\beta_j o$ costs at most $cj+\operatorname{polylog}(R)$ in total, also for $j=N-1$.

The number of graph splits is bounded by $n\exp(O((1+\log m)^2))$. The combined errors are at most
$$
 nm^{-200}+n\exp\big(O((1+\log m)^2)-(\log m)^4\big)=O(n/R).
$$
For the first comparison put the residue leg of $L_v=\gamma\theta+A_v$ at $VD$ when the independent pad is added in $J$. This is a local recoding of that pad because $\alpha\mid\gamma$ and the representatives $0,\ldots,q-1$ are distinct. Its price above the diagonal on $U$ is exactly $(\log q)(W(U\vee\{VD\})-W(U))$, the full allowance. All other added operations have common increment intervals in the two contexts by 9348–9396. For the second comparison place the seed read first in just one $J$ calculation. Every new split input is a function of the labels other than the old read's private shares, and the common split bounds apply in both orders. The change in normalized increment is bounded by the sum of the interval lengths by 8763–85. Interactions among many copies of already constructed labels require no independence claim about their prices.

## ER-DGC07. The clipped range and every intermediate step

At 11253–11330 take $A_x=\max I_x$, $g=\min I_y-A_x$ and $\ell=(r-A_x s)/g$. The seed hypothesis allows these two closed endpoints. The resulting bounds for $\ell/s$ are those in `dg:ranges`. The norm of the linear form $\ell$ is at most $2M^2$ by $g\ge1/M$. In the new clock the denominator on the unit circle is bounded below by $1/(100\sqrt2 M)$ and has Lipschitz constant at most $2M^2$. Subtracting the two fractions and using that clipping is nonexpansive gives Lipschitz constant at most $100\sqrt2 M+40000M^4\le M^7$. Each side subdivision has length at most $U_0^{-30}$ for $U_0=mM$, so its chord and sample errors meet `dg:sample`. Inserting endpoints of $I_w$ only decreases lengths. The midpoint is on the same side even at corners, and the original corner rays supply antipodes for the fan.

To justify this narrower range one needs more than a bound on the two endpoint times. For instance the abstract raw list $1,1+4/q,1+5/q,1+1/q$ starts and ends in the clip but has a positive step with zero clipped displacement. C2 rules out such excursions.

For a witnessing tuple as at 12038–75 the horizontal lower bounds are $-M^{-10}$ for the initial point and $-1/Z$ for each letter. At infinity an ordinary direction is unique, since any two distinct subsequential directions can be separated by a rational normal with opposite signs and the corresponding extended coordinate has a limit. In the bounded-slope sectors an infinite point has horizontal coordinate $+\infty$. Inducting the lower bounds forward and then finiteness backward from the final horizontal coordinate excludes every indeterminate horizontal sum. Thus the initial point and all letters are ordinary points, and every sum is ordinary by forward induction. This uses the graph relation of 4843–79, without assigning an arbitrary value to cancellation at infinity.

For $l_0\le2k$ put $\omega=2k(1+L)/Z$, $L=\|\ell\|$. The negative variation of $s$ and positive variation of $\ell$ are each at most $\omega$. The endpoint has $s\in[.9,1.1]$ and $\ell\ge .9(1-2/q)$. The resulting lower bound on $\ell$ throughout exceeds $LM^{-10}$, so the initial point is in the anchor sector. There $\ell\le(1+q^{-2})s$. These bounds give $s,\ell\in[.8,1.2]$ throughout and $\|P_i\|\le6M$ by $r=A_x s+g\ell$. The denominator is therefore $\ell$ throughout. For $T_i=s(P_i)/\ell(P_i)$ one has
$$
 T_i-T_{i-1}=\frac{s(Q_i)}{\ell(P_i)}
 -\frac{s(P_{i-1})\ell(Q_i)}{\ell(P_i)\ell(P_{i-1})}.
$$
In the letter sector this is between $s(Q_i)/2$ and $2s(Q_i)$, and for a ball step its absolute value is at most $4(1+L)/Z$. Hence the **total negative variation** is at most $4\omega$. In particular the entire raw range is inside
$$
 \left[(1+q^{-2})^{-1}-4\omega,\ (1-2/q)^{-1}+4\omega\right].
$$
The strict margins to the clip are at least $1/q-1/q^2-4\omega$ below and $(q-6)/(q(q-2))-4\omega$ above. Both are positive eventually. The step error, including the two samples, is at most $2U_0^{-20}+4(1+L)/Z=o(a)$. The total comparison uses only the two endpoint sampling errors, giving displacement at least $1/(2q-1)-2U_0^{-20}\ge1/(3q)$. All estimates are uniform for the specified $M$.

## ER-DGC08. Tags, actual divisions and the error spectrum

Use the map on label functions after applying $h$ and reducing at the test place. Here $p\ge X/m^{5\xi}$ eventually exceeds $q$ by 2909–16. In particular $h(\gamma)$ is a unit there. The column $\mathbf D$ of composed cuts satisfies $\Sigma\mathbf D=1$ since the two children sum to their parent. Thus $T_uT_v=T_{uv}$ for $T_u=\mathbf D M_u\Sigma$. The unmasked letters commute even if their originating cuts do not. Also $T_\theta$ is idempotent. The constant term in the ordered expansion is the identity of the direct sum. Using $T_1$ in its place could fail off the image of $\mathbf D$.

At a target in $E_w=\{.9\le s\le1.1,\ r/s\in I_w\}$ a slow block is excluded by $1/(5q)<1/(3q)$. In a group with fewer than $m$ pads choose just one $v$ containing the common $l$ in its dyadic interval. Split the selected $m$ copies of the normalized low letter into pieces by two horizontal cuts, using $a'\in(a/4,3a/10)$, $b'\in(3b,4b)$. The lower piece in any summand allows one lower restriction, which would require a displacement $\ge a$ despite an upper bound $2a'+o(a)<a$. If there is an upper piece instead, use one upper restriction, which would require displacement $<b$ despite a lower bound $b'/2-o(a)>b$. These are alternatives even when a summand contains both kinds. The middle piece passes tag one everywhere by 5001–08 and the strict band inclusion, since $Va/4>3/4$ eventually. Its last spectrum avoids $O$. Each multiplication by such a piece adds one to the global passed-tag count up to $m$ by 4919–28. Other multiplications and all cuts preserve the previous count, including at the exceptional pair of origins. This proves the exclusion without asserting additivity at that pair.

For the remaining groups the linear calculation agrees with the marked version by ER-DGC03. An actual division $v=\sum_B v_B$ gives
$$
 v_C-D_C v=\sum_{B\ne C}(D_Bv_C-D_Cv_B).
$$
Every term on the right has last spectrum in the $1/Z$ ball, since the open sector of a split piece and any other closed cell are disjoint in direction. For a masked operation this comparison applies to every complete source split **before** deletion. Splitting zero into $u,-u$ and retaining just $u$ illustrates the failure of a sum identity after deletion. C2 retains both holdings.

Normalize each node by $\gamma^{-d'}$ in this calculation, where $d'$ counts low and pad letters. All summands at a given graph node have common counts. At total degree $d_*$ the difference has last spectrum inside $\ell\le(d_*+1)L/Z$. Indeed each new division error satisfies $\ell\le L/Z$, each letter satisfies that upper bound itself, and upper-bounded coordinates add unambiguously in the graph, even with $-\infty$. A selection, sum or cut takes subsets of unions. The result is $o(1)$ versus $\ell>7/10$ at the target. Summing the retained end cells gives `dg:agreement` at interior slopes. The use of exact integral coefficients follows by clearing $\gamma^{D_0}$ before reduction.

A discarded first-factor piece can contribute only a momentum of norm at most $M^{-10}$. The hypothetical remaining anchor at a target would be finite and outside the anchor ball. Its slope could differ from the target slope by at most $(1+M)M^{-10}/(.9-M^{-10})<g/(2q)$, below the separation of $I_y$ and $I_w$. Thus $xy$ agrees with $x^+y$ there and the seed's exact error sum identifies $w$ with $xy$. At boundary slopes and elsewhere in the band the old holding suffices for $w$ and the actual end components pass separately by open-cell confinement. This includes infinite vertical coordinates by continuity along plane approximants in the strip. Finally a permutation entry can only have $|s|\le(3/4)/1000$ in its last spectrum. In a contributing product with $s=1$ the other horizontal coordinate must be in the excluded band. This checks the last tag after signs and permutations, even with variable lane count.

## ER-DGC09. What one marked pad buys at the split prime

This is the change relative to E 11205–11426 on which the later exchange of reads depends. The argument at 12342–12467 takes place on the **unconjugated actual labels** in $G_N=\mathcal O_K/(\alpha^N)$. This is a cyclic additive group by 3628–34. Its multiplication is biadditive, and multiplication by a fixed element is an additive homomorphism. Only the rules at 5494–5567 are needed. All the profiles below are nonnegative homogeneous PL functions given by finite data, as in 5080–5147. Each convolution is finite since the inputs are nonnegative and $P=P+0$ is an allowed splitting.

Set $H_0=10\ell_+$. Every ordinary letter has holding profile at least $H_0$ since $\ell\le0$ on the letter sector and $Z\ge10L$ elsewhere. In $T_*$ a **local label** at $VD$ determines the whole pad by the residue bijection. The label can be decoded before reducing the representative modulo $\alpha^N$. The resulting extra profile is $f_A=\max(h_U,Vs)$, with $h_U\ge0$ absorbing the negative half of $Vs$. Since $V/\sqrt{1+M^2}\ge U_0^{35}$ and $Z\ge U_0^{35}$, $f_A(Q)\ge U_0^{35}\|Q\|$ everywhere. An additive section of the reduction $G_N\to G_1$ for $N>1$ would be impossible, since all elements killed by $q$ in $G_N$ reduce to zero. The availability of an actual address is essential here.

Before and after every operation a confined component in $C$ has some knowledge profile $f_C$ dominating $Z\|P\|$ outside the open cell. This holds by the local holdings at a split, by minima on sums within the same cell and by a box support for a zero. For a complete split $u=\sum_Cu_C$, suppose $u$ is known on $f$ dominating $H_0$ on the open cell $C'$. Then $u_{C'}$ is known on
$$
 \max\big(f_{C'},\ \min(f,\min_{C\ne C'}f_C)\big)\ge H_0.
$$
The outer maximum uses two certificates for the same value. On the open cell all other confinement profiles suffice. Its own confinement suffices everywhere else, including the boundary. Consequently a complete split can only improve the available conclusion in the specified cell. This statement applies also to the split of an identically zero input.

For the marked application fix an immediate source $C$ and a retained $C'$ with $t_{C'}-t_C\ge a$. A strict failure of $f_C*f_A\ge H_0$ anywhere in the open target cell would supply a decomposition $P=P'+Q$ with $P\ne0$ and
$$
 \|Q\|/\|P\|<10L U_0^{-35}\le20M^2 U_0^{-35}=:\omega_0.
$$
Since $Z(1-\omega_0)>10L$ the point $P'$ must be in the open source cell. The normalized directions differ by at most $2\omega_0$ by inserting $P'/\|P\|$. Thus the time difference in absolute value is at most $2U_0^{-20}+40M^9 U_0^{-35}=o(a)$. This contradiction includes an exact tie at displacement $a$. No attainment assumption for the infimum is needed.

There is a concrete obstruction to doing this comparison with the start of a longer call. Let $C$ be an end cell with interior direction $u$ of unit norm, and let $v$ be perpendicular of unit norm. Choose $\epsilon>0$ small enough that all nonzero directions with $|v\cdot P|\le\epsilon u\cdot P$ lie in its interior. Then
$$
 f_C(P)=B_1\big(|v\cdot P|-\epsilon u\cdot P\big)_+
$$
is a finite support profile of the required confinement type for sufficiently large $B_1$, since its unscaled value is strictly positive on the compact complement of that open arc. But $f_C(u)=0$ and $f_A(0)=0$. A stationary step $C\to C$ therefore has $(f_C*f_A)(u)=0<H_0(u)$. Measuring the step from a much earlier cell, for instance a cell of the anchor with time much smaller, could have retained it. This is a counterexample to the profile implication with the wrong source. C2 takes the immediate source at 11802–09 and 12394–12431. It takes a whole-call start for the different projection of ER-DGC04.

The marked multiplication supplies $f_C*f_A$ by the biadditive rule. Apply the recovery argument to the entire source split and then keep the indicated destinations. Thus every post-selection output is known on $H_0$. In any later ordinary multiplication both the current sum and the letter are known on $H_0$, so the product is known there by $H_0*H_0=H_0$ from subadditivity and $P=P+0$. Recovery and equal-count linear combinations continue the induction. In particular all nodes of marked count one have the stronger property, treating the complete marked operation through selection as one step. Deleting the unused holdings from the tensor would preclude the subtraction of the other split terms. The nonretained holdings therefore remain available even though the routed output there is zero.

At a final end component, $H_0\ge s_+$ inside its open cell and the confinement profile dominates $s_+$ outside it. The maximum rule and sums give $s_+$ for each correction output. All exterior coefficients are reduced as **whole algebraic integers** after division in $K$. There is no inverse of $\gamma$ in $G_N$. A permutation entry is known on $s_+$ by its holding and $s_+*s_+=s_+$. This proves that $z-\beta_j o$ is known on $s_+$, and hence on $F$. The derivation uses only holdings and exact identities which remain available when the other circuits and reads are adjoined. It uses no auxiliary tower of splits from E 11227–56.

## ER-DGC10. Uniformity across positions and the integer carry

At 8858–8953 set $L_0=m^{10}$ and take $U$ and the three segments there. For $s>0$, $h_U/s=L_0\max(0,2-r/s,r/s-3)$ and $F/s=\min(1,(2-h_U/s)_+)$. This gives $F=s$ on $\Omega$, $h_U=0$ there, and at most two additional strips of slope length $2/L_0$ each. With half arc length, $0\le I_F-\Delta\le2/L_0$, a loss that will be charged at precision $N$. At $s=1$, $h_U\le3/4$ forces a finite slope in $\Omega^+$ with each of the three endpoints pairing to at least one. If the vertical coordinate is infinite, one of the two nonzero vertices of $U$ has positive infinite pairing.

Write $L_*=\lceil\exp((\log\log m)^2)\rceil$, $j_1=m$, $j_2=\lceil N/2\rceil$, $j_3=N-L_*$ and $j_4=N$. Every fixed power of $\log m$ is $o(L_*)$ and $L_*=m^{o(1)}$, so the positions are in the asserted order. On block $i$ use fresh independent copies of the circuit at $j_i$ and multiply its $z$ by $\beta_j/\beta_{j_i}$. The ratio is integral and preserves the tags by a scalar after conjugation and reduction. Its residue action at $(\alpha)$ is an additive homomorphism, carrying the known difference to precisely $z_j-\beta_j o_j$. The pricing and residue read still refer to the original circuit and use $R_i=R(j_i)$. There is no need to recover the full precision contract at every new position. A common lane count follows by independent products, with no averaging over different price tables. The tag property of a factor is tested by pulling back label functions into the full tensor with all its earlier labels still present.

The output $y=Y_0+\beta_mY_1$ determines both labels because the first is the chosen lift modulo $\alpha^m$ and the rest is recovered by exact division. Its width is $c(m+A)+O_K(1)=cm+o(\log m)$ for $A=\lfloor\sqrt{\log m}\rfloor$. With ordinary lifted shares of $w=y-\sum_j z_j$, $C=(w-\sum_i U_i)/\beta_N$ is integral. Measured in units of $e^{cN}$ at any embedding the lifted shares are bounded, $y$ tends to zero, and the first two blocks contribute at most
$$
 N\exp(-cN/2+m\operatorname{polylog}(m))
 \quad\text{and}\quad
 \exp(\operatorname{polylog}(m))\sum_{u\ge L_*}e^{-cu}.
$$
Both tend to zero since $N/m$ grows like a positive power of $m$ and $L_*$ dominates the second log overhead. For odd $N$ the last index of the first block is still strictly below $N/2$. The last block contributes at most $\exp(O((1+\log\log m)^{C_1}))$ times a convergent geometric sum. The lower bound on $|\iota(\beta_N)|$ and the integral-basis box estimate give $\log|\mathcal C|=O_K((1+\log\log m)^{C_1})=o(A)$ for the common carry alphabet, independently of the number of lanes.

The width and holding assumptions for admissibility now hold. The low count per lane is multiplied by at most $N$ and the cost is at most $nNm^{1+10\xi}\le nm^{2+12\xi}$. For $s=1$ with $h_U>3/4$, the original holdings suffice for $y$. In the other case the endpoint holdings of all three shares and the copy of $C$ at $D$ suffice for $w$ by the exact identity. Apply $h$ to that identity before reducing anywhere. There is no assumption that it preserves $(\alpha)$, and a mere congruence modulo $\alpha^N$ would not give the asserted tags. The tag conclusion for all $z_j$ in this aperture then gives the last tag on $y$ by sums.

## ER-DGC11. The cumulative price calculation

The danger here is to use the individual residue lower bounds after a context change that ties the next digit to earlier labels. For $H(T)$ the three-share reads cost at most their common total baseline $\mathcal B$ plus $nN I_F\log q$, and the exact carry copy costs at most $n\log|\mathcal C|$ since $W(\{O,D\})=1$. For the lower bound on $J$ discard that carry copy. At the exact output address decode and retain only $Y_1$. The low copies and $Y_1$ copies can be supplied first, as they do not use any share. The latter earn exactly $nA(\log q)\int(s/100-h_U)_+\,d\mu\ge nA\Delta(\log q)/100$ over the original diagonals and the $T_{j*}$. This uses independence of the diagonal $Y_1$ at this point. Keeping only the output's reduction modulo $\alpha$ would lose this gain.

The difference of $w'=y-\sum_j\beta_j o_j$ and $w$ modulo $\alpha^N$ is known on $F$ by ER-DGC09 and the low circuit certificates, including in the presence of the other copies. A read of either value supplies a decomposition on the three segments, making that value known on $F$. The other then costs zero after subtracting its baseline. Two orders therefore give equality of normalized increments. This justifies **replacing** a read by a fresh comparison involving $w'$. This comparison uses no isomorphism between the two tensors. A retained tuple for $w$ could have imposed additional dependence.

Each share modulo $\alpha^N$ has a unique expansion into a chosen representative modulo $\alpha^m$ and later terms $\beta_j u_{i,j}$ with $u_{i,j}$ chosen modulo $\alpha$. The positions permit independent unit choices because multiplication by $\beta_j$ identifies $\mathcal O_K/(\alpha)$ with $(\alpha^j)/(\alpha^{j+1})$. The first sum constraint is $Y_0$ modulo $\alpha^m$. Given earlier digits, divisibility of
$$
 Y_0+\beta_mY_1-\sum_{k<j,\ k\ge m}\beta_k o_k-\sum_iU_i^{(<j)}
$$
by $\beta_j$ is precisely the previous constraints. Divide and reduce modulo $\alpha$ to get $C_j$. The next constraint is $\sum_i u_{i,j}=C_j-o_j$ in that group. Every prefix satisfying its sums extends, since each next sum can be achieved. Thus a local bijection on each share and the entire central tuple gives the successive reads exactly, with no extra multiplicities. Their baselines sum to $\mathcal B$ by the linearity in $\log |G|$ in 5231–33.

As an algebraic check of the dependence issue, take $K=\mathbf Q$, odd $q$, $\beta_j=q^j$, $y=0$, all earlier signals and share digits zero, and $z_{N-1}=q^{N-1}o$ with $o$ equal to $0$ or $(q-1)/2$. Use the centered representatives of 3653–59. The three lifted shares with this prefix have the form $q^{N-1}u_i$ with $|u_i|\le(q-1)/2$. Having $C=1$ requires $\sum_i u_i=-q-o$. At $o=0$ this is achieved by $(-(q-1)/2,-(q-1)/2,-1)$. At the other value it is impossible by one unit. Thus an exact carry can preclude a product structure with an untouched digit, even with the prescribed representatives. This is a test of the arithmetic of shares. C2 removes the copy of $C$ and uses $C_{N-1}=0$ in this example. In general $C_j$ is defined entirely by earlier factors and shares, so the factor containing $o_j$ is untouched. No independence within a vector is required.

For the perturbation estimate at 9055–91 append an auxiliary read of $u=C_j$ on $\theta F$, $\theta=R_i^{-1/2}$ in the block. In that enlarged context a read of $u-o_j$ at scale $\theta$ makes $o_j$ free at that scale and conversely. Thus the normalized increment equals the original increment for $o_j$ by independence from the whole auxiliary factor. Convexity and zero at scale zero imply a full-scale increment there at least $n(\Delta\log q-\epsilon_j/\theta)$. If the auxiliary read costs $a_0$ before and $a_1$ after this full read, the unaided increment is the enlarged one plus $a_0-a_1$. Nonnegativity gives $a_0\ge0$, and comparison to the zero profile gives $a_1\le n\theta I_F\log q$. The auxiliary read is absent from the resulting comparison.

The first independent read of $Y_0$ already gives $nm(\log q)\int(F-h_U)_+\,d\mu\ge nm\Delta\log q$, even after the extra $Y_1$ copies. The subsequent $N-m$ estimates bring the principal total to $nN\Delta\log q$. Subtracting the bound for $H$, the old diagonal contribution and the common baselines cancel. Subtract **all** low allowances, using the separate initial comparisons with errors $b_j$. Dividing by $n$ gives
$$
 e(T)\ge \frac{A\Delta\log q}{100}
 -N(I_F-\Delta)\log q-\log|\mathcal C|
 -\sum_j\left(b_j+\epsilon_j/\theta_j+\theta_j I_F\log q\right).
$$
Since $b_j+\epsilon_j=O(R_i^{-1})=O(\theta_j^2)$ and $I_F$ is bounded, the last sum is $O(Nm^{-50}+N^{-9}+L_*^{-9})=o(1)$. The profile loss is $O(Nm^{-10})=o(1)$ and the alphabet loss is $o(A)$. This checks 9210–24 and the coefficient in 12533–40.

## ER-DGC12. Arithmetic induction, interfaces and disposition

For the seed geometry, 10215–65 and 10353–75 use all pairs of accepted first and second packets of the last two branches. Every retained $w$ is part of a full fan splitting of $xy$. The remaining pieces supply the exact sum on the closed retained sector including the boundary. The common bound two counts the two disjoint-interior lists of first factors once each. The passage from one witness for the slope ratio to all triples changes the ratio by at most $4w_f/d_{xy}$, negligible at fixed $q$. This is compatible with the closed endpoint estimates of ER-DGC07. The older price estimates enter at 10329–51 and 11145–54. Their derivation through the reflection and probe arguments is outside this check.

The following induction predicates can be chosen without quantifying over sequences of new sets.

* At 442–74, 5149–70 and 11156–97 one table compares the needed expressions over supplied data, with certificates of strict slack for partial operations where needed. Heights can be rounded upwards within a constant at each split. The wall, angle and clock lists, including ties, are available before a spectral test. For fixed $l$ an interval index comes from a finite search. Thresholds in two nonempty open intervals can be found by density of the given offsets after any rescaling. A different set of normals for each subsequent step is unnecessary.
* Fix the one test algebra. Coefficients, operators and paths in 11680–91 use number codes and the fixed operations. For any terminal failure, requiring the suffix of a witnessing tuple to satisfy the graph and last-spectrum conditions gives a closed code in a product of the input length. Nonemptiness is the tree test of 476–506, a number predicate in the supplied data and terminal point. One suffix realization extends by the product and cut axioms. Induct on this predicate to the full length and then take one realization, as in 4946–79. The later assertion that a given spectrum avoids an open half-space is likewise arithmetic by testing its intersections with a countable exhaustion by closed boxes. No associativity at indeterminate graph triples is presumed.
* A known profile in ER-DGC09 comes with a finite trace of actual rules over the fixed price and ordered tables. Intersection and finite minima and maxima use only the permitted calculations. In an arbitrarily supplied later context the induction on trace length at 5557–66 is over numerical context codes with those data. The post-selection graph construction concatenates such traces. It never has to decide whether a statement about all extensions is true in order to choose a new operation.
* At 9226–37 the three position choices and the price difference for every prefix can be evaluated on the same two price tables. The triangular comparison for a single prefix is arithmetical there. The tag application is made separately with one given algebra. The number of internal lanes and positions introduces no new price or spectral table into either induction.

In 12489–12543 the choice of $K,h,\delta$ precedes $q$, whose lower cutoff precedes the bands. The construction and the application of the upper bound use the same prices, direction data, positive lane counts and full allowances. I found no unresolved defect in the two checked implications for the indicated C2 version. The failures exhibited in ER-DGC04, ER-DGC07, ER-DGC09 and ER-DGC11 concern changes to the hypotheses or to the order of operations. C2 avoids each one. This review makes no independent certification of the price existence, the reflection theorem or the arithmetic upper bound.

## ER-DGC13. Recheck of the explicit cutoff on the subsequent drafts

During the final comparison of sources I checked the following later drafts as well. Line numbers in this paragraph are local to each draft.

| Source | SHA-256 |
| --- | --- |
| [Assembly with fixed cutoff](../drafts/assembly/fixed-q.tex) | `20169cd75c8d8befa1b11c19532b94337ce8a203448aa97c8776900ee35ebfb0` |
| [Reflection with fixed cutoff](../drafts/reflection/fixed-q.tex) | `a98faef42c28b27497f48f70f7463d843d60173431bf13e814a0f41bcac51fca` |
| [Conclusion with fixed cutoff](../drafts/conclusion/fixed-q.tex) | `d92667b98a997caffb55c85069c24ed6f7aca6d5387c3a4a6e5c396a84e0f44b` |

Assembly 29–36 and 138–39 take every fixed $q\ge10000$ in the regular data. This agrees with the new `rf:pulse` hypothesis at reflection 79 and the unchanged `dg:upgrade` hypothesis. Conclusion 19–26 takes $q$ at this same bound before the bands. The changes to assembly and conclusion affect these quantifiers only. For the uses of `rf:seed`, reflection 894–923 has $B\ge R\ge k$ eventually, with $R\ge(1+\log m)^{20}$ at high positions and $k=q$ fixed there. In particular $B^{210}\ge1000q$, $B^{-250}\le 2B^{-200}/q^2$ and $2B^{-12}\le1/(2q)$ eventually, giving the bounds in reflection 1125–46. The initial and residue errors at reflection 1101–22 and 1912–26 can depend on the fixed $q$. The outer estimate allows this dependence. The controlling numerical restriction within the high-digit upgrade is $q>6400$ in ER-DGC06. The margin calculation in ER-DGC07 needs only $q>6$ for its limiting upper margin, and its coarse strip bounds hold throughout $q\ge10000$. The additional fixed powers of $q$ in the error constants are absorbed by increasing the threshold for $m$. I find no need for a further lower cutoff in the two implications checked here. The separate justification of the filtered-power theorem remains an input as in ER-DGC12.
