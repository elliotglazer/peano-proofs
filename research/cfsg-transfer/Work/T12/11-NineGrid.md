# A reciprocal grid at nine

## N1. The entry

Take [10 L1](10-LargeCrossing.md) with $q=9$, $M=A_6$
by [III.15](../../RankTwo/15-indices.tex), still under the
singleton hypothesis with all $r_2(Q_i)\ge2$. We will obtain
the ten-letter answer. Here we reduce to two linked dihedral
eights. [12](12-NineRecovery.md) gives the reconstruction.

Use the following elementary facts, with the details on the
exceptional automorphisms in [Six §2](../../HighRank/standard/Six.md).

* An inner involution centralizer in $M$ is a dihedral eight.
  A projective exterior involution has centralizer of order
  ten there. In the full automorphism group neither of these
  centralizers has order divisible by three, since the outer
  group has order four.
* A field involution $h$ has $C_M(h)\simeq S_4$, and its
  automorphism centralizer is $\langle h\rangle\times S_4$.
  Indeed in the fixed basis its fixed projectivities are
  $\operatorname{PGL}_2(3)$, all of square determinant over
  the larger field. A further semilinear element differs
  from a projectivity by $h$.
* Either orbit of inner fours may be labelled as the regular
  four on four letters with two spare. Its normalizer in $M$
  is the parity-corrected $S_4$ on those letters. Exactly one
  field involution centralizes this normalizer, namely the
  transposition on the spare pair. All field involutions are
  induced by odd letter involutions, and the centralizer in
  $S_6$ of this $S_4$ is just that transposition and the
  identity. The two fours through the central involution in
  a Sylow eight are of opposite types. Indeed in coordinates
  with one regular, the other consists of the even flips of
  the two pairs in its central involution and the spare pair.

Use a minimal nonempty conjugation-invariant subset of $\Delta$
closed under matching. The large crossing argument of 10 L1
applies to this subset. We retain the letter $\Delta$ for it.
In L2 use the following replacement for the field step.
An involution with field action at $b$ fixes $S_4$ in $M_b$.
The inner generator of the acting four belongs to this
$S_4$ and acts nontrivially on it since it is centreless.
The displacement subgroup has image containing the normal
four, as every nonidentity normal subgroup of $S_4$ does.
Thus $[C_{K_b}(g),F]\le R_g\cap K_b$ still contains an
involution. This suffices on both uses in L2. We obtain
a reciprocal internal pair $b,f$ with the notation
$S,A,B,P,P'$ of 10 L3. In particular $Q_b,Q_f$ are
two-groups, $A,B$ commute, and $A,B$ are dihedral eights.

## N2. The field comparison in place of nonsolubility

Suppose $i,j$ are crossed with both $Q_i,Q_j$ two-groups.
Then field action at either end is equivalent to field
action at both, and in that case
$$
                     |C_{R_i}(j)|_2=2.                         \tag{7}
$$
Let $D=H_i\cap H_j$ and assume field action at $i$.
Now $\alpha_i(D)=\langle\alpha_i(j)\rangle\times S_4$,
since it contains the inner centralizer by fixed lifting
and the indicated field involution. In particular
$\alpha_i(D)$ has trivial odd core. The normal odd subgroup
$C_{B_j}(i)$ maps trivially there. Thus the kernel of
$\alpha_j$ on $D$ has two-group image under $\alpha_i$.
Hence $3\mid |\alpha_j(D)|$, proving field action at $j$
by N1. This reasoning did not assume that the odd kernels
had orders prime to three.

For (7) the image of $C_{R_i}(j)$ at $j$ is a normal
two-subgroup, since $C_{B_i}(j)$ has trivial image there.
It centralizes the image of $C_{K_i}(j)$, by the same
vanishing on the commutators. The latter image has order
divisible by three, by applying the preceding kernel test
to $C_{K_i}(j)$ which surjects at $i$ onto $S_4$.
In $\langle\alpha_j(i)\rangle\times S_4$ a normal
two-subgroup centralizing such an image lies in the
first factor. Indeed a three-cycle acts without nonzero
fixed point on the normal four of $S_4$. The remaining
projection kernel in $R_i\cap R_j$ is odd, proving (7).

This supplies every use of the field comparison in
[10 L3–L5](10-LargeCrossing.md). In particular if a
reflection $x\in B$ has field image at $b$, it is conjugate
to $b$ in $H_f$, so $Q_x$ is a two-group and (7) gives
$C_P(x)=\langle b\rangle$. Thus the obstruction in L3
would again give one conjugacy class closed under matching
and a pair of distinct matched classes. This contradicts
the minimal choice in N1. We therefore have a grid.

## N3. Excluding the mixed labels

Use [07 §5](07-ReciprocalGrid.md) on any grid $V=EF$
as there. The independent $S_3$ actions and the matching
equivalence apply unchanged. If any mixed point $v=bf$
were selected, all fifteen would be. The kernel of
$\alpha_v$ on $V$ meets neither pure plane, and its
dimension is at most two. Dimension two is impossible
by the graph and transposition argument there, regardless
of field actions.

In dimension one the image is a rank-three elementary
subgroup of $\operatorname{Aut}(A_6)$. Its projective
part is an inner four $D$. Indeed a projective elementary
group has rank at most two and an involution with field
part cannot have exterior determinant. Multiplying by
any projective member shows all determinants trivial.
The entire image centralizes $D$. This centralizer in
the automorphism group is exactly $D\times\langle h_0\rangle$
where $h_0$ is the field involution centralizing $N_M(D)$.
The projective centralizer is $D$ by the eigenline
pair calculation, and $h_0$ exists by N1. Consequently
every element normalizing this elementary eight fixes
$h_0$, by the intrinsic field test and uniqueness in N1.

This is incompatible with the independent transpositions
on the two pure planes fixing $b,f$. On $V/\langle v\rangle$
their common fixed space is the line of $b$, since the two
remaining basis vectors change separately by $b,f$.
The corresponding image of $b$ is inner, being a displacement
of a vector under a normalizing action and hence trivial
in the abelian outer group. Both transpositions are induced
in $H_v$ and would have to fix the noninner $h_0$.
This proves
$$
                         V\cap\Delta=E^\#\cup F^\#.            \tag{8}
$$

Thus the direct conjugation proof of
[08 S1–S5](08-Swaps.md) applies at nine as well. Its only
use of $q\ne9$ was the mixed-label test. Moreover
[T09 H1–H6](../T09/FourGrid.md) applies with (7) in place
of [G2](../T09/Grid.md) on field actions and (8) for
mixed labels. For precision, H3 first excludes matching
between the two distinct pairs by (C1) and centrelessness.
It then compares the four actions, whose field alternatives
are simultaneous by N2, since all four $Q$'s are two-groups
by the conjugate reciprocal pairs. In the projective case,
the inner-reflection exclusion of G3 uses the derived
rotation test of H3 and, at its last step, the incompatibility
of field at one end and projective action at the other.
Use N2 there too, with the kernel at the new reflection
conjugate to one of the original kernels. The exterior
case uses the quarter rotations of T09 E2–E5, yielding a
conjugate interchange excluded by 08. In the field case
(7) is exactly the bound forcing the opposite reflection
parity. The remaining H3–H6 use the dihedral groups,
the marked Sylow calculation and T05 on $H_v$, with
no use of simplicity of a smaller projective line.
In particular (1a) in [09](09-GridCompletion.md) holds
and the nine intersections of odd cores generate an odd
group $W$. We will also use the nonisolated alternative
of H3–H5 in 12.

## N4. Which dihedral groups occur

Use the notation $A=S\cap K_b$, $B=S\cap K_f$ and
$P=S\cap R_b$, $P'=S\cap R_f$. Thus $E\le B\cap P$ and
$F\le A\cap P'$. Call $B$ linked if $B\not\le P$, and
likewise for $A$ with $P'$. This is exactly the usage
of T09 H2 because the grid reflections belong to the
appropriate kernels. If $B$ is linked then $B\cap P=E$
and every reflection in $B-E$ has field action at $b$,
by the correction argument of 10 L3. We claim
$$
                         P=E\quad(B\text{ linked}).            \tag{9}
$$
Indeed the image of $S$ at $f$ contains no element with
exterior determinant. Commuting such an element with the
grid reflection in $E$ would put a generating rotation
of $B$ in $P$, as in T09 H3. More explicitly, in
[08 (S3)](08-Swaps.md) the odd exponent of the full
rotation doubles to an odd power of the inner rotation,
and the signed field power fixes the inner reflection.
The commutator belongs to $P\cap B$ by normality.

Thus $\alpha_f(P)\le\alpha_f(B)\times\langle h\rangle$
where $h$ is the signed field involution, centralizing
the inner dihedral eight. The intersection with that
eight is $\alpha_f(E)$. Otherwise a lift of an additional
inner reflection in $P$ would belong to $B$ by the
displacement test 07 (2) on its matched four through $b$.
A further rotation also yields such a reflection after
multiplication by the grid reflection. If there were
a field element in $\alpha_f(P)$, multiplication by the
contained four would give $h$ or $h\alpha_f(x)$ for a
chosen reflection $x\in B-E$. The corresponding member
of $P$ commutes with $x$ by joint injectivity, contradicting
(7). This proves (9). The symmetric assertion holds when
$A$ is linked.

If just $B$ were linked, all involutions of $R_b$ would
be conjugate to $b$ by (9), since $E\le K_f$ and $P$
is Sylow in $R_b$. But $Q_f$ has order at least eight
since $A\le P'$, whereas $Q_b$ has order four.
This violates the minimality of N1. The case of just
$A$ linked is symmetric.

If neither is linked use the two-four argument of
[10 L6](10-LargeCrossing.md) at nine. For clarity on
generation, each of the two fours in an inner Sylow
eight gives by its involution centralizers the normalizer
of that four of order $24$, by [Six (2)](../../HighRank/standard/Six.md)
after labelling it regular. These two groups are distinct
since each has just one normal four. Each is maximal of
index fifteen in $A_6$, by impossibility of indices three
and five, so together they generate. Independence of $W$
through $b,f$ and the single involution class then suffice
exactly as in 10 L6. This excludes the case by T08 H.

We are left with **both linked**. By (9),
$$
    P=E,\qquad P'=F,\qquad
    Q_b\simeq Q_f\simeq C_2^2,\qquad S=A\times B .             \tag{10}
$$
For the last equality the image at $b$ is inside an inner
dihedral eight times a field involution, with kernel of
order four. The product $AB$ has order $64$, already
the upper bound. Moreover $S$ is Sylow in $H_b,H_f$.
Indeed in $X_b$ every outer action in the image has a
representative centralizing the image of $f$ by the
single involution class in $M_b$. The preimage of that
centralizer in $D$ maps onto it by odd lifting, so the
outer image at $b$ has no exterior determinant and is
exactly the order-two field image. Thus
$$
          |X_b|=360\cdot4\cdot2=2880,\qquad |X_b|_2=64,
$$
and similarly at $f$. The action of $x\in B-E$ on $E$
for an involutory $x$ is the transvection with fixed
line $\langle b\rangle$, as seen inside $B$. We retain
these conclusions for the next step.
