# Quaternion singleton without a prior lift

## 1. Statement

Work at the rank-one exit of [Universal §5](Universal.md#5-rank-one-and-the-central-involution)
in a nonabelian simple group $G$ of 2-rank at least three. The
component $M_z$ of $X_z=H_z/O_z$ has maximal first two entries
in Universal (1) and its canonical lift $K_z$ contains $z$.
Write $\mathcal Z=z^G$.
Assume the following **single local condition**.

> $M_z$ is the only component of $X_z$ isomorphic to $M_z$.

No restriction is made on how often this type occurs in $X_v$
when $v\notin\mathcal Z$. No centrality of an odd kernel is
assumed. We obtain the centralizer description in
[quaternion 03-local](../quaternion/03-local.md), including
the single involution class. In particular
$$
 M_z\simeq{\rm SL}_2(q),\qquad
 X_z\ \ge\ {\rm SL}_2(q)*{\rm SL}_2(r),\qquad
 (q-\epsilon)_2=(r-\eta)_2=m_0\ge4,
$$
with $q,r$ odd prime powers, $3\le r<q$, and the product normal
with common central involution. Here $\epsilon,\eta\in\{\pm1\}$
are chosen by the residues modulo four. The outer group is a
simultaneous diagonal group of order two times an odd subgroup
of the field groups. The symbol $m_0$ is $m$ of the quaternion
notes, unrelated to the maximum simple order in Universal.

This note supplies the changes to the quaternion papers. It
replaces both the use of universality of actual components and
the unique involution theorem in the initial reduction.

## 2. The replacement for the centralizing subgroup

For each $i\in\mathcal Z$ transport $M_z,K_z$ to $M_i,K_i$ by
conjugation. This is unambiguous since $M_z$ is characteristic
in $X_z$ by the single local condition and $K_z$ is canonical.
Put
$$
        C_i=\{g\in H_i:[K_i,g]\le O_i\}.
$$
Both $K_i,C_i$ are normal in $H_i$. Also $O(C_i)=O_i$ since
$O_i\le C_i$, and $C_i/O_i=C_{X_i}(M_i)$. Commutation between
$C_i$ and $K_i$ is exact on a common 2-subgroup by oddness.
The image of $i$ generates $Z(M_i)$ since the latter is a
2-group in a generalized quaternion Sylow subgroup and that
Sylow has centre of order two. Every Sylow subgroup at two
of $K_i$ contains $i$ by centrality, so $i$ is its only
involution.

Let $v\ne i$ be an involution of $C_i$. Transfer from $M_i$
to $X_v$ by Universal §§1–2. The group $C_{K_i}(v)^{(\infty)}$
has odd index in $C_{K_i}(v)$ so contains $i$. The image must
therefore be single. A paired outcome would require the image
of $i$ to lie in the product and interchange the two factors,
which the product cannot do. This gives
$$
      M'_i\text{ a component of }X_v,\quad
      M'_i\simeq M_i,\quad Z(M'_i)=\langle iO_v\rangle .
                                                        \tag{1}
$$
Consequently $C_i\cap\mathcal Z=\{i\}$ since at a different
$v\in\mathcal Z$ the only such component has central involution
$vO_v$. Distinct commuting involutions remain distinct modulo
an odd kernel.

For **commuting** $i\ne j$ in $\mathcal Z$ we also have
$$
                         |C_i\cap C_j|\text{ odd}.      \tag{2}
$$
Indeed a common involution $v$ differs from both, and (1)
gives two components with distinct central involutions in
$X_v$. They commute. Transfer the one with centre $jO_v$
back across $i$. Its canonical lift contains $j$ since the
full preimage has odd quotient over the lift. Thus its
perfect fixed subgroup at $i$ also contains $j$ by odd
index. At $X_i$ the output must be single. In the paired
alternative the two factors would both be isomorphic to
$M_i$ by maximality of the first two coordinates and
injectivity of the diagonal. In the single alternative
the output is $M_i$ itself with $jO_i$ central by the
isomorphism in Universal (5), impossible since $i\ne j$.

## 3. Moving through a crossing

By III, Chapter 1, there is $x\in\mathcal Z-\{z\}$ commuting
with $z$. For any such pair, (1) excludes the trivial action
of $x$ on $M_z$ and of $z$ on $M_x$. The group $M_z$ itself
is $\mathrm{SL}_2(q)$ or $2.A_7$ by
[01-crossings §1](../quaternion/01-crossings.md#1-which-problem-is-being-solved),
using III for its dihedral simple quotient. All the local
automorphism calculations of §2 of that paper apply to $M_z$.

Fixed groups in $K_z$ map onto fixed groups in $M_z$ by odd
fibers. If $\bar s\in M_z$ has order four, $\bar s^2=\bar z$
and $\bar s^{\bar x}=\bar s^{-1}$, take a Sylow 2-subgroup
of the preimage of $\langle\bar s,\bar x\rangle$ through $x$.
It contains $z$ by centrality and maps isomorphically. The
lift $s$ of $\bar s$ there belongs to $K_z$ by odd index.
Thus $s^2=z$ and $x^s=xz$ exactly. By exchange of $z,x$
we get all six permutations of the three nonzero elements
of $E=\langle z,x\rangle$, which all belong to $\mathcal Z$.

For $R\in\operatorname{Syl}_2(D)$, $D=C_G(E)$, write
$$
          T_i=R\cap K_i,\qquad Q_i=R\cap C_i
                           \quad (i\in E^\#).
$$
These are normal in $R$. Any fixed quaternion eight in $M_z$
lifts to a quaternion eight in $C_{K_z}(x)$ with involution
$z$. This puts $z$ in $H_x'$ and the action on $M_x$ is
inner since the outer group is abelian. The contradiction
for field automorphisms and outer alternating actions in
[01-crossings §3](../quaternion/01-crossings.md#3-the-single-factor-case)
therefore applies. The alternating inner case is also excluded
since an order-eight cyclic group with involution $z$ must act
faithfully on $M_x$ and $S_7$ has no element of order eight.
Thus $M_z\simeq\mathrm{SL}_2(q)$ and each $T_i$ is cyclic
of order $m_0$ in an inner crossing or two in a diagonal one.

Different $T_i,T_j$ commute by their distinct involutions
and normality in $R$. Different $Q_i,Q_j$ commute by (2)
for the commuting letters. Also $Q_i,T_j$ commute for
$i\ne j$ by (1) and normality, while $Q_i$ commutes with
$T_i$ by commutation modulo $O_i$. If $s\in K_z$ interchanges
$x,xz$, take $R$ invariant under $s$ by the odd Sylow count.
Then $Q_x\to T_z,\ y\mapsto[y,s]$ is an injective homomorphism.
The values belong to $R$ by invariance and to $K_z$ by
normality in $H_z$. They commute with $Q_x$, and the kernel
lies in $Q_x\cap Q_{xz}=1$. Conjugating in $D$ gives the
bound for arbitrary choices. Thus all $Q_i$ are cyclic
and $|Q_i|\le |T_i|$.

Already $S\in\operatorname{Syl}_2(H_z)$ is Sylow in $G$.
Indeed $z$ is the only element of $\mathcal Z$ in $Z(S)$.
Any other such element centralizes $S\cap K_z$, projecting
onto a full Sylow in $M_z$, impossible by the cyclic
fixed-group conclusion above. Thus $N_G(S)\le H_z$, and
Sylow maximality follows from the normalizer condition.

## 4. An inner crossing exists

The proof of [02-singleton §§1–2](../quaternion/02-singleton.md)
now applies with $K_i$ in place of $J_i$ and actions on $M_i$.
The transported homomorphism test uses commutators in
$D\cap K_i$, where $T_i$ is Sylow, and the odd index just
proved. For an inner crossing $T_i$ acts faithfully on
$M_j$ for $i\ne j$, since the involution $i$ acts nontrivially.
It fixes the image of $T_j$ pointwise. The eigenvalue and
field argument there puts it in the projective linear torus
of order $q-\epsilon$, with image of order $m_0$. Thus
$T_j\le T_i Q_j$ by comparison in the action on $M_j$.
The index bound of §3 gives
$$
       T_i T_j=T_i Q_j\simeq C_{m_0}\times C_{m_0},
       \qquad |Q_j|=m_0.                               \tag{3}
$$
All three $T_i,Q_i$ lie in that product by the common
torus argument there. The transfer test then makes the field
projection of $H_z$ odd whether or not there is yet an inner
crossing. As either type supplies a nonsquare determinant
and the inner subgroup is already present, setting
$P=S\cap K_z,\ Q=S\cap C_z$ gives
$$
 |P|=2m_0,\quad [P,Q]=1,\quad P\cap Q=\langle z\rangle,
                  \quad [S:PQ]=2 .                    \tag{4}
$$

Suppose all crossings diagonal and take one $E$ with
$x\in S$. Then $C_Q(x)=\langle z\rangle$. For $|Q|\ge8$
take $c=xx^v\notin\langle z\rangle$ with $v\in Q$ as in
[02-singleton §3](../quaternion/02-singleton.md#3-a-diagonal-crossing-with-and-without-inner-crossings).
It is inverted by $x$, hence cannot be an involution as
that would put it in $C_Q(x)$. Its power $t$ of order four
therefore has square $z$ since its square is fixed by $x$.
The same dihedral calculation gives $xt\sim x$. For cyclic
$Q$ of order four take a generator $t$ instead, without
requiring that conjugacy. In either case choose $s$ as in
§3, first placing $s,x$ together in $S$ and only then
choosing $t$ in $Q$. This gives $y=st$ and the eight
$A=\langle E,y\rangle$ of the cited proof. It is Sylow
in $D$ by the same kernel and projective-centralizer bound.
All six permutations of $E^\#$ preserve $A$ after adjustment
inside $D$.

The conjugacy $yx\sim tx$ can be checked directly modulo
$O_z$. In $X_z$ the conjugator from $M_z$ carrying
$\bar s\bar x$ to $\bar x$ commutes with $\bar t$.
The possible discrepancy $\bar z$ is removed by $\bar s$.
Two involutions with conjugate images modulo an odd kernel
are conjugate by Sylow in the preimage of a group of order
two. Also $yx,yzx$ are conjugate by $s$. The same count as
in the cited proof excludes $tx\in\mathcal Z$, contradicting
$|Q|\ge8$. For cyclic $Q$ of order four use the transfer
test of that proof in $X_z/M_z$, inflating the homomorphism
to $H_z$. The two cosets outside the central kernel are
distinguished by $x,tx$, so the exclusion of $tx,ztx$
gives the same contradiction. When $|Q|=2$, (4)
implies $r_2(S)\le2$.

There is one additional small case. If $Q$ is a four, then
$PQ$ is the direct product of $P$ with a group of order two.
Its only four is $Q$. Every member of the other coset of
$PQ$ in $S$ acts on $Q$ by the same nonidentity transposition
as $x$, so no eight lies in $S$. This contradicts the
ambient rank. An inner crossing must exist.

## 5. An inverter of the matched torus

Take an inner crossing and a Sylow subgroup $R$ of $D$ as
above. Enlarge $R$ to $S\in\operatorname{Syl}_2(H_z)$.
Write $x=au$ in $PQ$ by the inner action. The element $a$
is noncentral in the quaternion $P$ and $a^2=u^2=z$, by
commutation and $x^2=1$. We have
$$
          W=C_Q(u)=C_Q(x)=Q_z,\qquad |W|=m_0.
$$
Indeed $Q_z$ is Sylow in $C_z\cap D$. Also $T_z=C_P(a)$
is the cyclic subgroup of order $m_0$ in $P$ through $a$.
If $Q=W$ then the rank obstruction of 02-singleton §4
applies. The product in (3) has index two in $S$ and
involution subgroup $E$. An element of $P$ inverting $a$
interchanges $x,xz$, so every member outside that product
acts nontrivially on $E$, impossible for an eight.

Suppose $Q>W$. Then $N=N_Q(W)>W$ and $[N:W]=2$ since
the action on the unique cyclic subgroup of order four in
$W$ has kernel $C_Q(u)=W$. Each $v\in N-W$ inverts $u$.
We show that no such $v$ can be an involution.

Choose $s\in P$ inverting $T_z$ with $s^2=z$, possible
by the quaternion presentation. If $v^2=1$, then $sv$
centralizes $z,x$ since both $s,v$ send $x$ to $xz$.
It inverts $T_z$ and has square $z$. In the action on
$M_x$ the image of $T_z$ has order $m_0$ and fills the
2-part of the projective torus by (3). The action of $sv$
is projective linear since the field projection is odd.
The generator inverted has eigenvalue ratio of order
$m_0\ge4$, so any inverter must exchange its two eigenlines.
In those coordinates such a matrix has square scalar, also
when the lines are defined over the quadratic extension.
Thus the action of $(sv)^2=z$ on $M_x$ is trivial, contrary
to the crossing.

Now $v^2\in W$ is fixed by $v$ and hence has order at most
two. In fact the exponent of the action on cyclic $W$ is
$-1\bmod4$ since $v$ inverts $u$. We have shown that
$v^2=z$ for every $v\in N-W$. Applying this to $v w$
for arbitrary $w\in W$ gives inversion on all of $W$.
Thus $N$ is generalized quaternion of order $2m_0$.
When $m_0>4$, $W$ is characteristic in $N$, whence
$N_Q(N)=N$ and $N=Q$.

At $m_0=4$, take a generator $d$ of $T_x$. Then $d^2=x$
and $d$ centralizes $W=Q_z$ by §3. It normalizes $Q$
by normality in $S$, hence normalizes $N\simeq Q_8$.
Its automorphism of $N$ has order four since its square
acts as conjugation by $u$. On the three axes of $N$
it acts as a transposition fixing $W$, since the kernel
of the axis action consists of sign changes and has
exponent two. The group generated by $d$ and $N_Q(N)$
lies in $S$, so its permutation image on the three axes
has order at most two. Every member of $N_Q(N)$ fixes
$W$, proving $N_Q(N)=N$ again. This gives $Q=N$ also
at the boundary. No assumption on the prior number of
involutions in $C_z$ was used.

## 6. Interface with the centralizer calculation

We now have exactly the Sylow groups and commuting actions
used in [02-singleton §5](../quaternion/02-singleton.md#5-a-seven-point-test-and-the-second-sylow-subgroup).
The induced action on $C_z/O(C_z)$ is the action on
$C_{X_z}(M_z)$, and $M_z$ centralizes that group. The
line colors, the permutation of the quaternion axes and
the final character on the distinguished rotation group
therefore apply in the quotient, using §4 for the transfer
test upstairs. The assertion that $y,yz$ are conjugate
in a diagonal crossing uses an inverter of $s$ in $P$,
which centralizes $t\in Q$ by (4). In particular the
second centralizer modulo its odd core is not a 2-group.

For [03-local §§1–3](../quaternion/03-local.md) the two
needed identities
$$
  O(C_z)=O_z,\qquad C_z/O_z=C_{X_z}(M_z)
$$
hold by definition and normality from §2. All subsequent
structural assertions are inside $X_z$, apart from (3),
(4) and their conjugation actions proved here. Its second
factor $\mathrm{SL}_2(r)$ is a component for $r\ge5$ and
then $r\le q$ by the maximal first entry of Universal (1).
Equality contradicts the single local condition, so $r<q$.
In [03-local §4](../quaternion/03-local.md#4-involution-classes-in-h_z)
the matched involution is constructed in $PQ$, where (4)
gives exact commutation. Faithfulness of $T_x$ on $M_z$
in the inner crossing follows from the nontrivial action
of its involution. This checks the last conjugacy argument
and yields a single class of involutions.

All new operations use products and conjugations of
subgroups in the same table or its odd-core quotients.
Sylow choices and centralizer tests are bounded subgroup
searches. The comparison of projective actions uses the
fields already constructed in III. This result leaves
the odd cores in the resulting centralizer description
unrestricted. The cases of more than one component of
the selected type at $z$ require further analysis.
