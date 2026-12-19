# Excluding the double cover of the alternating group of degree ten

## 1. The result and the local group at three

**Theorem D10.** A finite nonabelian simple group cannot have
the perfect double cover of $A_{10}$ as the centralizer of
an involution.

Only one centralizer of a three-element will be needed.
Suppose $H=C_G(t)=2.A_{10}$ and use the nine letters of
[DoubleNine §1](DoubleNine.md) with a tenth letter added.
As there let $a,b,c$ be the odd-order lifts of the three
consecutive disjoint three-cycles. Use
$$
           x=ab,\qquad P=\langle a,b\rangle,\qquad
           V=\langle t,u\rangle ,
$$
where $u$ is a lift of $(1\,4)(2\,5)(3\,6)(7\,8)$.
Put $C=C_G(x)$, $Q=O(C)$ and $F=C_H(x)$.

We have
$$
             F=P\rtimes B,\qquad B\simeq\mathrm{GL}_2(3).
                                                                  \tag{1}
$$
Indeed the permutation centralizer of $x$ in $A_{10}$
consists of the first two rotations and the symmetric
group on the last four letters, correcting the odd
permutations by $(1\,4)(2\,5)(3\,6)$. These all centralize
the unique odd lift $x$. Take $B$ to be the full preimage
of the indicated symmetric subgroup. A transposition in
it lifts to an involution since it is represented by four
pairs, and a double transposition to an element squaring
to $t$. Thus $B$ is the double cover identified by the
three adjacent transpositions in
[DoubleNine §5](DoubleNine.md). The induced action on
$P$ fixes $x$ and acts by the sign on $\langle ab^{-1}\rangle$.
In particular $O(F)=P$ and $C_P(V)=\langle x\rangle$.

The normalizer of $V$ in $G$ permutes the three involutions
as $S_3$ by [DoubleCover §§1–2](../outer/DoubleCover.md).
Again $\langle x\rangle$ is Sylow at three in $C_G(V)$,
since the centralizer in the full symmetric group on ten
letters of the four pairs of $u$ has order
$2^4\cdot 4!\cdot 2!$. Thus a rotation adjusts by
$C_G(V)$ and possibly squaring to give a rotation
in $N_C(V)$.

## 2. The simple quotient

We have $\langle x\rangle\le C_Q(t)\le P$ by centrality
and normality in $F$. Put $Y=C/Q$. The odd core of $Y$
is trivial, and by odd fibers
$$
             C_Y(t)=F/C_Q(t)=D\rtimes B,\qquad
             D=P/C_Q(t),\quad |D|\in\{1,3\}.                  \tag{2}
$$
Here $t$ denotes its image also. The Sylow subgroup $S$
at two of $B$ through $V$ has order sixteen and is
semidihedral by the multiplication and cubing action
on $\mathbf F_9$. It has center $\langle t\rangle$.
Its normalizer in $Y$ therefore lies in $C_Y(t)$, so
$S$ is Sylow in $Y$ by normalizer growth.

In $B$ the noncentral involutions are conjugate by
their eigenlines. They generate $B$, since products
of reflections give elementary shears and the reflections
have determinant $-1$. The rotation in §1 makes all
involutions of $Y$ conjugate. These involutions generate
$C_Y(t)$ in the sense that the ones lying in $C_Y(t)$
generate it. Indeed whenever $D$ is nontrivial the
reflections invert $D$, so their products with members
of $D$ are also involutions. Thus $Y$ has no nontrivial
normal $2$-subgroup and any minimal normal subgroup
$Y_0$ is nonabelian simple by the rank argument of
[DoubleNine §2](DoubleNine.md). It contains $C_Y(t)$
and $S$. Its involutions are conjugate internally by
[IV.1, f01:fusion](../../FinalRank/01-fusion.tex).
Hence $Y=Y_0 C_Y(t)=Y_0$.

The centralizer (2) modulo its odd core is $B$. Thus
[IV.1, f01:quotient](../../FinalRank/01-fusion.tex) gives
$$
               48=2q(q^2-1)|\Gamma|,\qquad q\ge3
$$
and necessarily $q=3$. Now
[IV.10, f10:three](../../FinalRank/10-three.tex) gives
trivial odd core in the centralizer itself. We deduce
$$
                       C_Q(t)=P.                              \tag{3}
$$
No classification of the other subgroups of $Y$ is
needed.

## 3. The anti-invariant plane

Rotation gives $|C_Q(v)|=9$ for every $v\in V^\#$,
and $C_Q(V)=\langle x\rangle$. The fixed-point formula
of [I.2, c02:hyperplanes](../../OddOrder/02-solvable.tex)
gives $|Q|=9^3/3^2=81$. It is elementary abelian.
For clarity, in $Q/\langle x\rangle$ each of the three
involutions fixes a group of order three, with common
fixed group trivial. The Frattini quotient has equal
multiplicities on the three nonprincipal binary
characters of $V$ by rotation. It has no principal
character by fixed-point lifting. Therefore it is
three-dimensional, exhausting $Q/\langle x\rangle$.
Lifts of the three weight lines commute with each other,
since their commutators in $\langle x\rangle$ are fixed by
$V$ but inverted by a member distinguishing the weights.
They can be taken in the corresponding conjugates of
$P$, which have exponent three. This proves the claim.

Hence
$$
               Q=P\times W,\qquad W=[Q,t]\cong\mathbf F_3^2 ,
$$
with $t$ acting as $-1$ on $W$. The action of $Y$ on
$Q$ is faithful by simplicity and the action of $t$.
In particular $c$ acts nontrivially. Indeed $c\in B$
has nontrivial image by (2). It centralizes $P$ and
$t$, hence acts nontrivially on $W$.

Now take any lift $d\in H$ of $(1\,2)(4\,5)$. It
inverts $x$, so preserves $Q$, and it commutes with $t$
and $c$. Its action on $W$ squares to $-1$ since
$d^2=t$. Its polynomial $X^2+1$ is irreducible over
$\mathbf F_3$, so its centralizer in $\mathrm{GL}(W)$
is the multiplicative group of $\mathbf F_9$, of order
eight. This is incompatible with the order-three action
of $c$. The contradiction proves D10.

The proof used the normalizer of $\langle x\rangle$ only
for one explicit element $d$, and the ambient simple
group only to obtain the rotation at the start. All
other groups are centralizers, their quotient tables
or the indicated small linear spaces. In particular
neither a bound on $|G|$ nor any external recognition
result on these four double-cover cases was used.
