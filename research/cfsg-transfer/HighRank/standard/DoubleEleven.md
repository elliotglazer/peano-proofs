# The centralizers at three from the double cover of degree eleven

## 1. Result and notation

Let $G$ be finite nonabelian simple and suppose
$H=C_G(t)=2.A_{11}$. Use the lift and rotation facts of
[the double-cover reduction §§1–2](../outer/DoubleCover.md).
Take the odd lifts
$$
     a=(1\,2\,3),\quad b=(4\,5\,6),\quad c=(7\,8\,9)
$$
where permutations designate the odd lifts only when
their orders are odd. Put $x=ab$, $P=\langle a,b\rangle$
and take $u$ lifting $(1\,4)(2\,5)(3\,6)(10\,11)$. This
is an involution. Write $V=\langle t,u\rangle$ and
$O$ for the odd core.

**Theorem D11.** There are just two classes of elements
of order three, represented by $a$ and $x$. In $H$ the
members of the first class have one three-cycle and
those of the second have two or three. We have
$|G|_3=3^7$ and the following local descriptions.

1. $C_G(a)$ is a perfect central extension of a finite
   nonabelian simple group $M$ by $\langle a\rangle$.
   The centralizer in $M$ of the image of $t$ is $2.A_8$.
   The extension does not split, and inversion of $a$
   is realized by an outer action on $M$.
2. $C_G(x)=Q\rtimes B$ with $Q=O(C_G(x))$ of order $3^6$,
   exponent three and $Z(Q)=Q'=P$. Here $B$ has order
   $240$ and is the double cover of $S_5$ in which
   transpositions lift to involutions and double
   transpositions to elements of order four.
   In particular $|C_G(x)|=174960$ and
   $|N_G(\langle x\rangle)|=349920$.
3. All elements of order nine are conjugate. They cube to
   members of $x^G$ and have centralizer of order $54$.
   A Sylow subgroup at three has exponent nine.

This argument uses [D8](DoubleEight.md) for the structure
at three of $M$, without assuming its order or prior
identification. Only when an identification as the
McLaughlin group is available can that name replace $M$
in the first assertion. No assertion of uniqueness of a
perfect triple cover is needed.

## 2. The rotations at a four

In $F_V=C_G(V)$ the group $\langle c\rangle$ is exactly
the odd core. To see this directly, the four pairs of
$u$ give the signed permutations of four symbols.
The whole even flip group is in the permutation image
of $F_V$. The lifts of a product of two flips commute
with $u$ by writing $u$ as a product of lifts on two
disjoint halves. Every odd normal subgroup centralizes
the even flip group and hence fixes each pair setwise,
since the action on two-subsets is faithful. Thus it is
trivial on the eight moved letters. The remaining three
letters have only their rotations available at odd order,
and these lift and centralize $V$. The odd core follows
since the action kernel is a $2$-group.

The group $\langle x,c\rangle$ is Sylow at three in $F_V$,
since the permutation centralizer of the four pairs
has order $2^4\cdot4!\cdot3!$. Take an element inducing
a rotation of $V^\#$ and adjust by $F_V$ to normalize
$\langle x,c\rangle$. It preserves the line $\langle c\rangle$.
Taking a square if necessary gives a rotation $r$ such that
$$
                     c^r=c,\qquad x^r=x c^j.                 \tag{1}
$$
The two diagonal signs are killed by squaring.

We first record the consequence in $C_G(c)$, and hence
in $C_G(a)$ by letter conjugacy. Write $K=C_G(c)$. Then
$$
                       C_K(t)=\langle c\rangle\times2.A_8 .    \tag{2}
$$
All the noncentral involutions in this centralizer are
conjugate there by the double-cover facts, and $u$ is
one of them. Its Sylow subgroup at two has center with
unique involution $t$. Indeed the number of noncentral
involutions in $2.A_8$ is twice the number of partitions of
eight letters into four pairs and is even. None can be
central in a Sylow group. Thus that Sylow group is Sylow
also in $K$ by normalizer growth. The rotation (1)
gives a single involution class in $K$.

The fixed group of $t$ on $O(K)$ is $\langle c\rangle$
by (2) and normality. Modulo $\langle c\rangle$ the
involution therefore inverts the odd group by fixed-point
lifting. The other two involutions of the four do also
by conjugacy, so the odd group is trivial. Hence
$$
                       O(K)=\langle c\rangle .
$$
The quotient $M=K/\langle c\rangle$ has one involution
class and the stated centralizer, using parity on
the odd fibers. It is simple. To justify this, a
nontrivial normal $2$-subgroup would have a central
involution, hence all involutions in its center, though
some do not commute. By the odd core calculation a
minimal normal subgroup is a product of nonabelian
simple groups. It contains all involutions. The product
has just one factor since involutions in one factor
and products from two factors could not then be
conjugate, the factors being permuted. This simple
normal subgroup contains $C_M(t)$, which is generated
by its involutions. Indeed the images of the latter
generate $A_8$ by normality and include $t$ upstairs.
It therefore contains every involution centralizer by
conjugacy. Its own involutions are conjugate internally.
For example the transpositions of $V^\#$ fixing one
of its members come from their centralizers, since
(1) and conjugation supply both centralizers and the
lift of a different double on a four-set inverts
one half of $u$ up to $t$. These transpositions and
the conjugacy inside (2) fuse every involution in
the common Sylow group to $t$. It follows that $M$
equals that normal subgroup times $C_M(t)$, proving
simplicity.

In particular $c$ cannot be conjugate to $x$ or $xc$.
If it were, any two realized in $H$ would be conjugate
there, by adjusting a conjugator on $t$ inside the
element centralizer, which has just one involution
class. The cycle types differ. Thus the single class
is separate.

## 3. Why a rotation must change the two-cycle type

Now put $C=C_G(x)$ and $Q=O(C)$. We have
$$
                   F=C_H(x)=P\rtimes B .                      \tag{3}
$$
The subgroup $B$ here denotes the full preimage of
the permutations of the five spare letters corrected
when odd by the parallel exchange $(1\,4)(2\,5)(3\,6)$.
Thus it contains $u$ and $c$. The order-two and
order-four lifts stated in §1 follow from the number
of pairs. The action on $P$ fixes $x$ and is by
sign on $\langle ab^{-1}\rangle$. Also $O(F)=P$.

A Sylow group of $B$ is semidihedral of order sixteen
with center $\langle t\rangle$. In fact the inverse
image over the symmetric group fixing a spare letter
is $\mathrm{GL}_2(3)$ by
[DoubleNine §5](DoubleNine.md), with full $2$-part.
The noncentral involutions of $B$ are conjugate,
being the lifts of transpositions, whose two lifts
interchange by a disjoint transposition lifted
with the same correction. Indeed the two lifts are
involutions and the product squares to $t$ by its
double transposition projection. The involutions
generate $B$, since the images generate $S_5$ and
the squares of these products supply $t$. The same
conjugacy of noncentral involutions holds in $F$ by
odd lifting.

Suppose some member of $C$ induces a rotation on $V$.
In $Y=C/Q$ the involution centralizer is
$$
                   C_Y(t)=\bigl(P/C_Q(t)\bigr)\rtimes B
$$
by parity on the odd fibers. Here $C_Q(t)$ is between
$\langle x\rangle$ and $P$. As in
[DoubleTen §2](DoubleTen.md), the semidihedral Sylow
group of this centralizer is Sylow in $Y$, and the
rotation gives one involution class. The involutions
of $C_Y(t)$ generate it, including its possible normal
group of order three by inversion under a transposition.
Consequently $Y$ is simple. Indeed the odd core vanishes,
a nontrivial normal $2$-group would have to contain all
involutions in its center, and the rank-two Sylow group
permits only one simple factor in a minimal normal subgroup.
That subgroup contains $C_Y(t)$ and has its own single
involution class by [IV.1, f01:fusion](../../FinalRank/01-fusion.tex).
Thus it is $Y$.

In [IV.1, f01:quotient](../../FinalRank/01-fusion.tex)
we now have $240=2q(q^2-1)|\Gamma|$, giving $q=5$,
since at $q=3$ there is no field group. At this value
[IV.11, f11:five](../../FinalRank/11-covers.tex),
with its induction discharged in
[IV.22](../../FinalRank/22-catalogue.tex),
gives trivial odd core of $C_Y(t)$. Thus $C_Q(t)=P$.
The rotation then gives $|Q|=3^4$ from the four-group
order formula, with $C_Q(V)=\langle x\rangle$. The
three-line argument of [DoubleTen §3](DoubleTen.md)
gives elementary abelian $Q$. The action of $Y$ on
$Q/\langle x\rangle$ is nontrivial by the fixed-group
orders, hence faithful by simplicity. This is impossible
since $5\nmid|\mathrm{GL}_3(3)|$.

Therefore **no** rotation of $V^\#$ centralizes $x$.
In particular $j\ne0$ in (1). This has two consequences.
First, $x$ is conjugate to the three-triple element
$xc$, using an even permutation to change the orientation
of $c$ if necessary. Secondly
$\langle c\rangle\le K'$ by (1), so the extension
$K$ of the simple perfect $M$ is itself perfect and
nonsplit. A lift of the product of a transposition
in the triple of $c$ and a transposition on its complement
inverts $c$. Its action on $M$ fixes $t$ and acts by an
odd permutation on the eight-letter quotient of $C_M(t)$.
An inner action would be implemented in $C_M(t)$, where
the permutations are even. Thus inversion induces an
outer automorphism, as claimed.

## 4. The odd core in the double centralizer

The involution $t$ is isolated in $C=C_G(x)$. To see
this, any other involution in $C_C(t)=F$ is $F$-conjugate
to $u$. If $t$ were $C$-conjugate to $u$, we would
obtain a transposition of $V^\#$ fixing $u$ as well
as one fixing $t$. Indeed transport the first available
transposition fixing $t$ to the other centralizer
and conjugate its moved involution back to $t$ inside
$C_C(u)$ by the just established conjugacy in $F$
transported there. These transpositions would give
the prohibited rotation. Hence by
[III.1, r01:isolated](../../RankTwo/01-isolation.tex)
$$
                             C=Q F .
$$
If $C_Q(t)=\langle x\rangle$, the subgroup
$P/\langle x\rangle$ would be normal odd in the quotient
$C/Q=F/C_Q(t)$, impossible. Thus $C_Q(t)=P$.

Here are the other fixed orders on $Q$. By (1) at
each of $u,tu$ the element $x$ has three triples in
its centralizer letters. Both exponents $j$ and $2j$
are nonzero modulo three. Therefore
$$
                 |C_C(u)|=|C_C(tu)|=3^3\cdot3!\cdot2!=324.
$$
The alternating parity factor cancels the double
cover. On the other hand $|C_F(u)|=36$. The fixed
group on $P$ has order three, and the centralizer
of $u$ in $B$ has order twelve. For the latter, the
permutation centralizer of a transposition in $S_5$
has order twelve, and the preimage has two lifts of
the transposition conjugate to each other there.
As $C=Q\rtimes B$ and $u\in B$, we obtain
$|C_Q(u)|=|C_Q(tu)|=27$. Thus
$$
  |Q|=\frac{|C_Q(t)|\,|C_Q(u)|\,|C_Q(tu)|}{|C_Q(V)|^2}
      =\frac{9\cdot27\cdot27}{3^2}=3^6 .                     \tag{4}
$$
This proves the order of $C$. Inversion of $x$ lifts
from the product of one transposition in each of its
triples, giving the claimed normalizer order.

For a useful structural refinement take $C_G(P)$.
Inside $C_G(a)/\langle a\rangle$ the image of $b$
is a single in the eight-letter problem D8. Its
centralizer lifts to $C_G(P)$, since $b$ cannot be
conjugate to $ba$ or $ba^{-1}$ by §2. By
[DoubleEight §§5–6](DoubleEight.md), the odd core
of $C_G(P)$ has order $3^6$. It is contained in $Q$,
since its image in $C/Q=B$ would be an odd subgroup
normalized by the inverse image of the spare $A_5$.
Such an image is trivial, as is seen by projecting
to the symmetric group. The odd cores are consequently
equal. In particular $Q$ centralizes $P$ and
$$
      Q/\langle a\rangle,\quad Q/\langle b\rangle
           \quad\text{are extraspecial of order }3^5
                 \text{ and exponent three}.                 \tag{5}
$$
This proves $Z(Q)=P$ and exponent three by the two
projections. Moreover $Q'\le P$ is nontrivial and
invariant under $N_H(P)$, which induces all signed
permutations of the two triples by correcting parity
off them. Hence $Q'=P$ by irreducibility.

## 5. The Sylow order and fusion

Put $R=Q\langle c\rangle$, of order $3^7$. Its center
is $P$. Indeed $c$ acts nontrivially on $Q/P$, by
the action at (5) of the corresponding third cycle
in [DoubleEight §6](DoubleEight.md). Inner actions
of $Q$ are trivial there, and $P$ is centralized by
$c$. Now $N_G(R)$ preserves $P$, so lies in $N_G(P)$.
On this plane the two single lines
$\langle a\rangle,\langle b\rangle$ must be preserved
as a pair by §2. Its action group thus has order
dividing eight, while $C_G(P)=Q\rtimes 2.A_5$ has
$3$-part $3^7$. This proves that $R$ is Sylow
by normalizer growth.

An element of order three in $R$ belongs to $C_G(a)$.
Modulo $\langle a\rangle$ it is trivial or conjugate
to the image of $b$ or $bc$ by D8. After lifting this
conjugacy it therefore has one, two or three triples
on the letters in $H$. Section 2 separates the first
type and §3 fuses the other two. This proves the
class assertion.

## 6. The cube calculation

For this paragraph use additive notation on $P$
and $T=Q/P$, with $T$ of dimension four over
$\mathbf F_3$. Put
$$
             J=c-1\ \text{on }T,\qquad D=\ker J,\qquad W=T/D,
$$
where the action is conjugation on the left.
By D8 applied to each projection (5),
$J^2=0$, $\operatorname{im}J=D$ is a plane and
its whole preimage in $Q$ centralizes $c$.
Indeed in either projection $c$ is the disjoint
spare three-cycle relative to $b$ or $a$, and
centralization on both projections is exact.

For $q\in Q$ with image $v\in T$ write $w=v+D$.
The cube calculation of
[DoubleEight §§6–7](DoubleEight.md) on both projections
gives the pair of quadratic forms
$$
           (qc)^3=\nu(w)=\tfrac12 [v,Jv]\in P .               \tag{6}
$$
Here brackets denote the alternating commutator on
$Q/P$ with values in $P$, with the same convention
as in D8. Both coordinates are anisotropic on $W$.
Thus all four nonzero lines of $W$ take values in
the four vectors $\pm a\pm b$.
They give each value exactly once. Indeed inverting
either $a$ or $b$ separately, corrected by the
transposition on letters ten and eleven, centralizes
$c$ and preserves $P,Q$. The independent sign changes
are transitive on these four possible values, and
$\nu(-w)=\nu(w)$.

For $w\ne0$ the map
$$
                       D\longrightarrow P,\quad d\longmapsto[v,d]
                                                                  \tag{7}
$$
is bijective. Otherwise take a nonzero $d=Jv'$
with zero pairing and put $w'=v'+D$. The polarization
of (6) is $[v,Jv']$ by either projection. Thus $w,w'$
are independent, since the self-pairing is $2\nu(w)$
and nonzero. But $\nu(w+w')=\nu(w-w')$ by the vanishing
polarization, contrary to the distinct values on these
two lines.

We can now count the roots of $x$. They all lie
in $C=Q\rtimes B$. Their $B$-images have order three
by the exponent of $Q$ and the fact that any cube
under consideration is the nonidentity element $x$
of order three. All twenty such images are conjugate
to $c$ in $B$. For that image there are two nonzero
vectors in $W$ giving $x$ and $|Q|/9=81$ lifts of
each, hence $3240$ roots in total.

Take such a root $g=qc$. Then $C_G(g)\le C$ and
$C_Q(g)=P$. In fact any member of $Q$ centralizing
$g$ projects into $D$, hence centralizes $c$, and
(7) finishes the calculation. In $B$ the image of
the centralizer lies in $C_B(c)$ of order twelve.
It cannot contain $t$, since conjugation by $Q$
does not change $w$ whereas $t$ negates the nonzero
$w$. For the latter fact $C_Q(t)=P$ by (4), so
$t$ acts as minus one on $T$. Thus $|C_G(g)|\le54$.
The orbit under $C$ has size at least
$174960/54=3240$, already the whole root count.
This proves equality and transitivity. Finally the
cosets $Qc,Qc^{-1}$ in $R$ have cubes of order
at most three by (6), with nontrivial ones all
conjugate to $x$. This proves both assertions on
the exponent and the class at nine.

## 7. Comparison and arithmetic

The derivation uses only elementary cover calculations,
I–IV and the smaller centralizer argument D8. In particular
the call at $q=5$ in §3 is in the already established
semidihedral result. The space $W$ of §6 has four
lines and the only two central coordinates are the
specified lifts of three-cycles.

For comparison, [Grüninger, Theorem 2.5(d)](https://msp.org/iig/2010/11-1/iig-v11-n1-p03-p.pdf#page=5)
summarizes the three-local data in the published Lyons
argument. The visible factor $3^6:(2\cdot A_5.2)$ has
order $174960$ if the first part denotes a group of
that order $3^6$. In the above calculation that is
the **centralizer** order. The normalizer of the cyclic
group is twice as large, as is witnessed already by an
element of $H$ inducing inversion. Accordingly the
proof uses (3)–(5) for the group orders and keeps the
central subgroup $P$ and the commutator structure explicit.
It does not require resolving a notational convention
in that summary.
