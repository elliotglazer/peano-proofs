# Central strongly closed subgroups seen in a proper section

## 1. The local hypothesis

Let $G$ be finite nonabelian simple, $P$ a Sylow two-subgroup, and $A\le Z(P)$ nontrivial elementary abelian. Assume
$$
                a\in A,\quad a^g\in P\quad\Longrightarrow\quad a^g\in A.
                                                                    \tag{1}
$$
Write $N=N_G(A)$, $C=C_G(A)$. We need the following inductive hypothesis **only on proper simple sections** of $G$.

> If a nonabelian simple section has a nontrivial elementary abelian strongly closed subgroup central in its Sylow two-subgroup, either that Sylow subgroup is abelian or the group is $\mathrm{Sz}(q)$ or $\mathrm{PSU}_3(q)$ for even $q$. In all cases the subgroup is the full group of elements of square one in the Sylow center.

The abelian alternatives and their centralizer properties are precisely [AbelianSlots §§1–2](../lifting/AbelianSlots.md) with [AbelianSylow](../lifting/AbelianSylow.md). No recognition in the nonsoluble rank-three alternative is needed. In each alternative the normalizer of the Sylow subgroup has a transitive cyclic group on the nonidentity elements of this central elementary group, by those papers and [II.2](../../Embedding/02-models.tex). In particular the last sentence of the hypothesis follows from the preceding one, even for a subgroup of a priori unknown dimension.

We use the notation
$$
 H_d=C_G(d),\qquad U_d=O(H_d),\qquad X_d=H_d/U_d,
$$
where $O$ denotes the odd core. The following calculations apply also when $d$ is an involution centralizing $A$ but outside $A$. All $2$-subgroups are identified with their images through odd kernels when only their multiplication or an induced action is in question.

## 2. Fusion

Any two-subgroup containing $A$ centralizes it. Indeed every Sylow subgroup containing $A$ has $A$ as its transported copy of $A$, by (1) and order. More generally $N$ controls all fusion on $P$. Given $B,B^g\le P$, both $A$ and $A^g$ centralize $B^g$. In $C_G(B^g)$ conjugate $A^g$ into a Sylow subgroup containing $A$. In any two-subgroup containing the two copies they are equal by (1), so this correction preserves the specified map on $B$ and makes the conjugator normalize $A$.

The group $N/C$ is odd, since $P\le C$, and is induced by $N_G(P)$ by matching Sylow subgroups in $C$. Hence every $N$-invariant subgroup of $A$ remains strongly closed. We may take $A$ minimal nonzero with this property, so $N/C$ acts irreducibly. Its fixed group is trivial by the isolated-involution corollary of [III.1](../../RankTwo/01-isolation.tex), in particular $\dim A\ge2$. Minimality will be imposed where used.

In $X_d$ the image of $A$ is again central in every Sylow subgroup containing it, and strongly closed there. To see this, lift such a Sylow subgroup over $U_d$ with the actual $A$ in it. On conjugating a subgroup of $A$ into the projected Sylow subgroup, adjust inside the preimage through $U_d$ by Sylow conjugacy. The adjusted elements are in $A$ by (1), as can be checked in a Sylow subgroup of $G$ containing that lift. This proves both assertions.

## 3. Action on one component

Fix $d$ as above. Write $X=X_d$, $S$ for a Sylow two-subgroup of $X$ containing $A$, $D=O_2(X)$, and $J$ for any component of $X$. Thus $J$ is subnormal quasisimple and $Z=Z(J)$ is a two-group since $O(X)=1$. Put $Q=S\cap J$, a Sylow subgroup of $J$. The subgroup $A$ normalizes $J$, since it centralizes $Q$ and all other components commute with $J$, whereas $Q$ contains a member outside $Z$. Call $J$ moving if $[A,J]\ne1$.

**Claim.** A moving component is simple, and
$$
       V=A\cap J=\Omega_1(Z(Q)),\qquad A=V\times C_A(J).         \tag{2}
$$
Here $\Omega_1$ on a center means its subgroup killed by two. The simple group $J$ is one of the inductive alternatives in §1. Each element of $A$ acts on $J$ by the indicated $V$ coordinate.

First the image of $A\cap J$ in $J/Z$ is nontrivial. Otherwise choose $a\in A$ acting nontrivially on $J$. It acts nontrivially also on $J/Z$ by perfectness and central displacement. If the action were inner there by an element of $J/Z$, one still uses the external semidirect product
$$
                         (J/Z)\rtimes\langle a_*\rangle
$$
with an abstract involution acting by this automorphism. Its odd core is trivial since an odd normal subgroup projects trivially to the quotient of order two. A conjugate of $a_*$ in the Sylow subgroup $(Q/Z)\times\langle a_*\rangle$ differs from $a_*$ by the image of a displacement $a^j a$ lying in $QZ=Q$ for some $j\in J$. But $a^j\in S$ gives $a^j\in A$, so the displacement is in $A\cap J$ and has trivial image. This isolates $a_*$, contradicting III.1.

The image of $A\cap J$ is central in $Q/Z$ and strongly closed in $J/Z$, since a conjugate landing in $Q/Z$ lifts inside $Q$. Apply §1 to this proper simple section. In particular the image is the full subgroup of the Sylow center killed by two. If $Q/Z$ is abelian, it is elementary by AbelianSlots. Hence $Q=(A\cap J)Z$ is abelian. Transfer to $Q$ detects $Z$ by the odd power on that central subgroup, so perfectness gives $Z=1$.

In the two nonabelian cases we give the central kernel argument explicitly. In $J/Z$ take a generator of the cyclic pair torus at the Sylow subgroup, and lift it to an odd-order element $h$ normalizing $Q$. It normalizes $A\cap J$ by strong closure and acts trivially on $Z$. Thus $V_0=[A\cap J,h]$ maps isomorphically onto the full subgroup of elements of square one in $Q/Z$ by odd averaging and transitivity of the pair torus. In particular $V_0\le Z(Q)$. The quotient $Q/V_0$ is a central extension by $Z$ of the additive group of size $q$ in the Suzuki case or $q^2$ in the unitary case. The scalar order of $h$ there is $q-1$ or $(q^2-1)/(3,q+1)$ respectively. By the digit test of [FixedLines §2](../lifting/FixedLines.md) no two of its binary eigencharacters are inverses. Thus the invariant binary commutator to $\Omega_1(Z)$ is zero. Averaging on the resulting abelian $Q/V_0$ projects onto $Z$, its fixed subgroup. Transfer to $Q/Q'$ followed by this projection detects $Z$, again giving $Z=1$. This use of FixedLines needs only its eigencharacter calculation on the two models, including the unitary parameter four.

It remains to determine the action on $J$ by $A$, which centralizes $Q$. In the abelian cases use [AbelianSlots (3)](../lifting/AbelianSlots.md). At Suzuki, automorphisms fixing $V$ pointwise come from $Q$ by [SuzukiLines §1](../lifting/SuzukiLines.md). At unitary, [UnitaryLines (1)](../lifting/UnitaryLines.md) puts these automorphisms in $Q$ extended by norm-one scalars and conjugation. To centralize $Q$ requires trivial action on the two-dimensional norm space, so only the inner $Q$ remains. In either case the centralizer automorphisms come from $Z(Q)=V$. These two calculations use only the pair torus and root matrices. This proves (2).

## 4. All moving components

Use $J_i$ for the moving components, $V_i=A\cap J_i$, and $B_i=C_A(J_i)$. They give
$$
 \begin{split}
 A&=(A\cap D)\times\prod_i V_i, \qquad
 B_i=(A\cap D)\times\prod_{j\ne i} V_j,\\
 X&=\Big(\prod_i J_i\Big)N_X(A).                               \tag{3}
 \end{split}
$$
Indeed the $V_i$ commute with all other components. Correct each element of $A$ by its $V_i$ coordinates to centralize the layer. The remainder centralizes $D$ as well, since $D\le S$. The centralizer of $D E(X)$ lies in that product by [Components §3.1](../../B5/Components.md), and the center of the layer is contained in $D$. This proves the decomposition. For the last equality $A\le D E(X)$ and one can put any conjugate of $A$ into $S\cap D E(X)$ by conjugation in $D E(X)$. By strong closure this gives $A$. The factors outside the moving list centralize $A$.

Every $J_i$ is normalized by $S$ since $S$ fixes $V_i$ pointwise. There is an element of $N_X(S)\cap J_i$ inducing a Singer cycle on $V_i$ and fixing $B_i$. For the abelian Sylow cases $S$ acts on $J_i$ by inner elements of $V_i$ by AbelianSlots (3). In the Suzuki and unitary cases $S$ acts by $Q_i=S\cap J_i$ and possibly, in the unitary case, one extra reflection on the norm space. In this last case use the plane torus of order $q-1$ in the linear group on the hyperbolic pair as in UnitaryLines §1. Its scalars on the norm space are exactly the nonzero scalars of the small field, so it commutes there with every norm-one scalar and every reflection. Thus in all cases a suitable rotating element $h$ from $J_i$ has $[S,h]\le Q_i$, as is seen by restricting the commutator to the centerless $J_i$. Hence $h$ normalizes $S$.

When $d\in Z(P)$ take $S$ to be the image of $P$. The rotation lifts to $N_G(P)\cap H_d$ by Sylow adjustment over $U_d$. For the actual action on $P$ we have
$$
                         [P,h]\le Q_i,                           \tag{4}
$$
where $Q_i$ now denotes its inverse image inside the identified $P$. If $d\in A$ the rotation always lifts in this way. Even for other $d$ it lifts to $N_G(A)$ by adjustment on $A$ alone.

## 5. The common centralizer

Let $d,u$ be distinct commuting involutions centralizing $A$, and consider first the case $u\in A$. As in [AbelianSlots §4](../lifting/AbelianSlots.md) the common subgroup $H_d\cap H_u$ maps onto $C_{X_d}(u)$ with odd kernel. Identify the quotients by odd cores from both ends, with their copies of $A$. We retain a moving component of the common quotient only when $A$ acts nontrivially on it. For the list read from $X_d$, take each moving pair $(V_i,B_i)$ and put $v=u_{V_i}$ in (3).

* For $v=1$ retain $J_i$ and the same pair.
* For $v\ne1$ in the nonsoluble rank-three case of AbelianSlots (1), retain the simple projective factor in $C_{J_i}(v)$ there. The new pair consists of its Sylow four in $V_i$ and $B_i\langle v\rangle$.
* Otherwise retain nothing.

Indeed $u$ preserves every component, and $A$ centralizes each nonmoving component. By [LocalTransfer §§1–2](LocalTransfer.md) the full list in the quotient comes from the fixed groups in these coordinates. For the moving list all coordinates are centerless, and the stated fixed groups are soluble outside the two listed cases by AbelianSlots §2 and II.2. Every retained subgroup is itself simple, subnormal in the common group on this side, and intersects its odd core trivially. Its centralizer in $A$ is therefore unchanged after division by that odd core. The intersection with $A$ is unchanged too, since the odd core centralizes the simple subgroup by subnormality and an involution in the product must then lie in the simple subgroup.

These identifications are consistent in any common subgroup obtained by requiring several members of $A$ to be fixed. Simultaneous fixed subgroups lift through the odd kernels as in §2. A full moving component remains full as long as all the indicated coordinates are trivial. A surviving rank-three fixed factor becomes soluble when a second independent coordinate acts, by the centralizer of an inner involution on its projective line. This proves the required consistency wherever the same pair is retained.

Here is a second useful consequence for the odd kernels:
$$
             C_{U_u}(d)\ \longrightarrow\ O(C_{X_d}(u)).        \tag{5}
$$
The containment of the image holds by normality and surjectivity. This image centralizes $D=O_2(X_d)$ since $u$ centralizes $D$, and it centralizes every component fixed pointwise by $u$ since the product of those components is normal in $C_{X_d}(u)$ and has odd core one. The other components are moving and are individually preserved by this image. Indeed their inner labels $v$ generate a normal elementary abelian subgroup of $C_{X_d}(u)$, so the odd normal subgroup centralizes them and cannot permute the associated coordinates.

On a moving component the image acts trivially except possibly when that component is $\mathrm{PSL}_2(s)$ for odd $s>5$ with a Sylow four and $v\ne1$. For a nontrivial label on an abelian Sylow factor of rank at least three use [AbelianSlots (4)](../lifting/AbelianSlots.md). The fixed subgroup of that factor has odd core one and so is centralized, and its centralizer in the automorphism group is a two-group. For $s=5$ the same conclusion follows since the centralizer of the Sylow four in the full automorphism group is that four. In Suzuki and unitary the fixed group at $v$ contains the normal root subgroup $Q_i$ and has trivial odd core. In fact it lies in the point stabilizer since $v$ fixes just that point, and the torus acts faithfully on $Q_i/V_i$. The centralizer of $Q_i$ in the automorphism group is a two-group by §3. This proves the claim.

In particular if all these actions are trivial then the image in (5) is trivial by self-centralization of $D E(X_d)$ and the fact that its center is a two-group. The assertions about the odd normal subgroup apply to $O(C_{X_d}(u))$ itself. They apply unchanged with $u$ replaced by $ud$, because $d$ is central in $X_d$.

## 6. A proper subgroup containing centralizers

The following consequence of (1) will be used to detect when a proposed proper subgroup is too large. Suppose a proper subgroup $M$ of $G$ contains $N$ and every $H_a$ for $a\in A^\#$. Then $N$ is transitive on $A^\#$.

Indeed let $I$ be the union of the nonidentity members of the conjugates of $A$. A member of $I$ in $M$ is $M$-conjugate into $A$ by Sylow conjugacy and strong closure. Each $a\in A^\#$ fixes exactly one coset of $M$. If $a^g\in M$, adjust on the right by $M$ to have $a^g\in A$. Then by §2 some member of $N$ has the same action on $a$, and $H_a\le M$, giving $g\in M$. By conjugation the unique fixed coset assertion holds for all $I$. In particular two commuting members have the same fixed coset, since a commuting permutation preserves a singleton fixed set.

For two members $a,b$ of $I$ with different fixed cosets, the product has odd order. Otherwise let $w$ be its involution power. The involution $aw$ is conjugate to $a$ or $b$ in the dihedral subgroup. As $a,aw$ commute they lie together inside a conjugate of $A$ by (1) and Sylow conjugacy. Thus $w\in I$ and commutes with both $a,b$, impossible. The odd product now makes $a,b$ conjugate. Comparing any two members attached to the same coset with one at a different coset yields a single conjugacy class. Fusion control proves the assertion. We did not assume that the conjugates of $A$ inside $M$ were disjoint.

## 7. Bounds

The comparison at one component passes from a proper involution centralizer to a simple section of strictly smaller order. A second operator of order two acts on the explicitly formed simple table in the isolation argument. The only enlargement used there is a semidirect product of twice that order. All component and conjugacy lists use subgroup and map masks on the given tables as in LocalTransfer §7. The root and torus calculations are on the three concrete models and the abelian Sylow alternatives of AbelianSlots, with the indicated parameters at most the simple section order. The dependencies here are the earlier Parts, the AbelianSylow proof, the independent model calculations and the stated proper-section hypothesis.
