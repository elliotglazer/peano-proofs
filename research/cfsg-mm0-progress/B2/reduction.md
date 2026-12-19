# Strong embedding inside one input table

## 1. Statement of the reduction

Write $x^g=g^{-1}xg$, let $I(A)$ denote the involutions of a finite group $A$, let $L(A)=\langle I(A)\rangle$, and put $O(A)=O_{2'}(A)$. The rank condition $r_2(A)\ge2$ means that $A$ contains a four-group. The input in [v2, §30, B2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L5476-L5479) is a nonabelian simple table $G$ with a subgroup
$$
\mathrm{SE}(G,M)\quad\Longleftrightarrow\quad M<G,\qquad 2\mid |M|,\qquad
|M\cap M^g|\text{ odd whenever }g\notin M .
$$

Write $R(G)$ for the existence of a group isomorphism onto one of the three [explicit Bender models](models.md). For an arbitrary finite group $A$ with $\mathrm{SE}(A,B)$, let $T(A,B)$ denote the following [source conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Interfaces.lean#L337-L352).

* Either $r_2(L(A))<2$,
* or, writing $L=L(A)$ and $O=O(L)$, we have $O\le B\cap L$, $R(L/O)$, and $(B\cap L)/O$ is a solvable Sylow 2-normalizer in $L/O$.

Let $P(G)$ mean that $T(A,B)$ holds for every proper subgroup $A<G$ and every $B$ with $\mathrm{SE}(A,B)$. This is **additional recognition data**. The $K_C(G)$ of the v2 assembly does not supply it.

**Reduction theorem.** For the rank-at-least-two part of B2, the following three assertions suffice in $I\Sigma_1$. Throughout assume that $G$ is nonabelian simple, $r_2(G)\ge2$, $\mathrm{SE}(G,M)$ and all odd-order sections of $G$ are solvable. For N and S also assume $P(G)$. Let $\Omega$ be the left cosets of $M$, let $\alpha=M$, and put $d=|\Omega|$.

| Input | Required conclusion |
|---|---|
| D | There is an involution $t\notin M$ such that $[M:M\cap M^t]=d-1$. |
| N | Under D, for **one** outside involution satisfying its equality there is $Q\triangleleft M$ with $M=Q(M\cap M^t)$ and $Q\cap M^t=1$. |
| S | If a normal subgroup of $M$ acts regularly on $\Omega\setminus\{\alpha\}$, then $R(G)$. |

The rank-one part is supplied by [the B3 argument](../B3/RankOne.md). The proofs of [D](double.md) and [N](normal.md) and the recognition argument in §6 below use the displayed hypotheses. The odd-order premise follows from B1 by [B4, OddSpan](../B4/OddSpan.md), or under $K_C(G)$ for an even input by [B4, catalogue parity §1](../B4/CatalogueParity.md). It passes to sections by preimages. Section 4 constructs the extra recognition hypothesis $P(G)$ during the proof.

The proof also gives, with no rank-one exclusion, the full conditional statement $T(A,B)$ whenever every rank-at-least-two simple section with strong embedding of that input has been recognized. This uses neither the general odd-order theorem nor an inductive assumption about arbitrary smaller tables.

## 2. Involutions and coset calculations

Work first in arbitrary $A$ with $\mathrm{SE}(A,B)$. For a nontrivial 2-subgroup $U\le B$, $N_A(U)\le B$, since an element of the normalizer outside $B$ would put $U$ in an odd intersection. In particular $C_A(z)\le B$ for $z\in I(B)$. A Sylow 2-subgroup $S$ of $B$ is Sylow in $A$. Otherwise choose a larger 2-subgroup containing it and take the normalizer of $S$ there. The 2-group normalizer condition gives a subgroup strictly larger than $S$ inside $B$. This contradicts its Sylow order.

Thus $[A:B]$ is odd and every involution fixes exactly one point of the left coset action. Existence follows by conjugacy into $S$. Uniqueness follows from the odd intersections of distinct point stabilizers. In particular there are involutions outside $B$, by conjugating $z\in I(B)$ by any element outside $B$.

For $z\in I(B)$ and $s\in I(A)\setminus B$, $zs$ has odd order. If its order were even, its middle power would be an involution commuting with both $z$ and $s$, since each inverts $zs$. This involution would lie in $B$ by centralizing $z$, forcing $s\in B$ as well. For $r=zs$ of order $h$ put $k=(h+1)/2$. Then $u=z r^k$ is an involution and $z^u=z r^{2k}=s$. Indeed $z$ inverts $r$, and $u\ne1$ since $r$ has odd order. Thus all involutions form one class already in $L(A)$, by using an outside involution to connect two inside ones and conversely. Conjugacy between two inside ones can only use an element of $B$ by the odd-intersection condition.

Fix $z\in I(B)$ and let $C=C_A(z)$. The map
$$
I(A)\setminus B\longrightarrow I(A)\setminus B,\qquad t\longmapsto z^t
$$
takes values outside $B$ by strong embedding and is onto by the preceding construction. It is a bijection by finiteness. As $z^u=z^x$ iff $ux^{-1}\in C$, each right coset $Cx$ with $x\notin B$ contains exactly one involution. In particular each $Bx$ outside $B$ contains exactly $[B:C]=|I(B)|$ involutions.

### A sharply transitive set and the two-point stabilizer

Fix $t\in I(A)\setminus B$, let $D_t=B\cap B^t$ and $K_t=\{d\in D_t:d^t=d^{-1}\}$. Then the multiplication map
$$
C\times K_t\longrightarrow B,\qquad (c,d)\longmapsto c d^{-1}
$$
is a bijection. Indeed, given $b\in B$ choose the unique involution $u=c t b^{-1}$ in $C t b^{-1}$. Its square is one precisely when $d=b^{-1}c$ satisfies $t d t=d^{-1}$. This places $d$ in $D_t$ and $b=c d^{-1}$. Conversely any such representation gives that same involution and hence the same $c,d$.

It follows that for each ordered pair of involutions of $B$ there is a unique member of $K_t$ conjugating the first to the second. In particular $|K_t|=|I(B)|$. If $r_2(A)\ge2$, then $S$ contains a four-group, so $|K_t|\ge3$. This discharges the nontriviality condition used in [Theorem6Final.lean](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Theorem6Final.lean#L45-L59).

Also $|K_t|=[D_t:C_{D_t}(t)]$. To see this, $D_t$ is normalized by $t$ and the map $a\mapsto a^{-1}a^t$ on $D_t$ has fibers the right cosets of $C_{D_t}(t)$. Its image lies in $K_t$, and every $d\in K_t$ is the image of a power $a=d^j$, choosing $-2j\equiv1\pmod{\mathrm{ord}(d)}$ since $D_t$ has odd order. Thus
$$
|C_{D_t}(z)|=|C_{D_t}(t)|=\frac{|D_t|}{|I(B)|}.
$$
The first equality uses the transitivity of $D_t$ on $I(B)$. The set of involutions interchanging the base point and $t$ times that point is exactly $K_t t$. The first assertion of this paragraph and the sharply transitive property do not require that $K_t$ be a subgroup.

Finally $L(A)$ acts transitively on the cosets, since inversion of the outside right cosets found above gives an involution in each outside left coset. An arbitrary nonbase point has the form $tB$, so the lengths of the $B$-orbits there are $[B:D_t]$, each divisible by $|S|$ with odd quotient. This proves the equivalence of D with double transitivity, without presupposing it.

These arguments cover the elementary interfaces of [StrongEmbeddingCentralizerCosets](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/StrongEmbeddingCentralizerCosets.lean#L67-L211) and [StrongEmbeddingCounting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/StrongEmbeddingCounting.lean#L124-L195).

## 3. Extracting a simple section directly

Assume $r_2(L)\ge2$ with $L=L(A)$. This is equivalent to $r_2(A)\ge2$, since four-groups are generated by involutions. All involutions of $A$ are already conjugate in $L$ by §2. Any even-order normal subgroup of $L$ contains an involution, hence all involutions, so equals $L$. Every proper normal subgroup of $L$ is therefore odd and contained in $O=O(L)$. It follows that $Y=L/O$ is simple. A four-group of $L$ maps injectively into $Y$, so $Y$ has rank at least two and is nonabelian.

We need $O\le B$ to restrict strong embedding to this section. The following finite argument avoids any solvability assumption about odd-order groups.

**Four-group action.** If $E$ is a four-group of automorphisms of an odd-order group $D$, allowing a nonfaithful action, then $D$ is generated by the three subgroups $C_D(e)$ for $e\in E\setminus\{1\}$. For each prime $p\mid |D|$ the number of Sylow $p$-subgroups divides the odd number $|D|$. The $E$-action on that list therefore fixes a Sylow subgroup $U$.

For an abelian odd-order $E$-group $Z$ use additive notation, with $a,b$ the independent involutions of $E$. The sum
$$
(x+a x)+(x+b x)+(x+ab x)-(x+a x+b x+ab x)=2x
$$
lies in the sum of the three fixed subgroups. Doubling is bijective, proving generation. Apply this first to $Z(U)$, which is nontrivial if $U\ne1$. In $U/Z(U)$ the same generation holds by repeating the argument down the central quotients. A coset fixed by $e$ has odd size, so contains an $e$-fixed representative. This lifts the generation to $U$ since its center has already been covered. One may build the ascending central series inside $U$ and run the argument backwards through at most $|U|$ strict steps. Finally the subgroup generated in $D$ contains one full Sylow for every prime divisor of $|D|$. Lagrange's theorem forces equality with $D$.

Choose $E\le S\le B$ a four-group, where $S$ is as in §2. Then $E\le L$, and each $C_O(e)$ lies in $C_A(e)\le B$. The preceding argument gives $O\le B\cap L$. The subgroup $B\cap L$ is proper in $L$ by the existence of outside involutions. Its order is even. It inherits the odd-intersection condition, which passes to $\bar B=(B\cap L)/O$ in $Y$ since lifting the intersection gives exactly $(B\cap L)\cap(B\cap L)^g$ for any lift $g\in L$. Thus $\mathrm{SE}(Y,\bar B)$.

**Consequence.** The single recognition statement $R(Y)$ for this simple section gives $T(A,B)$ by the point-stabilizer proof in [models.md](models.md). For the rank-below-two option $T(A,B)$ is automatic by definition. This direct passage implements the conclusion needed by [Final.lean, lines 553–573](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Final.lean#L553-L573) without the recursion on all smaller finite groups used in [its minimal step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Final.lean#L646-L784).

## 4. Assembly over sections

Fix a nonabelian simple root table $X$ of size $n$ with strong embedding and all odd-order sections solvable. By [B3, RankOne](../B3/RankOne.md) its rank is at least two. Form the v2 list of pairs $(U,V)$ with $V\triangleleft U\le X$. Retain for recognition only those sections $G=U/V$ that are nonabelian simple, have rank at least two, and admit some $M$ with $\mathrm{SE}(G,M)$. Each retained $G$ has all odd-order sections solvable by preimages in $X$. At a retained position, assume $R$ for all retained positions of size at most $|G|/2$ that are needed now. For each $A<G$ and $B$ strongly embedded in $A$, apply §3 if its rank test succeeds. The section $Y=L(A)/O(L(A))$ is a retained position up to isomorphism, by taking the preimages of its two masks under $U\to G$. Moreover
$$
|Y|\le |A|\le |G|/2.
$$
Thus $R(Y)$ is available, and §3 yields $T(A,B)$ in all cases. This proves $P(G)$ with the universal range required for N and S.

Choose $M$ strongly embedded in $G$. The left coset action is faithful, since its kernel is normal and lies in the proper subgroup $M$ of the simple group $G$. D makes $M$ transitive on all points other than $\alpha$, with $D_t=M\cap M^t$ the stabilizer there of $t\alpha$. By N there exists $Q\triangleleft M$ such that $Q D_t=M$ and $Q\cap D_t=1$. Hence the orbit of $t\alpha$ under $Q$ is the full complement and the action there is regular. In particular $|Q|=d-1$ is even. Now S gives $R(G)$. This supplies the new position. At the root, [models.md](models.md) gives the actual $C(X)$.

For a source comparison, D is the conclusion of [Theorem4a.lean](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Theorem4a.lean#L197-L211) in orbit-size form. N needs just one normal complement. It is weaker than the [nilpotent complement conclusion for every outside element](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Interfaces.lean#L278-L285). A sufficient target for N is disjointness of an inclusion-minimal normal supplement of $D_t$ in $M$. Such a supplement exists since $M$ itself is one. The last implication only needs the disjointness. It does not require proving nilpotence before applying S.

The hypotheses just verified include all of [Hypothesis A](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/PFchapter1section1/Basic.lean#L143-L168). The [source Suzuki conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/Suzuki.lean#L437-L497) gives a normal subgroup of odd index with one of the three models and additional action data. In a simple group of even order, that normal subgroup equals the whole group. This explains why the simple-ambient S is enough. The arithmetic proof below uses the same $P(G)$ and odd-order premise as N.

### Arithmetic bookkeeping

All groups in §§2–4 use at most $n$ labels, products and powers are table operations, and every subgroup mask fits in $n$ bits. Testing generation uses at most $n$ strict increases. Quotients use coset representatives and have at most $n$ labels. Every needed section of a section is taken by preimage. A four-group, central series, Sylow list, normal supplement or fixed-point witness is located by a bounded scan. The finite calculations on abelian centers can be done with their multiplication tables. An odd-order element's square root within its cyclic group uses an exponent at most its order. A smaller group's action is represented by a list of at most $n$ permutations on at most $n$ points.

The recognition predicate $R$ has a primitive recursive decision procedure. The degree and subgroup bounds in [models.md](models.md) restrict the field tables to at most $n^2$ entries in the underlying set, and the matrix dimension to four. Check a candidate group isomorphism by enumerating finite label maps and testing each product. This observation supplies **no existence theorem** for recognized models.

Use the [§6 section list and halving induction](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L1153-L1199). In round $j$ maintain existence of a list of $R$-witnesses for the retained positions of size at most $2^j$, with dummies elsewhere. A single isomorphism at each position suffices for every choice of its strongly embedded subgroup by the point-stabilizer argument. At $j=0$ there are no active positions. The preceding proof and induction on the length of a new partial list yield the next round. After $\lceil\log_2 n\rceil$ rounds all active positions are covered. The invariant uses existentially quantified codes and traces for the fixed primitive recursive tests, so this is $\Sigma_1$ induction. No induction on a universal classification hypothesis occurs.

## 5. A second route for the global assembly

A local simplification is available if the other branches are proved independently. Suppose $G$ has a strongly embedded $M$ with $C_M(O_2(M))\le O_2(M)$. Then **every** 2-local of $G$ has characteristic two. Indeed conjugate its nontrivial defining 2-subgroup $P$ into $M$ by §2. Then $N_G(P)\le M$ by strong embedding, so $N_G(P)=N_M(P)$, which has characteristic two by [v2, §5 inheritance](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L912-L941).

In particular the hypothesis follows if the regular normal subgroup $Q$ in §4 is a 2-group. Its odd index in $M$ makes it $O_2(M)$. For $c\in C_M(Q)$, choose $u\in Q$ taking the point $t\alpha$ to $c(t\alpha)$. On the remaining points, identified with $Q$, $c$ acts by right translation by $u$, since it commutes with every left translation. Faithfulness gives a subgroup of the opposite 2-group of right translations. Thus $C_M(Q)$ is a 2-group and is contained in the normal Sylow $Q$.

Consequently if $K_C(G)$ is available and the characteristic-two branches B6–B8 are proved with no dependence on the present recognition step, they give $C(G)$ in this case. This conditional shortcut supplies neither a proof of S nor the stronger $R$ data needed inside §4. It cannot be fed back as a substitute for $P(G)$.

## 6. Recognition S

Apply [centralization.md](centralization.md) and [transfer.md §1](transfer.md) under the hypotheses of §1. Their fixed-point conclusions precede the supposition in the proof of N that a minimal supplement has nontrivial intersection with a pair stabilizer. They remain available here once the regular $Q$ has been obtained.

The [prime-order automorphism theorem](thompson.md) and [root.md](root.md) give nilpotence of $Q$, an elementary abelian group $U$ formed by its involutions and the identity, and a cyclic group $K$ of order $q-1$, $q=|U|\ge4$, acting freely on $Q\setminus\{1\}$. The only smaller model identifications needed are the proper centralizers in [transfer.md §1](transfer.md), supplied by $P(G)$. [Mixed.md](mixed.md) and [field.md](field.md) show $Q$ is a 2-group. This also gives the characteristic-two conclusion of §5.

The [structure proof](higman.md) and [cases.md](cases.md) now give precisely three possibilities. For $Q=U$, the [elementary proof](elementary.md) gives $\mathrm{PSL}_2(q)$ since the odd pair stabilizer is solvable. For the nonabelian case $|Q|=q^2$, [suzuki.md](suzuki.md) gives $\mathrm{Sz}(q)$ with $q=2^{2m+1}$ and $m\ge1$. For $|Q|=q^3$, [charts.md](charts.md) and [unitary.md](unitary.md) give $\mathrm{PSU}_3(q)$. All three identifications are with the matrices in [models.md](models.md). This proves $R(G)$ and finishes the induction in §4 without any appeal to B6–B8.
