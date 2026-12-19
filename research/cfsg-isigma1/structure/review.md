# Adversarial review of CF-H and CF-K

The reviewed drafts are [CF-H](../editor/04-integral-closure.md) at SHA-256 `87928be9acc438c4c2730c4bafccaf33ba01d63ffa26818d91ba96a9aa2f0560` and [CF-K](../editor/02-compactness.md) at `7381096b0972fcfac8f0642c43dc57d1cdfed2cd55465366316168c663fb8f0b`. The comments below concern the paper reductions. They do not constitute formal verification.

**Finding.** H1–H5 work for the stated finite list of explicitly supplied coordinate maps. I found no defect in the cumulative-count proof. I would tighten the handling of rank zero in the uniform tree, make the homogenization witness explicit, and state exactly which ideal quantifiers survive the arithmetic translation. K1–K4 also work at their stated positive-score interfaces. The field, index-set and normalization qualifications below matter.

## H1. Tests of the counting proof

The invariant must include $\deg P\le k$ and the equality of $P(t)$ with the **remaining** count for every $t\ge A$, counting all smaller cells as well. At a fixed stage let $m$ be the number of marked cells of dimension $k$ and put
$$
 Q(t)=P(t)-\sum_{\rm marked}B_b(t).
$$
The test point has total degree $|b|+kT$, which may greatly exceed $T$. That is harmless. All cell points of degree at most $T$ lie componentwise below this point. Thus $Q(T)\ge0$. Since $T$ is **strictly above** the sign threshold for this very sublist, either $Q=0$ or its leading coefficient is positive. In particular $[t^k]P\ge m/k!$. Without the degree invariant this last inference need not hold.

Suppose one marked cell has a missing point $b+u$. For each unmarked cell use $T$ and for this cell use $R=1+\max_{j\in J}u_j$. For all sufficiently large $t$, counting by a union bound gives
$$
 P(t)\le \sum_{\rm other\ marks}B_b(t)
 + (kT\,n_{\rm unmarked}+kR+n_{\rm smaller})(t+1)^{k-1}.
$$
Indeed a surviving point with no small increment would dominate a missing point. The difference of the left and right sides has coefficient at least $1/k!$ in degree $k$. One evaluation beyond its sign threshold contradicts the bound. Using the same bound with all marked cells retained and the $kR$ term removed proves $[t^k]P=m/k!$. Thus subtraction reduces the degree. This works with $m=0$, $k=1$, and the zero polynomial. The sign threshold for the contradiction may depend on the missing point. It never enters the output bound.

Raising $A$ only to include the **old** bases is enough after a split. Only the removed full cells need their eventual formulas. The shifted surviving cells are counted by exact disjoint union even before their own base degrees. At $k=0$ the bound independent of membership should include **all** remaining singleton bases, or explicitly branch on both accept and reject. To bound a coordinate by truncation, take $B$ strictly greater than every recorded base coordinate, since equality with a fixed coordinate must also be preserved. The all-empty union and $r=0$ give no difficulty.

A mechanical check used every antichain $A\subseteq\{0,\ldots,4\}^2$ as a set of minimal exclusions. Choosing $j$ distinct first coordinates increasingly and $j$ second coordinates decreasingly gives all 252 cases. For reproducibility, compute $2P$ by inclusion-exclusion with summands $(-1)^{|L|}(t-|{\vee L}|+1)(t-|{\vee L}|+2)$ over $L\subseteq A$, using the zero vector for the empty join. Set $A_0$ to the largest join degree and $C$ to the sum of absolute coefficients of $2P$. I used $T=2+\max(A_0,C+6)$ for the plane and $T'=2+\max(A_0,2T,C+4\sum_{h<T}(T+h))$ for the rays. These crude thresholds dominate the relevant sublist tests. For a nonempty antichain test the two rays with bases $(T,h)$ and $(h,T)$ for each $h<T$. All 11,756 ray tests agreed with direct fullness by the excluded vectors. The degree-two and degree-one mark counts agreed with the predicted leading coefficients. This small check tests the cumulative convention, with the general proof supplied above.

## H2. Rank reduction without a hidden recursion

Let $C$ be the chosen independent columns and $C_R$ their selected square row minor. For any input column $u$ one has the polynomial identity
$$
 \delta u=C\operatorname{adj}(C_R)u_R.
$$
On selected rows this is the adjugate identity. Other rows follow by the vanishing of the bordered minors. Thus projection is injective on the image by cancellation of $\delta$. The free contribution on unselected rows is an equality of counts, requiring no direct-sum splitting of the original quotient. For a check, take shifts $(0,1)$ and one column $(x,1)$ in two variables. Selecting the first row gives $\binom{t+1}{2}+(t+1)=\binom{t+2}{2}$ for $t\ge1$. Selecting the second row gives the right side directly.

The finite-field enlargement cannot be omitted. For example $xy(x+y)$ is nonzero yet vanishes at every point of $\mathbf F_2^2$. The stated enlargement suffices. The monic coordinate change preserves weighted degrees because all entries of each minor product have the same total degree. When multiplying a projected column by $X_r^j$ the new column degree is $d_i+j$ and the row shifts are $s_h+u$ for $0\le u<e$. Reduction decreases the last-variable exponent at each cancellation. Cumulative counts over a fixed base field and its extension agree at each supplied $t$ by coefficient matrix rank. These observations justify a single iterative pass, carrying the sum of free contributions and the maximum starting threshold.

## H3. The elimination witness

For fixed degree the possible leading positions of nonzero combinations are exactly the pivot positions of the echelon basis. A homogeneous generator list describes all homogeneous pieces by taking the component in that degree of any supplied representation. Even for a nonhomogeneous element its leading monomial is the leading monomial of the corresponding homogeneous piece. Lexicographic cancellation inside a single degree therefore suffices.

The affine-to-homogeneous implication has an explicit witness. Write $M=\max(1,\deg f_i)$ after replacing negative powers by inverse variables. For a kernel polynomial $F(X)$ of degree $d$, telescope each monomial by replacing the $X_i$ factors one at a time by $f_i$. Every product of a multiplier with a graph relation has degree at most $Md$. Reduce the resulting parameter polynomial by removing pairs $z_jz'_j$ via $z_jz'_j-1$. This never increases degree. The final Laurent normal form vanishes coefficientwise. Homogenizing this explicit sum to degree $Md$ proves
$$
 h^{Md-d}F^{\rm hom}\in J_{\rm graph}^{\rm hom}
$$
where the ideal on the right is generated by the individually homogenized displayed relations. The left side lies in the retained variables. This avoids a search for saturation powers or arbitrary ideal-membership certificates. The zero polynomial needs no witness.

## H4. Integer contraction

The crucial integer object is the entire lattice in each degree. The two primitive columns $x+2y,x-2y$ span the rational space of linear forms but recover only $x$ modulo two. Simply clearing denominators of an arbitrary rational generating list fails this example. The draft avoids the problem by taking the kernel of integral equations for the rational space. Each nontrivial row reduction discards one coordinate of a unimodular basis in the previous direct summand. Keeping the discarded coordinates also gives explicit coordinates in the ambient lattice.

Consequently every reduced degree space has the prescribed dimension. The degree spaces are closed under multiplication by variables since the rational spaces are, and integer multiplication preserves integrality. The H1 bound is independent of $p$ and requires **no prior generator list** for these reductions. For degree $t$ the span of monomial multiples must be tested in the rank-$l$ basis of $L_t$. Full rank modulo $p$ in that basis follows from injectivity of its reduction into the ambient space. A nonzero maximal minor bounds every prime needing consideration. If their gcd were greater than one, a least nontrivial divisor of that gcd would be a prime witnessing failure. The adjugate and Bézout step therefore gives explicit integral representations, including coefficients for later Hopf checks. The rank-zero exception is essential.

Setting $h=1$ contracts the correct ideal because the power of $h$ from H3 multiplies the **integral** homogenized input. This does not require the rational elimination multipliers to be integral. Reduction of this kernel at $p$ and recomputation after reducing the maps are different tasks.


## H5. Terminal words, Hopf ideals and scope

The independence proof correctly cancels in the parameter domain **before** specializing the last letter. Factoring out the smallest last-variable power leaves a nonzero formal constant coefficient in that variable. The counting contradiction uses $(lDN+1)^r\le(lD+1)^rN^r<N^{r+1}$ when $l=r+1$. The number of variables here is the fixed target count for this input, independent of the successively larger parameter lists. Each single-letter extension is tested by polynomial identity. The additive homomorphism $t\mapsto I+(t^p-t)E_{12}$ in characteristic $p$ is trivial on all prime-field points but has a nonzero parameter polynomial. A test on those points would give a false kernel.

At termination a generator test extends to every identity by the H3 division and graph representation. Reading a supplied word backwards preserves membership in the terminal kernel coefficient by coefficient. In the integral case an integral Laurent polynomial vanishing rationally has all coefficients zero. The comultiplication argument can be checked directly in the two variable blocks. If $a_i(Y)=\sum_j c_{ji}A_j(Y)$, write
$$
 \sum_i a_i(X)b_i(X')
 =\sum_i\Big(a_i(X)-\sum_jc_{ji}A_j(X)\Big)b_i(X')
 +\sum_j A_j(X)\sum_i c_{ji}b_i(X').
$$
The parentheses vanish on $Y$. The last coefficient polynomials vanish on $Y$ by independence in the first parameter block and comparison of coefficients in the second. The column operations must retain the **unsaturated** image lattice here, unlike H4. For instance $2t,4t$ generate the lattice with basis $2t$, and the rational basis $t$ would have no integral lift from their span. The displayed calculation avoids any assumption about tensoring two arbitrary quotient injections. Coordinate-ring relations, including each reciprocal determinant equation, have to remain among the ambient defining relations.

There is a useful strengthening of the finite-generator comparison. For any fixed competitor $J$ with a $\Sigma^0_1$ membership predicate, assume that it satisfies the ideal and Hopf laws with finite algebraic decompositions and is killed by the input letters. Then
$$
 \forall f,w\ \big(J(f)\ \land\ |w|\le n\ \Longrightarrow\ f(w)=0\big)
$$
is $\Pi^0_1$ because word evaluation is a primitive recursive polynomial test. Induction on $n$ uses the counit at zero, the antipode for reversed letters, and a supplied coproduct decomposition at each successor. Thus $J$ lies in the terminal kernel. This is a proof schema, with no quantifier over arbitrary ideals. In ordinary algebra the same elementwise argument applies to any competitor, matching [the common-kernel universal property](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/AlgebraicGroup/HopfIdeal/CommonKernel/Basic.lean#L68-L92).

One boundary is genuine. [The toral definition](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/UniversalEnveloping/Kostant/RootSubgroup/Scheme/ToralClosure/Basic.lean#L64-L95) requires a finite torus index but leaves the root-map index type arbitrary. The H5 **algorithm** requires finite input lists or another effective stopping test. For an infinite primitive recursive enumeration use a zero additive root map until a specified machine has halted by the current stage, and the ordinary root map after that. An algorithm returning finite generators for all such families would decide halting by testing whether every returned generator vanishes on the ordinary root map. This is not an objection for finite lists of numbered roots. [The F4 file](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/PrimeField/Carrier.lean#L15-L36) expressly distinguishes the two special-fiber constructions. Neither the comparison for all group schemes nor a formula for the action on all special-fiber points follows from the algorithm alone.

## Uniformity in IΣ₁

* Use a fixed primitive recursive verifier for each count or membership problem, or a fixed parameterized family. No single primitive recursive universal evaluator for codes of primitive recursive programs is available. H1’s branch bound does not require such an evaluator. H3 and H4 use concrete uniform matrix tests.
* In H1 each step of the hypothetical tree computes a finite next list from the current list. Iterate this operation $r+1$ times. Explicitly retain all singleton bounds at the last level. For the actual tree the universal count invariant includes the degree restriction. Induction on universal primitive recursive assertions is available by running the existential failure predicate backwards from any proposed counterexample.
* H2 iterates on the variable count. H3 uses those two completed procedures, then bounded matrix reductions. H4 calls H1 on the common polynomial and threshold, followed by finite integer linear algebra. H5 iterates the previously defined field procedure at most $r+1$ times including its stopping test, then invokes the integral procedure once if needed. No higher-level procedure calls itself recursively on a larger input at lower rank.
* This argument consumes the eventual polynomial and a valid starting threshold, computed from given homogeneous generators in H2. It does not give such data for a sequence of progressively supplied equations. There is no conflict with [the unrestricted chain obstruction](../editor/01-closed-chains.md).

## CF-K. Compactness and thresholds

The nearest-point calculation and strict-drop support argument in K1 are sound. The projection parameters are indexed $1,\ldots,j$, with barycentric coordinate $\mu_0=1-\sum_{i=1}^j t_i$ also included when testing for a negative coordinate. For a selected convex combination $p$, the finite certificate consists of its coefficients, $(s-p,p)\ge0$ for every input $s$, and the norm calculation. If $p=0$ it certifies absence of a positive score. It need not certify a maximum of zero on the unit sphere. For $S=\{-1,1\}$ in dimension one the maximum is $-1$. Squaring the comparison $m(v)\le(p,v)$ must be restricted to positive scores, as in the draft.

At a frame $g$ put $D_g=(p_g,p_g)$. For $D=\max D_g>0$, any $v$ of squared norm $D$ with score at least $D$ satisfies
$$
 D^2\le(p_g,v)^2\le D_gD\le D^2 .
$$
Equality and the positive sign give $v=p_g$. Thus all candidate optimizer pairs can actually be listed, one per maximizing frame. For [the normalizer step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/BorelTits/Kempf.lean#L106-L141), the transported second frame is $(g_1b_1)n(w)=g_2b_2^{-1}$. This verifies the order of products and the sign of the Weyl action. In the [triangular and graded-kernel conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/BorelTits/WeightedMatrix.lean#L543-L563) one can use the unnormalized shift $D$.

The [filtration theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootWeightOptimalFiltration.lean#L277-L307) uses unit-length directions. A raw optimizer with squared norm $D$ must have its direction, shift and breakpoints divided by $\sqrt D$ to recover that convention. For example $S=\{(1,1)\}$ gives raw score 2 and normalized score $\sqrt2$. The raw filtration at threshold $c\sqrt D$ gives the normalized filtration at $c$. For testing a shift inclusion $aF(c)\subseteq F(c+u)$ it suffices to test source breakpoints. In a gap, passing to its upper endpoint leaves the source unchanged and only shrinks the target. Equality of two filtrations is tested at the union of the two breakpoint lists, with zero above the last. This handles ties. The uniqueness clause for an arbitrary proposed filtration follows by evaluating it at one maximizing pair, as in [the caller](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootWeightOptimalParabolic.lean#L366-L377).

For semilinear transport, check the finite permutation of weights and preservation of their pairwise Gram products. A linear relation is preserved because the image combination has the same squared norm zero. Hence the permutation induces an isometry of the rational span. It can be extended by the identity on its orthogonal complement if needed. The [conjugation rule](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootWeightOptimalFiltration.lean#L146-L155) also requires the indicated transport of weight spaces and of group frames. A permutation alone does not determine a Bruhat representative. Keep the actual finite group element together with its weight permutation for each decomposition used. The [ordinary Gram matrix](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/WeylSpace.lean#L46-L61) and [twist-fixed equations](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootWeightFiltrationSpace.lean#L268-L289) support the asserted rational calculation. An arbitrary upper-semicontinuous score, arbitrary compact domain or arbitrary nonarithmetic dominant region remains outside this replacement.
