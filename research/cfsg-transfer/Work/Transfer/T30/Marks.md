# R1 · A finite interpretation of the standard-type input

The source for this deduction is AxiomMath/CFSG at a41915e0ff87cecea74bdae2913db9b498a39c90. The defining files are [GL83LieDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L22-L579), [GL83LocalCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean#L10-L116), [LargeEvenDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/LargeEvenDefs.lean#L20-L92), [GeneratedCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GeneratedCore.lean#L11-L17) and [LocalVocabulary](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/LocalVocabulary.lean#L12-L43). We interpret the **canonical** marking used in the conclusion of [large_even_of_cases](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/LargeEven.lean#L2688-L2729). Terms obtained by the local syntax in GL83LocalCore are read after substituting the displayed subgroup operations in those formulas. The argument uses [finite records, maximization and tables](../../../Transfer/General.md) inside $I\Sigma_1$.

**R1.** For one finite group table $G$ of order $m$, the tests for membership in $\beta_4$, weak-core locality at such primes, the binary alternative, $S^*(p,B,x,L)$ and standard type on each such tuple admit simultaneous truth tables, with actual witnesses of the markings needed in positive cases. The tables agree with the definitions on all the indicated inputs. This includes the universal neighbor test and the odd commutator test. The marking test uses existential finite maximization. No total algorithm for negative answers on an unbounded search is inferred.

## 1. Local data

The rank, normalizer, core, commutator and subnormal tests use the finite interpretation in [Coverage §1](../../../Transfer/Coverage.md). In particular a rank is measured by elementary subgroups of the indicated subgroup. For $p\in\beta_4$ the prime is odd, divides $m$ and has maximum local rank $e_p\ge4$ in normalizers of nontrivial $2$-subgroups. The weak-core test uses ambient rank at least three and every Sylow $p$-subgroup $P$ of $G$. For that $P$ join the normalizers of precisely those $X\le P$ with

$$
               r_p(X)\ge 2,\qquad
               r_p\big(\langle X,C_P(X)\rangle\big)\ge 3.
$$

The join must lie in some $2$-local. Removing the second inequality would give a different definition. The binary test chooses a maximal $2$-local $M$ with every characteristic abelian subgroup of $O_2(M)$ cyclic. It asks that $M$ contain an elementary abelian $3$-group $B$ of size $3^{e_3}$ normalizing a nonidentity $2$-subgroup. These are table tests even when $e_3=0$. No hypothesis $e_3\ge4$ appears here.

For $S^*$ the analogous maximal-rank elementary group is at $p$, with $1\ne x\in B$. The component $L$ is in $C_G(x)$ itself. Every $p$-subgroup of $C_G(L)$ must be cyclic. For the neighboring tests a $p$-component of $X$ is subnormal in $X$, maps to a component in the quotient by the normal $p'$-core of $X$ and has no proper subgroup subnormal in $X$ with that same image. The $p$-layer is the join of those subgroups. In each definition use the quotient map on the given subgroup of $X$.

Use exactly [GL83LocalCore lines 85–116](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LocalCore.lean#L85-L116) to form the following masks.

* For $\widehat S(p,B,y,J)$ take the $p$-component test at $C_G(y)$ and the stated maximal-rank and membership tests. The equivalence on each $b\in G$ compares membership in $\langle y\rangle$ with the conjunction of membership in $B$, normalization of $J$ and $[J,\langle b\rangle]\le O_{p'}(J)$.
* For the preliminary standard subgroups test all $D\le B$ of elementary order $p^2$ through $x$. Take $K$ equal to the whole layer of $C_L(D)$, require that $K$ itself be a component there and check $D=C_B(K)$. At $p=3$ keep only nonsmall $K$ if any preliminary pair has nonsmall $K$. Small means either the specified projective unitary model in dimension four over a field of cardinality four or $A_6$. This uses only fixed finite carriers.
* For a neighbor of a pair $(D,K)$ require $D=\langle x,y\rangle$, containment of $J$ in the join of the conjugates of $K$ by members of the $p$-layer at $C_G(y)$ and $[J,\langle x\rangle]\nleq O_{p'}(J)$. A neighbor $(y,J)$ of the original tuple must satisfy $\widehat S$ and this relation for **some** retained pair. Store the relation on both pairs, since a later existential requirement is separately imposed for **each** retained pair.

Every one of these predicates is obtained on subgroup masks, products of finite label sets or their quotient tables. In particular none calls a marking as a subtest.

## 2. A fixed label

Fix a label $(t,r,n)$ satisfying [the specified range](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L22-L58). We first give a primitive recursive check on a proposed marking of $J\le G$, allowing $r,n$ as parameters of that check. The recipe for the label uses a field of specified finite cardinality. Enumerate all operation tables for that field size, retaining the fields by their laws. Equivalently use one such table in the witness. Transport by a field isomorphism preserves the field polynomials, matrix products, subgroups, quotients, map graphs and the subsequent equations. For universally quantified field scalars use the entire carrier. There is no appeal to a uniform choice of a field in all degrees.

Here are the exact numerical tests in [LargeEvenSplit and LargeEvenHalfSplit](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L38-L57). Let $q=2^n$ and take
$$
 U=\{A,B,C,D,E_6,E_7,E_8,F_4,G_2,B2der,G2der\}.
$$
The symbol $t$ always refers to the **original** tag, including any derived suffix. Split is the disjunction of the following conditions.

1. $t\in U$ and $p\mid q-1$.
2. $t\notin U$, $t\ne\mathrm{triD4}$ and $p\mid q+1$.
3. $t\in\{\mathrm{twD},\mathrm{triD4}\}$ and $p\mid q-1$.
4. $n=1$ and $p=3$.

Half-split retains all these cases and adds five alternatives.

1. $t\in\{B,D,F_4,E_7,E_8\}$ and $p\mid q+1$.
2. Either $t=\mathrm{twA}$ at rank five or $t=\mathrm{twE6}$, in both cases with $p\mid q-1$.
3. $t=A$, $r=5$, $n=2$, $Z(J)=1$ and $p=5$.
4. $t=A$, $r=8$, $n=1$ and $p=7$.
5. $t=E_6$, $n=1$ and $p=7$.

In particular $\mathrm{twD}$ can use either divisibility test. The half-split additional condition on $B$ does not apply to $C$, even if the underlying groups are isomorphic. The exclusion of triality at $p=3$ in the prime-field test below acts only in that disjunct. These are integer comparisons, divisibility and a centre test on the given $J$.

The classical recipes in [lines 71–209](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L71-L209) are finite matrix, subgroup, quotient and permutation tests once the field table is given, with one additional exponent. In the minus form, use the exact base element $u=(0,1)$ in the two-coordinate quadratic algebra. The operator at $k$ depends on the pair
$$
        \left((s^{2^k})_{s\in K},\, u^{2^k}\right).
$$
Starting at $k=0$ this is a deterministic iteration by squaring on at most $|K|^{|K|+2}$ states. Every pair occurs before the first repeat, by induction after a collision. Thus the existential exponent of the field image need only be tried below this bound. Transport the **same** power on the base field and quadratic block. This argument does not assume a period of $|K|$ or invertibility of either iteration.

In [lines 214–306](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L214-L306) roots are inductively generated on integer vectors by the **row** reflections $v\mapsto v-(A v)_i e_i$. Finiteness of the carriers suffices once this unbounded definition has been checked. For the six matrices used by the recipes, let $D$ be diagonal with the entries below. Here $B=D A$ is symmetric and the last column gives its leading principal minors, obtained by determinant expansion.

| Matrix | Diagonal of $D$ | Leading minors of $B$ |
|---|---|---|
| $G_2$ | $3,1$ | $6,3$ |
| $F_4$ | $2,2,1,1$ | $4,12,8,4$ |
| $D_4$ | all one | $2,4,4,4$ |
| $E_6$ | all one | $2,4,6,5,4,3$ |
| $E_7$ | all one | $2,4,6,5,4,3,2$ |
| $E_8$ | all one | $2,4,6,5,4,3,2,1$ |

Thus elimination gives positive pivots, ratios of consecutive minors starting with minor one at size zero. Each reflection preserves $v^{\mathsf T}Bv$ by expansion since $B_{ii}=2D_{ii}$. Its value on a root is therefore at most six. Applying the square inequality for this positive form to $v$ and $B^{-1} e_i$ gives

$$
                    v_i^2\le 6(B^{-1})_{ii}.
$$

This is rational arithmetic by completing a square. Choose any integer $h\ge1$ at least as large as these eight or fewer rational bounds. Close the initial roots under reflections inside $[-h,h]^r$ for the relevant matrix size $r\le8$.
Each first addition records a derivation, and induction along any supplied reflection word puts its endpoint in the resulting closed set. This proves both directions of the inductive root predicate. A string at a root has offset bounded by $2h$ in either direction. For a prescribed arbitrary vector the corresponding coordinate difference is bounded by $h+|v_i|$, with zero the supremum of an empty list. Thus the root-indexed finitely supported module uses an ordinary finite list of coordinates. Compute the displayed endomorphisms by their values on that list. Integer exponents on units use inversion where needed.

In [lines 306–493](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L306-L493), subgroup closures, derived groups, diagonal images, linked pairs of generators, parent actions and entrywise field operations now take place in finite groups and finite rings of matrices. Each choice of generating endomorphism is tested inside the indicated general linear group. The defining graph test [at lines 59–61](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L59-L61) is just a universal implication on pairs. It imposes no independent totality condition. Use separate totality tests only where the defining clauses supply them. In particular the half $F_4$ recipe pulls a generated subgroup of pairs back along the diagonal. It does not require identifying that subgroup in advance as the graph of an automorphism. The derived $G_2$ case and the half $F_4$ case at $a=0$ include the parent conjugation images of the **canonical** recipe.

Finally compute the resulting carrier $R$, test nonabelian simplicity, and retain both sets of automorphisms $I,F$ in the recipe, without replacing either by an asserted description of an outer group. Test perfection of $J$ and a proposed bijective homomorphism $\theta:J/Z(J)\to R$. This supplies the promised primitive recursive marking check for any given label and witness.

## 3. All markings observed by the terminal predicate

The definition in [lines 494–579](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L494-L579) still permits an unbounded label. Fix $J\le G$ and $p\in\beta_4$. Put $A=J/Z(J)$ on its actual quotient table. On each witness of §2 retain the following data

$$
   I_0=\theta^{-1}I\theta,\qquad F_0=\theta^{-1}F\theta,\qquad
               \epsilon,\ \eta,\ \delta .
$$

The first two entries are masks on the finite list $\operatorname{Aut}(A)$. The three bits express, respectively, the specified split predicate at $p$, the half-split predicate with the truth value of $Z(J)=1$, and the assertion that the label is different from triality or $p\ne3$. The split and half-split formulas use the displayed integer cases without altering exceptional ranks or exponents. Call this tuple an observation.

For each $(p,J)$ there are at most $8\cdot 2^{2|A|!}$ possible observations. For each ask whether there exists a label and §2 witness producing **exactly** that observation. These questions have primitive recursive matrices even though the label ranges over the naturals. Use [General §2](../../../Transfer/General.md) over all $(p,J)$ and these observations at once. Specifically, maximize the size of a list of distinct keys supplied with witnesses. Existence of such a list of a given size is existential. If there were no maximum, induction on the lower bound would produce more entries than keys. A maximum list contains every realizable key by appending any omitted witness. No assertion of a verified negative entry occurs inside that induction.

The elementary graph tests commute with this transport. For any relation on $J$ and any $\varphi\in\operatorname{Aut}(R)$ the assertion on the transported mask is precisely

$$
  \forall a,b\in J,\qquad
      \operatorname{rel}(a,b)\ \Longrightarrow\
       (\theta^{-1}\varphi\theta)(aZ(J))=bZ(J).
$$

Transport preserves orders, products and inverses as well. Thus both uses of the continuation in the source are exact on the stored observations.

1. For $J=L$ require one retained observation with $\epsilon=1$, normalization of $L$ by $B$, and for each $b\in B$ a member of **that same** $I_0$ satisfying the graph test for $a\mapsto b^{-1}ab$.
2. For each neighbor $(y,J)$ require normalization by $B$ and some retained observation with either $\eta=1$ or the following property. Require $\delta=1$ and choose $f\in F_0$, $u\in I_0$ with $|f|=p$ such that $ufu^{-1}$ satisfies the graph test for $a\mapsto x^{-1}ax$. This is the relation on pairs of members of $J$, also when $x$ is not stipulated to normalize $J$.

Combining separately realizable $I_0,F_0$ or taking a different observation for each $b$ could change these conditions. Conversely every accepted observation comes with one full original witness, so a subsequent implication requiring the existential marking receives that witness.

For the remaining clauses check for a $2$-subgroup of $C_G(x)$ normalized but not centralized by $B$, and at each retained pair $(D,K)$ require a neighbor satisfying $\widehat S$ and the pair-specific relation of §1. For every $1\ne d\in D$ require $[K,O_{p'}(C_G(d))]$ of odd order. These checks recover all clauses of standard type. This proves R1. $\square$

## 4. Consequence and limit

A simultaneous truth table suffices even for negative uses of the specified standard-type predicate on the given ambient group. For a positive use one may also just supply all the individual records. A finite list of neighbors poses no extra unbounded alternation. Neither argument requires that a label be unique.

This proves an interpretation of the **input** to the standard recognition theorem. In a deeper deduction that binds arbitrary labels, one may still reason about an actual mark as a parameter. If it needs to compare other quantities across all labels, such as unbounded exact integer exponents, the observation table above cannot erase that dependence. For actual positive GL83 labels the additional bound is supplied by [T25 Inputs §4](../T25/Inputs.md#4-keeping-exact-numerical-labels) with [the even-model order calculation](../T25/EvenOrder.md). The raw rank and exponent are each at most $|J/Z(J)|$. Keeping both integers in every key therefore retains exact labels, including at the smaller derived and low-rank tags, when that order input is available. In particular isomorphism of a marked carrier to an indexed simple group does not automatically transport the required automorphism masks, and the existence of a marking alone gives no classification of $G$.
