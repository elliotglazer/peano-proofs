# The nonquadratic action one above equality

This note continues [T22, Proposition 22.4](../T22/Inactive.md). The proof concerns the particular class-two construction there. A general binary module inequality with an extra dimension of permissible displacement would be stronger than what we prove.

**Proposition I.** Under the hypotheses of T22, Proposition 22.4, including $p\ge5$, and using the catalogue calculations specified in [M1](Module.md) and below, one has

$$
                            E=\langle (\Omega_1 Z(T))^X\rangle\le U .
$$

Neither normality of the elementary group $B$ in $T/R$ nor a bound on $r_2(T/U)$ is needed.

## 1. Structure on the elementary group

Suppose $E\nleq U$. Use T22 §§1–5 throughout, in particular its groups $L,D=L\cap E,\ B=LR/R\cong L/D$ and $V=L/L'$, its alternating commutator pairing $\beta$ with values in $L'=Z(L)$, its negative element $e\in E$, and the hyperplane $E_0$ of positive elements. Put $m=\min\{j>0:2^j=\pm1\bmod p\}$. In this note $d=r_2(B)$, so $d\ge2m\ge4$. By T22

$$
 d_E(B)\le d+1,\quad [E_0,B]=L',\quad
 [E,B]=D,\quad [L',B]=1,\quad D\le E_0 .
\tag{1}
$$

The first displacement $b\mapsto[e,b]\bmod L'$ identifies $B$ with $D/L'$, since on $V$ the difference of $e$ has image and kernel both $D/L'$. Commuting once more gives a bilinear map

$$
                 \gamma:B\times B\longrightarrow L',
                  \qquad (b,c)\longmapsto [e,b,c].
$$

This uses arbitrary lifts in $L$, which act on $E$ through $B$. It is alternating since each operator in $B$ squares to one. Its values span $L'$ by (1), $[E_0,B,B]=1$ and the first displacement isomorphism. The pairing between $D/L'$ and $V/(D/L')$ is nonsingular in both variables by the two complementary totally isotropic spaces of T22, so $\gamma$ has zero radical.

We record three refinements suggested by the T22 pairing calculation.

* $m\mid d$.
* Every nonzero binary functional $\theta$ on $L'$ gives an alternating form $\theta\gamma$ of rank at least $2m$.
* $d_E(b)\le d-m+1<d$ for every $1\ne b\in B$.

Indeed, extend scalars to split $\langle a\rangle$ for the odd element in T22. Choose one weight $\lambda$ from every pair $\{\lambda,-\lambda\}$ on $V$. The sum of these weight spaces maps isomorphically to $V/(D/L')$ since $D/L'$ is the sum of the fixed graphs of $e$. On the chosen spaces $\gamma$ is the orthogonal sum of the forms

$$
                (v,w)\longmapsto \beta(v^e,w)
                          \qquad(v,w\in V_\lambda).
$$

The Frobenius action permutes the **pairs**, with orbits of length $m$, inducing the corresponding semilinear permutation of these summands of the quotient. Replacing a representative by its negative identifies the two versions by $e$, since $v$ and $v^e$ have the same image in the quotient. Thus dimensions and ranks of the scalar forms $\theta\gamma$ are constant on each orbit. At least one rank is positive by spanning, hence at least two by alternation. This proves the first two refinements.

For the third, the map $w\mapsto\gamma(w,b)$ has kernel of dimension at least $m$. In each summand it kills the component of $b$ in that summand by alternation and orthogonality, and some orbit of $m$ components is nonzero throughout for a nonzero binary $b$. By T22 §4 the action of every element of $E_0$ on $L$ is conjugation by a member of $D$. Thus $[E_0,b]=[D,b]=\gamma(B,b)$, and adjoining $e$ costs at most one more dimension. These arguments work for vector-valued commutator maps without choosing a nonsingular scalar combination.

## 2. No inversion centralizing a hyperplane

Write $\widehat Y$ for the image of $Y=X/R$ on $E$, $W=T/R$, $F=C/R$ and $Y_*=X/C$, with $C=\operatorname{core}_X(M)$ and $M=X\cap H$ as in N. The action kernel lies in $F$, so we identify $B,W$ with their images. For each hyperplane $B_1<B$,

$$
                [E,B_1,B_1]=L',\qquad C_E(B_1)\le E_0 .
\tag{2}
$$

Indeed otherwise some nonzero scalar form $\theta\gamma$ vanishes on $B_1\times B_1$ and has rank at most two, impossible. For the second assertion, every element in the coset $e E_0$ has nonzero displacement modulo $L'$ under any nonidentity $b\in B_1$ by the first displacement isomorphism.

Consequently there do not exist $b\in B$ and a nonidentity element $y\in\widehat Y$ of odd order such that $y^b=y^{-1}$ and $[y,B_1]=1$. For by (2), $y$ preserves both $C_E(B_1)$ and $L'\le C_E(B_1)$. On the latter and on their quotient $b$ acts trivially by (1). So $y$ must act trivially on both by inversion and odd order, and hence trivially on $C_E(B_1)$ by triangularity. The nonzero space $[E,y]$ is $B_1$-invariant and has no nonzero $y$-fixed vector, contradicting the fixed-vector property of $B_1$.

If $Y_*$ has an abelian minimal normal subgroup, the argument of [StrongSolvable §1](../../HighRank/large/StrongSolvable.md) through its (4) gives an odd normal subgroup of $Y$ whose Frattini quotient is the faithful irreducible affine space for $W$. Its image in $\widehat Y$ has the same quotient, since the kernel lies in $F$. On this odd elementary group choose any nontrivial sign of $B$ with kernel $B_1$. Lift a nonzero vector in that sign space to a $B_1$-fixed element by parity of the odd fibre. Take its difference under $b\in B\setminus B_1$. This yields just the forbidden odd element, inverted by $b$, centralizing $B_1$, and nonidentity by doubling on the quotient.

Otherwise apply [VisibleKernel §§1–3](../../HighRank/large/VisibleKernel.md). We spell out the only modified step. The image $\widehat F$ is nilpotent and in the Frattini subgroup by §1 there. If $B$ acts nontrivially on it, some Sylow Frattini quotient has a nontrivial sign, and the same parity-and-difference construction is impossible. Thus $B$ centralizes $\widehat F$, which suffices for §3 there. We obtain a unique minimal normal subgroup

$$
                        N=N_1\times\cdots\times N_s
$$

of $Y_*$, where the $N_i$ are isomorphic nonabelian simple groups, $Y_*=NW\le\operatorname{Aut}(N)$ and $W$ permutes the factors transitively. In $\widehat Y$ the lifts are commuting perfect central extensions by odd kernels, with their product the terminal derived subgroup and with $\widehat F$ its center.

## 3. How to use the ordinary strict costs

We use the catalogue input boundary of M1. There is no reliance on the assertion $d_E(B)\le d$ from the earlier applications. Every overgroup exclusion of [StrongEven §1](../../HighRank/large/StrongEven.md), and every rank exclusion in the original group using VisibleKernel §§4–6, applies unchanged. For every surviving factor use the given indexed witness for its preimage over $C$ in the proper group $X$. Use the catalogue transport of M1, including all fixed presentation checks on tag 3. The rank bound is $r_3(X)\le3$.

Here is the modification of the test of [StrongCosts §§1–4](../../HighRank/large/StrongCosts.md). In every row satisfying its strict inner displacement thresholds, an elementary group acting transitively on an orbit of factors has **one element** with fixed codimension greater than the rank of the induced elementary group, whenever that group is nontrivial. Indeed on $2^a$ factors the permutation kernel embeds into one automorphism group. A member inner and nontrivial there has the stated cost on all the factors simultaneously by §2 of that paper. In the absence of such a member, a nontrivial kernel embeds into the outer group, and the commutator estimate of §3 there supplies the cost of a member outer on every factor. With trivial kernel any nontrivial permutation exchanges pairs throughout. These are exactly the three numerical comparisons of §4 there.

Take a $B$-orbit with nontrivial induced action. If $B$ acts faithfully on its factors, the single element just obtained contradicts $d_E(b)<d$. If the kernel is nontrivial, it acts faithfully on the other factors. Its cost on $E$ is strictly greater than its rank by the ordinary orbit induction. On its fixed space the original orbit still has faithful perfect-factor actions modulo their centers, by the filtration of [StrongLine §1](../../HighRank/large/StrongLine.md). Its induced elementary action costs strictly more than its rank there, giving $d_E(B)\ge d+2$, also impossible.

This removes the following rows, in each case using their rank or overgroup exclusions first.

* [StrongOddA](../../HighRank/large/StrongOddA.md), [StrongOddForms](../../HighRank/large/StrongOddForms.md), and [StrongOddExceptional](../../HighRank/large/StrongOddExceptional.md). For the exceptional small symplectic comparison at five use the explicit involution with representative of square $-I$ of StrongOddForms §3 for a singleton orbit of large rank. This supplies exactly the single-element cost above.
* [StrongSporadic](../../HighRank/large/StrongSporadic.md), including the inner estimates on the four remaining indices $0,5,7,14$ of its table after the other exclusions.
* The Suzuki groups by the same orbit proof with the single-element bounds of StrongEven §2.

## 4. Alternating and odd projective lines

For alternating groups use [StrongAlternating §§1–3](../../HighRank/large/StrongAlternating.md). Degrees five and six pass to the line rows. The overgroup and ternary exclusions leave only a single factor in degree nine. There $B$ acts on nine letters and $d\ge4$ forces equality at four. Its action is the independent product on orbits of sizes two or four, with one fixed letter. Some member is a product of four transpositions and costs at least four by the nine-point affine plane calculation there, impossible.

In odd projective lines $N_i=\mathrm{PSL}_2(t)$ with $t\ge7$ use [StrongOddLine §§1–4](../../HighRank/large/StrongOddLine.md). There are at most two factors, and one factor alone has automorphism rank at most three, impossible. For $t\ge13$ the single-factor strict costs of §2 there work on each faithful projection. When $B$ preserves both factors, either projection has nontrivial kernel by $d\ge4$ and rank at most three. The two strict costs therefore add to at least $d+2$, as in §3. With an interchange $d\le4$, and for $t=13$ even $d\le3$. For $t\ge17$ the preserving subgroup has rank three and contains a simultaneous nonidentity projective linear involution on both sides. The independent inverted torus estimate there gives cost greater than four. The two stable overgroups exclude eleven.

At seven an interchange again gives $d\le3$. Otherwise $d=4$ and $B$ is the full product of its two elementary projections of rank two. Each contains a nonidentity inner involution. We verify a simultaneous cost of at least four. As shown in StrongOddLine §3 the stabilizer of each factor has a nonsquare component, and the perfect lifts are simple. On a factor the nonsquare operation and the square torus give all six nonzero translation weights. In the simple tensor lists of [StrongCosts §2](../../HighRank/large/StrongCosts.md) on either factor these weights occur as well. Indeed the list is invariant under the factor stabilizer by conjugation and uniqueness of the composition multiset, and has some nonzero weight by faithfulness. A translation of order seven is a product of three involutions. In determinant-one matrices the product of the translation with entries $(1,1;0,1)$ and the reversing matrix $(0,-1;1,0)$ has trace one and projective order three. This last element is inverted by the antidiagonal Weyl element in an eigenbasis over $\mathbf F_7$, since the discriminant is $-3=4$. It is thus a product of two involutions. By conjugacy of inner involutions each costs at least two on its tensor list by subadditivity. The tensor comparison gives the stated simultaneous cost.

At nine with common nontrivial central three, the common outer inversion character gives $d\le5$, or $d\le4$ with an interchange. A nontrivial inner member costs at least six by StrongOddLine §4, and without one the rank is at most two. With trivial central lifts an interchange costs at least four against $d\le4$. In the preserving case $d\le6$ and a simultaneous inner involution costs at least eight. If the inner intersection is supported on one side then $d\le3+1=4$ by the outer rank on the other side, whereas a nontrivial inner involution costs at least four. With trivial inner intersection $d\le2$. These are all the possibilities.

## 5. Even projective lines

For $q=2^f$, $f\ge2$, we again have at most two factors by VisibleKernel §4. Use [StrongLine §1](../../HighRank/large/StrongLine.md). The image on $E$ has trivial odd kernel over $Y_*$. Each factor has automorphism rank at most $f$, and a nonidentity translation costs at least $f$. With one factor some nontrivial translation occurs by $d\ge4$, impossible.

With an interchange $d\le f+1$ and the preserving subgroup embeds in either projection. As it has rank at least three it contains a simultaneous nonidentity translation, of cost at least $2f>d$. Suppose therefore that $B$ preserves both factors. Again any simultaneous nonidentity translation costs at least $2f\ge d$. The intersection $I=B\cap N$ has rank at least $d-2\ge2$ by the cyclic field groups. It must be supported on the first factor alone, after relabeling. The kernel of the second field projection embeds into the first automorphism group, since a pure translation on the second is forbidden. Thus $d\le f+1$. A member of $I$ costs at least $f$, so $d=f+1$ and $f\ge3$. The kernel just considered projects with full rank $f$ on the first factor, so acts there entirely by translations by $1+f/2<f$. It therefore equals $I$ and is a hyperplane.

An element outside $I$ induces a field involution with possible translation adjustment on the second factor. It inverts a nontrivial odd element of that factor by StrongLine §1, using the diagonal torus of order $2^{f/2}+1$ after removing the translation adjustment. The odd element centralizes $I$, contradicting §2.

## 6. The other even groups

The overgroup exclusions of StrongEven §1 leave the linear and unitary three-spaces and the symplectic four-space, over $q=2^f$ with $f\ge2$. The order-168 overlap was treated at seven. In the four-space only one factor is possible by StrongEven §3. The outer group has 2-rank at most one, so $B$ has a nontrivial inner element. The inner cost at least $3f$ against rank at most $3f$ is impossible by §1. For a single three-space the corresponding inner cost is at least $2f$ against rank at most $2f$, and the outer rank is at most two. These rank estimates include the outside involution cases of [EvenThree §§2–4](../../B6/EvenThree.md) and [EvenFour §4](../../B6/EvenFour.md).

There are at most two three-space factors. Use the bounds in StrongEven §4 for two factors. With an interchange $d\le1+2f$, and a nontrivial inner member must occur on both sides by $d\ge4$ and the outer rank at most two on a single projection. It costs at least $4f$, impossible. In the preserving case a simultaneous nonidentity inner member again costs at least $4f\ge d$. With no nontrivial inner member $d\le4$ and the only possible case is the linear row with both outer images of rank two, where some member active on both sides costs at least $2f\ge4$ by StrongEven §4, equation (2).

It remains that $I=B\cap N$ is nontrivial and supported just on the first factor. Write $h\le2$ for the outer rank on the second. The kernel of this outer action embeds in the first automorphism group, giving $d\le2f+h$. A nontrivial member of $I$ has cost at least $2f$, whence

$$
                     2f+m-1\le d\le2f+h\le2f+2 .
$$

If $d=2f+1$, then $m=2$ contrary to $m\mid d$. So $d=2f+2$, $h=2$ and the linear row is necessary. The kernel of the second outer action has full rank $2f$ in the first automorphism group, and hence is entirely inner there by EvenThree §3. Thus the kernel equals $I$.

On $E$ the group $I$ costs at least $2f+1$. Indeed equality at $2f$ would make the fixed space of every nonidentity element of $I$ the same. A graph component of the first factor stabilizer in $W$ interchanges the two rank-$2f$ elementary groups in the first upper Sylow, with nontrivial intersection. The fixed spaces would agree across the two groups, since they share an involution. Their displacements would land in the common fixed space, forcing commutation, impossible.

On $C_E(I)$ the second perfect lift still acts nontrivially by the fixed-space filtration. The induced elementary group $B/I$ has rank two with full field and graph projections on the second side. It costs more than two. Indeed the graph component on this space gives the inner bound $2f$ there by StrongEven §3, and each outside involution costs at least $f$ by a commutator with an upper Sylow member it moves. If $f=2$ and the joint cost were two, the field and graph generators would have exactly the same fixed space. A central upper translation moved by the field generator and fixed by the graph generator would preserve that space. The commutator with the field generator would then be a nonidentity inner involution costing at most two, impossible, precisely the last test of EvenThree §3. In this argument the upper translations and their conjugates are taken in the perfect lift on the second side. No assumption of a separately present pure field operation on the original module is needed.

Thus $d_E(B)\ge2f+1+3=d+2$, impossible. All catalogue cases have been excluded. This proves I. $\square$

The arithmetic operations beyond the indicated prior inputs are linear equations on the finite splitting field used in T22, hyperplane and orbit tests, and the matrix products at seven. The rank of a scalar alternating form is even by splitting off a nonsingular pair and proceeding on its perpendicular complement. This takes at most $d$ steps. The hyperplane argument only quantifies over subsets of $B$, and the normal subgroups, action images and lifts in §§2–6 are computed inside $X$ or its displayed finite images. See [the arithmetic and dependency record](Verification.md) for the common transfer boundary.
