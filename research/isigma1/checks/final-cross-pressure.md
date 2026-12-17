# Local prices and pressure at variable copy counts

## Scope

Work over $T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$, with set parameters. The arguments below concern §§12–17 of the weak arithmetic manuscript and the use of these results in the finite mesh of §19. They take as inputs the plane and height comparison, exact number field operations and the estimates for the integrals of the linear models. The conclusions concern an informal proof in $T$.

The distinction between cuts and named reals is substantive even for an array supported at one point. The individual sectors have names uniformly in all the numerical parameters. Naming their supremum in general would give arithmetical comprehension. For the application it suffices to use finitely many enclosures at stated accuracies, explicit integral names for certain model pressures, and one tuple of local prices at the sector to which the adelic inequality is applied.

## Prices on a varying list of places

For a family of decidably coded supports the strict assertion $p_v(X)<b$ in §12 has a witness consisting of an exponent and a finite decomposition whose cost divided by that exponent is less than $b$. A calculation of the cost to sufficient accuracy is part of the witness. Entry norms and the one-term costs give simultaneous bounds. The truth values on any specified finite mesh are available by $\Sigma^0_1$ induction. Maximize the number of distinct questions jointly witnessed, retaining the witnesses. A further true question would increase this number. This procedure also works when the length of the mesh is nonstandard.

In the support calculation the finite list of rays is fixed before the exponent. With witness length $d$, a decomposition for $n=hd+r$ uses $h$ products and a remainder of length $r<d$. A strict margin in the cost absorbs this remainder at an explicitly bounded threshold. For each mesh ray one can use multiples of its denominator. A product of the denominators suffices for the joint divisibility condition. At an intermediate binomial type the projections to nonzero entries and insertions of the two factors alter the cost by the stated coordinate bounds. This permits interpolation from the mesh at the chosen length. No family of optimizing decompositions indexed by all lengths is required.

The simultaneous label argument uses lower levels strictly below $p_v(U)$ at a common tensor $U$. Fix all these levels before choosing any local price. Each price problem is then a closed diagram with prescribed rational lower level. In the binary presentation of §2, emptiness has a finite witness, a level at which every node has been rejected. Thus feasibility of the product over the first $i$ places is $\Pi^0_1$ relative to the data. In proving the successor implication one can realize a feasible prefix by weak König's lemma and extend it by the single-place existence theorem. Induction is on the level test. The same observation applies to the product over the demands on a common compositum. At a place of a subfield one can compare the finitely many values above it after obtaining this tuple. Selecting the largest at that target gives at least the weighted average, by the identity for local degrees.

In fact, for the fixed geometric price $H$ one may prescribe **a countable list of demands** $(F,T_0,S,\lambda)$ with all real data in one table. Use coordinates of place prices on rational placements. For a nonzero $X$ at $x$ with dimensions $d_j$ impose

$$
 |P_v(X;x)-\lambda\log F_v(X)|\le\sum_j |x_j|\log d_j.
$$

For a residue price $J_v$ use the same bound with center zero. These bounds follow by moving the legs to the origin. Impose the price laws including movement, the upper estimate, the adelic inequality on the specified target, and the comparison on all integral lifts. These are closed conditions. A real placement in the target gives a continuous test by allowing $\delta\sum_j\log d_j$ error per price at a rational approximation within $\delta$ per leg, for $\delta$ tending to zero. No unknown prices enter the integrality or reduction tests.

For a single demand choose the place tuple by §12. With the tuple fixed, the residue problems are separate closed diagrams. Apply the prefix argument to them. Next apply it to the joint diagrams for the successive demands, including the residue coordinates and keeping the same $H$. Compactness gives a single table. This permits a different price at a given place for each demand. It gives the whole price on every array over the relevant field once the demand is chosen. In particular the table can include all number fields, all algebraic arrays with positions over the real algebraic field $D_0$, all eligible finite place lists and all positive rational parameters. No price in this table is required to maximize over admissible prices.

## The complexity of a sector test

Fix the common coefficient and real data tables and a price $Q$. The price index is held fixed in every query of the following form.

$$
 a<R_Q(A)\quad\Longleftrightarrow\quad
 \exists N,D\ \big(A_{N,D}\ne0\ \land\
                  Q(A_{N,D})+b\cdot D>Na\big).
$$

At $N,D$ enumerate the compositions at each leg. For a marker coefficient $k$ sum over compositions of $k$ after multiplying the coefficient entries in separate copies. All these coefficients have exact zero tests. In a composite expression pass finite box requests backwards first. For example a translation by $S^a x$ with $a>0$ can require at most $\lfloor k/a\rfloor$ further degrees of the translated variable. An unmarked translation of independent rows has additional degree bounded by the old model tap totals plus the new totals times the corresponding polynomial degrees. These bounds use the input box and the recorded operations. They avoid any search for a last nonzero term of a series.

For a nonzero sector with dimensions $d_j$ approximate the positions within $\epsilon/(4(1+\sum_j d_j))$. Evaluate the price there and the score to error $\epsilon/4$ each. Movement gives the required accuracy even when the approximation changes which sites coincide. Grouping at rational sites is decidable. Thus a zero flag and a name in the nonzero case belong to one table, by recursive comprehension. A capped maximum over the finite set $D_i,k\le LN$ is obtained from the flags and maxima of rational approximations. There is no real equality test to be answered for the whole sequence of maxima.

The displayed strict test is $\Sigma^0_1$ even for named $a$. If a prescribed finite list of upper bounds exists only separately, the assertion for each index has form $\exists M\,\forall N,D\, (r_Q(N,D)\le M)$, with the precision universal quantifier included in the last block. Collection supplies a common bound. A nonzero entry of each array gives a lower level by finite search. The finite mesh argument now encloses all the pressures, retaining sectors strictly above the lower endpoints. For a chain of masks with named upper increments $a_j$ and initial bound $C$, a violation of $R_i\le C+\sum_{j\le i}a_j$ is enumerable. A first such violation would have a bounded predecessor and would contradict the single-step estimate. This proves boundedness before the enclosures are used in any telescoping calculation.

## A sharp obstruction to naming the pressure

Over $\mathsf{RCA}_0$, the assertion that every nonempty bounded pressure cut has a real name already implies $\mathsf{ACA}_0$ for the following restricted class. Allow two degree legs at the origin, a given table of zeros and ones, no marker and scores $(\sqrt2,-1)$. The price of each nonzero sector is zero, so the assertion about this class requires no existence theorem for prices. The converse follows by arithmetical comprehension from the strict test.

For an injection $f$ of the nonnegative integers into themselves put

$$
 s_m=\sum_{i<m}4^{-1-f(i)},\qquad n_m=\lceil\sqrt2\,m-s_m\rceil,
 \qquad A_{m,n}=\mathbf1_{n=n_m}.
$$

The coefficients are decidable relative to $f$ by integer arithmetic, and $0\le s_m\le1/3$. Every nonzero sector has rate an average of numbers $\sqrt2\,m-n_m\le s_m$. Each individual number occurs at one copy. In the sense of strict rational lower tests the pressure is $\sup_m s_m$. To prove the reverse inclusion take $0\le a<s_m$ and choose odd $j>m$ with

$$
 0<e=(\sqrt2-1)^j=d\sqrt2-k<s_m-a .
$$

Here $e<2^{-j}$ and $d\ge j$, $k>0$ are integers by expansion. Take $h=\lfloor s_m/e\rfloor$ and $u=hd$. Then $h\ge1$, $u\ge m$ and $a<he\le s_m\le s_u\le1/3$. It follows that $n_u=hk$ and the one-copy rate at $u$ exceeds $a$. Negative $a$ are covered at $(0,0)$.

Given a name $R$ for this pressure, for each $b$ search for $m$ with $R-s_m<4^{-1-b}$. Such an $m$ exists by the cut identity. Then $b$ belongs to the range of $f$ exactly when it occurs before $m$. The range is given by recursive comprehension. In particular, relative to any set, the injection on input $\langle i,s\rangle$ that outputs $2i$ if machine $i$ on input $i$ first halts at step $s$, and $2\langle i,s\rangle+1$ otherwise, computes the relative jump by its range. Finitely many successive jumps decide any fixed arithmetical formula.

This example applies to the general coefficient-table convention of §14. The finite linear models of §15 have additional structure supplying the integral names used there.

## Eliminating an auxiliary residue price

For a strict integral linear model $M$ whose bases are preserved under reduction, let $I$ be the integral of the gain in maximum basis weight. Fix one admissible local price $P_w$. The residue theorem and the upper bound give

$$
 R_{J_w}(\overline M)\le R_{P_w}(M)\le R_H(M).
$$

Reduction commutes with formation of a specified sector. A nonzero reduced sector has a nonzero lift with the same score. The two outside cuts equal the named integral $I$. Thus for each rational $\epsilon>0$ the test

$$
 \exists N,D\quad M_{N,D}\ne0,\qquad
             r_{P_w}(N,D)>I-\epsilon
$$

succeeds. The test uses only $P_w$ and the model data. The residue price can be discharged before invoking induction on existence of a finite list of search traces. In particular there is no collection over second-order witnesses for the different places. The fixed $J$ used in the excess at the prime $(\alpha)$ has a different role. Its comparison with $H$ on ground-field lifts persists under all later choices of prices.

The same distinction is needed for a paired-row auxiliary system. Exchange one side to obtain a strict linear model. Take a sector near its **local** pressure. The equality of the two linear model cuts does not imply equality of the local and geometric prices on a given sector. Raising the tap intercepts by a fixed admissible $\delta$ gives the bound $d/N\le (t/\delta)(1+C\log(2+t))$ for the degree of a near witness. The inverse exchange therefore costs at most $C_D\log(2+t)/t$ by the digit sum estimate. All constants use the model data. Dummies of the mask graphs have exactly matching integral values. The pair terms have the stated uniform error.

## One length for the two directed comparisons

For an unmarked witness of length $n$, write $N=hn+j$, $0\le j<n$. A projection to the indicated block totals and to $j$ padding entries recovers a tensor power times a known scalar. The rate loss is bounded by $n/N$ times the absolute difference of witness and padding rates. The ratios of totals to $N$ are bounded by the larger of the witness ratios and the padding degrees. For a prescribed finite list all the padding thresholds and caps are now numerical. In particular they can use actual local model witnesses from the preceding paragraph.

In §17 the initial sector is unmarked and may be repeated at multiples of its length. After introduction of the marker, no marked sector is repeated. For the list $A_0,\dots,A_s$ compute local caps $L_0,\dots,L_s$ forwards. Set $M_s=L_s$ and compute geometric caps $M_{s-1},\dots,M_0$ backwards. Each fold at fixed incoming cap is bounded by $B_i/\sqrt N$ for a computable $B_i$. Choose one multiple $N$ of the initial length above all padding thresholds with $\sqrt N>\sum_i B_i/\epsilon$. The two terminal maxima then range over precisely the same sectors.

At a terminal marker degree $k$, every coefficient has valuation at least $kd_p$, with $d_p=(p-1)/p^2$. The initial weight and the paired factors are integral and independent of the marker. The remaining marked factors satisfy the bound on any requested coefficient box. The final taps are marker-independent. Multiplication preserves the bound term by term since the marker degrees add. Thus the local upper correction is at most $-\lambda k d_p\log p$ before division by $N$, which pays the charge $k\beta_p/t$ for $\lambda=c/t$ and $\beta_p=c\rho_p$ with $\rho_p\le d_p\log p$. Nonzero sectors propagate through the directed comparisons. The terminal comparison and the two finite sums leave only the initial exchange error, the paired-row errors and an arbitrarily small prescribed tolerance.

The caps, padding choices and $N$ may depend on $P_w$ and $t$. Their costs have been absorbed into the arbitrary tolerance. The constants multiplying $\log(2+t)/t$ depend only on the finite certificate data. This distinction permits the threshold for $t$ to be fixed before any price tuple is chosen.

## The order of the remaining choices

In §§13 and 16 each finite derivation is taken with its actual extension. Its substitutions, reads, numerical polytopes and earlier identities are part of the derivation. Verification of an increment through an arbitrary number of copies uses the named prices of the actual prefixes. The finite probe diagram fixes the collars, scale, shell cutoff and dilation exponents before setting the common accuracy for the depth derivations. Thus the approximation uses a prescribed finite list of bounded cuts. The resulting probe table satisfies closed inequalities. Its construction does not select limits of the implemented pressures. Independent tables for a prescribed countable family of such contexts can be obtained by the same closed-product argument as for prices.

In §19 take the finite place list, rational lower rewards, mesh, displacement parameter $c$ and numerical certificate programs first. The field extension containing each required $\pi_p$ is finite. Take the maximum of the calculated thresholds for the mesh and the places. For an integer $t$ above it, choose a mesh point and a geometric sector $A$ within $1/t$ of its cut. For this one $A$ use its adelic tuple on the extension, at parameter $c/t$. Compare each local cut to the geometric shifted cut. These are inequalities in the chosen price tuple, with no remaining auxiliary witness. The endpoint cuts admit joint finite enclosures before summation. The identity $\sum_{w\mid v}n_w=n_v$ then gives the ground-field weights. The copy count used to prove a local comparison need not be the copy count of $A$.

The initial geometric pressure must be finite at every scale to which a comparison is applied. In the sensor application this follows at every positive integer scale from the finite starting tensor and the mask estimates. For general coefficient tables finiteness at a single scale would not suffice. For example, group the degree indices $(d,l)$ at the origin and $e$ at a point of distance one. Take entries one exactly at $e=d$ with $2^{l-1}\le d<2^l$ for $l\ge1$, also allowing $(0,0,0)$, and score only $l$ at rate $-2/t$. At $N$ copies and total $L$ for the middle degree, the nonzero sector is a partial permutation matrix of rank at most $2^{N+2L}$ by counting compositions and then choices of $d$. Its geometric price is the logarithm of that rank. The pressure is bounded at $t=1$. At $N=2$, totals $D=E=3\cdot2^{j-1}-1$ and $L=2j$ allow $2^{j-1}$ choices with both middle indices $j$. The rate is at least $(j-1)\log(2)/2-2j/t$, unbounded for $t\ge8$. This is why the varying-scale assertion carries the per-scale hypothesis.
