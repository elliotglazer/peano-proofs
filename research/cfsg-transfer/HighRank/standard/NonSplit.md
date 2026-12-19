# A cyclic quotient of order four over an alternating subgroup

## 1. The remaining quotient shapes

Let $H=C_G(t)$ for an involution $t$, let $X=H/O(H)$, and assume
$X$ has a normal subgroup $L\cong A_m$, $m\ge8$. Put $Q=C_X(L)$
and assume $r_2(Q)=1$. As in [Roots](Roots.md), bars denote
images modulo the odd kernel. If $|Q|_2\ge4$, Theorem R gives
$tO(G)\in Z(G/O(G))$. In the remaining case $Q=\langle\bar t\rangle$.
Indeed its central Sylow subgroup has a normal odd complement by
[I.2, c02:burnside](../../OddOrder/02-solvable.tex), and $O(Q)=1$.

Conjugation on $L$ gives $X/Q$ between $A_m$ and $S_m$. Use the
[letter automorphism argument](../../B5/Alternating.md#1-elementary-facts-used-in-recognition).
The inner subgroup is $L\times Q$. If there are outer actions then
$X/L$ has order four. It is either elementary abelian or cyclic.
In the first case an index-two subgroup of $X$ complementary to
$Q$ maps isomorphically onto $S_m$. In the second case every lift
of a transposition squares to $\bar t$, and every involution
belongs to $LQ$. In fact $X$ is the subgroup of $S_m\times C_4$
given by equality of permutation parity and residue modulo two.
This follows by mapping simultaneously onto $X/Q$ and $X/L$,
checking the kernel and the order.

**Theorem N.** If $X/L$ is cyclic of order four and $m\ge12$, then
$tO(G)\in Z(G/O(G))$.

## 2. Full translations

Suppose the conclusion fails. Use $m=4k+r$, $0\le r<4$, and
$\bar V$ a product of independent regular fours on $k$ disjoint
four-sets. Choose a Sylow lift $E=\langle t\rangle\times V$ of
$\langle\bar t\rangle\times\bar V$ in $H$. The argument of
[Fusion §§2–6](Fusion.md) gives
$$
              \operatorname{Aut}_G(E)=V\rtimes
                         (\operatorname{GL}_2(2)\wr S_k),
$$
with translations fixing $V$ pointwise and taking $t$ to $t+v$.
Here is a check of the changed hypotheses.

* Every involution maps into $LQ$. The exclusion of a conjugate
  of $t$ in $L$ still works. At such a conjugate $x$, use the
  homomorphism $C_G(x)\to C_4$ that is nonzero at $x$. This kills
  the derived group and odd kernel in the same way as the earlier
  map to $C_2$.
* Hence all commuting conjugates are represented in $E$ after
  $H$-conjugation. At any of them, the image of $E$ is a product
  of its central involution and a rank $2k$ elementary group in
  the alternating subgroup, since all involutions are inner.
  The alternating normalizer action alone moves every vector
  outside that central line in the sense of having no common
  fixed vector there. Thus the orbit of $t$ in
  $\operatorname{Aut}_G(E)$ is nontrivial.
* The action fixing $t$ on $V$ is now the full plane group, since
  every letter permutation lifts. The minimum-weight argument,
  the two-plane contradiction on three coordinates and the
  weight-one conclusion go through with no parity correction.

## 3. Squares recover the missing line

The centralizer $D=C_G(E)$ lies in $H$. Its image is the full
$C_X(\bar E)$. For any lift of an element centralizing $\bar E$,
adjust it by an odd-kernel element to normalize $E$, using
Sylow conjugacy above $\bar E$. It then centralizes $E$ since
the projection of $E$ is faithful.

On letters the centralizer of the independent regular fours is
their product times $S_r$ on spare letters. A centralizing
permutation must preserve each four-set as the support of its
regular four. On it the centralizer of that regular abelian group
is itself. By the description of $X$ in §1 every such permutation
lifts to an element of $C_X(\bar E)$. Therefore
$$
 D/O(D)\simeq
 \begin{cases}
        V\times C_4 & (r=2,3),\\
        E           & (r=0,1).
 \end{cases}
$$
Indeed for $r=3$ the extra alternating group of order three
is normal in the group on the spare letters and deleting it
leaves the cyclic quotient. In the first case the unique
nontrivial square is the image of $t$, since a transposition on
the spare letters has a lift squaring to $\bar t$. This is
invariant under $N_G(E)$, contrary to translations and injectivity
of $E\to D/O(D)$.

Now let $r=0,1$. In $N_G(E)/O(D)$ the subgroup $D/O(D)$ is
identified with $E$. Choose $\gamma\in N_H(E)$ lifting a
transposition on the first four-set, using the same adjustment
as above. Its square maps to $\bar t$ and lies in $D$, so
$\gamma^2=t$ modulo $O(D)$. Choose $g\in N_G(E)$ acting by a
translation with nonzero coordinate $v$ on just the second plane.
These actions commute on $E$. Thus in the indicated quotient
$\gamma^g=\gamma e$ with $e\in E$, and
$$
     t+v=(\gamma^2)^g=(\gamma e)^2=t+[e,\gamma]
$$
in additive notation on $E$. But $[E,\gamma]$ is in the first
plane. This contradiction proves the theorem.

## 4. Application to a standard simple alternating subgroup

Let $L_0\cong A_m$ be standard in a nonabelian simple $G$, with
$C=C_G(L_0)$ of $2$-rank one. Choose an involution $t\in C$. Then
$H=C_G(t)\le N_G(L_0)$ by uniqueness of attachment. It contains
$L_0$, whose image $L$ in $X$ is faithful and normal. Since
$[L_0,O(H)]\le L_0\cap O(H)=1$, a member of $H$ centralizing
$L$ modulo $O(H)$ actually centralizes $L_0$. Hence $Q$ is the
image of $C_C(t)$. The group $C_C(t)$ contains a Sylow
$2$-subgroup of $C$, by taking one through $t$ and using uniqueness
of the involution in it. Thus $r_2(Q)=1$ and $|Q|_2=|C|_2$.

For $m\ge12$ the only possible shapes in this rank-one case
are consequently $2\times A_m$ and $2\times S_m$, with the
distinguished involution in the first factor. This reduction
uses the stated normal simple subgroup. A quasisimple double
cover with central involution is a different case.

The argument uses the same bounded lifts, Sylow tables and
elementary group maps as [Fusion §7](Fusion.md#7-scope-and-comparison).
All square tests and odd-core quotients are taken in subgroups
of the input table. No classification of central extensions is
needed.
