# T15.R. A rank-one test in the quotient centralizer

## 1. Result

Let $t$ be an involution of a finite group $G$. Put $H_t=C_G(t)$ and $X_t=H_t/O(H_t)$, using $O$ for odd core. Assume $S_t\lhd X_t$ is **nonabelian simple**. Write $Q_t=C_{X_t}(S_t)$ and suppose $r_2(Q_t)=1$. Suppose the supplied model of $S_t$ is one of the following, where $q=2^f,\ f\ge1$.

| Model | Range |
| --- | --- |
| $\operatorname{PSL}_n(q)$ | $n\ge3$, excluding $(n,q)=(3,2),(4,2)$ |
| $\operatorname{PSU}_n(q)$ | $n\ge3$, $q\ge4$ at $n=3$, except $(4,2)$ |
| $\operatorname{Sp}_{2l}(q)$ | $l\ge2$, $q\ge4$ at $l=2$ |
| $\Omega_{2l}^{\pm}(q)$ | $l\ge4$ |

**Theorem R.** If $tO(G)$ is noncentral in $G/O(G)$ then $Q_t=\langle \bar t\rangle$. In particular a nonabelian simple $G$ never has this configuration with $|Q_t|_2\ge4$.

There is no restriction on $O(H_t)$ or on the action on it. The proof never transfers an automorphism centralizer from one group to another by assuming the odd cores equal. It can be used before standardness or a lifting argument. We treat the omission $(4,2)$ in the unitary row separately in the [index discussion](README.md).

## 2. Reduction to a single square root

Identify a nonabelian simple $S$ with its inner automorphisms. Test the following property of $S$.

> For no involution $x\in\operatorname{Aut}(S)$ is there a subgroup $D\le\operatorname{Aut}(S)$ normalized by $C_S(x)$, with unique involution $x$, and containing $y$ with $y^2=x$.

Denote this property by (R). In particular $D$ centralizes $x$. We first prove Theorem R whenever $S_t$ has (R). The argument refines the method of [Roots §§1–4](../../HighRank/standard/Roots.md).

Transport $S_t,Q_t$ to each $a\in t^G$ by conjugation. This is independent of the transporter by normality. Each $Q_a$ has unique involution $\bar a$, since that central involution would generate a four with any other. Write $\rho_a:H_a\to\operatorname{Aut}(S_a)$ for the induced action.

Assume $|Q_t|_2\ge4$ and take distinct commuting $a,b\in t^G$. The image $\rho_b(a)=x$ is an involution, since the four $\langle a,b\rangle$ injects through the odd kernel and $Q_b$ has only one involution. Put $F=H_a\cap H_b$. It maps onto $C_{X_a}(\bar b)$ with odd kernel. Indeed an element projecting to the latter centralizer can be corrected by an element of the odd kernel, since any two involutions above $\bar b$ are conjugate by that kernel by Sylow conjugacy. The analogous assertion holds at $b$.

Let $A\lhd F$ be the preimage of $C_{Q_a}(\bar b)$ in $F$. Every involution of $A$ equals $a$, by centrality of $a$ and uniqueness in $Q_a$. Thus $\rho_b$ has odd kernel on $A$, and $D=\rho_b(A)$ has unique involution $x$. This uses Sylow lifting through an odd kernel. Moreover $\rho_b(F)$ contains $C_{S_b}(x)$, since $S_b$ itself is a subgroup of $X_b$ and $F$ maps onto the full fixed group there. This proves the normalization in (R).

Choose a Sylow 2-subgroup $P$ of $Q_a$ normalized by $\bar b$ by parity on the Sylow set. If $|C_P(\bar b)|>2$, its unique involution $\bar a$ has a square root there, by taking a power of an element of order at least four. Lift its cyclic group to a Sylow group in its inverse image in $A$. Its square must be $a$. Its image under $\rho_b$ contradicts (R). Thus $C_P(\bar b)=\langle\bar a\rangle$. In particular $\rho_a(b)$ cannot be inner, since an inner action makes $\bar b$ the product of an element of $S_a$ and an involution or identity of $Q_a$, hence centralizes $P$.

The number of cosets of $C_P(\bar b)$ in $P$ is even, so besides the identity coset a second one is fixed. Its representative $v$ satisfies $v^{-1}v^{\bar b}=\bar a$. Thus $\bar b^v=\bar a\bar b$. Lifting conjugacy through the odd kernel gives $ab\in t^G$. These conclusions hold for **every** such pair.

If $tO(G)$ is noncentral then such a pair exists by [III.1, isolated-involution theorem](../../RankTwo/01-isolation.tex). Keep $a,b$ as above. In $S_a\rtimes\langle\rho_a(b)\rangle$ the outer involution $\rho_a(b)$ is noncentral modulo the odd core. Indeed the odd core meets the normal simple subgroup trivially. Apply III.1 there to obtain a distinct commuting conjugate by an element $s\in S_a$. Then $\bar b,\bar b^s$ commute in $X_a$, since their commutator belongs to $S_a$ and acts trivially on it. Lift $\bar b^s$ to an involution $b'$ of $F$ by the fixed-group surjection. It is a conjugate of $b$ by the odd-kernel correction and differs from $b$. Now $bb'\in t^G$, commutes with $a$, and has nonidentity image in $S_a$. It is different from $a$. This contradicts the exclusion of an inner action at $a$.

This proves $|Q_t|_2=2$. The central Sylow subgroup $\langle\bar t\rangle$ gives a normal odd complement by [I.2, central Sylow transfer](../../OddOrder/02-solvable.tex). It is characteristic in $Q_t$ and $O(X_t)=1$, so it is trivial.

## 3. Tools for proving (R)

Suppose $D,x,y$ contradict (R). The following elementary tests will be used repeatedly.

1. If $U\le C_S(x)$ is normalized by $y$, then $[U,y]\le D\cap U$. For elementary abelian $U$ this is contained in $\langle x\rangle$. If $x\notin U$ and $U$ is a 2-group, the intersection is trivial. If $x\in U$ and there is no square root of $x$ in $D\cap U$, this intersection equals $\langle x\rangle$.
2. If $x\notin S$, then $D\cap S$ is odd. In particular $y$ centralizes every $y$-invariant subgroup $B\le C_S(x)$ having $O(B)=1$. Indeed $[B,y]\le D\cap B\le O(B)$.
3. If $x$ is represented by a linear unipotent involution $1+N$, its only eigenvalue is one. Every projective transformation centralizing it preserves the chosen representative exactly in conjugation, since a scalar is fixed by this eigenvalue condition. The same applies to inverse transpose followed by semilinear conjugation. Hence ordinary block calculations apply, and all unipotent subgroups used below inject through the scalar quotient.

The descriptions of automorphisms used here are proved on the actual models in [Linear §1](../../HighRank/balance/Linear.md), [Unitary §§1–3](../../HighRank/balance/Unitary.md), [Symplectic §1](../../HighRank/balance/Symplectic.md) and [OrthogonalGeometry §§1–4](../../HighRank/balance/OrthogonalGeometry.md). For the split quadratic eight-space one may conjugate $y$ into the semilinear subgroup. Indeed its permutation on the three families has 2-power order. The image also contains the transposition from a hyperbolic exchange preserving the point family, so either the given permutation fixes this family already or the image contains all of $S_3$ and one can conjugate to achieve this. Conjugate all the data together. The possible permutation of root lengths for the symplectic four-space is treated in §5.

## 4. Field and graph issues

In the linear case inverse transpose contributes a homomorphism to $C_2$, so $x=y^2$ has no inverse-transpose part. In the unitary case use the field changes of the coefficient field of size $q^2$ as in Unitary (6). In the orthogonal case normalize a semilinear similitude to a semilinear isometry by the unique square root of the multiplier. For symplectic groups assume for now $y$ preserves transvections and use the same normalization.

Suppose $x$ has nonidentity field projection $\sigma$. The representative of $x$ can be rescaled to square one. In the linear case use the norm to the fixed field for the scalar square, which is fixed by $\sigma$. In the formed cases the square of the isometric representative is scalar and must be one. For the unitary case this scalar has norm one and is fixed by the conjugation $\sigma$, giving the assertion in characteristic two. A basis fixed by the representative exists, since $v+xv$ and $cv+c^\sigma xv$ with $c^\sigma\ne c$ are fixed and span $v$. In the fixed basis the form descends. It is symmetric bilinear for the unitary case, alternating for symplectic and quadratic with nondegenerate polar form for orthogonal. Write $k_0$ for the fixed field. Because the field projection of $y$ squares to $\sigma$, $|k_0|\ge4$.

In the linear, symplectic and quadratic cases the embedded $\operatorname{PSL}_n(k_0)$, $\operatorname{Sp}_{2l}(k_0)$ or derived isometry group of the descended form is normalized by $y$. Indeed its matrix part is defined projectively over $k_0$ by commutation with $\sigma$, as seen by setting one nonzero entry to one. Inverse transpose also preserves the subfield linear group. The indicated groups have trivial odd core by [Linear (1)](../../HighRank/balance/Linear.md), [Symplectic §2](../../HighRank/balance/Symplectic.md) and [Orthogonal §§1–2](../../HighRank/balance/Orthogonal.md), respectively. Their membership in $C_S(x)$ follows by extension of the matrices, using commutators for the derived orthogonal group. Thus $y$ centralizes them by §3. In the linear case inverse transpose is then impossible, since it interchanges the two types of transvection cliques over the subfield. In all three cases comparing arbitrary scalar parameters of a single elementary group forces the field change of $y$ to fix $k_0$. Use $1+aE_{ij}$, transvections in one direction, or $t_e(a z)$ for a singular plane $\langle e,z\rangle$ in the quadratic case. Equality for parameter one fixes the corresponding linear difference matrix, then equality for every parameter fixes each scalar. This leaves field order at most two, a contradiction.

For the unitary case write $b$ for the descended nonsingular symmetric bilinear form. A representative of $y$ induces a semilinear similitude on the descended space by the same projective argument. Choose any nonzero $v$ with $b(v,v)=0$, available since $\sqrt{b(v,v)}$ is linear. The transvections $T_v(a)=1+a v b(v,-)$ for $a\in k_0$ belong to $C_S(x)$. Each is centralized by $y$. In fact its image by $y$ is another such transvection, and the product lies in $D\cap S$ of odd order. If the directions are perpendicular the transvections commute and must be equal. Otherwise the two lie in the embedded $\operatorname{SL}_2(k_0)$ on their nonsingular alternating plane, fixing its perpendicular complement. Their product belongs to the normal odd subgroup $D\cap\operatorname{SL}_2(k_0)$ there, trivial by Linear (1). Again all parameters are fixed, impossible.

## 5. The four-dimensional symplectic interchange

Here $q\ge4$. If $y$ does not preserve transvections, it interchanges the transvection class and the rank-two alternating class of [Symplectic §1](../../HighRank/balance/Symplectic.md), so $x$ still preserves transvections.

If $x$ has field part, its fixed group in $S$ is the entire symplectic group over the fixed field by the fixed basis in §4. It is normalized by $y$ and has trivial odd core even when the fixed field has order two, by Symplectic (1). By §3, $y$ centralizes it. It contains transvections, impossible.

If $x$ is linear it belongs to $S$. It cannot belong to either of the interchanged classes, so it is rank two and nonalternating. The list is exhaustive since $\operatorname{im}(x-1)$ is totally isotropic, and the block from a dual plane to the image is symmetric. In particular $x$ lies in the center of a Sylow 2-subgroup of $S$ by the explicit list of Sylow-center classes in Symplectic §1. The group $C_S(x)$ therefore has full 2-part. Choose a $y$-invariant Sylow subgroup there by parity. Its elementary center $Z$ of order $q^2$ contains $x$, and is the direct product of the two order-$q$ directions of transvections and alternating rank-two elements, respectively. The action of $y$ interchanges these directions. Thus $[Z,y]$ has order at least $q>2$, contrary to §3.

## 6. Linear unipotents

We may now take $x=1+N$ linear, $N^2=0$, $N\ne0$. First consider $S=\operatorname{PSL}_n(q)$. Set $r=\operatorname{rank}N,\ m=n-2r$. Choose blocks of sizes $r,m,r$ adapted to image and kernel, with the only nonzero block of $N$ equal to the top right identity. The group
$$
 U=\left\{\begin{pmatrix}I&A&B\\0&I&C\\0&0&I\end{pmatrix}\right\}
$$
is contained in $C_S(x)$ and is normalized by $y$, even if $y$ is a duality. For a duality the annihilator flag reverses, and the resulting flag is the image-kernel flag of the transformed $N$. Write $T$ for the subgroup with $A=C=0$. It is elementary abelian and central in $U$.

We have $D\cap U=\langle x\rangle$. Otherwise it contains an element $u$ squaring to $x$, hence $AC=I_r$. Its commutators with the elements having only the $C'$ block off-diagonal give all matrices $AC'$ in $T$, so $T\le D$. This forces $r=1,q=2$. Now $m\ge2$ by the excluded parameters. Take $0\ne w\in\ker A$ and let $g=1+wA$ on the middle block. It fixes $A$ under right multiplication and sends $C$ to $C+w$. Its block extension lies in $C_S(x)$. The commutator with $u$ in $D\cap U$ is then a noncentral involution, since it has just one nonzero block modulo $T$. This proves the assertion.

Consequently $[U,y]\le\langle x\rangle$. If $m>0$, $y$ acts trivially on $U/T$. A duality interchanges the two nonzero summands, so is impossible. For a semilinear action this triviality on all $A,C$ kills the field change and gives the same scalar on each of the three diagonal blocks, by testing matrix units and their multiples. Hence $y$ lies projectively in $U$, impossible.

When $m=0$ one has $r\ge2$. On $T$ the action of $y$ fixes every matrix modulo the additive order-two group $\{0,I\}$. If $q>2$, compare a rank-one matrix and its multiples by scalars different from zero and one. Independence from $I$ forces the field action to be trivial and the displacement zero. If $q=2$, $r\ge3$ and the difference of two rank-one matrices has rank at most two, so the same assertion follows. A duality cannot fix all rank-one matrices, since it interchanges common-image and common-kernel families. The remaining action centralizes $T$ and comparison of matrix units gives equal scalar diagonal blocks. Again $y\in U$ projectively, a contradiction.

## 7. Unitary and symplectic unipotents

In a unitary or symplectic space the image $R$ of $N$ is totally isotropic, the kernel $R^\perp$, and $N$ self-adjoint by $x=x^{-1}$. Use blocks $R,E,R'$ with $R'$ a totally isotropic dual, $\dim R=r,\ \dim E=m$. The top right block $X$ of $N$ is nonsingular Hermitian or symmetric. Take $J$ the Gram matrix on $E$ and star the conjugate transpose or ordinary transpose, respectively. Then
$$
 U=\left\{\begin{pmatrix}
 I&A^*J&B\\0&I&A\\0&0&I
 \end{pmatrix}:\ B+B^*=A^*JA\right\}
 \le C_S(x)
$$
is normalized by $y$. Every $A$ occurs by the trace map on the diagonal in the unitary case and alternation of $J$ in the symplectic case. Let $T$ have $A=0$.

Again $D\cap U=\langle x\rangle$. If $u\in D\cap U$ squares to $x$, then $A^*JA=X$ and $A$ is injective. The commutators with arbitrary $A'$ give $A^*JA'+(A^*JA')^*$ in $D\cap T$, which is contained in $\langle x\rangle$. The first summand ranges over all matrices. Hence all Hermitian matrices in the unitary case, or all alternating matrices in the symplectic case, form a space of order at most two. In the symplectic case $X$ itself is alternating under this square-root hypothesis. Thus the only possibilities are $r=1,q=2$ in the unitary case or $r=2,q=2$ in the symplectic case.

In the first case $m\ge2$ and the column $A$ has nonzero norm. Some isotropic vector $v$ in $E$ pairs nontrivially with it since isotropic vectors span, by [Unitary §1](../../HighRank/balance/Unitary.md). Commute $u$ with the transvection into $v$ extended on the middle block. The resulting element of $D\cap U$ has nonzero isotropic column and thus is an involution different from $x$. In the second case use any nonzero vector pairing nontrivially with the image of $A$. The corresponding symplectic transvection gives a nonzero rank-one difference of $A$ blocks, whose Gram matrix is zero by alternation. This gives the same contradiction.

Thus $y$ acts trivially on $U/T$. If $m>0$, comparison of all $A$ matrices kills the field action and forces identical scalar diagonal blocks on $E$ and $R'$. In the unitary case this scalar has norm one and in the symplectic case it is one, by the isometry condition on $E$. Duality gives the same scalar on $R$. Hence $y\in U$ projectively, impossible.

When $m=0$ the space represented by $T$ contains all Hermitian or symmetric matrices $vv^*$. Here $r\ge2$. Each is fixed modulo $\{0,X\}$. For $q>2$ compare base-field multiples as in §6 using independence from $X$. For $q=2$ we have $r\ge3$ by the exclusions, so the rank argument of §6 applies. All $vv^*$ are fixed exactly. Thus the semilinear action on $R$ preserves every coefficient-field line. Testing the coordinate lines and their pairwise combinations forces it to be scalar with trivial field change, also in the unitary case over $\mathbf F_{q^2}$. Fixing one $vv^*$ gives norm one or square one, respectively. Again $y$ is projectively in $U$.

The orthogonal proof continues in [Quadratic.md](Quadratic.md). The bounds and input comparison in its last section apply to the whole proof.
