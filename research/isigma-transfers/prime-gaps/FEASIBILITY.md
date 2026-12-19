# Prime gaps of length at most 156 in $I\Sigma_1$

## Scope and assessment

The target is the sentence from the [introduction of the PA paper][intro]

$$
 G_{156} \equiv
 \forall b\ \exists p,q\ \bigl[
 b<p<q\le p+156\ \land\ \operatorname{Pr}(p)\land\operatorname{Pr}(q)
 \land \forall m<q\,(p<m\ \longrightarrow\ \neg\operatorname{Pr}(m))\bigr].
$$

Primality has a bounded divisibility test. This is a $\Pi^0_2$ assertion, uniform in $b$. The same paper gives pairs in $(x,2x+156)$ for every sufficiently large integer $x$. The stronger interval assertion has a different quantifier prefix. It suffices here to construct a suitable interval beyond each given $b$.

**Difficulty is high.** The main open question for this transfer is whether one can carry out the curve and specialization arguments uniformly in the prime, the covering degree and the coefficient precision. There is a promising route for the rest. I estimate **20–50 focused researcher-days** for an informal paper and a first detailed mathematical audit if the constructions below work. Allow 4–9 days for the analytic and sieve estimates, 12–31 days for the finite-field machinery, and 4–10 days for composition and review. The estimate has low confidence at the upper end. A failure of the proposed specialization or Jacobian constructions could require a new argument. No time for proof-assistant formalization is included.

Work in $T=\mathsf{WKL}_0+\mathsf{B}\Sigma^0_2$ with set parameters, using [Proposition 2.1 and the induction conventions in the ERH paper][logic]. Apply first-order conservation once to $G_{156}$. A finite list of existential computation questions can be answered by maximizing the number with joint positive witnesses. A predetermined finite list of eventual $\Pi^0_1$ estimates admits a common stage by collection. Neither principle supplies arbitrary sequences of such choices. The [PA interpretation][pa] uses arithmetical comprehension explicitly.

## How much of the sieve has to be transferred?

[Theorems 1.2, 1.3 and 1.5][intro] separate a universal finite-field estimate $\mathcal K$ from a numerical assertion $\mathcal S$. The latter asserts $\exists m\,l(m)>0$ for a rational lower sum. The 256-frequency calculation gives $l(2^{30})>0.00006294$. Thus one can use the closed inequality $l(2^{30})>1/20000$ in $I\Sigma_1$, by a finite computation proof for a true closed $\Sigma^0_1$ test. This is an existence argument for a proof. It relies on the paper's numerical result and does not certify a new numerical run. Neither the shorter 192-frequency comparison nor a uniform correctness proof for the quadrature software is required.

The logical work starts with the implication from this particular inequality and $\mathcal K$ to the existence of primes.

* In [§§12–15][measure] and [§15.1][mesh], retain the finite lower approximation with its rational margin. Allocate strictly less than $1/20000$ of the normalized main term to all outstanding losses. Resolve affine inequalities on each face after substitution, including the two reflected diagonal cases. Use finite sums of upper and lower ramps for the remaining boundaries. The finite fragment approximation has error $2Y_1/(\delta 2^m)$ with $\delta=0.000002$. Inclusion-exclusion over the fragments and polynomial approximation of the ramps then have fixed accuracy. In [the Fourier estimate][fourier], truncate first the two total frequencies, then the 68 site frequencies, then the marks, preserving the integrable tail with exponent $-14$. These steps should give a finite list of comparisons without choosing exact signs for an infinite list of real values. The error allocation still needs checking through the smooth weights and denominators.
* In [§10][sieve], the succession $\mathcal B(2),\mathcal A(1+1/2),\mathcal B(1+1/3),\ldots$ concerns estimates with quantified constants and thresholds. Choose the final exponent loss first, take a sufficiently large **standard even** index, and write down that many applications with the intermediate losses chosen backwards. This avoids induction on a statement of the form $\forall\epsilon\,\exists C\,\forall X\cdots$. Check the dyadic tails in the appendix at those losses. [Proposition 11.1][bands] and the [distribution notes][bandsnotes] leave very little slack in rows S18 and S79. The smallest numerator before division by eight is only one millionth. Any weakening of $\mathcal K$ by a power of the prime needs an explicit recalculation.
* In [the final comparison][end] use $D\ge0$, $D\ge H$ and positivity of the weighted average of $rH-D$. If $r=0$ or $1$ the summand is nonpositive. Hence for some translate at least two of the 34 shifts are prime. Bounded search between them gives a consecutive pair. Take $x>b$ large enough for the finite list above.

### A shorter small-conductor argument

For [§9][small] one can use the repository's [ERH theorem][erh] through the [cyclotomic calculation in the Goldbach paper][grh]. This route depends on the validity of those manuscripts. The original exceptional-character dichotomy is also plausible in $T$ for **fixed** choices of the exponents $A,D$, using one chosen exceptional zero in the second branch. There is no need for a function selecting exceptional moduli for all $D$.

Here is a quantitative detail that matters when importing ERH. For a primitive nonprincipal character of conductor $d\le(\log X)^D$, set $H=(\log X)^{1/60}$, $h=H^{-20}$, $Y=\exp H$. On the disk of radius $4/3$ about $c=2+it$ there are no zeros. Partial summation gives $|L|\le C d(2+|t|)$ there and the Euler product gives $|L(c)|\ge1/2$. For the logarithm of $L(s)/L(c)$ vanishing at the center, the real part has upper bound $M=\log(2Cd(2+|t|))$. Its coefficient of degree $j\ge1$ has modulus at most $2M(4/3)^{-j}$, by taking a Fourier coefficient of $M$ minus the real part on a circle. Consequently on radius $7/6$,

$$
 |L'/L|\le \frac{2M(4/3)}{(4/3-7/6)^2}\ll_D H
 \qquad (|t|\le Y).
$$

This uses the [finite disk method][disk] with a logarithmic conductor dependence. Its displayed coarse bound linear in $d$ would lose too much here. At $1+1/H+it$, $|1/L|\le1+H$. Integrating the derivative estimate horizontally to $1-h+it$ loses a bounded factor. Apply the same reasoning to $(s-1)\zeta(s)$, allowing a fixed additional power of $2+|t|$ in the growth estimate. The pole in $-\zeta'/\zeta$ contributes $X$ in Perron's formula. The paper's errors $X^{1-h}H^{22}$ and $XH^{21}/Y$ suffice since $h\log X=H^{40}$. For unbounded heights in §15 use the same zeta disk with a horizontal displacement of order $1/\log(3+|t|)$, the Euler product farther right and the Laurent expansion near the pole. This addresses the analytic use of characters. ERH supplies no corresponding estimate for the finite-field correlations below.

## The central difficulty

[Proposition 8.1 and Corollary 8.2][complete] require the rank $2,3,4$ normalized Kloosterman bounds, a mixed ternary character sum bounded by $27\sqrt p$, and a product of four kernels bounded entrywise by $10^9/\sqrt p$ when **either** endpoint avoids all the distinct finite poles. The choices of adjoints are independent. The [integer sign test][test] is sound in weak arithmetic. After squaring and clearing denominators, a nonzero value of a polynomial of coefficient norm $B$ at a root of order $p(p-1)$ has modulus at least $B^{1-p(p-1)}$ by the circulant determinant argument. This explains the $\Pi^0_1$ presentation. Checking an instance gives no proof for all primes.

The bounded number of convolutions and the bound $4\cdot256^3$ on the indicated rank and error calculation do not bound the genera of the covers occurring in [§§3–5][curve]. The [uniformity argument in §8.1][uniform] forms tables of least complete cocycle lists, stable images, and vanishing ideals by arithmetic predicates. Such tables cannot simply be taken over into $T$.

There is a concrete warning in [§3.1][monomial]. For arbitrary dimension $k$, consider lexicographically decreasing lists in $\mathbb N^k$ with every coordinate at index $i$ at most $t+i$. These are bad lists for the componentwise order. In dimension one use $t,t-1,\ldots,0$ and let $F_k(t)$ be $t$ plus the length of the constructed list. In dimension $k+1$ use first coordinates $t,\ldots,0$ in blocks, starting each suffix list at the current value of $t+i$. Then
$$
 F_1(t)=2t+1,\qquad F_{k+1}(t)=F_k^{\circ(t+1)}(t).
$$
A uniform bound on all such lists would dominate an Ackermannian diagonal. Compare [Figueira, Figueira, Schmitz and Schnoebelen, §VI][dickson] and the [witnessing discussion in the ERH appendix][witness]. This rules out asking $I\Sigma_1$ for that generic $\Pi^0_2$ length bound. It gives no independence result for the particular ideals, $\mathcal K$, or $G_{156}$.

## Candidate replacements for the uniformity argument

The following are local reductions. Their compatibility through the full construction remains to be established.

### Polynomial and curve calculations

For a polynomial system $Ax=b$ linear in the unknown polynomials, test consistency over the fraction field. Take a nonzero full-rank minor $\Delta$ of size $r$ and make it monic in the last variable by a linear change over the infinite base field and a scalar. Cramer's rule gives $\Delta y=c-Bz$ for the pivot variables $y$. It suffices to solve the congruence for $z$ modulo $\Delta$. If $D=\deg\Delta>0$, replace each free variable by a polynomial of last-variable degree below $D$. Comparing remainders gives one linear system in one fewer variable. If the original degrees were at most $d$, all coefficients here have degree at most $2rd$, since monic division of total degree $D$ does not raise total degree. Homogeneous generators lift together with the directions $z=\Delta e_j$. Rank zero and constant $\Delta$ are immediate. Record forward divisions for any proposed solution and reconstruct backwards. This gives a primitive recursive route for these syzygies without unrestricted ideal stabilization.

For [the Jacobian charts][jac] a possible replacement for completion arguments is to choose a finite map to the line separating the support of a divisor $\sum m_i x_i$, unramified on the chosen fibres. A sufficiently large pole divisor provides the interpolation conditions, with a double zero away from the prescribed points costing two conditions as the point varies in dimension one. Étale locally the polynomial with roots the images of the divisor factors into coprime monic blocks of degrees $m_i$, by invertibility of the resultant. Over each universal finite free root scheme choose a section through $x_i$ by étale lifting. In section coordinates the derivative is an invertible map of finite free modules. The corresponding ordered roots then reduce to the ordinary symmetric polynomial calculation, using flat base change of the invariant kernel even when $p\mid g!$. For translates of a nonspecial chart, each fixed class excludes a proper closed subset of the $g$-fold product of the curve as shifts. For $g+1$ shifts the simultaneous bad incidence has dimension at most $g+(g+1)(g-1)<g(g+1)$. This suggests a bounded atlas. The quotient chart, dimension computations, and the Euler and Koszul arguments on variable products in §3.3 need full checks.

In [the Tate module comparison][tate], first scale both degree-$n$ polynomials by $P(X)\mapsto s^nP(X/s)$ for the same sufficiently large power $s$ of $\ell$. This makes both monic integral over $\mathbb Z_\ell$ and preserves the valuation comparisons by testing $F(sX)$ in place of $F(X)$. In particular this does not assume integrality of the coefficients of the degree polynomial merely because its values on integers are integral. Factor by testing finite degree patterns modulo every $\ell^a$ and lifting a maximal pattern by weak König's lemma. For an irreducible factor $R$ take $F_a=(R\bmod\ell^{2a})+\ell^a$. Multiplication by $F_a$ modulo $R$ is $\ell^a(I+\ell^a A)$ in an integral basis. Its resultant valuation is $a\deg R$. Against every distinct irreducible factor the valuation stabilizes once $a$ exceeds the valuation of the corresponding nonzero resultant. Consecutive differences thus recover multiplicities from the paper's degree identities.

### Finite cochains and passage to the limit

In [§4][cochains], let $N$ be the normal subgroup of the geometric fundamental group $\pi$ from a connected Galois cover of degree $d$ trivializing $M$, with $mM=0$ for $m=\ell^a$. Let the compactification have genus $g$ and $s\ge1$ punctures. A crossed homomorphism restricts to a homomorphism on $N$. The characteristic subgroup
$$
 N_m=\bigcap_{\psi:N\to\mathbb Z/m}\ker\psi
$$
therefore kills all such restrictions. The Kummer calculation gives exactly $m^{2g+s-1}$ characters. Their common quotient has that order by finite abelian duality. Hence $[\pi:N_m]=d\,m^{2g+s-1}$. Once the Jacobian torsion calculation is in place one can stop an enumeration on exhibiting this many distinct certified characters. This is a positive completion criterion. Distinctness, common refinements, and the $H^2$ lifting argument must still be verified uniformly. Restriction to a Sylow subgroup and induction on successful finite cochain lifts look suitable. In the regular trace calculation keep the integral comparison before dividing by a centralizer order.

There is also a way to remove the countably many stable-image tests for $H_c^1$. By [exactness of the two terms][complex], on reductions of one free lattice the terms are free and commute with reduction. Lift bases successively. Write $d$ for the resulting differential over the coefficient DVR, with uniformizer $\lambda$. Choose its rank by maximizing the order of a minor detected as nonzero at some precision. In Smith form let $E$ be the largest exponent of a nonzero elementary divisor, or zero if there is none. Then for every $a$,
$$
 \operatorname{im}(\ker d_{a+E}\to\ker d_a)
   =(\ker d)/\lambda^a(\ker d)
   \quad\text{inside }\ker d_a .
$$
Indeed every nonzero diagonal coordinate of a solution at $a+E$ vanishes at $a$, and every free coordinate lifts. One choice of $E$ suffices for a given generic complex. Verify functorial transport of these images and the torsion-free cokernel at each of the finitely many system constructions.

### Specialization and weights

For [§5][spec] put $A=R[u]$, $K=\operatorname{Frac}R$ and $D=A_{(z)}$ for the vertical parameter $z$. The normalization equals the intersection of the generic normalization over $K[u]$ and the supplied étale lattice over $D$, by the characteristic polynomial test and $K[u]\cap D=A$. A generic basis can be sought between an order and its trace dual, whose quotient is finite dimensional over $K$. Relative to this basis the vertical lattice lies in $z^{-a}D^r$. An element $z^{-a}w$ with $w\in A^r$ belongs precisely when a matrix congruence $Lw=0\bmod z^N$ holds after clearing denominators prime to $z$. Use $A\cap z^ND=z^NA$ and $R/z^N\simeq k[z]/z^N$. This becomes a linear system over $k[u]$. Lift generators and add the $z^N$ directions. The uniform construction of certified generic bases remains an issue.

**First discriminating test.** In [the algebraization step][lift] write the actual framed chart, including bases of sufficiently high twists, their evaluation kernels and maps in coordinates fixed by unit minors. Prove that *every* solution reducing to the marked fibre modulo $z^a$ lifts one order. Nilpotent invariance of finite étale data alone does not show this for auxiliary chart variables. If this lifting property holds, freeze the nonpivot variables of a maximal residual Jacobian minor and solve the pivot equations by Hensel's lemma. At each order any full lift can be corrected by $z^a$ times a vector of the residual Jacobian kernel, which projects bijectively onto the nonpivot coordinates. The corrected lift agrees with the Hensel solution by uniqueness. All equations then hold to every order and hence exactly. Check this also for isomorphisms and inertia-fixed markings, allowing $\ell\mid |G|$. This would avoid choosing a transcendence basis of formal series. It is the first test I would run before committing to a completion date.

Finally, in [§6.2–3][weights] one can try to bypass the entire ideal of the geometric image. For a tensor word $W$ on the geometrically simple summands $V_i$, take $N$ spanned by $(\gamma-1)W$ for geometric $\gamma$. Use a maximal minor on compatible lifts to witness its dimension. If $M$ kills all geometric determinants, the algebraic group
$$
 \{h\in\textstyle\prod_i GL(V_i)\mid
   (\rho_W(h)-1)W\subseteq N,\quad \det(h_i)^M=1\}
$$
contains the geometric image and is normalized by Frobenius. Each $V_i$ remains simple. The paper's normalizer power argument then acts on $W/N$ by the required scalar power. For splitting an invariant subspace use its stabilizer instead. This keeps the ambient group variables bounded as the tensor exponent grows. The Rankin argument needs arbitrary tensor exponents. In particular one must still justify compatible lifts, subspace calculations and uniform matrix group arguments at those exponents. These are genuine remaining obligations for a transfer of $\mathcal K$.

[intro]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L103-L243
[logic]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L194-L263
[pa]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L281-L405
[measure]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L3259-L3540
[mesh]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L5140-L5314
[fourier]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L4892-L4960
[sieve]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2905-L3003
[bands]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L3066-L3257
[bandsnotes]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/distribution.md
[end]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L5947-L6017
[small]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2745-L2904
[erh]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex
[grh]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/goldbach-isigma1.tex#L1047-L1135
[disk]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/goldbach-isigma1.tex#L1137-L1202
[complete]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2302-L2336
[test]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2660-L2744
[curve]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L408-L419
[uniform]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2471-L2658
[monomial]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L441-L471
[dickson]: https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/FFSS-lics11.pdf#page=6
[witness]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L16393-L16429
[jac]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L581-L775
[tate]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L909-L937
[cochains]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L1127-L1217
[complex]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L1218-L1295
[spec]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L1515-L1571
[lift]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L1600-L1721
[weights]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L1832-L1960
