# Odd zeta values and $\pi$ with $\Sigma_1$ induction

Feasibility assessment, 19 December 2026. The most economical route appears to retain the quantitative statement of the existing manuscript. The work is concentrated in a comparison for one fixed base point, with a variable number of word factors. A fresh proof of the full Schanuel argument would greatly increase the scope.

I use **O** for [the odd-zeta paper](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/oddzeta.tex), **S** for [Primitive Recursive Schanuel with restricted induction](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel-isigma1.tex), and **E** for [the companion on ERH](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex). The comparisons below refer to the TeX line numbers at this revision. The [earlier uniformity study](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/odd-zeta/proof/checks/uniformity.md) treats PA. Its use of arbitrary arithmetically defined sets in OZ-U1 and OZ-U6 needs replacement. The [weak-arithmetic review](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/verification/induction.md) documents the corrections incorporated in S, including the anchor restrictions.

## The precise assertion

O, Theorem 1.1 (113–174, 1541–1629), takes arbitrary $k\ge0$ and a nonzero integral polynomial $P_0$ in $k+1$ variables. Normalize the coefficient list first by summing repeated terms, dropping zero coefficients and ordering by exponent tuple. Write $J=\{3,5,\ldots,2k+1\}$, $L=\sum|c_\alpha|$, $D=\max(1,\deg P_0)$,
$$
 a_n=(2^n-2)n!,\quad a=4\prod_{n\in J} a_n^2,\quad
 H=\max\{100(2k+3)^2,2D,1+\lceil\log_2((4a)^D L^2)\rceil\}.
$$
Define $F_1(x)=2^x$ and $F_{j+1}(x)=F_j^{[x]}(1)$, the $x$-fold iterate. Set $X=\max(10F_2(6),H)$, $K=2^{F_9(X)}$, $M=2^{10K^2}$. The universal sentence is
$$
 2^{3K^2}
 \left|P_0\left(4\sum_{j=0}^{M-1}\frac{(-1)^j}{2j+1},
        \left(\sum_{j=1}^M j^{-n}\right)_{n\in J}\right)\right|\ge1 .
$$
The validity test is an antecedent. With positive denominators, one can forbid a computation trace failing the cross-multiplied inequality. This is first-order $\Pi^0_1$. All nine levels are fixed primitive recursive definitions and $I\Sigma_1$ proves totality of these computations. For the ordinary values the conclusion is $|P_0(\pi,(\zeta(n)))|>2^{-3K^2-1}$. The Gregory error is at most $4/(2M+1)$ and the zeta tail is at most $1/(2M^2)$ uniformly. Replacing one factor at a time in each monomial bounds the total error by $LD4^D/M$. Thus the arithmetic target already gives the qualitative assertion for every finite tuple, including gaps between the chosen indices. Denominators of rational coefficients may be cleared.

## A proof route without induction on the dimension

Use $T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. E, Proposition 2.1 (197–218) and Appendix A, gives first-order $\Pi^0_2$ conservation over $I\Sigma_1$. S 237–250 explains the joint finite sign tables and uniformly prepared closed diagrams. Work externally with a countably saturated elementary extension of a putative countermodel of $T$.

**The large-input case.** Suppose $X$ is nonstandard. Put
$$
 I=\bigcup_{j\ {\rm standard}}[0,F_8^{[j]}(X)] .
$$
The large parameter called $k$ in S is **$K$** here. We have $F_8^{[\lfloor X/2\rfloor]}(1)>X$, and the number of remaining iterations exceeds every standard integer. Thus $\log K>I$ by S 453–487, including the factor $\log 2$. In particular $O_I(1)$ denotes an internal bound in $I$, and $o_I(1)$ is smaller in modulus than every positive reciprocal from $I$. Keep all sums of errors uniform before multiplying by any count in $I$. S 489–538 is essential for the passage from errors at individual entries to errors on internally long lists.

All of $h=k+1$, $d=(2k+1)H$, the weighted monomial count $q_*\le(d+1)^h$, $m=10^6 d q_*$, and the ambient rank bound $q_*2^{2d(m+1)}$ belong to $I$. So do the explicit coefficient, chart and jet bounds in O 1293–1359. The fixed number $b_3$ in O 1263–1289 is standard even though enormous, so $F_8^{[b_3]}(X)\in I$. This is enough growth room for the arithmetic argument. Invoking S, Theorem 1.1 about exponential tuples, would leave the zeta comparison unproved. The required input is its intermediate word and measurement argument. The zero-dimensional chart avoids S's separated-sheet argument, induction on dimension, and unspecified constant in its final theorem.

**The small-input case.** If $X$ is standard, then $H,k,D,L$ are standard. After normalization, even when a sparse input had nonstandard length, its distinct tuples lie in a standard finite box and have bounded coefficients. Thus its canonical polynomial is standard, and so are $K,M$ and the rational computation. To retain the exact cutoff, take ordinary truth of this numerical inequality from the ordinary argument of O §§5–7. This is an external mathematical use on standard data, as in S 21013–21043. There is no internal assertion of PA soundness. A manuscript should identify the dependence on O's ordinary estimates here.

There is a useful independent variant. Allow $X=\max(c,H)$ for some standard positive $c$. If every choice of $c$ failed to give a proof in $T$, compactness applied to a parameter $X\ge H$ exceeding all standard integers and a failing instance would give a counterexample in the large-input case. For each finite fragment one uses a countermodel with $c$ larger than its lower bounds. Thus the large-input argument alone would give one standard cutoff, and conservation would give the uniform result in $I\Sigma_1$. This variant gives algebraic independence without deciding the old constant. Externally, an exhaustive search through pairs of numerals $c$ and proofs would then terminate. Compactness itself supplies no numerical upper bound on $c$.

## Where the transfer requires proof

### Loop comparison and conjugate markings

Use O 218–357 and the two-letter equation at the ordinary point $-1$. The change of variable $z\mapsto-z$ places the point at $1$ in S. For a simultaneous cutoff in orders $j\le m$ and desired error $2^{-r}$ the circle and the omitted integral at $\epsilon=e^{-A}$ are bounded together by
$$
 (16\cdot2^m+m+1)e^{-A} A^m .
$$
Take $A\ge8$ strictly above $(16\cdot2^m+m+1)(m+1)!\,2^r$ and use the exponential term of degree $m+1$. The geometric-series integral remainder is at most $(b+1)^{-j-1}$ after $b$ terms. Finite jets and subdivisions in S 15992–16012 therefore suffice to read all requested coefficients in one list. The factor $2^n n!$ is applied **before** residue reduction. A signed exponential $e^{as}$ contributes the integer $(2a-1)^n$ to the centered moment.

The arithmetic comparison uses the ordered frames in O 443–483. S, Proposition 20.2 and §20.3 (15182–15392), already treats variable permutation covers, algebraic component indicators and pointed identifications. For the additional cover $r^N=z,\ t^N=1-r$, $N=2^q$, there is a direct finite way of avoiding a universal primitivity test over arbitrary algebraic idempotents.

* Form the ordered-frame summand for the word and radical covers using the complements of the separability idempotents. The base fiber has size $a!b!$ for cover degrees $a,b$. Find the $u$ orbits of the two meridians by finite graph search. Obtain their indicators by S 15273–15286. Verify algebraically that the $u$ nonzero idempotents are orthogonal and sum to one.
* After conjugation the pointed word identification and the rational equations of the radical cover give the same number $u$ of orbits. Each conjugate idempotent has nonempty support on the base fiber. Indeed the trace of multiplication by a nonzero idempotent over the fraction field is its positive integer rank, by splitting kernel and image. The same trace in the localized polynomial ring is therefore that constant and remains positive on specialization. Its support is a union of meridian orbits by uniqueness of continuation of the two values zero and one. The $u$ disjoint supports consequently each occupy one orbit.
* A word of length below $a!b!$ now realizes both transported frames. The same argument applies to every required pair of frames by induction on numerical certificates. No induction over assertions about arbitrary field extensions is needed. The ordered-frame degree can exceed $I$ and belongs solely to the inner fixed data.

One should check this argument at the **largest** prescribed dyadic width, retain both signs in the moment recursion and reduce with the Smith allowances of S 15358–15367. In O 485–535 the coefficient shift is indexed by the arrival point. The principal roots at successive widths obey $(R^{\rm high}_jR^{\rm high}_{j+N})^2=R^{\rm low}_j$. This gives compatible lower moments by integer induction, including the short final grade.

### A flag in the full tensor space

This is the most important check. S 17653–17666 states the comparison for multiplicative templates. O requires $q_*$ copies of the full tensor of $2d$ word spaces before taking the moment quotient. S, Proposition 23.1, cannot simply be cited with a changed template. One must specialize its proof. The first decisive test is to derive the comparison for the rational line of O 820–923 from S 14648–14900, 15956–16036, 16242–16282 and 17790–17967.

Take loss $\ell=m-1$, length $m>\ell$ in each factor, and use separate slopes for both moving ends. For $A=2^{2m+1}-1$ and $J_0=8(2d+1)A^2$, S, Lemma 19.1 and Proposition 19.2, supplies the rectangular rank test and the order bound. The precision $D_0=m(J_0+1)+1$ leaves $D_0-mJ_0=m+1$ digits. The divisibility tests have length $D_0+m$. They are on the original input slots, with no differentiation of a retained error. The augmentations to one unit force the scalar to be common to all summands. Since the lifted vector $\widetilde Q$ is constant, all positive derivatives vanish. This gives the inclusion of the requested line at $m-d$ and the reverse inclusion at $1-d$. Clip above $m-d$ and add the full space through $-d$. The graph must specialize **before** the final projection. O 556–645 gives the central homogeneous moment quotient and the lattice index $I_0\le(m!)^{2dq_*}$. The reference degree of $T^\alpha Z^b$ after removing the twist is $\alpha$, distinct from its weighted degree.

The pre-specialization instructions are a graph on actual word seeds. S 16022–16036 constructs the shear on those seeds. Its analytic slope uses the individual word cover. Only after the disk argument in S 17882–17933 should one take the new subspace and kernel. Their rational bases, the two inverse bounds for the comparison in scaled norms, and the scalar target must satisfy the simultaneous-frame hypotheses of S 13772–13795 and 14210–14378. The two-stage flattening in S 17935–17950 permits the final row images by including cold targets from the start. The Maxwell estimates of S 9324–9558 and O Appendix A use localization when claiming exact identities and only the upper bound on the entire locus.

### Packet width and count

Let $\lambda=1/200$, $\tau_0=\lambda/(10q_*^2)$ and $w=\lfloor\tau_0 F_9(X)\rfloor$. The small initial field $E$ has degree $e\in I$. O 656–784 provides $q_*$ rows and a determinant valuation bound $v_*\in I$, so $w>v_*$. Its translation argument starts over $\mathbb Q$ before passing to the subgroup fixing $E$. The index loss is at most $e$, including when $E$ already contains a fourth root of two. Empty translation lists give the same cyclotomic interpolation for $k=0$.

The embedding law at a point is S, Theorem 4.2, the last sentence of Lemma 5.1 and Lemma 5.3. All lifts of the initial packets must be retained. Because $h\tau_0\le\lambda/10$, packet mass is at least $(e2^{wh})^{-1}\ge K^{-\lambda/5}$. The call budget $O_I((1+\log K)^2)$ therefore fits $\delta K^{1-8\lambda}$. With $\alpha'=1-6\lambda$ and $\gamma=1-4\lambda$, the interval for $\beta$ in S 17696–17700 has all the required positive gaps. Enlarge the band first. A radius $B_0\in I$ needs at most $10(B_0+1)/\tau_0$ grades. The row tests with their cold anchors have $O_I(1)$ generators and log order $O_I(\log K)$ at multiplicity one, as required by S 16242–16262. A single simultaneous choice covers the $q_*+1$ packets, every row and every grade. Including the full ordered-frame degree in the packet denominator, or making a new sampling choice for each grade, would lose this argument.

As a check on sufficiency, O 1183–1252 needs only S's large-band size, active stability and the two image inequalities (14210–14296, 14400–14467). The index costs and the sum of kernel costs are bounded by
$$
 \frac{2g(v_*+\log_2 I_0)\log 2+2\log I_0}{\log K}=o_I(1)
$$
for $g$ grades. One must multiply the row determinant by the actual lattice basis determinant before using this bound. The active perturbation at the destination is at most $e^{-K^2/2}$, below every required $e^{-CK}$ for $C\in I$. After cancellation of $2B_0q_*$ the contradiction is $10^4 d q_*\le64d q_*+o_I(1)$. This checks the scale and the dependence on every input parameter.

## Assessment and effort

The transfer looks **moderate** relative to the existing weak-arithmetic papers. I found no growth obstruction for the uniform assertion, even at the old explicit scale. The main unresolved verification task is to write the full-word version of the one-point comparison and check all its analytic and arithmetic interfaces together. The graph construction, support count and budget above give concrete tests for it. A proof that quotes only the exponential-graph conclusion, or assumes all PA-definable sets remain available in a weak model, would leave a gap.

Allow roughly **one to two focused researcher-days** for a first bridge draft, **three to six total** for an informal argument including a second reading, a source concordance and checks of the corrected disk, frame and packet steps. This estimate assumes the common weak-arithmetic machinery survives scrutiny. If one has to repair a simultaneous-selection or disk argument inside S, allow an additional one to three weeks with substantial uncertainty. These estimates do not cover an independent reconstruction of S and E or formal verification. The coefficient-sensitive and fixed-height tower supplements impose sharper targets and are outside this estimate.
