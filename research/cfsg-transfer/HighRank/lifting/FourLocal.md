# A central strongly closed four-group

## 1. Statement and local alternatives

We prove that if $G$ is finite nonabelian simple and a
four-group $A$ is strongly closed in a Sylow 2-subgroup $P$
and contained in $Z(P)$, then either
$$
    P=A,\quad G\simeq\mathrm{PSL}_2(q),\quad
         q\equiv3,5\bmod 8,\quad q\ge5,
      \qquad\text{or}\qquad G\simeq\mathrm{PSU}_3(4).
$$
Here $q$ in the projective row is odd. The proof continues
in [FourKernels](FourKernels.md), [FourSpread](FourSpread.md)
and [ClosedEight](../outer/ClosedEight.md). We use
[OddBlocks](OddBlocks.md) independently of this induction.

Take a least-order counterexample. The rank-two cases follow
from [III.2](../../RankTwo/02-shapes.tex),
[III.3](../../RankTwo/03-exception.tex) and
[III.8](../../RankTwo/08-four-recognition.tex), since the
nonabelian dihedral, semidihedral and wreathed groups have
cyclic center. Hence there is an involution of $P-A$.
We can also assume $P$ nonabelian. If $P$ is abelian
the reduction in [AbelianGuide](AbelianGuide.md) gives
one involution class at rank at least three, contrary
to strong closure. No identification of the simple
rank-three groups is needed here.
The odd automizer of $A$ is cyclic of order three, by
centrality in $P$ and the movement corollary of
[III.1](../../RankTwo/01-isolation.tex), matching the two
Sylow subgroups in the centralizer of the target. More
generally $N_G(A)$ controls fusion in $P$. Indeed for
$B,B^g\le P$, both $A$ and $A^g$ centralize $B^g$.
Conjugate them into the same Sylow of $C_G(B^g)$ there.
They then coincide by strong closure, giving the required
adjustment. Every 2-subgroup of $G$ containing $A$ centralizes
it by embedding in a Sylow subgroup and using strong closure.

Write $D=C_G(A)$, $H_x=C_G(x)$, $U_x=O(H_x)$,
$X_x=H_x/U_x$. In odd quotients we identify 2-subgroups
with their images. We use the following description for
**any** proper subgroup $H$ containing $A$, with $X=H/O(H)$.

* Either $A$ is normal in $X$, or there is a unique simple
  normal factor $J$ in $X$ containing $A$ in which $A$ is
  not central. This factor has one of the two types in the
  statement above, with $A$ respectively a Sylow subgroup
  or the center of one.
* Call the factor **active** if it is projective with $q>5$.
  Only in that case can $O(C_X(a))$ be nontrivial for
  $a\in A^\#$. In every case except the active one,
  $O(C_X(A))=1$ as well.
* In the active case $X=J C_X(A)$. Its induced automorphisms
  of $J$ lie in $\mathrm{PSL}_2(q)$ extended by field
  automorphisms of odd order. The action on $J$ of a
  2-element centralizing $A$ is inner by a unique member
  of $A$.

Here and below say that $x$ is active if this happens in
$X_x$. We prove the description, including the assertions
about arbitrary central kernels.

The image of $A$ in $X$ remains central strongly closed in
the Sylow subgroup through it. In fact the preimage of
that Sylow subgroup consists of a Sylow subgroup of $H$
through $A$ times the odd kernel. An element of 2-power
order there can be conjugated into that Sylow by the kernel,
and we apply strong closure in $G$.

Put $T=O_2(X)$, $L=C_X(T)$, $Z=Z(T)$. Then $L/Z$ has
no nontrivial normal 2-subgroup since $O_2(L)=Z$.
It has no normal odd subgroup either. The preimage of
such a subgroup has central Sylow subgroup $Z$, hence a
characteristic normal odd complement by [I.2](../../OddOrder/02-solvable.tex).
This contradicts $O(L)=1$ unless the quotient subgroup
is trivial. Thus the product of the minimal normal subgroups
of $L/Z$ is a direct product of nonabelian simple groups
with trivial centralizer, as in
[AbelianSlots §3](AbelianSlots.md). Take the perfect
lifts $J$ of those simple factors in $L$ by taking terminal
derived subgroups of the preimages. Each maps onto the
simple factor with central kernel contained in $Z$.
These lifts commute pairwise by central displacement
and perfectness. They are permuted by $X$, and
$$
                   C_X(T\prod J)\le Z.                        \tag{1}
$$
Each $J$ meets the chosen Sylow subgroup of $X$ in a Sylow
subgroup $S$ of $J$ by subnormality. The group $A$
centralizes $T$ and each such $S$. Hence it preserves
each $J$, since the image of $S$ in the product of simple
groups is nontrivial on its own factor.

Suppose $a\in A^\#$ acts nontrivially on $J$. It acts
nontrivially on the simple group $\bar J=J/Z(J)$ by
perfectness. Form the semidirect product of $\bar J$
by an abstract involution inducing $a$. It has odd core
one and that involution is central in a Sylow subgroup
$\bar S\times\langle a\rangle$. By III.1 it has a distinct
conjugate in that Sylow subgroup. Thus $[a,g]$ has nonidentity
image in $\bar S$ for some $g\in J$, and belongs to $S$
since the central kernel is a 2-group. Strong closure gives
$[a,g]\in A\cap J$. Now the image of $A\cap J$ in
$\bar S$ is central strongly closed there by the same
preimage argument. It cannot have order two by III.1.
Consequently $A\le J$ and $A\cap Z(J)=1$. The smaller
simple group $\bar J$ is covered by induction. In the
projective case $S=A\times Z(J)$, so transfer to the
second factor kills the kernel by perfectness. In the
unitary case the preimage in $S$
of $Z(\bar S)$ is $A\times Z(J)$, central in $S$.
The subgroup $A$ is preserved by a lift of the pair
torus normalizing $S$, by strong closure in $X$. The
argument of [FixedLines §2](FixedLines.md) now applies
to $S/A$ and kills $Z(J)$ by transfer. Thus $J$ itself
is simple.

This factor is unique by commutation of the lifts. It
is normal in $X$ since $T\prod J$ is normal, and every
conjugate of this factor contains a conjugate of $A$.
For precision, if some element of $X$ moved the factor,
the moved factor would have a Sylow subgroup inside the
chosen Sylow of $X$ after adjustment by the moved factor
itself. That would put a conjugate of $A$ there, necessarily
$A$ by strong closure, impossible in a different factor.
If there is no such factor, (1) puts $A$ in $Z$ and
strong closure makes it normal in $X$.

## 2. The odd kernels and the direct factor test

If $A$ is normal in $X$ then it centralizes $T\prod J$
by the preceding argument. Every normal odd subgroup of
$C_X(a)$ or $C_X(A)$ centralizes $T\prod J$ since its
intersection there is trivial. Use (1). In the projective
case at $q=5$, the involution centralizer in the full
automorphism group is a 2-group by III.8. In the unitary
case at $q=4$, $C_J(a)$ has normal Sylow subgroup $Q$
and $C_J(A)=C_J(a)$, by [II.2](../../Embedding/02-models.tex).
An odd normal subgroup of either indicated centralizer in
$X$ centralizes $Q$ and hence acts trivially on $J$ by
[UnitaryLines §1](UnitaryLines.md). In either case it
also centralizes $T$ and the product of the other factors,
again giving triviality.

For the active projective group, the field degree is odd.
A Sylow four can be taken over the prime field since the
residue modulo eight is unchanged by odd powers. In such
coordinates field automorphisms fix that four pointwise.
The normalizer of the four in the inner group induces a
three-cycle, by fusion, as in [EightBalance §2](EightBalance.md).
For every $x\in X$, correct by $J$ to preserve $A$. The
induced automizer is odd by centrality in the Sylow subgroup.
Hence we can correct again by the three-cycle to centralize
$A$, giving $X=JC_X(A)$. The centralizer of $A$ in
$\mathrm{PGL}_2(q)$ is $A$ by the eigenline-pair argument
of AbelianSlots §2. The automorphism description from
III.8 proves the remaining assertions of §1.

For $a\in A^\#$ the normal case must occur in $X_a$ since
$a$ is central there. Therefore
$$
    H_a=U_a D,\qquad U_a\cap D=V=O(D),\qquad
                         N_G(A)/D\simeq C_3.                  \tag{2}
$$
Indeed $N_{H_a}(A)=D$ and Sylow conjugacy through $U_a$
gives the product. A normal odd subgroup of $D$ is
absorbed by $U_a$ by this same product.

For an active $u\in P-A$, write $J_u$ for the factor in
$X_u$ and $\phi_u:H_u\to\operatorname{Aut}(J_u)$ for its
conjugation action. On $C_P(u)$ its image is $A$,
identified with inner automorphisms, and the restriction
to $A$ is identity. Thus
$$
                C_P(u)=A\times\ker(\phi_u|_{C_P(u)}).         \tag{3}
$$
There is an element of $N_{H_u}(A)$ rotating $A^\#$
by lifting the three-cycle in $J_u$ through the odd
kernel and adjusting by that kernel.

If $A$ is a direct factor of $P$, we will use a complement
$R$ strongly closed in $P$. To obtain it, transfer from $D$
to $P$ followed by a projection onto $A$ gives a homomorphism
$D\to A$ identical on the central $A$ since the index is
odd. Sum its three conjugates under $N_G(A)/D$ with the
natural actions on source and target. The result is
equivariant and still identity on $A$. Its kernel in $P$
is the required $R$ by fusion control. In particular for
an active involution $u$ in this case we must have $u\in R$,
by the rotation in (3). Moreover $\phi_u$ kills every
member of $C_R(u)$. To check the latter assertion one
may realize the inner rotation on all of $C_P(u)$ after
the following adjustment. In $X_u$ the chosen three-cycle
of $J_u$ acts on each member of $C_P(u)$ by multiplication
by its projected $A$-coordinate change. This follows since
the other factor centralizes $J_u$. The resulting subgroup
of the odd quotient is unchanged. Adjust by the odd kernel
to normalize $C_P(u)$, keeping all these actions. Now
strong closure of $R$ gives the assertion.

## 3. The first odd completion

Fix an involution $t\in P-A$, put $E=A\times\langle t\rangle$
and write
$$
                     D_t=C_D(t),\qquad V_t=O(D_t).
$$
For any $x\in tA$ the group $D_t$ is $C_D(x)$. Suppose
first that no $x$ in that coset is active. We claim that
for each $a\in A^\#$,
$$
           V_t\le U_x,\qquad
           C_{U_x}(a)=C_{U_a}(x)V_t.                          \tag{4}
$$
Indeed $D_t$ maps onto $C_{X_x}(A)$ by simultaneous lifting
through $U_x$, matching the two copies of $A$ by the odd
kernel. Thus $V_t$ maps trivially by §2. Similarly
$C_{U_a}(x)$ has odd normal image in $C_{X_x}(a)$,
so belongs to $U_x$. Conversely by (2) and coprime lifting,
$$
        C_{H_a}(x)=C_{U_a}(x)D_t,\qquad
        C_{H_a}(x)/C_{U_a}(x)\simeq D_t/C_V(t).
$$
Indeed $H_a/U_a=D/V$, $x\in D$ and $D_t$ maps onto the
corresponding centralizer of $x$. The image of $C_{U_x}(a)$ is
normal odd in that quotient. Since $C_V(t)\le V_t$, this
proves the reverse inclusion in (4).

On $E^\#$ take the odd subgroups
$$
                    U_a V_t\quad(a\in A^\#),\qquad
                    U_x\quad(x\in tA).
$$
They are $E$-invariant and balanced, meaning the two
fixed groups at the ends of every pair agree.
Between $a$ and $x$ this is (4). Between two points
of $A^\#$ the common fixed group is $V V_t$ by (2).
Between $x$ and $xa$ use the two comparisons with $a$,
since on the group attached at $a$ the actions of $x$
and $xa$ agree. Thus [OddSpan](../../B4/OddSpan.md)
makes the group they generate odd. In particular
$N=\langle U_a:a\in A^\#\rangle$ is odd. It is normalized
by $N_G(A)$ and
$$
                  M=N N_G(A)
                   =\langle H_a,N_G(A):a\in A^\#\rangle       \tag{5}
$$
by (2). Here $M$ is proper since $N$ is odd normal in it
and $A$ is not normal in $G$. Now $A O(M)$ is normal
and [OddBlocks](OddBlocks.md) applies, impossible since
there is an involution outside $A$ in $P$. Consequently
**every** such coset $tA$ contains an active involution.
