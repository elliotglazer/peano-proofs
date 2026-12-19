# The maximum, including a rank-one centralizer

## P1. Theorem

Let $G$ be nonabelian simple with connected commuting graph on
involutions, satisfying $K_C(G)$ of
[Part IV](../../FinalRank/22-catalogue.tex). Write
$H_t=C_G(t)$, $U_t=O_{2'}(H_t)$, $X_t=H_t/U_t$.
Fix one simple type $S$ of maximum order $m$ among the simple
quotients of components of all $X_t$. Allow all ties. Use a
supplied odd classical identification of $S$ with parameter $q$
and dimension $d$ as follows.

| Family | Minimum $d$ | Single sign size $a$ |
| --- | ---: | ---: |
| A, linear or unitary | 9 | 2 |
| C, symplectic | 10 | 2 |
| O, quadratic of either type | 17 | 4 |

Use the literal arithmetic and cover inputs of
[T06 Corollary Z1–Z2](../T06/Corollary.md) and
[Recovery K4](Recovery.md) on the specified indices.
In particular on C at ten over three use
[T10 Perfect M1](../T10/Perfect.md) at positions 19 and 20.
These conditions refer to the supplied tables.

**Theorem.** For every component $M$ of $X_t$ over $S$,
the terminal derived subgroup $K$ of its preimage in $H_t$
satisfies $[K,U_t]=1$. Thus $K$ is an actual component with
$K/Z(K)\cong S$.

We use the specific four-sign completion $W(t)$ of Z1.
By Z1 it suffices to rule out $W=W(t)\ne1$ with a unique
component over $S$ and
$$
                      r_2(C_{X_t}(M))=1.                    \tag{P1}
$$
In particular $M$ is normal in $X_t$. No exclusion of a
smaller component with generalized quaternion Sylow group
is assumed.

Set $N=N_G(W)$, $Q=O_{2'}(N)$ and $Y=N/Q$, and use bars
for images in $Y$. Since $W$ is odd and nontrivial,
$H_t\le N<G$. At any $b$ such that $H_b\le N$ we have
$$
                    X_b=C_Y(\bar b)/O(C_Y(\bar b))          \tag{P2}
$$
up to the indicated quotient identification. This is the
centralizer map through $Q$ with odd fibers. Any property
invariant under $N$ may be checked on one lift of an
involution through $Q$ by Sylow conjugacy.

At $t$, the canonical lift of $M$ in $C_Y(\bar t)$ is
quasisimple and occupies a single orbit on the components
of $Y$. In a singleton the corresponding coordinate $J$
has a natural fixed block over $S$. This follows from
[Lower L2](Lower.md) at the present dimensions. In detail
these dimensions meet [T14 Blocks §§1–4](../T14/Blocks.md)
and [Fixed D1](Fixed.md), with no quadratic sixteen-space
case. Each defining valuation is at least 25 so a literal
host is excluded also here, where a component of $Y$ need
not have order at most $m$. A pair gives the full diagonal
by [LocalTransfer (5)](../../HighRank/outer/LocalTransfer.md).
Every lifted basic sign $x$ of $M$ satisfies
$$
                  H_x\le N,\qquad
       X_x\text{ has a component over }S\ \Longrightarrow\
                         W(x)=W                             \tag{P3}
$$
by [FirstSign](FirstSign.md). In the lift in $Y$ its
image is the corresponding quaternion commutator, by
central odd kernel as in Normalizer §2.

## P2. A pair in the normalizer

Suppose $\bar t$ interchanges the supporting components
$L_1,L_2$ of $Y$. Identify their simple coordinates
using $\bar t$. Both have label $S$. Any product of
one basic sign in each component, with independent
choices of blocks and orientations, lifts to involutions
in $N$ with the first property of (P3). Indeed begin
with a matched product, then conjugate in $L_1,L_2$
separately and lift the conjugation to $N$. Transitivity
including the two determinant orientations is
[FirstSign A4](FirstSign.md).

Take an involution $i$ of $N$ over a pure basic sign
of $L_1$. In $C_Y(\bar i)$ take as principal blocks the
complementary $(d-a)$-space of $L_1$ and all of $L_2$.
Use [Recovery K1–K6](Recovery.md) with the matched
operators. Each is a product of basic signs as just
considered, hence satisfies (K1). In particular the
opposite signs on the second component can be chosen
inside its corresponding $(d-a)$-space. All lower
dimension tests of K4 are met. Thus
$$
         O(C_N(i))=U_i,\qquad
         C_N(i)\text{ and }H_i\text{ have identical
         actual canonical lifts}.                           \tag{P4}
$$
Consequently $X_i$ has two distinct components over
the complementary label $R$ and $S$. The first has
a four by disjoint signs with a nonzero spare.
By Z1 on the second component we have $W(i)=1$.

We prove $W\le W(i)$, taking care that the two systems
are not on two entire equal spaces at $i$. In $Y$
take four disjoint basic signs $e_{1,j}$ on $L_1$
with $e_{1,1}=\bar i$ and mates $e_{2,j}$ on $L_2$.
Write
$$
       P=\langle e_{1,j}e_{2,j}:1\le j\le4\rangle,\qquad
       P_2=\langle e_{2,j}:1\le j\le4\rangle .
$$
Lift the two pure lists simultaneously through $Q$,
using the same letters upstairs, and arrange that the
first lift is $i$. This is possible by Sylow conjugacy.
On the diagonal alone we can instead lift through
$C_N(t)$, obtaining the signs of $M$ at $t$ and thus
$D_*(P)=W$ in the notation of FirstSign. So this
equality holds for our simultaneous choice by conjugacy
through $Q\le N$. All these lifts commute with $i$.
By (P4) the three $e_{1,j}$ with $j>1$ and the four
$e_{2,j}$ give actual signs on the two components in
$X_i$, by the common quotient of $C_N(i)$ through
$O(C_N(i))$. Thus $D_*(P_2)=W(i)$.

For every hyperplane $A\le P$ and $c\in P_2^\#$ we check
$C_{D(A)}(c)\le U_c$. Use
[T06 Completion C2–C5](../T06/Completion.md).
The part of $A$ avoiding the first position has rank
at least two. At an individual $e_{2,j}$ choose a
nonzero word there also avoiding position $j$. It
transfers by [T06 F2](../T06/Frames.md) into the product
of the untouched first component and the positive block
of the second. Either label suffices for the mark and
literal tests of [FirstSign A4](FirstSign.md). At a
row of weight two or three use any nonzero word avoiding
the first position. Both sides on the second component
are perfect. By C3 the untouched first label already
suffices if received, and otherwise C5 forces both
sides of the second component, using the individual
tests for the same $D(A)$. At weight four use the
negative block of the second component, or the unchanged
first. Thus the computations of
[T06 Singles S2–S5](../T06/Singles.md) apply. At C
over three with $d\ge14$ use also the fifth position
of S5. Its individual test holds since the whole second
list is in its complement. At $q\ge5$ the same combined
tests suffice by [N2–N3](../T06/Numerical.md). For C of
dimension ten over three at weights two and three the
negative product on the second component is **exactly**
$c$, since the tested row is pure. The centerless
singleton contradiction of [T06 X3](../T06/Ten.md)
applies without a point condition. This finishes the
checks. Since $P_2$ centralizes $P$, hyperplane
generation gives $D(A)\le D_*(P_2)$ for every $A$.
This proves $W\le W(i)=1$, a contradiction.

## P3. The natural space in the singleton

Let $L$ now be the single supporting component of $Y$,
with simple coordinate $J$ and natural dimension $n$.
Take the first sign $x$ of (P3). We claim that the
occurrence of $S$ on $J$ is ordinary, of the same
family and parameter, and
$$
                           d\le n\le d+a.                    \tag{P5}
$$

To see this first use the entire list of representations
in [Normalizer §2](Normalizer.md). In each one $\bar x$
acts on $J$ as a sign, with the same support size $a$
or the doubled size $2a$ measured on the original
coordinates. In particular the negative and positive
spaces in the ambient group are ordinary complementary
spaces, nonsingular for a form. The positive group on
$J$ gives a component over a simple label $J^+$ in
$X_x$ by (P2). The positive dimension is at least $d-a$
on unchanged dimension, at least $2(d-a)$ on doubled
dimension, so these special groups are quasisimple.
The fixed group at $\bar t$ on $J^+$ has a component
modulo its odd core over the original $R$ of dimension
$d-a$. Indeed the representation on the positive space
is the restriction of the given fixed-block representation
to the complementary subspace, together with any original
unused summand. Equivalently, the perfect lift on this
subspace is subnormal in the joint centralizer of
$\bar t,\bar x$ by the ordinary eigenspace calculation
in $S$ and intersection of the fixed-block subnormal
chain. It lies in the positive group by the block table.
Projection to the positive simple coordinate gives the
same canonical label by LocalTransfer (3). This concerns
the supplied fixed component in the actual intersection.

Now $|J^+|\le m$. Apply [EndpointBlocks M1](EndpointBlocks.md)
to the indicated natural model of $J^+$. The result
requires its family, sign in A and parameter to be
those of $R$, and its dimension to be at most $d$.
This excludes the change of family, graph and field
cases of the representation list. It also excludes
doubling since $2(d-a)>d$. Thus the original
representation is ordinary with sign size $a$, and
(P5) follows. In particular $n=d$ means $J$ is exactly
$S$ and $\bar t$ centralizes $L$. For $n>d$ one has
$|J|>m$ by the order comparison M6.

Call an involution in $N$ a pure single sign if its
image lies in $L$ and is a prescribed basic sign there.
Every pure single sign has (P3), since it is $N$-conjugate
to $x$ by A4 and odd-kernel lifting. Call it a pure
double sign if its image in $L$ is a quaternion commutator
of lifts from the special or derived group of a block
of size $2a$, split in O, and acts by negation on that
block alone. No arbitrary central multiple of a double
sign is needed.

## P4. Trivial action and pure double signs

First let $b\in N$ be an involution whose image centralizes
$L$. Take the full $J$ in [Recovery](Recovery.md).
The operators are pure single signs, satisfying (K1).
The large single-label case of K4 applies, giving (K2).
Thus $X_b$ has a component over $J$. This is impossible
when $n>d$. When $n=d$, the four pure signs in $L$
determine $W$ at $t$ and $W(b)$ at $b$ by (K2). To
verify this choose one list in $L$ and lift separately
in $C_N(t)$ and $C_N(b)$ by odd fibers, using (P2)
at $t$ and the canonical lifts of (K2) at $b$.
Both choices in $N$ are conjugate by $Q$ and $Q$
normalizes $W$. Thus $W(b)=W$ and $H_b\le N$.

Next let $b$ be a pure double sign. Use the complementary
block in $L$, of dimension $h=n-2a$, in K1. Its
operators are pure single signs, so (K1) holds.
Also the smaller block of dimension $2a$ supplies the
additional lift $T'$ of K3. A single sign on it likewise
has its centralizer in $N$, and $b\in T'$. In detail
$\bar b$ is a commutator of lifts on that block. Hence
it belongs to its terminal derived preimage, since
the block is perfect with only central kernel on lifting
in $L$. This preimage centralizes $\bar b$ by central
displacement and is a component on the smaller space.
Lifting to $F=C_N(b)$ preserves membership of $b$
by odd index.

The minima of $h$ are five, six and nine in A, C, O.
At parameter three, in A at $h=5$ or 6 one has $n\le10$,
in C at $h=6$ or 8 one has $n\le12$. The source orders
are then below $m_{25}$ by [T06 B2](../T06/Endpoints.md).
In C at $h=6$ also $d=n=10$ and $b\in T'$ gives the
special case of K4. In O the second dimension is eight.
At five in C the second dimension is four. Thus every
condition of K4 holds and (K2) follows.

For any $g\in H_b$ the conjugate of the large lift
$T$ is a canonical lift in $F$. Choose a listed
$u\in T$. If the image of $T^g$ in $Y$ is supported
off $L$, the image of $u^g$ centralizes $L$. This
was impossible for $n>d$ and otherwise gives
$W(u^g)=W$ at an occurrence of $S$. Then also
$W(u)=W$ by (P3), so $g\in N$. If its support meets
$L$, it is the same large block, since the other
summand has dimension $2a<h$ and smaller defining
part. Consequently $u^g$ is a pure single sign by
the natural automorphism comparison and commutator
calculation of [TwoStep R7](TwoStep.md), valid here
in A down to five by FixedInvolutions §1. As $u,u^g$
are conjugate in $N$ and $H_u\le N$, again $g\in N$.
We have proved
$$
          H_b\le N\quad\text{for every pure double sign}.    \tag{P6}
$$

## P5. Operators on other natural fixed blocks

Suppose $b\in N$ and $\bar b$ preserves $L$. Take a largest
natural fixed block on $J$ of simple label $R$, family
A, C or O, parameter $k$ and dimension $h$. Use the table
of [TypeAFactors §3](../../HighRank/outer/TypeAFactors.md).
An ordinary split takes at least half, rounded up to
even dimension in C. For the dual and restriction cases
the dimension is halved, again necessarily even for a
symplectic block. For the polarity and field cases it
is unchanged. Thus $h$ is at least five in A, six in C
and nine in O, including a possible polarity of an A
space of dimension nine. The field has the original
characteristic $p$.

Every operator $u$ from K1 is a pure single or a pure
double sign of $L$. The sizes follow from the table in
Normalizer §2. In the case of a quadratic ambient form,
a traced or dual subspace has the required split type
by the totally singular half-space calculation there.
The quaternion arguments lie in the indicated special
or derived subgroup, since the source plane groups are
generated by elements of odd order, with the explicit
determinants and pairings in that section. The fixed
lift in $C_Y(\bar b)$ has only a central odd kernel
over its component in $F/O(F)$. Thus its involution
over the chosen sign is the actual commutator of
lifts of those same arguments. These verifications
apply also to V1 and to the exchanged planes in E2.

In the only single-block orientation issue, a supported
quaternion commutator in a split quadratic four-space
is a prescribed sign of one of the two determinant
factors. Indeed the derived group there is the product
of the two special linear factors by
[FourAxes §3](../../HighRank/outer/FourAxes.md) and
the determinant description. In $L$ their individual
lifts generated by $p$-elements are exact copies and
commute. Express the two arguments as such products,
up to central factors. The pair of commutators projects
to negation on the four-space. In
$\mathrm{SL}_2\times\mathrm{SL}_2$ it must therefore
be one of $(-1,1),(1,-1)$, giving exactly the two
allowed choices upstairs. Hence (P3) or (P6) always
provides (K1), without a qualification on the center
of $L$.

## P6. A coordinate equal to the maximum

Suppose $n=d$. Then $\bar t$ centralizes $L$ and the
image of $L$ in (P2) is the original component $M$. By
[III.1, isolated-involution theorem](../../RankTwo/01-isolation.tex#L795)
there is a conjugate $b$ of $t$ commuting with $t$
and different from $t$. Indeed $G$ is simple, centerless
and has trivial odd core. Now $b\in H_t\le N$.
Its image normalizes $L$ by uniqueness of the selected
component of $X_t$ and the orbit correspondence of
LocalTransfer (3). Its action on $J$ is nontrivial,
since otherwise its image in $X_t$ centralizes $M$
and generates a four with $tU_t$, contrary to (P1).
The four survives because $U_t$ is odd.

Use the largest natural fixed block of P5. Its simple
label $R$ satisfies $|R|<m$ since it is a section
of the proper fixed subgroup of the simple $J=S$.
Conjugating $M$ to $X_b$ gives a component $A$ over
$S$ with $r_2(C_{X_b}(A))=1$. By K2, **before any
literal test**, $U_b\le F=C_N(b)$, the principal lift
$T$ maps into $E(X_b)$, and $A\le F_1=F/U_b$. Indeed
the component over $S$ cannot be missing since its
characteristic is the same $p$.

The subgroup $A$ is a component of $F_1$ by intersection
of the subnormal chain. It centralizes $O(F_1)$ by the
component dichotomy, and embeds in $F_1/O(F_1)$ since
its center has 2-power order. In this quotient it is
a component distinct from the one covered by $T$,
by the strict order inequality. Thus the image of $T$
in $F_1$ centralizes $A$ modulo $O(F_1)$. It centralizes
$A$ exactly. For each element of that image the
displacement on $A$ into $O(F_1)$ is a homomorphism
since $O(F_1)$ centralizes $A$, and is trivial by
perfectness and odd solvability. But $T$ has a four
surviving $U_b$. In A and O use V1. In C take two
disjoint plane signs with a plane spare and lift
simultaneously. This contradicts the rank-one assertion
at $A$, proving $n\ne d$.

## P7. A larger coordinate

Thus $n>d$. By P4 no involution of $N$ can centralize
$L$ on passing to $Y$. The component $L$ is normal in
$Y$. Otherwise conjugate a pure single sign to a
different component, where it centralizes $L$.

Let $b$ be an arbitrary involution of $N$. We use
**full** recovery on the largest block of P5. In an
ordinary split the other block, whenever needed in
K4, provides $T'$ and a pure single sign there is
available for K3. Here is the check of all the small
rows.

* In A at $k=3$ and $h=5$, the split has $n=10$,
  with two five-spaces and $d\le9$. Halving from C
  would require $n=10$ there, impossible for $n>d$.
  A halving from O is also impossible. A halving from
  A itself changes to the square field, so cannot
  produce parameter three.
* In A at $k=3,h=6$ a split has $11\le n\le12$,
  hence the other dimension is at least five. A
  halving from C gives $n=12$, so $d=10$ and
  $m<m_{25}$. Again O is too large and halving from
  A uses a square field.
* In C at $k=3$ or five with $h=6$, the only
  possibility is the split $6+6$, since $n\ge12$
  in a symplectic ambient space and a polarity
  preserves the dimension. Thus $d=10$ and at three
  the order bound holds. At $k=3,h=8$ a split has
  $12\le n\le16$. At $n=12$ use $d=10$ and the
  order bound, otherwise the other block has
  dimension at least six.
* In O at $k=3,h=9$ a split has $n=18$ and two
  nine-spaces. In dimension ten the split has
  $19\le n\le20$, with the other block at least
  nine. A polarity can give ten only on an A space
  with $n=10$, then $d=9$ and $m<m_{25}$.
  Quadratic halving uses a square parameter.

The order exclusions used here are B2 on the actual
sources at three. Unchanged dimensions under field
descent meet the large tests. This proves (K2) at
every such $b$.

For $g\in H_b$, take a listed $u\in T$. The canonical
lift $T^g$ of $F$ has support meeting $L$, since
otherwise $\overline{u^g}$ centralizes $L$ contrary to
P4. If it is the same fixed block, the induced
automorphism on its simple label takes a basic sign
to another basic sign of that label by the natural
automorphism comparison of P4. The two signs are
conjugate in the component of $F/O(F)$ by the exact
plane lifts, determinant and orientation argument of
A4, using only the spare $h-a_R\ge3,4,5$ respectively.
Lift the conjugation to $F$ and adjust by Sylow
conjugacy through $O(F)$. Thus $u^g$ is $N$-conjugate
to $u$. This argument works on the fixed label itself
even in a doubled representation. The only other
possibility is an ordinary split with equal dimensions,
since a smaller block has smaller defining part.
Then both signs are pure single signs of $L$ and
are again $N$-conjugate. Since $H_u\le N$ in every
case, $g\in N$.

We have $H_b\le N$ at every involution in $N$. Starting
at $t$, a commuting path puts every involution in $N$,
contradicting simplicity by normal generation. Thus
$W=1$. Displacement in Z1 and the argument of
[Normalizer §7](Normalizer.md) prove the actual lifting
and centralization assertion of P1.

## P8. Arithmetic and witness

All coordinates in $Y$ and $X_b$ use proper sections by
pulling back inside $N<G$ and $H_b<G$ respectively.
All restrictions to fixed blocks are in the actual
matrix groups of those witnesses. For a table of size
$g$, maxima, component lists and subnormal chains use
the mask, bijection and chain bounds of Normalizer §8.
The only additional products have two blocks, and the
two comparison systems in P2 have at most eight basic
positions together. The adjustments of lifts by odd
kernels are finite conjugacy tests inside the same
tables. P6 uses the proved isolation theorem on $G$
itself, with no proper-section classification assumption
on $G$ beyond the original $K_C(G)$. All inequalities
are the finite order comparisons in the cited proofs.
Thus the argument uses the finite-table interpretation
of $I\Sigma_1$ under the stated inputs. The map
$K/Z(K)\to S$ is the induced isomorphism from
$K\to M\to S$ and transports the supplied indexed
identification with all its field and form data.
No choice of a new presentation witness is needed.
