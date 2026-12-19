# A finite test for the rank-three generated core

This is a paper proof in the finite-table interpretation of $I\Sigma_1$. The two inputs are the [definition of the generated core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GeneratedCore.lean#L9-L18) and the [selected primes and local condition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/RankThreeEvenDefs.lean#L12-L37). The argument works at any odd prime, with no assumption on the proper sections of $G$. The last step states the remaining universal exclusion as a search for noncommuting conjugates.

## 1. Two tests using involutions

Use right conjugation $x^g=g^{-1}xg$. A plane and a triple at $p$ mean elementary abelian groups of orders $p^2,p^3$, respectively. For a subgroup $J$ define
$$
 \mathcal B(J)=\{t\in G: |t|=2,\ [t,t^g]=1\text{ for every }g\in J\}.
$$
The orbit $t^J$ commutes pairwise if and only if $t\in\mathcal B(J)$ for an involution $t$. Conjugate a pair by the inverse of the first conjugator. Hence $t$ lies in this set if and only if it belongs to some nontrivial elementary abelian 2-subgroup normalized by $J$.

**Test 1.** For any prime $p$ odd and $k\ge1$, the maximum $p$-rank of a 2-local is at least $k$ if and only if some $E\cong C_p^k$ has $\mathcal B(E)\ne\varnothing$. In this test one may require $t$ to centralize a hyperplane in $E$.

In fact, if $E\le N_G(R)$ for a nontrivial 2-group $R$, take the nonzero elementary abelian group $\Omega_1(Z(R))$ of central elements killed by 2. It is normalized by $E$. The converse uses $R=\langle t^E\rangle$. The hyperplane refinement follows from §2. In particular, the test does not require a search through the subgroups of a Sylow 2-subgroup. Requiring $t$ to centralize *all* of $E$ could miss an action without fixed points.

Form the graph $\Gamma_p$ with triples as vertices and distinct triples adjacent precisely when they have a plane in common. For a triple $E$, let $\Delta(E)$ be its component, and use the condition
$$
 \mathcal J_E(g)\quad\Longleftrightarrow\quad E^g\in\Delta(E).
$$
It is a subgroup test, since conjugation permutes components. For $P\in\operatorname{Syl}_p(G)$ of $p$-rank at least three put
$$
 A(P)=
 \left\langle N_G(X):\ X\le P,\ r_p(X)\ge2,\
                         r_p(X C_P(X))\ge3\right\rangle .
$$
Here the product agrees with the join in the source. In particular, the second rank test applies to the product, not just to $C_P(X)$.

**Test 2.** For any triple $E\le P$ the following are equivalent.

1. $A(P)$ is contained in a 2-local.
2. $O_2(A(P))\ne1$.
3. There is an involution $t$ centralizing a plane of $E$ with
   $$
   [t,t^g]=1\qquad\text{for every }g\in G\text{ such that }\mathcal J_E(g).
   $$

The choice of $P$ and of $E\le P$ does not affect the result. We prove the equivalence in §§2–5. In the application one selects a triple detected by Test 1, avoiding the construction of a Sylow subgroup.

## 2. Generation by hyperplane centralizers

Let $E\cong C_p^k$ act on an $r$-group $R$, $r\ne p$. Then
$$
 R=\langle C_R(U): U\text{ a hyperplane in }E\rangle .                 \tag{1}
$$
For an elementary abelian $r$-group, take a finite splitting field for $X^p-1$ over $\mathbf F_r$. A finite construction adjoins one root of an irreducible factor at each step, finding the factor by trial division against all monic polynomials of degree at most $p$. The extension degree is at most $p^p$. Each of the $k$ generating matrices diagonalizes there by separability. Successively splitting the common eigenspaces works since the matrices commute. On each resulting line the action maps $E$ to the $p$ roots of unity, so the kernel contains a hyperplane. The original fixed spaces span before extension, since row reduction over the smaller field computes their bases and the rank of their union without change of rank. In particular there is a nonzero fixed vector for some hyperplane when $R\ne1$.

In general take $Z=\Omega_1(Z(R))\ne1$ when $R\ne1$. Apply the elementary case to $Z$ and use induction on $|R|$ for $R/Z$. Each $U$-invariant coset has size prime to $p$ and therefore a fixed representative, by counting orbits of the $p$-group $U$. This proves (1). More generally, for an $E$-invariant group $R$ of order prime to $p$, take an $E$-invariant Sylow subgroup at each prime dividing $|R|$. Such a Sylow exists since the number of choices divides $|R|$. Applying (1) to each shows that the generated subgroup contains the full prime part at each prime and therefore equals $R$. No solvability assumption occurs.

## 3. The geometry of a Sylow subgroup

Every finite $p$-group $D$ of rank at least two, for $p$ odd, contains a normal plane. Here is a proof that includes the case of a cyclic maximum-order normal abelian subgroup $B$. We have $C_D(B)=B$. Otherwise $C_D(B)/B$ is a nontrivial normal subgroup of $D/B$ meeting the center nontrivially, by orbit counting. Lifting a central subgroup of order $p$ in that intersection enlarges $B$. If $B$ is noncyclic, the elements killed by $p$ in $B$ have rank at least two. Indeed, if the $p$-power map has kernel of size $p$, its image is cyclic by induction, and a lift of a generator gives the result, taking a generator of $B$ directly if $|B|=p$. Fixed vectors on the subgroup killed by $p$ and then modulo a fixed line provide an invariant plane.

If $B=\langle b\rangle$ has order $p^m$, then $D/B$ embeds into the units modulo $p^m$. Choose $x$ of order $p$ outside $B$ using the rank hypothesis. Here $m\ge2$ by the order of the units, and $x$ acts with exponent $1+u p^{m-1}$. Indeed an exponent of order $p$ reduces to $1$ modulo $p$, and for $p\nmid v$ the binomial expansion shows that $(1+v p^j)^p-1$ has valuation $j+1$ for $j\ge1$. Since the unit group is abelian, $x^d=xb^s$ for every $d\in D$. Raising to the $p$-th power gives $1=b^{ps}$, since the $p$ exponents sum to $p$ modulo $p^m$ by oddness. Consequently $\langle x,b^{p^{m-1}}\rangle$ is a normal plane.

Now suppose $D$ has rank at least three and $V$ is any normal plane. The action on $V$ has image of size at most $p$ since $|\mathrm{GL}_2(p)|=(p^2-1)(p^2-p)$. For each triple $E\le D$, $E\cap C_D(V)$ thus contains a plane $U$. The product $UV$ is elementary abelian. If $U=V$ then $E$ contains $V$. Otherwise the product contains a triple through $V$, and $E$ can be joined to such a triple. When $U\cap V$ has order $p$, take $UV$. When $U\cap V=1$, take successively $U$ times a line of $V$ and $V$ times a line of $U$. These triples intersect in at least a plane. All triples through $V$ are connected. Thus every normal plane extends to a triple in $D$, and all triples in $D$ are in one component by paths internal to $D$.

## 4. Exact identification of the stabilizer

**Theorem.** If $P\in\operatorname{Syl}_p(G)$ and $E\le P$ is a triple, then
$$
                  A(P)=\operatorname{Stab}_G(\Delta(E)).               \tag{2}
$$

Write $\Delta=\Delta(E)$. Given a qualifying $X\le P$, choose a plane $V\triangleleft X$ by §3. Both $V$ and $V^g$ for $g\in N_G(X)$ are normal in $D=X C_P(X)$, as the second factor centralizes $X$. Each extends to a triple in $D$ by the second rank condition. A triple through $V$ in $D$ is sent by $g$ to one through $V^g$, so its image meets a triple of $D$ in a plane. All triples of $D$ are in $\Delta$ by §3. This proves $A(P)\le\operatorname{Stab}_G(\Delta)$. This step does not require $g$ to normalize $D$.

For the reverse inclusion define a relation on the Sylow subgroups by
$$
 P\sim Q\quad\Longleftrightarrow\quad Q=P^a\text{ for some }a\in A(P).
$$
Conjugation carries the defining generators to those of the conjugated Sylow, so $A(Q)=A(P)$ when $P\sim Q$. This makes $\sim$ an equivalence relation.

If $D=P\cap Q$ has rank at least three, then $P\sim Q$. Prove this by downward induction on intersection order for all pairs. The equal pair is immediate. Otherwise $N_P(D)$ and $N_Q(D)$ are both strictly larger than $D$ by the normalizer condition. Choose $g\in N_G(D)\le A(P)$ so that $N_Q(D)^g$ and $N_P(D)$ are contained in the same Sylow subgroup of $N_G(D)$. Extend that Sylow to $R\in\operatorname{Syl}_p(G)$. Both $P\cap R$ and $Q^g\cap R$ contain $D$ strictly. By induction $P\sim R\sim Q^g$. Conjugating back by $g^{-1}\in A(P)$ proves the claim.

If a plane $U\le P\cap Q$ extends to a triple in each, then $P\sim Q$ as well. Here $N_G(U)\le A(P)$, and we can conjugate $C_Q(U)$ by some $g\in C_G(U)$ to put it into a common Sylow of $C_G(U)$ with $C_P(U)$. Extend to $R$ as before. Both intersections now have rank at least three by the assumed extensions, so the previous paragraph applies.

Given a path in $\Delta$, choose one Sylow subgroup through each vertex, starting at $P$. Consecutive choices are related by the plane argument. If $g$ stabilizes $\Delta$, choose a path from $E$ to $E^g$ and finish at $P^g$. When $E=E^g$ the common triple suffices. Thus $P^g=P^a$ for $a\in A(P)$ and $ga^{-1}\in N_G(P)\le A(P)$. This proves (2).

## 5. The 2-core and the local obstruction

Let $H$ denote the group in (2). For every triple $F\in\Delta$, all Sylow subgroups through $F$ are $H$-conjugate to $P$ by §4, and hence contained in $H$. For every plane $U\le F$, $N_G(U)\le H$ because $F$ and $F^g$ meet in a plane for every such normalizer element. In particular every $F$-invariant $p'$-group lies in $H$ by (1). Also every $F$-invariant $p$-group lies in $H$ by adjoining $F$ and passing to a Sylow subgroup.

If $H\le N_G(R)$ for a nontrivial 2-group $R$, the preceding paragraph gives $R\le H$, so $R\le O_2(H)$. Conversely $H$ normalizes its 2-core. A nontrivial $Q=O_2(H)$ gives a member of $\mathcal B(H)$ centralizing a plane of $E$, by applying §2 to $\Omega_1(Z(Q))$. Conversely such an involution generates with its $H$-orbit a nontrivial elementary abelian 2-group normalized by $H$. This finishes Test 2.

There is a useful strengthening when $G$ is of characteristic two type. If $Q=O_2(H)>1$, set $M=N_G(Q)$. Then
$$
                 O_2(M)=Q,\qquad C_G(Q)\le Q.
$$
Indeed $Q\le O_2(M)$, and $O_2(M)$ is normalized by $H$, so the converse follows by §5. Now $C_G(Q)=C_M(Q)\le Q$ by characteristic two. In particular $H$ is itself of characteristic two even though it has only been assumed to lie in a 2-local. No overgroup of $H$ can normalize a nontrivial 2-group outside $Q$.

## 6. What remains in rank three

When $e(G)=3$, select the odd primes attaining local rank three. Give priority to those above $5$, then to $5$, then to $3$, retaining **all** in the first nonempty tier. This is exactly $\sigma_A(G)$ in [the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/RankThreeEvenDefs.lean#L18-L37). In particular, taking any one prime of rank three without priority can give the wrong local-core test.

By Sylow conjugacy, failure of the source condition AschCoreLocal is equivalent to the following statement, abbreviated here as (NC).

> For some selected $p$, choose one triple $E$ at $p$. For each involution $t$ centralizing a plane of $E$, there exists $g\in G$ with $[t,t^g]\ne1$ and a path from $E$ to $E^g$ in $\Gamma_p$.

This is the remaining universal claim on the simple groups in B7, **not a proof of that claim**. If $\Gamma_p$ is connected for one selected $p$, (NC) follows at once, since $H=G$ has trivial 2-core. For a fixed table the certificate records at most $|G|$ conjugators and paths. There is no fixed upper bound needed for an external collection of tables.

## 7. Induction costs

Write $n=|G|$. A positive local rank at least three requires $p^3\mid n$, so trial division up to $\lfloor n^{1/3}\rfloor$ suffices. At each such prime, lists of at most $n^3$ ordered triples and $n^4$ ordered quadruples suffice to detect local rank three and local rank at least four. Check commutation and distinctness of the $p^k$ products of powers, skipping $p^k>n$. Test 1 scans at most $n$ involutions and $n$ powers-products per tuple. The graph has at most $n^3$ vertices. Plane intersections are mask intersections, and paths can be shortened to length at most $n^3-1$. Test 2 scans at most $n$ involutions and $n$ conjugators for each prime, testing the component once by reachability.

All these tests are polynomial in the order of the multiplication table group. The proof of the tests may use more space, including masks of subgroups and the bounded auxiliary splitting fields of §2. In §4 the induction on $n-|P\cap Q|$ tests only Sylow subgroups, conjugators and masks of one table. The induction in (1) ranges over the tables of size at most the starting bound and the actions of the fixed finite actor, represented by arrays. All order, fixed-space and generation assertions have primitive recursive tests. They can use the existential traces of [§2 of the manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/02-arithmetic.tex). In particular the core identification is independent of an induction on a catalogue or a proof in a stronger theory.
