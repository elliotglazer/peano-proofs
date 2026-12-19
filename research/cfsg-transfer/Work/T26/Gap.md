# A primitive displacement estimate for a single simple module

Use [N](Normalizer.md), the indexed calculations of [M1](Module.md), and the constituent calculations cited below. Write $Y=X/R$, $W=T/R$, $Y_*=X/C$ and $F=C/R$. Assume $r_3(X)\le3$ as in N. Let $D$ be a nontrivial simple binary $X$-module, so $R$ acts trivially and the kernel in $Y$ lies in $F$.

**Proposition G.** If an elementary $B\le W$ of rank $j>0$ satisfies

$$
                           d_D(B)<31j/30 ,
\tag{1}
$$

then either $\dim D\le8$ or the image of $O^2(X)$ on $D$ is a direct product of one or two groups $\mathrm{SL}_2(2^f)$ acting independently on their natural binary spaces, with $D$ the direct sum of those spaces. In the latter description $T$ permutes the summands transitively. If $j\ge31$ only this description is possible.

## 1. The small ranks

For $j\le30$, (1) gives the ordinary inequality $d_D(B)\le j$. Apply the primitive calculations of M1 at this single offender, with $D$ simple. In the affine case [StrongSolvable §§1–2](../../HighRank/large/StrongSolvable.md) gives at most two signed planes and a trivial summand for the odd subgroup. The latter vanishes by simplicity. In degree nine [StrongAlternating §§3–4](../../HighRank/large/StrongAlternating.md) gives the simple deleted eight-space as a submodule. The other retained row is a product of one or two even projective lines by [StrongLine §§1–2](../../HighRank/large/StrongLine.md) and [VisibleKernel §4](../../HighRank/large/VisibleKernel.md). A nontrivial single-factor projection gives an actual equality subgroup supported on that factor. The binary module there is natural modulo its fixed space or a deleted five-letter module with trivial complement. The transitivity of $W$ gives the same conclusion on every factor. The commuting-factor argument of StrongLine §3 applies before its use of largest subgroups. Equivalently, the sum of the moving submodules is invariant and exhausts $D$ by simplicity. Their fixed radicals sum to an invariant space fixed by all factors, hence vanish. We obtain either the two possible natural cases or dimension at most eight. The odd-generated image in the natural case is the product of the line groups by perfectness and the 2-group quotient.

## 2. The odd kernel at large rank

Assume $j\ge31$. If the primitive group has an abelian minimal normal subgroup, use the ordinary affine description through (4) of StrongSolvable §1. The odd normal subgroup in the action has a Frattini quotient on which $B$ acts faithfully. More generally consider a faithful action of $B$ on an odd nilpotent normal subgroup of the action image. Choose $j$ independent signs on the Sylow Frattini quotients by the Frattini kernel test. The number of independent signs taken at three is at most three. In the affine case this follows from VisibleKernel §4 applied to the original odd subgroup in $Y$ at three. For the image of $F$ use the same test on the original Sylow 3-subgroup in $F$. A subgroup of $B$ dual to the selected signs at three acts faithfully there. The rank of the Sylow subgroup itself lifts over $R$.

For the generator $b_i$ dual to a sign at $\ell$, lift a vector of the sign through the other generators' fixed points by parity, then take its difference under $b_i$. This produces a nonidentity element $y_i$ of $\ell$-power order inverted by $b_i$ and fixed by the other generators. The fixed space of those generators in $[D,y_i]$ is nonzero by the 2-group property. It has no $y_i$-fixed vector. By pairing inverse eigenvalues with their Frobenius translates, the cost of $b_i$ on it is at least one, and at least two for $\ell\ge5$. Indeed a reciprocal Frobenius set of nonidentity eigenvalues of odd prime-power order at $\ell\ge5$ has size at least four. As in StrongSolvable §2 the costs are independent modulo $C_D(B)$, by applying each $b_i-1$ separately to a relation. Thus

$$
                         d_D(B)\ge2j-3 ,
$$

impossible. This excludes the affine case.

In the nonabelian case [VisibleKernel §§1,3](../../HighRank/large/VisibleKernel.md) now apply, since $B$ cannot act faithfully on the image of $F$. Thus on the module we have commuting perfect odd central lifts of the simple factors of the socle $N$ of $Y_*$. These are the hypotheses for the catalogue and tensor tests below. The rank tests at three are, as in M1, taken on the original lifts.

## 3. The bounded-rank and Suzuki rows

Every strict numerical test of [StrongCosts](../../HighRank/large/StrongCosts.md) used in [Cubic §3](Cubic.md) actually supplies cost at least $31/30$ times the rank. Here are the comparisons. On one orbit of $2^a$ factors write $h,o$ for the bounds on automorphism and outer elementary ranks in that test. In the odd linear, unitary, symplectic, orthogonal, exceptional and four surviving sporadic rows they are at most eight, by the tables and bounds in the same cited calculations. With $a=0$, a strict integral inequality suffices. For $a\ge1$ and inner displacement bound $l>\max(h,2o)$, the respective three comparisons of StrongCosts §4 are

$$
  2^a l\ge \tfrac{31}{30}(h+a),\qquad
  2^{a-1} l\ge\tfrac{31}{30}(o+a)\quad(o\ge1),\qquad
  2^{a-1} l\ge\tfrac{31}{30}a .
$$

These follow from $2^a\ge a+1$, $l\ge h+1\ge3$ and $l\ge 2o+1$. The small symplectic exception at five uses $l=4$, $h\le5$, $o\le1$, still sufficient for all three when $a\ge1$. Its singleton comparison is the strict integral one proved there. For Suzuki factors use [StrongEven §2](../../HighRank/large/StrongEven.md), where on $2^a$ factors at field degree $f\ge3$ the costs are at least $2^{a+1} f$ against rank at most $f+a$ or, for pure interchange, $2^a f$ against rank $a$. In each of these arguments the numerical bound adds by the fixed-space induction of StrongCosts §4.

The remaining odd projective lines have at most two factors with automorphism rank at most three by [StrongOddLine §§1–2](../../HighRank/large/StrongOddLine.md). Alternating degrees outside five and six leave at most the one nine-letter factor of rank at most four by StrongAlternating §§1–3. These cannot reach $j\ge31$. All the independent rank and overgroup exclusions continue to apply, in particular StrongEven §1 and the sporadic presentation checks of M1.

## 4. The three- and four-spaces in even characteristic

Use StrongEven §§3–4. One factor is excluded exactly by [InactiveEven §2](../../HighRank/large/InactiveEven.md). This uses the Sylow geometry, inner displacement inequalities and (1), with no need of a normal subgroup of the point stabilizer. In particular, in the linear and symplectic cases of full inner rank bound $m=2f,3f$ respectively, a subgroup of rank greater than $30m/31$ shares a central involution with its graph conjugate. The two fixed-space comparison gives cost at least $5m/4$ by the noncommuting pair there.

Only the two three-space factors remain, of field degree $f$. Write $I=B\cap N$ in $Y_*$. Since the two outer ranks are at most two, $I$ has rank at least $j-5$ even allowing interchange. An interchange would give $j\le2f+1$ and an element of $I$ acting nontrivially on both sides of cost at least $4f$, impossible. So the factors are preserved.

If $I$ acts on both sides, one member is nontrivial in both, giving cost $4f$. Thus $j>120f/31$ while $j\le4f$. In particular $f\ge8$. Both projections have rank greater than $58f/31$, impossible for unitary factors or an outside action by StrongEven §3. Hence in both linear factors the projection is in one of the upper elementary groups of rank $2f$. The kernel on the other side has rank at least $j-2f>58f/31$. We detail a useful comparison at this threshold. For a subgroup of rank $u>3f/2$ inside one of the upper elementary groups, its intersection with the center of rank $f$ has rank $>f/2$. Its conjugate by a graph component in the factor stabilizer therefore shares a nonidentity central involution. The two elementary groups have elements outside that center which do not commute. As in InactiveEven §2, if the first subgroup has fixed codimension $c$, the two fixed spaces have codimension at most $c-2f$ in the common central involution's fixed space. Each ordered product of the two noncommuting differences has rank at most $2(c-2f)$. Their difference has rank at least $2f$ by the commutator bound. Thus $c\ge5f/2$.

Take the two single-factor kernels, of ranks $>58f/31$ each. Choose a member of $W$ stabilizing the factors and having graph component on the first. In $B$ and its conjugate the single-factor kernels on each side then have intersections with the Sylow center of rank $>f/2$. Thus $B$ and its conjugate share an involution nontrivial on both sides, of cost at least $4f$. Take a noncommuting pair on the first side as above, multiplying each by the same shared nonidentity central involution on the second side. Each of these two members now has cost at least $4f$, and their commutator has cost at least $2f$. The same ordered-products calculation gives $2f\le4(d_D(B)-4f)$, impossible by (1) and $j\le4f$.

If $I$ is supported on just the first side, $j\le2f+2$ by projecting to the second outer group, and $d_D(B)\ge2f$. Thus $f\ge15$. The rank of $I$ is at least $j-4>60f/31-4>3f/2$. The unitary case is impossible by its inner rank bound. On the linear side apply the single-factor comparison above to $I$, giving $d_D(B)\ge5f/2>31(2f+2)/30$, impossible.

## 5. The even lines

Use $q=2^f$, $f\ge2$. There are one or two factors by VisibleKernel §4, with trivial odd central kernels by its §3. Each elementary automorphism group has rank at most $f$, and one with nontrivial field projection has rank at most $f/2+1$ by StrongLine §1. Here $f\ge16$ since $j\ge31$, also in the interchange case where $j\le f+1$. That case is impossible by the simultaneous cost $2f$, since the preserving subgroup of rank at least thirty contains a simultaneous nonidentity translation.

We claim that $B$ contains a subgroup $J$ of translations supported on one factor with

$$
                r_2(J)>f/2,\qquad d_D(J)\le16f/15 .
\tag{2}
$$

For one factor a translation occurs, so $f<31j/30$ and the rank excludes any field projection. Take $J=B$. For two factors put $I=B\cap N$ of rank at least $j-2$. If a simultaneous nonidentity translation occurs we have $j>60f/31$ by cost $2f$. Both projections have rank greater than $29f/31$ and must be translations. The kernel on either factor has rank at least $j-f>29f/31$. Otherwise $I$ is supported on the first side, say, so $j\le f+1$ by projecting to the second field group, and $j>30f/31$ by a nonzero translation. Take $J=I$ of rank at least $j-2>f/2$ here. In either case take a subgroup supported on the first factor as just specified, with quotient acting faithfully on the other factor or, in the last case, enlarge to the kernel on the other factor. In the last case the first projection has rank at least $j-1$ because the kernel of the second field projection embeds there and has rank at least $j-1$. This excludes a field component on the first side. Hence the kernel on the second factor is still made of translations. The fixed-space filtration and StrongLine §1 give

$$
 d_D(J)\le d_D(B)-r_2(B/J)
            <r_2(J)+j/30\le f+f/15 ,
$$

as asserted.

Restrict $D$ to the corresponding simple factor. The restriction is semisimple. Indeed the sum of simple submodules on the normal product is nonzero and invariant under $X$, and on each such submodule use the same argument for an individual normal factor of the product. The absolute constituents and descent of [InactiveLinear §4](../../HighRank/large/InactiveLinear.md) now apply to (2). An orbit of tensor types with $u>0$ twisting digits and Frobenius orbit length $a$ costs at least $a2^{u-1}$ at each nonzero translation. Writing $l=f/a\mid u$, this is at least $4f/3$ for $u\ge2$ except possibly $u=l=2$. In that case the two digits are separated by $f/2$ and $|J|>2^{f/2}$ gives common fixed codimension at least $3f/2$ on the orbit by the mixed-coordinate polynomial test there. Thus the restriction consists of one natural orbit and trivial modules. The natural orbit over the binary field is the natural $2f$-space, by the commuting-field descent in the same calculation or the unique reduced-echelon descent of intertwiners.

Consequently the moving space of the factor is its natural binary plane, and all other factors centralize it by perfectness and the scalar commuting ring. Transitivity gives the same conclusion on each factor. Their sum is direct by the independent actions, and is all of $D$ by simplicity. The image of $O^2(X)$ is their product since they are perfect and the quotient is a 2-group. This completes G. $\square$

The numerical argument uses the same catalogue witnesses as M1, with no simple-section calls outside $X<G$. The extra comparisons are integer inequalities after clearing denominators. The tensor type sets and all finite field operations are bounded as in InactiveLinear and the project transfer lemmas.
