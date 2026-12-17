# Finding the finite input and avoiding a tower of factors

**Research draft.** The [main theorem](hadwiger-nelson-quantitative.md) accepts a certificate. The [universal graph](hadwiger-nelson-universal.md) needs only a lower bound on the normalised gap. Here we consider what one can do when initially given just the assertion that a measurable colouring is impossible.

There are two distinct conclusions.

* A finite rational optimisation on a grid of explicit size approximates the optimal periodic conflict from both sides. A positive lower endpoint gives an explicit labelled Fourier certificate and hence an exact algebraic graph. This part has no limiting construction.
* If the optimal conflict is zero, one simultaneous subsequence of grid tables gives disjoint Borel independent sets covering almost all of space. Thus failure of such a cover implies that the finite search stops. This is a termination proof. It does not give an a priori upper bound on the first successful grid from a bare assertion of nonexistence.

For context see [Davies, Theorems 1.1 and 2.2](https://arxiv.org/html/2610.12301v1), [Koshelev, Kupavskii and Voronov, §§1 and 5](https://arxiv.org/html/2610.18907v1) and [Bass, result 2](https://github.com/outsidetext/euclidean-chromatic-transfer). The aim here is to separate an arithmetic weak transfer from the classical completion to an everywhere measurable colouring. The route from a graph colouring to the grids uses the [planar lemma](hadwiger-nelson-planar.md) through the finite all-character theorem. The route from the grids to a Borel cover below uses only smoothing of the ordinary sphere average.

## 1. Rational finite lower and upper bounds

First take just the unit distance, $n,k\ge2$. Use the grid and weights of (U18)–(U19) at tolerance $0<\gamma\le1$. The mean conflict $\mu_{n,k}$ is the infimum over all periodic grid tables. Put

$$
 b=\min_{c:U\to[k]}\sum_{e=\{u,v\}} h_e1_{c(u)=c(v)} .
$$

The minimisation is on exactly $(pT)^n$ sites and all weights are rational. Then

$$
 \max(0,b-\gamma/16)\ \le\ \mu_{n,k}\ \le\ b+\gamma/8 .
\tag{C1}
$$

For the upper bound periodise a minimiser, restoring the missing probability and the wrap comparisons as in (U18). For the lower bound use $b$ in place of $3\gamma/4$ in (U19) and $z=\gamma/16$. The assignment inequality holds by definition. The modulus (23) gives nonnegative radial symbol. If $b>z$, the objective gap is $b-z$, hence (U7) gives $\mu_{n,k}\ge(b-z)/W_0\ge b-z$ since $0<W_0\le1$. The case $b\le z$ is automatic. If a positive Fourier margin is desired one can add $(b-z)/2$ to $z$ when $b>z$.

Thus (C1) only uses the ordinary moment and periodic Fourier calculations. It does not require evaluating the large graph bounds to approximate this real number. To search for a finite witness try $\gamma=1,1/2,1/4,\ldots$ and stop when $b>\gamma/16$. The accepted labelled certificate uses the full table of assignments, or (22) with $b_0=b$. Feed it to the main theorem or take $H(n,b-\gamma/16)$.

### Several distances

For a nonempty finite list of positive algebraic radii $r_j$, $1\le j\le l$, take the mean of the $l$ conflicts with equal weights and then the infimum, denoted $\mu$. Choose rational $0<m\le\min(1,r_1,\ldots,r_l)$ and integer $B\ge1+\max r_j$. Use

$$
 p=\lceil2^{20}n/(m\gamma^2)\rceil,\qquad
 T=\lceil16nB/\gamma\rceil,\qquad N=pT .
$$

For each $r_j$ use (U18) on the **same grid**, with $h_d(y)=\prod_i(1-|pr_j y_i-d_i|)_+$ for $d\in[-pB,pB]^n\cap\mathbb Z^n$. Set $M=(2pB+1)^n$, $\epsilon_0=\gamma/(64M)$, and take coordinate degree $\lceil(npB/\epsilon_0)^2\rceil$ for the Bernstein polynomials. Their means $v_d$ are algebraic by the same moments. Round $\max(0,v_d-\epsilon_0)$ down to a multiple of $\epsilon_0$. Total probability lost is at most $3M\epsilon_0<\gamma/16$ per radius, and the wrap fraction is at most $nB/T\le\gamma/16$. Every retained distance for radius $j$ has relative error at most $n/(pm)$, hence radial discrepancy at most $\gamma/16$ from $r_j$.

Let $h_e$ be the average of the $l$ retained pair weights, $W_j$ their total before averaging for radius $j$, and $W_0=l^{-1}\sum W_j$. Use the same $b,A=W_0/k-b,S,z$ as before and use coefficients $a_j=(k-1)W_j/(kl)$ for the forbidden steps. The gap is $b-z$. As in (U6)–(U7), each periodic table satisfies

$$
 b-z \le l^{-1}\sum_j W_j\mu_j(f)\le l^{-1}\sum_j\mu_j(f),
$$

where $\mu_j(f)$ is its mean conflict at radius $r_j$. To see this, average the local inequality once with the common rotated list and replace the unit term by the sum of the $l$ rounded forbidden-step correlations. The simplex excess of each such term is $k\mu_j(f)/(k-1)$ in the limit with the explicit errors of (U4)–(U7). Thus (C1) holds also for $\mu$, and §8 of the main theorem supplies a graph when the lower bound is positive.

## 2. One array of limiting cell fractions

Again take $n,k\ge2$. Allow a nonempty finite or countably infinite sequence of positive algebraic radii. For a sequence, dovetail the tests of §1 over prefix length and dyadic tolerance, for example by increasing sum of prefix length and tolerance exponent. Suppose none has $b>\gamma/16$. Then every such list has infimum zero by (C1). We describe the construction with the infinite indexing, repeating a finite list if necessary.

At stage $s\ge1$ use the first $s$ radii. Find a periodic grid table such that the sum of its $s$ conflicts is less than $2^{-s}/(2s)^n$. It suffices to take $\gamma$ small enough in (C1) and use the minimiser. Among the finitely many translates by its own grid steps choose one for which the integral of that sum with starting points in $[-s,s)^n$ is below $2^{-s}$. Indeed averaging over translations gives exactly the volume times the periodic sum, by the uniform fractional cell offset. Use the table throughout space, writing $f_{s,i}$ for its $i$-th indicator. One may find the translate by strict approximation using a slightly smaller starting tolerance.

Pass to a single subsequence on which all fractions of all colours on all bounded dyadic cubes of side $2^{-j}$, $j\ge0$, converge. For example, enumerate the cube-colour pairs. A finite node at depth $d$ prescribes closed dyadic intervals of length $2^{-d}$ for the first $d$ coordinates, refining the previous ones. Mark a node if infinitely many stages meet it. A marked node has a marked child since the refinement is finite. Select the first such child and increasing stages in the successive nodes. Marking is one arithmetical predicate on finite codes. In particular this does not require an iteration of subsequence principles at increasing set complexity.

Let $p_{j,i}$ be the step field of the limiting cell fractions at level $j$. These functions are nonnegative, sum to one, and are consistent under averaging. On each integer cube $D=[-d,d)^n$ one has, for $l\ge j$,

$$
 \|p_{l,i}-p_{j,i}\|_{L^2(D)}^2
 =\|p_{l,i}\|_{L^2(D)}^2-\|p_{j,i}\|_{L^2(D)}^2 .
\tag{C2}
$$

The increasing energies are bounded by $|D|$. This gives local $L^2$ Cauchy names, simultaneously for all cubes and colours, by arithmetically choosing indices after which the energy increases by less than a prescribed rational. Write $p_i$ for the resulting fields. The equations and the bounds $0\le p_i\le1$ hold in the integral sense. No pointwise representatives need be chosen.

## 3. Smoothing transfers the exclusion

Fix $D$ as above, a colour and one radius $r>0$ from the sequence. Restrict the indicators and the limiting fields to $D$, extending them by zero outside on a torus of integer side bigger than $4d+4r+4$, chosen even. Denote the spherical averaging operator of radius $r$ there by $T_r$ and dyadic cell projection by $P_j$.

For $h=2^{-j}$ and angular frequencies cut at $A\ge 8/r$,

$$
 \|(1-P_j)T_r\|_{2\to2}
 \le nhA+32n\sqrt{8/(r A)} .
\tag{C3}
$$

For the low frequencies use the one-coordinate projection estimate of (E3) successively and the gradient bound $A$ by the finite transform. On high frequencies the multiplier is $\Omega_n(r|\xi|/(2\pi))$ in angular frequency units. Apply (6). The estimate tends to zero with $A=\max(8/r,2^{j/2})$. For step inputs one can again start with finite product Fejér polynomials and use the strip and tail estimate of §2 of the [spatial proof](hadwiger-nelson-eight.md). Cauchy limits preserve the estimates.

In particular the change in $\langle u,T_r u\rangle$ upon replacing $u$ by $P_j u$ is at most twice the bound in (C3) times $\|u\|_2^2$, by self-adjointness and orthogonality as in (E3). For fixed $j$ the projected subsequence converges in a finite array to $1_D p_{j,i}$. Before projection the conflict integral of the restricted indicators tends to zero since for large stages both $D$ and $r$ were included and all integrands are nonnegative. First taking the subsequence limit at fixed $j$ and then using (C2)–(C3) proves

$$
 \langle 1_D p_i,T_r(1_D p_i)\rangle=0 .
\tag{C4}
$$

The directional correlations used here have an unambiguous continuous meaning even for the Cauchy names. If $u_j\to u$ in $L^2$ then $\langle u_j,\tau_v u_j\rangle$ differs from $\langle u,\tau_v u\rangle$ by at most $(\|u\|_2+\|u_j\|_2)\|u-u_j\|_2$, uniformly in the translation $v$. Thus the integral in (C4) really is the spherical average of these correlations.

The argument is simultaneous in all the countably many parameters. There is no subsequent choice of a subsequence depending on a radius.

## 4. A Borel cover with no internal forbidden pair

Define $h_i=(1-2k p_i)_+$ using the Lipschitz positive-part operation on the local Cauchy names. Use the Borel sets

$$
 A_i=\left\{x:\ \lim_{j\to\infty}
     \frac1{|B_{2^{-j}}|}\int_{B_{2^{-j}}(x)} h_i =0\right\}.
\tag{C5}
$$

For each fixed radius the mean is a continuous function of the centre, by the symmetric difference of two balls and $0\le h_i\le1$. Thus (C5) has a fixed countable description. The sets cover almost every point. Here are details to avoid a regularity assumption on the limiting functions.

On a fixed cube approximate $h_i$ in $L^1$ on its one-neighbourhood by $h_{j,i}=(1-2k p_{j,i})_+$. For any $\epsilon>0$ the set where the average of $|h_i-h_{j,i}|$ over some dyadic-radius ball of radius at most one exceeds $\epsilon$ has volume at most

$$
 3^n\epsilon^{-1}\|h_i-h_{j,i}\|_{L^1(\text{one-neighbourhood})}.
\tag{C6}
$$

Enumerate all witnessing balls of the allowed radii with rational centres in the cube. The strict inequality and continuity in the centre ensure that these balls cover all exceptional centres, including at the boundary of the cube. For any finite initial family choose a disjoint subfamily greedily in decreasing radius order. Their threefold enlargements cover the family. Since the selected balls are contained in the one-neighbourhood, this gives the asserted bound for every finite union and hence for the countable union. Outside the union of these exceptions over $i$ and the step boundaries, at least one $h_{j,i}$ vanishes on a neighbourhood of the point, since some fraction is at least $1/k$. For this $i$ the upper limit in (C5) is at most $\epsilon$. Taking $j$ large sends the exceptional volume to zero for each fixed $\epsilon$. Intersect over positive reciprocal integers. Since the palette is finite, the minimum of the upper limits is zero almost everywhere, as required.

Suppose $x,y\in A_i$ and $|x-y|=r$ is forbidden. Take $D$ containing large neighbourhoods of both points. With $u=2^{-j}$ small, each of the two integrals in (C5) over radius $u$ is less than $|B_{u/2}|/4$. On $z\in B_{u/2}(x)$ and directions with $|r\omega-(y-x)|<u/2$ we have $z+r\omega\in B_u(y)$. The pointwise inequality for the fraction approximants, and hence the integral inequality for their limits, gives

$$
 \int_{B_{u/2}(x)} p_i(z)p_i(z+r\omega)\,dz
 \ge\frac1{4k^2}
 \int_{B_{u/2}(x)}\big(1-h_i(z)-h_i(z+r\omega)\big)\,dz
 > \frac{|B_{u/2}|}{8k^2}.
$$

The direction cap has positive surface measure. This contradicts (C4). Thus every $A_i$ is independent for all the radii, with **no exceptional pairs**. Take successive set differences to make the cover disjoint.

The argument through (C6) uses scalar limits of finite averages, simultaneous coding of a subsequence and arithmetical comprehension. Nullity can be expressed by open covers of arbitrarily small volume using (C6), the countably many cubes and a summable error budget. In particular one can work with these coded cores in $\mathsf{ACA}_0$. No iteration of factors is used to pass from finite graph colourability to them.

## 5. Scope of the converse

The logical order is useful in applications.

1. If every finite algebraic graph for the specified distances can be coloured, the finite construction excludes every successful test of §1. Sections 2–4 then give the coded independent Borel cover up to a null set. The result also applies to a countable sequence, since each finite test uses only finitely many radii.
2. Conversely, a disjoint independent Borel cover up to a null set gives a colouring of any finite point set by translating all its points together off the omitted set. In particular the two notions agree at the level of finite witnesses.
3. In classical mathematics one can complete to a proper Lebesgue-measurable colouring everywhere. Prescribe the labels of points in their own class that are density-one points of that class. This still covers almost all points by differentiation, or by the ball argument of §4 applied to approximations of the class indicators. Any finite colouring problem with those prescriptions is soluble. A sufficiently small random translation preserves all finitely many prescribed labels with positive probability and misses the omitted null set at every tested point. Compactness of the product of finite palettes extends the prescriptions globally. Each colour class differs from a Borel set by a subset of a null set and is Lebesgue measurable. This last uncountable compactness step is outside the arithmetic transfer statement.

As an example of the distinction, [Pelleriti's nine-colour argument, §1, Theorems 11 and 26](https://lemmata.iol.berlin/three-space-nine) excludes eight disjoint independent Borel classes covering almost all of three-space, before using the ordinary-to-measurable implication. Taking that **geometric exclusion** as an external hypothesis proves that the unit-distance search of §1 stops for $n=3,k=8$. This gives a terminating search conditional on that result. We have not extracted a first successful scale for nine colours or audited the full geometric exclusion here. For the lower bound of eight colours, [the explicit estimates](hadwiger-nelson-eight.md) give the scale directly.
