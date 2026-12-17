# Referee review of the geometric bound and the individual circuits

## ER-AG01. Result and versions

16 December 2026 Pacific time, 17 December UTC. I checked §§12 and 13 from the definitions through the construction of a family for the opposing upper bound. I also checked the high-digit interface in §14, the exact price and tag conventions at these applications, the order of choices and the changes after C2. I found no outstanding mathematical objection in this scope. The proof uses the full central tuple throughout. Forgetting the distinction between an integral address and a residue, or between a fresh circuit and a second use of its label, can invalidate the lower bound.

All line numbers below are in the individual files in this table, denoted by capital letters for brevity.

| Text | SHA-256 |
| --- | --- |
| [A, assembly](../drafts/assembly/fixed-q.tex) | `20169cd75c8d8befa1b11c19532b94337ce8a203448aa97c8776900ee35ebfb0` |
| [R, reflection](../drafts/reflection/fixed-q.tex) | `a98faef42c28b27497f48f70f7463d843d60173431bf13e814a0f41bcac51fca` |
| [D, high digits](../drafts/digits/digits-02.tex) | `fac891a0a85b43aa22433520314e0f5a4784ffbf54ff762edf361ec60caa7bba` |
| [V, admissibility](../drafts/admissible/unweighted.tex) | `3fd8db95db6861c689198b41266e7467563e46af6b12227af82dc0474c24eb41` |
| [P, prices](../drafts/prices/prices-03.tex) | `9b0a5c4c4c26a7a64ca04bac9ef723a5a313f056f1e7b509bcc4a2566ff5b105` |
| [B, finite reads and pressure](../drafts/pressure/tail.tex) | `4eb9f3e0aa064890fbbe9d6e7d24008ed9291eb07d47d3043841388ce8554ba7` |
| [N, regular data and representative bounds](../drafts/primes/02-primes.tex) | `7f3eed30e00da0895fd08139d25a79097608ec040a0bb504220c060f11a2584b` |
| [Arithmetic framework](../drafts/foundations/clarifications.tex) | `a629b21a70738df8245d1044b5c1fa961785914833f3fcfceab622566dc9b414` |
| [U, upper bound](../drafts/upper/post-c2.tex) | `68378e455b5aa3d06ca1a7c05737d5f7e256702772f472bdfa9d7597654f2f7f` |
| [Conclusion](../drafts/conclusion/fixed-q.tex) | `d92667b98a997caffb55c85069c24ed6f7aca6d5387c3a4a6e5c396a84e0f44b` |
| [C2 for comparison](../history/c2/erh.tex) | `6fd625a115f6d1120f75362b36e11582a824b4638a0900f98ecd3e296a050727` |

The method of the two readings and the three precisions comes from [OpenAI §§13–14](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6878-L7537), in particular lines 7290–7509. Its [§§15–18](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7541-L9978) give the split, reflection, filtered power and tangent arguments. The pinned source at d8a83e95 has SHA-256 `7231eac3da04b6f8792231b635667fc9b011441e90845778a89990e4068f2916`. The check here concerns the actual continuation proof, including its own matching and high-digit choices.

I use the fixed-price existence and geometric properties of P, the finite read and probe theorems of B, and the high-digit ordered product identities in D. I checked their required hypotheses and effects on the construction. Separate records cover the [price proof](prices.md), [pressure proof](pressure.md), [reflection proof](reflection.md), [high-digit comparison](reflection-digits.md), and [upper bound on this family](reflection-upper.md). This review does not establish all of the upstream theorems or constitute machine verification.

## ER-AG02. The two different kinds of information

A 13–158, V 4–107 and 191–335, P 14–107 and B 119–215. The price difference is
\[
  n e(T)=J(T^+)-H(T)-\sum_i(\log q)
                  \int (v_i s-h_{K_i})_+\,d\mu .
\]
The field for $J$ is $\mathbb F_q$. The array at the start of either price calculation has one nonzero entry of coefficient one per central label, with private classical indices. Keeping the full label at $O$ prevents cancellation when several addresses coincide after a local change. On unrelated auxiliary tensors one only needs a nonzero coefficient tensor for some old central label, as in B 152–159. Grouping coincident sites, retaining different indices at those sites, adding copies at current readers, and deleting redundant copies are covered by P 14–21, 95–108, 736–789. In particular even the labels of a huge permutation or a huge box are legitimate basis indices in characteristic $q$.

At the tag test the coefficient field is instead the residue field $k$ at a place over $p$. The signal map is the given unital $k$-algebra map on functions of the full central label, and $h$ acts on integral values before reducing. Pullback of functions along a factor projection is itself unital over $k$. Old local holdings remain holdings in the larger tensor, and the same low conditions apply for the same $l$. All spectra and cut operators can therefore be reused. A vanishing scalar can only help by giving empty spectra. The initial tag assumptions use $T$ alone. All low *residue* and final *integral* legs used by $J$ are added later in $T^+$. For example two outputs with the same residue at $(\alpha)$ are still different choices of a basis vector at $D/100$.

A full circuit has four logically separate requirements at A 107–135. A low circuit or a high seed may supply a large $J$ increment for the $o$ read only in its own context. The identity giving knowledge of $z-\beta_j o$ must persist in every indicated extension. B 441–514 gives exactly this stronger statement for a derivation, including simultaneous use and the arbitrary later contexts. A 68–90 gives a third comparison for steps with *fresh* randomness. For prices of such steps in a common interval $[b,b+\epsilon]$, the discrepancy in either direction is at most $\epsilon$. Summing the differences, while keeping old holdings and the same nominal intervals, preserves the earlier read estimate up to the total error. No monotonicity under adjoining arbitrary correlated side information is needed.

## ER-AG03. Integral splits, controllers and actual local operations

R 93–219, 925–1147 and B 161–215. For $d'$ integral coordinates, the fresh $x_A$ ranges over exactly $L^{d'}$ choices. Sending each address of $x_B=x-x_A$ to its coordinate residues modulo $L$ gives every tuple for the two-share read once per old label. The central recoding can retain $x_A$ because its reduction on the specified box is bijective. This proves the lower endpoint
\[
               d'\log L\, W(U\vee A\vee B)
\]
by the zero-sum baseline and nonnegativity. That result works for every finite abelian group in either price. In particular $L$ may be divisible by $q$, or have an unrelated prime factor. The cyclic $q$-group condition for the later knowledge calculus plays no role in this step.

For the upper endpoint create the independent diagonal on $U\vee A$. Both $x,x_A$ are then known on $U$, so $x_B$ can be computed there. Its side range has length at most $L+O_K(e^h)$ per coordinate and hence log alphabet at most $d'\log L+O_K(e^{-u})$. Revealing on $U\vee B$ now charges only the incremental width. Subtract the common lower endpoint to obtain the minimum of the two added supports above $h_U$, plus the radius term of R 116–120. The same bounds hold when $x$ is identically zero. Independent labels are still created in this case.

In a binary fan cut the tangent and its quarter turn have equal length between one and $\sqrt 2$. On the wrong closed side the support from the two added points is at least $2D_0\|P\|$. Simultaneous overlap of the two positive added supports is confined to angular length at most $4\arctan(2D_0/L_0)$. Its smaller support is at most $2\sqrt 2D_0$ on the unit circle. The overlap integral is consequently $O(D_0^2/L_0)$, independent of the shortest cell. Repeated halving after the first antipodal cut costs $b-1$ binary splits but increases the log width only on a path of length at most $1+\lceil\log_2 b\rceil$.

For the actual circuit $K_{\rm com}\subset K_{\rm in}\cap S$, since $W_0 T_0=B^{5120}<B^{6000}$. The up tip $(3B^{10},-B^{210})$ also lies in $S$. Thus the first permutation, each outer permutation of a sum on $K_{\rm com}$, and the inverse permutation of the up operand are computed where their controllers are available. The down tip lies outside $S$ and requires no such operation. The two branches give
\[
 (\pi Y-a)v=\pi\big(Y(\pi^{-1}v)\big)-av
\]
as an exact unfiltered identity before the bin selections. The controller acts on all polynomial coefficients in the low case. Each coefficient of every input to a split gets its own fresh label. Holding copies from unused sectors are retained, which is necessary for subtraction in R and in D. There is no uncontrolled charge for computing an entire vector in one remote place.


## ER-AG04. Why the reflection bound applies to this tensor

R 221–886, P 553–705 and 791–1043. I checked the intermediate fit as follows.

* For a finite list of tests, the sum on a spanning tree of binary wires bounds the mass of a nonnegative combination of log spectral points. Removing dependencies leaves at most the number of coordinates many vectors. On a bounded ball the remaining positive orthant contribution is bounded too, giving the closed cone test. A separating vector has nonnegative coordinates. Perturbing it first by the wire sum gives room to rationalize before strict comparison of products. The direction in P 567–577 is the required one, with full direct sum multiplicity independent of the power.
* Exact old constraints include the binary diagonal on the old set and the old direct sum of $X$ with the unit, with trivial legs outside that set. When the old width is positive, strict convexity of $\log(1+\exp t)$ at the normalized average forces the component log values proportional to the desired old values. Zero-width components have zero nonzero-tensor evaluations there. For two pages the two proportionality factors coincide by the shared $S$-diagonal. Via $O$ the new wire distance is at most twice this factor. Equality of the sum with the lower prescription forces individual equality in the two-page fit. Nonnegative log values allow the single remaining upper test to be met by a positive-factor component. These finite assertions require no simultaneous choice from measures. The coordinate bounds after rescaling follow from the old distances, the distance via $O$ or $a$, and the dimension estimate.
* In R 479–533 a controlled-vector ratio may be negative. A constant nonzero family has ratio zero. Clipping negative values therefore keeps the supremum $M_*$. At the new site $o$ a contraction of the two new bundles in a power gives a family of vectors indexed by the other bundle. For a fixed multiplicity $C$ the ordinary sum penalty divided by the power tends to zero. With the resulting prescription $W(o\mid S)=0$, adjoining a segment point $Z$ from $A$ toward $o$ costs zero over $A,S$. When $C$ raises the support of $A,B$, the corresponding directions have $r>0$, $|s|<2\epsilon r$, so $A$ dominates the finite set $S$ there for small $\epsilon$. Submodularity in both orders then gives $W(Z\mid A,B)\le W(Z\mid A,C)$.

For the tangent calculation, the local planar width equals the semiperimeter. On a triangle, retaining the progressing triples with differences in a sphere of base-$2m$ words of digits below $m$ gives a diagonal of log size $(2-o(1))\log n$ from the three wires. The progression test is on integer **addresses**, also in positive characteristic. The polygon upper bound follows by subtracting the shared diagonal widths. For the lower bound the derivative at collapse inherits joint convexity and the spanning tree bound, hence translation invariance along each line. Submodularity on the successive translates of $A+[0,z]$ gives the upper bound for the increment sequence by the first increment. Diameter after $l$ additions is at least $l\|z\|$, forcing that first increment to be $\|z\|$ by subadditivity. Thus the derivative agrees on sums of segments. Apply this to the difference body $A+(-A)$ and use both upper bounds on the two summands. This proves the local formula including a triangle contained in a Euclidean strip. Degenerate segments already have the asserted width by pair distance.

The vertical secant argument at R 534–649 can take a differentiability point $A$ where a strictly negative forward secant persists. Existence follows from telescoping two bounded coordinate slopes in successively smaller rational boxes, then taking the nested point. P 793–807 supplies the quadratic inequality and Euclidean sectors for two limiting rays. Writing the limiting squared distance as $\|b\|^2+t^2+2te_b$, quadratic convexity first gives $e_b\le D_b\rho(A)$. The triangle inequality gives the square root at least $t+D_b\rho(A)$, so $t\to\infty$ gives equality of the coefficients. At $t=0$ the two compared excess side lengths vanish, and their right derivatives are $D_{b/\|b\|}\rho(A)$. The derivative for $(1/2,\epsilon)$ normalized would be strictly smaller than for $(1,0)$, contrary to the width comparison. This proves vertical monotonicity. Applying the quadratic inequality up from $O$ gives $M_*^2\ge 1-u$ for every $0<u<1$, as required.

## ER-AG05. The full permutation, common lane count and angular lower bound

R 652–886 and 925–947. In a sum with equal prices and the summand label on $S$, revealing the label everywhere gives the full direct sum. Its price minus the reveal upper bound leaves the common price plus $W(S)$ times the log count. Concatenating every left translate of a list of permutations therefore increases or preserves the adjusted price. Each permutation occurs the same number of times in the result, and its repeats are exactly one independent diagonal. Repetitions are allowed even when the characteristic divides their number. This argument also applies to the subgroup preserving blocks, giving superadditivity of $t_n$. The one-page wire routes give a linear upper bound. For each fixed $l$, partitioning $n$ into $\lfloor n/l\rfloor$ blocks and a remainder proves convergence to the supremum. For two independent twists group by $\pi_2\pi_1^{-1}$ and undo this fixed permutation on the second factor of each group. The same reveal estimate now proves subadditivity for a common twist of the product.

For the two-end wire, after choosing a controlled family near the supremum, a maximal type in the $l$th power loses at most $W(S\cup\{a\})m'\log(l+1)$. A nonzero type uses no zero vector. For $D>1$ group together the least number $b_0$ of copies of a $D$-wire with $D^{b_0}\ge2d'$. At the two ends use fixed matrices $[I,A,0]$ and $[B^{\mathsf T},I,0]$. For the letter $i$, pairing $A$ with $v_iv_i^{\mathsf T}-A$ gives $v_i v_i^{\mathsf T}$ as required. The pairing is a bijection for each letter, and the fixed type supplies equal counts in every list. Thus independent words at both ends really are possible, using occurrence order and the same permutation of lanes throughout the second page. Equal resulting permutations from distinct word pairs stay separately indexed on $S$. The adjusted log bound divided by $b_0l|\mathcal A|$ tends first in $l$ to at least $2(1-\epsilon)\log d'/b_0$. Enlargement of $d'$ by powers and then decreasing $\epsilon$ gives $2\log D$. This makes no assertion about a rate uniform in the dimension or vector family.

In the joined diagram the distance between paired points in the two upper strips minus twice their height is convex, nonpositive and zero at an interior point. It must vanish throughout the strip. Across the joined line P 799–802 makes the squared-distance excess convex, hence nonnegative beyond its zero ray. The segment through the common axis gives the reverse bound. The two strips unfold isometrically. For the lower bound on adding $V$, the auxiliary $D_*=(T_0-1,0)$ is on the shared axis. Submodularity gives
\[
 W(V\mid K_1)\ge W(D_*\mid K_1)-W(D_*\mid K_0,V).
\]
Only the second term uses the unfolded strip. This matters because $K_1$ need not lie in it. For $s\le0$ the support difference in R 864–870 vanishes. For $s>0$ and $r\ge-s$ it again vanishes. On $-T_0s\le r<-s$ it is $-s-r$. For $r<-T_0s$ the second positive part is zero and the first is nonnegative. Reflecting $r$ gives the asserted integral and the loss on extending to infinity is at most $1/(2T_0)$.

The actual $K_0$ satisfies $h_{K_0}=0$ on $s>0,r\le-s$, and extending it to $K_{\rm in}$ changes no support on $s>0,r\ge-T_0s$. The shared rectangle lies below the axis and spans all required horizontal coordinates. Thus the full permutation estimate applies, with another $B^{-120}$ allowed in the strict numerical test. At a fixed scale the strict inequality eventually holds at **all** lane counts. Taking the maximum threshold over a supplied finite list is a number operation. There is a second valid choice at A 199–215. Independent products bring individual positive counts to any common multiple, preserving prices and the joint read per lane. This uses independent products of already constructed circuits, and does not require a block permutation to have the full permutation law on the larger set.

## ER-AG06. Split losses and the joint estimate after the new labels

R 888–1147. Choose the exponent in $B$ after the regularity bounds. With $B$ an integer and $k\le B$, there are $2B^{380}+3$ ordinary fan cells including the exterior pieces and at most $O(B^{762})$ scalar fans per lane, counting polynomial coefficients. The ordinary tolerance gives $O(B^{-138})$. In the gap split the smaller positive support is at most $3B^{10}$ in a slope band of size $6B^{-200}$. With log widths below $B^4$ and $u=500\log B$, each error is
\[
 O(B^{4+10-200}+B^{210-500})=O(B^{-186}).
\]
There are $O(k^2)$ of these per lane. Each ordinary fan adds $O(\log^2 B)$ to the log width on one path. The degree-one multiplication uses at most two coefficient products per order, and sums contain at most $2b_f^3$ packets. The maximum width recurrence therefore gives $O(i\log^2 B)$ through stage $i$, excluding a first violation of $B^4$. Each permutation selects one entry at any label. None of these width estimates introduces $\log n$.

At low positions, introducing the independent $A,Y$ on $K_{\rm in}$ permits the exact prices for both diagonals. The low value $A+\alpha Y$ has residue exactly the chosen letter $A$. Giving $A$ on $10kD$ at the outset adds precisely its allowance. At high positions there is no such signal in R. With or without the probe-independent copy of $b=\pi Y$ at $V$, the same split intervals hold. Comparing the two $J$ calculations therefore retains the mirror increment in R 1115–1123 up to $O_q(nB^{-120})$. Comparing $H(T)$ with $J(T_*)$ retains the whole low allowance up to the same error. In particular the large $W(S)\log(n!)$ cancels algebraically before any limit estimate. The argument never bounds this number by $O(n)$.

## ER-AG07. Pinning at a bin, the tag and the lower coefficients

R 1125–1358 and V 136–172, 191–272. A retained bin has ratio error $\le2\chi$ for every triple, because at a witness the ratio is in $[0,1]$ and moving endpoints adds at most $4w_f/d_{xy}=O(B^{-50})$. At any finite product splitting with both supports at most $B^4$, a factor away from its sector has norm $\le B^4/W_0$. Giving it any slope in its bin creates vertical error at most $(1+U)B^4/W_0$. Division by $s(a_y-a_x)\ge 2B^{-2}g$ still gives $o(\chi)$. This justifies the $3\chi$ bound for $s(P_x)/s-1/i$ without assuming an a priori horizontal sign for either factor.

The same estimate at a compactified addition is used only where the output has small support in a regular bin and finite horizontal coordinate. Approximating with support bounds doubled, the output stays in the bounded-slope sector and has bounded vertical coordinate. Both horizontal summands have lower bounds $-2B^4/W_0$, and hence upper bounds by the finite horizontal sum. Vertical summands are then bounded by the bin slopes or the small ball condition. All operands are ordinary. For a permutation only the horizontal controller bound is needed, even if vertical cancellation is undetermined. On a node band the two operand frequencies differ from $s/i$ by at most $3\chi s\le3qB^{-11}<B^{-8}$. They are strictly positive. Consequently the two-origin exception to addition of tags cannot occur here. A controller contributes a horizontal shift of at most $B^{-5996}$ or suffices on its own. In the permutation product the old signal alone supplies the requisite tag.

For each packet in an ordinary split subtract the other packets from the input and take the maximum with its own holding profile. The other supports all suffice wherever its own support is small. The product split has this property within its retained sector too, including the boundary. A coefficient below assigned degree in a product involves at least one such coefficient of an operand. Thus it has depth one in the sense of the **finite** knowledge rules on the indicated band. The bound for the leading term after the pressure probes instead uses the weighted Jensen inequality for $\psi$. These are separate calculations. In the first all products use the biadditive multiplication of $\mathcal O_K/(\alpha^N)$. The second uses genuine residues in $\mathbb F_q$ and the depth rules of B 1537–1563.

At low positions take $k=m$ and $\lvert s-1/k\rvert\le B^{-4}$ at the input. The displacement $|ksl-l|\le B^{-2}$ is strictly below the trim margin $B^{-1}$, and $10ks>3/4$. The total horizontal shrinkage is $O(kB^{-8})=o(B^{-4})$. This gives the final tag on $s=1$ at degree $k$. The multiplier $\beta_j/\alpha^k$ is integral. For the correction, the copy at $10kD$ decodes the integer letter $A$ completely, so its reduction modulo $\alpha^N$ is known on $10ks_+$. At the output all lower coefficients are known on profiles at least one on $s=1$ for every finite $r$. By homogeneity and nonnegativity they dominate $s_+$ everywhere. Each multiplier $\beta_j\alpha^{e-k}$ with $e<k$ is integral as well. This gives the required persistent correction on $F$. The log width of $z$ is bounded by $cj+O(m\log^2 m)$ over all embeddings, using N 774–807 and the fixed $\alpha$.

## ER-AG08. Formal split variables and the tangent comparison

R 1361–1705 and B 1537–1563, 1655–1710. The genuine matrix of a permutation has rows of orthogonal idempotents summing to one in the algebra of label functions. It therefore preserves coordinatewise multiplication also over a polynomial extension of that algebra. An auxiliary starred entry itself need not be idempotent or invariant under the $q$th power. This distinction is essential. In the scaled units of R the copies give at least the asserted support, because $\omega\le1$. The two auxiliary profiles in R 1470–1482 have minimum the old one. They are allowed to be positive at zero or unbounded for a *depth*. The actual requested probes are bounded and zero near zero. B 1669–1678 introduces the auxiliary clauses with a strict gap at zero by decreasing all the new intercepts, including in the case of a positive depth at zero.

On one mesh cell the chord line has intercept $-\eta a_0 b_0$. Outside the $B^{-15}$ window the gap to the interpolant is at least $\eta(B^{-15}-B^{-50})^2>B^{-40}$. For the starred term the extra $B^{20}$ slope outside the $B^{-3}$ window and the common wall $W_0(-T_0s-r)_+$ dominate all positive parts of the tilted line plus the error off the larger neighborhood. Inside it, $\kappa(2T_0s+r)$ is nonnegative except at slopes already covered by that wall. Thus any shallow point has $s\ge1$ and slope between $-2T_0$ and $B^{125}$, within the regular bins. The controller can change $s$ by at most $B^{-5996}$ when its support is at most $B^4$.

The affine lower bounds add exactly with the assigned degrees. Excesses in a convolution are nonnegative, so a strictly shallow convolution has a decomposition with each factor shallow. In a shallow product, if $t_x,t_y$ are the two horizontal frequencies per degree then
\[
 \left|\frac{s(P_x)}s-\frac1i\right|
 =\frac{(i-1)|t_x-t_y|}{i^2(s/i)}
 \le B^{-15}/2<\chi .
\]
Every closed bin containing the resulting weighted mean slope is retained, including at a tie. In the converse direction, for *every* decomposition with small supports in one retained bin, the pinning error plus $B^{-15}$ is less than $B^{-3}/2$. In the discrepancy at R 1597–1626 the terms $x^\circ y$ and $x^*y^\circ$ therefore have a deep remainder for all such decompositions. Discarded packets have their own large support there. The maximum of the two profiles proves the error assertion. The different window sizes are necessary for these two implications.

The up and down shallow regions have strict opposite signs of slope. A convolution of up representatives cannot be shallow at a down slope since each horizontal contribution is positive. The down part at any intermediate step is therefore an error by the gap identity. The induction on $v_i^*$ uses all accepted pairs of each branch and keeps the same $\zeta$, by additivity of the affine lower bounds and the minimum rule for sums. The last identity uses only
\[
    (u^*)^k=(u-u^\circ)^k=u-(u^\circ)^k
\]
since $k$ is a power of $q$ and $u$ is genuine. The depth of $(u^\circ)^k$ follows from the scaled power rule at $P/k$. On the target $4qk\sigma<\zeta$ absorbs the tilt and the extra factor. Concluding by a maximum over mesh cells is legitimate because **all** those conclusions concern the same genuine $o-b$, even though their auxiliary variables differ. The derivations are finite polynomial and PL records.

## ER-AG09. Pressure scales and the exact aperture constant

R 1708–1926, B 1565–1653, 1711–1823. Use the same $J$, $T_*$ and finite list of input profiles at each scale. The precise input cost is bounded by
\[
 \omega D_0+O_q(\omega^2+\omega^2/W_0),\qquad
 D_0=\int_{\Gamma_+} s\,d\mu\int_1^q\psi(t)\frac{dt}{t^2}.
\]
Indeed the negative arc may be enlarged to all of $\Gamma_-$. Its reflected angular integral equals that of $\Gamma_+$. The endpoint tapers have width $\omega$ and height $O_q(\omega)$. Outside this arc only slopes within $O_q(\omega/W_0)$ of $-1$ can contribute on the other side. The output probes are free at $\omega\Phi$ after the input probes by the shrunk bands. This bounds $E(\omega)$ above.

The shell at R 1792–1798 has radial ratio $q$ on every ray, including $s\le0$. For the latter a positive deficit needs $r>(W_0-1)|s|$ by the common wall. The cost there is $O_q(1/W_0)$. On the positive half the shell cost with zero depth equals the mirror term $(\log q)\int_{\Gamma_+}(r-s)\,d\mu$. On the slopes $1+2\omega\le r/s\le T_0$ the shell uses exactly $1\le s/k\le q$, and $r-s$ is at least $2\omega s$. The base depth there therefore saves
\[
 \omega D_0-O_q(\omega^2+\omega/T_0).
\]
The substitution $t=s(P)/k$ cancels the factor $k$ in the depth against the radial factor $s(\theta)/k$ in $du/u^2$. On the smaller target of R 1750–1753 the extra saving at the second test is $\omega\sigma(D_+-O_q(\eta))$, where $D_+=(\log q)\int_{\Gamma_+}s\,d\mu$. This uses $\psi\le t$ and $0\le D_+-D_0\le 3q\eta D_+$ only on the extra term. The unscaled residue of $b$ determines its whole address. Applying B 1583–1591 to these $n$ copies and using the earlier mirror lower bound therefore gives
\[
 E(\omega(1+\sigma))-E(\omega)
 \ge \omega\sigma(D_+-O_q(\eta))-O_q(B^{-120}).
\]
The two occurrences of $\omega D_0$ cancel before division. Substituting $D_+$ separately there would risk an error of order $\eta/\sigma$, which grows. Instead the error after dividing by $\omega\sigma=B^{-105}$ is $O_q(B^{-2}+B^{-15})$. Convexity, nonnegativity and adding the input probes last now give the claimed lower bound on the output probes alone. All quantities in this subtraction are the increments already defined by B 1618–1647. It does not subtract sector values chosen from incompatible subsequences.

For the finite reads, $\lambda G$ dominates $\lambda\Phi$, vanishes off $\Gamma_+$ and is at most $\lambda s$ there. Thus B 1578–1582 gives a lower bound for the joint normalized increment. An invertible affine coordinate change applies the linear matrix to every share vector and adds the translation to the first vector alone. All $n$ shares for any one polytope are colocated, so the change and its inverse are local. Unused affine coordinates can be completed and assigned zero profile at zero normalized cost. Changing each profile to the common one then loses at most the positive part of the difference by B 175–188. This yields the bound at R 1860–1910 with error per original lane, also for a rank smaller than $n$. In A the rank is exactly $n$, the coordinates are the original ones, $\lambda=\tau$, and each $f_a=\tau F$. On $\Omega$ the minimum is $\tau s$ and
\[
 \int_\Omega s\,d\mu
 =\frac12\int_2^3(1+t^2)^{-3/2}\,dt
 =\frac12(3/\sqrt{10}-2/\sqrt 5)=\Delta.
\]
The factor $1/2$ is the normalization of angular measure. Since $B\ge R$ the loss $O_q(\tau B^{-2}+\omega)$ is $O_q(R^{-1})$.

## ER-AG10. Passing the high seed to the high-digit proof

R 34–88 and 1125–1147, D 1–115, 478–745, 1001–1257. For the last stage $i=q$, the all-triples error $\le2B^{-12}$ implies
\[
        1/(2q)\le(a_y-a_w)/(a_y-a_x)\le 2/q<1 .
\]
The ordering is strict. The chosen $M=B^{210}$ eventually bounds the endpoints, $1/d_{xy}$ and $1000q$, with $w_f/d_{xy}\le B^{-50}/2<q^{-2}$ and $W_0\ge M^{10}$. At a closed retained bin all the other packets of that product split have the required support even on the boundary. Their exact sum is $xy-w$ before sign and reordering. The seed permutation is held on $S\supset\{\pm1000D\}$. Both initial comparison requirements of the seed are those for $T_*=T$, with no low signals or allowance. They were checked in ER-AG06 and ER-AG09.

For the angular budget there are only two first-factor fans at that stage. Within each, the bin interiors are disjoint. Thus $\sum_x\int_{C(I_x)}s\,d\mu\le2$ for the list of **vectors** before reuse across products. D 490–546 creates the new localization and pads once per list entry, lane, bit and dyadic frequency interval, reusing them for all occurrences. Since $Z>2V$, the directions in the budget are confined to that first sector. Summing reciprocal thresholds gives at most $16m^\xi/a$ per bit. With $1/a=O_q(m(1+\log m))$ this costs at most $nm^{1+10\xi}$. Paying once per product pair instead would have introduced an unaccounted fan count. The low positions already satisfy the same budget at R 1039–1059 by $L/k$ with threshold $m^{-\xi}/k$.

I checked the following effects of the high-digit graph, using the ordered identities of D 116–476.

* $r_0D_0=O(m^{1+\xi}(1+\log m))=o(N)$, hence $\beta_j/\gamma^{D_0}$ is integral for the entire high range. At test primes the conjugate of $\gamma$ is invertible because $p>q$ eventually. At $(\alpha)$ use the exterior ratio as a single integral coefficient. There is no cancellation by a nonunit in $\mathcal O_K/(\alpha^N)$.
* The path count of at most $D_0-m$ low letters leaves a saving $m\eta$ for $\eta=cr_0$ in D 664–692. It absorbs all $O(k(1+\log m)^5)+\operatorname{polylog}(m)$ costs, uniformly even for the last block. The $o$ contribution with overhead $\operatorname{polylog}(R)$ remains. Every output permutation selects one entry at each label. The graph split count linear in $n$ times $\exp(O((1+\log m)^2))$ is absorbed by the tolerance $\exp(-(\log m)^4)$. With the first-factor fan cost this is $O(n/R)$ since $R\le m^{61}$.
* The independent pad is recovered as its **whole chosen representative** by the physical low copy, and can be appended at its creation for the price comparison. Its cost relative to the free diagonal is exactly the allowance. The split intervals remain the same with the old $o$ read present, so its normalized increment decreases by at most $O(n/R)$. Neither the pad nor that auxiliary read is acquired by a change of measure.
* In the tag test the $E_w$ calculation uses the anchor estimate in D 1075–1097 and the seed’s exact sum before reordering. At the remaining slopes in the strip use the support of $w$ and confinement of the actual end components. An entry of the permutation controller is held with support $\ge1000|s|$, so a last-spectrum summand at $s=1$ would require the other argument within $[0.9,1.1]$, already excluded. The finite sum over lanes uses the union rule alone.
* For knowledge at $(\alpha)$ the pad reading uses its local representative and the integral correction uses a complete division before any destination restrictions. At a retained destination the convolution with the pad dominates $10\ell_+$ by D 1178–1206. Subtraction of the other cells at that destination is available because the full split remains held. Once the distinguished occurrence has been passed, the identity $H_0*H_0=H_0$ and the minimum rule preserve this. At each end component the better of the confinement and $H_0$ profiles dominates $s_+$. The controller is also known there and $s_+*s_+=s_+$. These are finite derivations from the supplied identities, so survive adjoining other factors and copies. This is the persistence needed in A 439–446.

## ER-AG11. The aperture, the three positions and the first carry

A 163–356 and N 757–807. At $s>0$ write $t=r/s$. Then
\[
 h_U/s=m^{10}\max(0,2-t,t-3),\qquad
 F/s=\min(1,(2-h_U/s)_+).
\]
At $s\le0$ the first clause already gives $F=0$. Thus $F=s$ on the aperture, its positive support lies in $\Omega^+$ for large $m$, and the two extra slope bands have total length at most $4m^{-10}$. In particular $0\le I_F-\Delta\le2m^{-10}$. When $s=1$ and $h_U>3/4$ the original $Y_0,Y_1$ give the required tag directly, including both infinite vertical directions. Otherwise the vertical coordinate is finite, $\operatorname{dist}(t,[2,3])$ is at most $3/(4m^{10})$, and $F=1$. The three share endpoints pair to at least one, as does $D$. The equality case $h_U=3/4$ is included here.

Choose $j_1=m,j_2=\lceil N/2\rceil,j_3=N-L_*$ and $j_4=N$. The logarithmic definitions give $L_*/(\log m)^C\to\infty$ and $L_*/m^\epsilon\to0$ for each fixed $C,\epsilon>0$. The indices increase strictly on a tail since $N/m$ grows as $m^{2\xi}$. There are three calls for circuits, with the common profile just checked. Every use at a later position in a block is a product with a fresh copy of that starting circuit. Changing $z$ to $z_j=(\beta_j/\beta_{j_i})z$ changes only the indicated signal. It preserves the tag by scalar multiplication and the correction by an additive endomorphism of the same cyclic quotient. In particular the multiplier need not induce an automorphism. The $o$ read, both prices, the low lists and the starting errors are unchanged. The extra log width is at most $c(j-j_i)+O_K(1)$. The copied circuit need only obey its **block** bounds, and is never assumed to attain the optimal individual precision at its new position.

The pair of independent representatives $Y_0,Y_1$ maps injectively to $y=Y_0+\beta_mY_1$. First reduce modulo $(\alpha^m)$ to recover the chosen $Y_0$, then subtract and divide in the field. The log width is at most $c(m+A)+O_K(1)=cm+o(\log m)$. The three lifted shares satisfy $\sum U_i\equiv w\bmod(\alpha^N)$, giving an integral
\[
 C=\frac{y-\sum_j z_j-\sum_i U_i}{\beta_N}.
\]
Thus $\sum U_i+\beta_N C=w$ exactly in the original ring. Each share leg determines its prescribed representative, so the tag consequence uses this exact identity after applying $h$, even when $h((\alpha))$ differs from $(\alpha)$. Every $h(z_j)$ used here is covered by the factor pullback. Summation now gives the tag on $h(y)$.

The two-sided generator estimate, uniformly in embeddings, is essential in bounding the carry. In units of $e^{cN}$ the three shares cost $O_K(1)$ and $y$ costs $o(1)$. The first block costs at most $N\exp(-cN/2+m\operatorname{polylog}(m))=o(1)$. The middle block costs at most $\exp(\operatorname{polylog}(m)-cL_*)/(1-e^{-c})=o(1)$. In the last block the sum of exponential weights is at most $1/(e^c-1)$ and the extra log width is $O((1+\log\log m)^{C_1})$. A single integral basis box now gives
\[
 \log|\mathcal C|\le O_K((1+\log\log m)^{C_1})=o(A).
\]
Here $c=(\log q)/d>0$ and the degree and all fixed exponents can be arbitrarily large model parameters. The denominator $1-e^{-c}$ and the dimension of this box are fixed before the outer scale. The box bounds **one** carry entry uniformly over all labels and lanes. Charging its log size once per lane avoids any dependence on the number of possible histories.

## ER-AG12. Successive histories and free replacement of the sum

A 398–513, B 161–215, 290–300 and 441–514. On the $J$ side remove the copies of $C$ at $D$ first and decode the exact final addresses to $Y_1$. This uses local maps in the correct direction for a lower bound. Extra deterministic indices at $O$ are immaterial when the complete old tuple is retained. The new $Y_1$ legs and all low copies can precede the shares. They do not depend on those share choices. At this stage the inputs are still the product of $T_{j*}$, $Y_0$ and the extended $Y_1$ factors. In this context
\[
 w'-w=\sum_j(z_j-\beta_j o_j)\pmod{\alpha^N}
\]
is known on the common profile by the simultaneous derivations. With either list of private share reads in place, its shares give the read value on $F$, so adding the other list has normalized cost zero. The two orders have identical final presentations and summed baseline. This proves equality of the two increments without claiming a local map sending an individual share of $w$ to the corresponding one of $w'$.

Multiplication by $\beta_j$ induces a bijection of the additive group of the residue field onto $(\alpha^j)/(\alpha^{j+1})$. Thus replacing one share by $U_i^{(0)}$ and its $N-m$ individual digits is a local bijection at its endpoint and at $O$. For every choice of earlier representatives write
\[
 D_j=Y_0+\beta_mY_1-\sum_{k<j,\ k\ge m}\beta_k o_k-\sum_{i=1}^3 U_i^{(<j)} .
\]
The first prefix condition is $D_m\in(\beta_m)$ by the initial sum on $Y_0$. When $D_j\in(\beta_j)$ one has
\[
 D_{j+1}=D_j-\beta_j(o_j+\sum_i u_{i,j}),\qquad
 D_{j+1}\in(\beta_{j+1})
 \iff \sum_i u_{i,j}=D_j/\beta_j-o_j \pmod{\alpha}.
\]
This computes $C_j=D_j/\beta_j\bmod\alpha$ using only prior circuits, prior shares and the two fresh blocks. Full earlier values of $o_k$ are available from the central label. The argument requires only that the ideals be the stated powers.

For each prefix and each lane the first two new shares can be chosen freely and the third is forced. All prefixes extend, and the choices give each final tuple once by the bijection. The tensor is constructed by **adjoining** successive reads. Projecting future share labels out of the completed sum would risk introducing a multiplicity divisible by the characteristic. In the actual order, after any prefix the untouched circuits still occur as independent product factors. At $j=m$ the term $Y_1$ is already revealed, but the additional $(Y_0-\sum U_i^{(0)})/\beta_m$ still has to be included in $C_m$. At the two block transitions there is no reset of the carry. The same divisibility recursion works there. Correlations among lanes of $C_j$ or among lanes of $o_j$ do not affect the product decomposition between these two contexts.

### A check with nonmultiplicative generators

I also tested the local bijection and the dependence on the full earlier values by enumeration. This is an illustrative finite check of the residue identities alone, outside the scale and prime cutoffs for the geometric theorem. In $\mathbb Z[i]$ take $q=5$, $\alpha=2+i$, $m=1$, $N=3$, $\beta_1=i\alpha$, $\beta_2=\alpha^2$. The map $i\mapsto68\bmod125$ realizes the quotient by $(\alpha^3)$ since $68^2\equiv-1$ and $2+68$ has 5-adic order one. The multipliers are $10,25\bmod125$ and $\beta_1^2\ne\beta_2$. Using representatives $-2,\dots,2$, all $v_0+10v_1+25v_2$ occur once modulo 125. In each of the four cases below I enumerated triples summing to $y-10o_1-25o_2\bmod125$ directly and compared the set and multiplicity with successive triples satisfying the prefix equations.

| $(y,o_1,o_2)$ | Initial triples | Prefixes after position 1 | Distinct completed triples in both | Prefixes changing $C_2$ if $o_1$ is replaced by its least nonnegative residue |
| --- | ---: | ---: | ---: | ---: |
| $(12,5,3)$ | 25 | 625 | 15625 | 625 |
| $(22,-5,26)$ | 25 | 625 | 15625 | 625 |
| $(-21,11,-10)$ | 25 | 625 | 15625 | 625 |
| $(0,0,0)$ | 25 | 625 | 15625 | 0 |

The counts also follow by hand. Each step adds two free letters per lane, giving $5^2$, $5^4$, $5^6$ histories in this example. The change of the carry is $10(o_1-(o_1\bmod5))/25\bmod5$, equal respectively to $2,-2,4,0$. Thus truncating the previous output would be a genuine error. The construction uses its full value. No computation is needed for the general argument.

## ER-AG13. Perturbation of a read and cancellation of all allowances

A 360–395 and 398–529. For the read at position $j$ use $u=C_j$ and $o=o_j\bmod\alpha$ in independent contexts. After adjoining a read of $u$ on $\theta F$, reading $u-o$ on $\theta F$ permits the $o$ read there for zero normalized increment, and conversely. This follows by taking the available decompositions and using the minimum rule for sums. The two orders again reach the same final price with the same baselines. The $o$ increment is unchanged from the standalone one by product additivity, since the entire augmented $u$ context is independent. For the normalized increment $D_1(t)$ with that auxiliary $u$ read present, convexity and $D_1(0)=0$ give
\[
 D_1(1)\ge D_1(\theta)/\theta
          \ge n(\Delta\log q-\epsilon_j/\theta), \qquad 0<\theta\le1 .
\]
The desired increment before adjoining the auxiliary read is $D_1(1)+a_0-a_1$, where $a_0,a_1$ denote the cost of adjoining it before and after the full read. Nonnegativity and comparison with zero bound the loss by $n\theta I_F\log q$. No independence between the two reads on overlapping values has been assumed. As a stress test, setting $u=o$ with the **same** underlying random input would make the difference identically zero and generally violate the proposed lower bound. This is why it is essential that the next circuit is fresh at each prefix.

Let $B_j$ be the low allowance of circuit $j$ and let $\mathcal B$ be the summed three-share baseline. The latter is identical in both fields and equals the prefix sum of baselines because $m\log q+(N-m)\log q=N\log q$. The first term in the table includes $P_0=n(m+A)(\log q)W(U)$. The bounds on the whole tensors have the following separate components.

| Term | Upper bound on $H(T)$ | Lower bound on $J(T^+)$ |
| --- | --- | --- |
| Initial prices and free labels | $\sum H(T_j)+P_0$ | $\sum H(T_j)+P_0+\sum B_j-n\sum b_j$ |
| Three-share baselines | $\mathcal B$ | $\mathcal B$ |
| Normalized shares | $nN I_F\log q$ | $nN\Delta\log q-n\sum(\epsilon_j/\theta_j+\theta_j I_F\log q)$ |
| First carry | $n\log\lvert\mathcal C\rvert$ | $0$ after erasure |
| New final legs | $0$ | $nA\Delta(\log q)/100$ |

The upper share bound follows from B 175–188. In the lower bound the initial read has normalized cost $nm(\log q)\int(F-h_U)_+\,d\mu\ge nm\Delta\log q$ by the independent diagonal formula in B 290–300. The remaining $N-m$ terms use the perturbed read above. The final leg gain is the increase in width for the independent $Y_1$ label, since $h_U=0$ on $\Omega$. The $H$ bound for the carry uses a wire of length one per entry with the previously bounded common alphabet. The $J$ proof does not assert the carry itself is free.

Subtract the upper bound on $H(T)$ from the lower bound on $J(T^+)$. Subtract the full allowance $\sum B_j$ once and divide by the common $n>0$. This gives
\[
 e(T)\ge\frac{A\Delta\log q}{100}
   -N(I_F-\Delta)\log q-\log|\mathcal C|
   -\sum_j\big(b_j+\epsilon_j/\theta_j+\theta_j I_F\log q\big).
\]
In each block $b_j+\epsilon_j=O(\theta_j^2)$ even near the right endpoint, because the precision in use is that at the left endpoint. The error sum is $O(Nm^{-50}+N^{-9}+L_*^{-9})=o(1)$. The angular excess costs $O(Nm^{-10})=o(1)$ with $q$ fixed. The only remaining loss is $o(A)$ by ER-AG11. The total budget bound $nN m^{1+10\xi}\le n m^{2+12\xi}$ fits V 97–107. Replication by $N-m$ preserves the quasi-polynomial bound on all low counts per lane. Other placements and arbitrary auxiliary address counts incur no extra budget there. This verifies A 28–37 with exactly the numerator, denominator and integral-leg convention opposed to U 3–13.

## ER-AG14. Arithmetic uniformity, changes since C2 and disposition

A 199–258 and 531–542, R 370–388, 467–477, 534–610, 1191–1213, 1318–1331, 1665–1672 and 1928–1985. The choices are in the following order.

1. Fix the field, $\delta$, $h$, then the completely split $q\ge10000$ and its principal prime. Choose the regular bands, $H,J$ and the outer scales. N 41–78 requires closed bands with a polynomial trim margin. This gives the needed exponent for $B$, independently of the number of lanes. At high positions $R\ge(\log m)^{20}$, so all comparisons between increasing powers of $B$ and a given power of $q$ hold uniformly in position. At D 547–551 one needs $6400s_v<q s_v$. This is the explicit additional cutoff. The small ball, ratio and time inequalities of D 860–932 have slack for the same $q$. The resulting scale threshold may depend on all fixed data, including a nonstandard degree or a very small positive $\xi$.
2. For each of the three starting positions use the original price table to search for a strict mirror witness. The auxiliary fits, differentiability point, tangent and unfolded pages prove the threshold for this search. They are never searched for as a tuple of sets. Their local compactness and upper limits use the countable names of P and the numerical sign, projection and subsequence rules. In the tangent diagram a term of depth $d$ with leaves of radius at most $R_0$ stays in that ball by convexity. Perturbing each geodesic parameter by $\epsilon/((d+1)(1+2R_0))$ adds at most $2R_0$ times that error per level. The input perturbations pass to their maximum. This verifies the new dyadic approximation detail at R 593–602 also for internally long terms.
3. After selecting lanes, the vertices, normals, labels, powers, coefficients, boxes and formal derivation traces have number codes. Include all slopes and the data of D in a common direction table before a test. A fixed test algebra has a single table of excluded open boxes for its spectra. Failure on a closed band is a compact nonemptiness test on that table. It is this number predicate that supports propagation induction. For the final sum one can use plain membership at the fixed conclusion point. No induction over all algebras or all possible fields of directions is used.
4. The pressure limits concern an already chosen finite tensor and each already specified finite list. Prefix values use one arithmetic rule on that table. The $B^{-105}$ gap is fixed during the pressure limits. Likewise an arbitrary number of lane products, share choices and digit readings can be handled by finite numerical recursions with fixed prices. All outer errors after division by $n$ are independent of $n$. Only after these estimates does the outer scale increase.

Relative to C2, A makes the $q$ bound explicit in both theorem statements. R adds the dyadic detail just checked and states the same $q$ cutoff with its role in D. D agrees with its C2 text. B 959–964 rephrases the fixed-$t$ linear tail estimate, with no change of limit or measure. V 29–38 now explicitly restricts the admissible tensor to an unweighted centered label sum. Every circuit here is made of free labels and deterministic copies, and each share extension uses every allowed tuple with coefficient one. This gives exactly that form, separately for $T$, $T^+$ and the intermediate inputs. Weighted contexts in B remain auxiliary. The two previous drafts [before the tail clarification](../drafts/pressure/pressure-v3.tex) and [before the label clarification](../drafts/admissible/post-c2.tex) were checked against the replacements at these lines. The new conclusion fixes this bound before choosing the bands, and uses one pair $H,J$ throughout. No replacement of those functionals, new prime-sum premise in the geometric bound, or further change of the construction is required. The principal tests in this audit were the preservation of arbitrary exact representatives, the choice of independent histories, the rate in the joint read, and the unconditional subtraction of all low allowances. The counterexamples to altered procedures above do not apply to the reviewed versions.
