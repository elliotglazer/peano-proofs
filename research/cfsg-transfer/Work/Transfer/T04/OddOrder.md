# Finite certificates for the Part I field arguments

## A minimum degree identity over the prime field

The [_Variable degrees_ argument](section.tex) and [T04 §12](../T04.md) use the minimum in `RepresentationTheory/MinimalLinearCover.lean` 159–182, 207–214 at `LocalAnalysis/UniquenessCase/PartOne/Section8/SuzukiCrossCharReduction.lean` 124–196. Here is a certificate for the universal lower bound which also works over arbitrary commutative coefficient rings of the same prime characteristic.

Let $H\ne1$ be perfect of order $h$, with given finite ground field $F$ of characteristic $\ell$. Split a regular flag over $k/F$ by [I.3.5](../../../OddOrder/03-characters.tex#L417-L500). Including $X^{h_{\ell'}}-1$ for the later abelian actions costs in all at most $(h_{\ell'})!h^h$ in relative degree. Record the matrix span rank $d^2$ on each simple factor of dimension $d$, as proved there. Write $I$ for the augmentation ideal. Then $I=I^2$, since $g\mapsto g-1\bmod I^2$ maps $H$ to an additive group and spans $I/I^2$. Thus some flag factor is nontrivial, since otherwise $I^h$ annihilates the regular module. Let $m$ be the least dimension among nontrivial factors. Perfection gives $m\ge2$.

Set $a=(m-1)^2+1$. In $\mathbb F_\ell H$ form the span $J$ of all evaluations on group elements of

$$
 \sum_{\pi\in S_a}\operatorname{sgn}(\pi)
 Y_0 X_{\pi(1)}Y_1\cdots X_{\pi(a)}Y_a .
$$

This is a two-sided ideal by the two end variables. The expression vanishes on matrices of degree $r<m$. Expand the $X_i$ in matrix units. Some two units coincide since $r^2<a$, and pairing permutations cancels the sum even in characteristic two. In particular $J\subseteq I$ by augmentation.

After extension to $k$, the image of $J$ on every nontrivial factor contains each matrix unit $E_{uv}$. Indeed choose $a$ distinct units $X_i=E_{b_i c_i}$, and take $Y_0=E_{u b_1}$, $Y_i=E_{c_i b_{i+1}}$ for $0<i<a$ and $Y_a=E_{c_a v}$. Only the identity permutation contributes. Multilinearity and the recorded ranks allow these evaluations. The images of the regular flag in $kH/kJ$ have only trivial nonzero factors since $kJ$ kills this quotient. Thus $I^h\subseteq kJ$ over $k$, by applying the action to the unit coset. Hence $I=kJ$ there. Equality descends by matrix rank.

Over the prime field one can consequently express every $g-1$ as a linear combination of the displayed evaluations, using $h$ rows and at most $h^{2a+1}$ columns of $a!$ signed terms each. Substitution proves triviality below $m$ without comparing the competing action's field with $k$. This gives $m\le\dim W$ for the original faithful action. Pullback gives the same lower bound on the image of a chosen least-degree factor. No assertion that this factor occurs in $W$ is needed.

## Integral induction and realization with small matrices

For `Milestones/BI_Brauer_characterization.lean` 13–21 and `CharacterTheory/Blocks/CharacterCriterion.lean` 30–55 take $h=|H|>1$, $h\mid g$, $O=\mathbb Z[\zeta_{4g}]$ and $E=\mathbb Q(\zeta_{4g})$. Use the elementary induction ideal $J$ in the $O$-character ring of [I.3.24](../../../OddOrder/03-characters.tex#L1359-L1498). The cyclic calculation there gives $h1_H\in J$. The following construction supplies the other Bézout inputs directly by coset counts.

For each prime $p\mid h$ and each class representative $x=yw$ with commuting $p'$-part $y$ and $p$-part $w$, put $C=\langle y\rangle$, $P\in\operatorname{Syl}_p(C_H(y))$, $D=C\times P$. Let $f_x\in J$ be induced from the inflation to $D$ of $|C|$ times the indicator of $y$ on $C$. This source is an $O$-combination of linear characters by the cyclic sum. Among cosets $sD$ with $s^{-1}ys=y$, left multiplication by $w$ permutes the cosets. Its fixed cosets are precisely those contributing at $x$, since $s^{-1}ws\in D$ implies $s^{-1}ws\in P$, and membership of $s^{-1}xs$ in $yP$ determines both primary parts. Each contributes $|C|$. Thus

$$
  0\le f_x(x)\le h,\qquad f_x(x)\equiv |C_H(y)|/|P|\ne0\pmod p .
$$

The product over these representatives of $f_x-f_x(x)1_H$ vanishes identically. Expanding modulo $J$ gives $u_p1_H\in J$ with $u_p=\prod_x f_x(x)\le h^h$ prime to $p$. Consequently $\gcd(h,(u_p)_{p\mid h})=1$, giving $1_H\in J$. Extract the coefficient of $1$ in the power basis in each irreducible coordinate after all products, as in I.3.24. This also recovers its stated coefficient bound by first reducing the resulting coefficients modulo $h$ and replacing the multiples of $h$ by the cyclic formula.

One can realize a chosen $\chi$ of degree $d$ over $E$ with intermediate modules of dimension at most $h$. Replace each elementary inducing column by its linear source as in [I.3.25](../../../OddOrder/03-characters.tex#L1509-L1586). Project the resulting coset modules by

$$
 e_\chi=(d/h)\sum_{x\in H}\chi(x^{-1})x\in E[H].
$$

This selects the $\chi$-summands after splitting by [I.3.15](../../../OddOrder/03-characters.tex#L974-L1046), by taking traces of the central scalar. The nonzero multiplicities have gcd one by integral induction. For a pair of multiplicities $b\ge c>0$ inject the second projected module into the first. Over the splitting field this is possible by multiplicity. Over $E$ use the intertwiner basis and the maximal-minor grid of I.3.25, at most $(h+1)^{h^2}$ trials. Passing to the quotient retains multiplicity $b-c$ and leaves only that type after splitting. Keep the second, discard zeros and iterate. Each step decreases the total multiplicity, initially at most $h^2 2^h$ by the elementary column count. At the end one module realizes $\chi$ absolutely. Thus the matrix dimensions in descent can be bounded independently of the signed induction coefficients.

## A cyclic summand on the original field in the odd-order proof

The [reduction](../transfer.tex) uses [I.11.2](../../../OddOrder/11-conclusion.tex#L9-L60) for `Assembly/Reduction.lean` 58–68. Inside the configuration argument [I.6](../../../OddOrder/06-configuration.tex#L587-L614) uses the fixed-space conclusion of [I.4, An operator moving a nilpotent group](../../../OddOrder/04-uniqueness.tex#L98-L223). [Quadratic action](../../../OddOrder/04-uniqueness.tex#L241-L264) needs the defining-characteristic conclusion. In fact in both cases the operator $x$ has a summand isomorphic to the regular module for $\langle x\rangle$ over the ground field.

Use exactly the hypotheses there. The moved minimal $r$-group $D$ has exponent $r$. For a field of size $s$ split the $r$-th roots and, if the characteristic differs from $q=|x|$, the $q$-th roots, at relative degree at most $rq$. In the abelian case an orbit of weight vectors gives a cyclic basis of length $q$. In the nonabelian case let $W$ of dimension $d$ be the irreducible with chosen nontrivial central weight, $d^2=|D/Z(D)|$. The subgroup over the maximal isotropic space acts through commuting operators on that weight space. In matching $W$ with its twist use the same subgroup on both modules, since their central weight is identical and each contains every extending weight. This requires no invariant choice of isotropic subspace.

Normalize the intertwiner $T$ by [I.3.10](../../../OddOrder/03-characters.tex#L705-L719) since $d$ is a power of $r\ne q$. A nonzero eigenmap of $f\mapsto xfT^{-1}$ embeds $W$ with $x$ acting by $\xi T$, $\xi^q=1$. As in I.4, conjugation permutes the endomorphism basis with one singleton and $(d^2-1)/q$ full cycles. Thus

$$
 \dim C_{\operatorname{End}(W)}(T)=1+(d^2-1)/q<d^2/(q-1).
$$

Indeed $q\mid(d-1)(d+1)$ and odd $d>1$ give $d>q-1$. Outside characteristic $q$, the sum of squared eigenspace dimensions forces every root to occur, unaffected by $\xi$. In characteristic $q$ write $N=T-1$, $N^q=0$. Split a longest chain of length $b$ starting at $v$ by the projection

$$
 z\longmapsto\sum_{i=0}^{b-1}\varphi(N^{b-1-i}z)N^iv ,
$$

where $\varphi$ takes value one on the last chain vector and zero on the others. This projection commutes with $N$ since $N^b=0$. Iterate on the kernel. If $n_i$ counts chains of length at least $i$, the centralizer dimension is $\sum_i n_i^2$ by counting maps between each pair of chains. If $n_q=0$ this is at least $d^2/(q-1)$ since $\sum n_i=d$. Thus a full chain occurs.

In both cases the minimal polynomial on the entire input is $X^q-1$, detected by rank $q$ of $1,x,\ldots,x^{q-1}$ on flattening matrices. This rank descends. In characteristic $q$ split a longest chain directly there. Otherwise factor $X^q-1$ over the original finite field. Take one nonzero vector from each distinct factor kernel and add them. Its annihilator is generated by $X^q-1$ by coprimality. Its translates form a regular basis and averaging splits the span. The two callers therefore need no descent of an auxiliary invariant subspace.
