# Transport to the first sign at a maximum

## A1. Hypotheses and result

Use [Normalizer §1](Normalizer.md) with the following changes.
Let $m$ be the maximum of the orders **modulo center** of
components of all $X_b$. Assume $S=M/Z(M)$ has order $m$.
Use an odd classical identification of $S$ with parameter
$q=p^f$ in the ranges
$$
                 d\ge9,\quad d\ge10,\quad d\ge17
$$
in A, C, O respectively. Use [T06, Low D1](../T06/Low.md),
[Singles S1](../T06/Singles.md) and
[Ten X1](../T06/Ten.md), with their stated literal inputs
from [T06](../T06/README.md). In particular X1 on the
symplectic ten-space over three uses the perfect-cover input
at indices 19 and 20.

At any occurrence of the selected $S$ set $W(t)$ to the
completion with $k=3$ of these notes on four ordinary disjoint
basic signs of sizes $a=2,2,4$ respectively. In O they are on
split four-spaces. Use one specified special linear factor of
each determinant space. Except in Ten use also the point $t$.
In Ten the full system may be larger, but four independent
plane signs still suffice to determine it. These facts include
the comparison across all components over this $S$, the
independence of choices and $G$-equivariance, by the indicated
results of T06. Put $W=W(t)$ and $N=N_G(W)$. In particular
$H_t\le N$ and $[K,U_t]\le W$.

**Assertion.** Take $x$ in $H_t$ an involution lifting any
one of the prescribed basic signs of $M$. Then
$$
                  H_x\le N.                                  \tag{A1}
$$
If $X_x$ has any component over $S$, then $W(x)=W$.
The first assertion does not require such a component.

## A2. The transported block

Write $h=d-a$ and $R$ for the simple label of the complementary
$h$-space. As in [Normalizer §§2–3](Normalizer.md), the actual
intersection $H_t\cap H_x$ identifies the two quotients by
odd cores of $C_{X_t}(x)$ and $C_{X_x}(t)$. Its common
component on the $h$-space lifts on the second side to a
single orbit of components of $X_x$. By
[EndpointBlocks M1](EndpointBlocks.md) and LocalTransfer,
the possibilities are precisely

* an ordinary $h$-space $V$ in a single coordinate with
  natural space $V\oplus B$ and $h\le h+\dim B\le d$, of
  unchanged family and parameter, or
* a full diagonal on two coordinates each over $R$.

Denote the orbit by $\mathcal L$. In the first case the
simple coordinate can have different quadratic type from
the original $S$. The ordinary inclusion always has the
specified type on $V$. In the second case identify both
coordinates by the action of $t$. The lifts over $R$ are
quasisimple by M1 and the diagonal assertion of LocalTransfer.
In particular a further odd kernel in either fixed lift is
central. These facts apply on the $X_x$ side without first
placing $H_x$ in $N$.

For any elementary abelian four-space $P$ of involutions
write
$$
              D_*(P)=\langle D(A): A\le P,\ \dim A=3\rangle
$$
as in [Completion C1](../T06/Completion.md). This expression
is defined even before proving oddness. The following
four-spaces in $H_x$ give $D_*(P)=W$.

1. Use $x$ and three basic signs on disjoint blocks in $V$,
   diagonal in the paired case. There is a nonzero spare
   summand. Choose the signs by quaternion commutators
   with the transported orientation on each quadratic block.
2. In the singleton O case we may instead use $x$ together
   with the three generators on ten dimensions of
   [ShortExchange V2](ShortExchange.md). They leave at
   least three unused dimensions in $V$.

To check the exact lifts, first choose the signs on the
original $h$-space. In its actual matrix group on the
complement of $x$ the signs belong to the perfect block.
In $M$ their quaternion commutators lie in its perfect
preimage, since the kernel on lifting that block is central.
Their images in the common component lift simultaneously
through $H_t\cap H_x$ as in Normalizer §2. Adjoin $x$,
which is central in $H_x$. The chosen images in the two
centralizers are the required commutators, by uniqueness
of involutions over them in a central odd extension.
These signs commute with $x$ also before taking the
quotient. Thus at $t$ these are four pure signs of the
ordinary system, or the four generators in V2. This
proves the formula. Semilinear identification and the
linear dual operation allow any indicated decomposition.
A similitude may rescale all three binary planes of V1
by a common multiplier. The proof there still applies,
since the determinant model is then multiplied by that
scalar.

The assertion holds for **every** simultaneous lift in
$H_x$ of such a four-space in $X_x$. Indeed $x$ belongs
to a defining full frame at $t$, so $U_x\le N$ by C1.
All lifts are conjugate by $U_x$. A lift contains $x$
since $x$ is central and is the only involution over its
image. In particular a member of $X_x$ centralizing such
a four-space belongs to the image
$$
                 Z=(H_x\cap N)/U_x\le X_x .
$$
In fact a representative acts on the set of lifts and
can be corrected by $U_x$ to preserve the actual four-space.
For this reason no injectivity assertion about general
odd-kernel lifts is needed.

## A3. The supporting components stabilize $W$

In the singleton case write $L$ for the component and
$J=L/Z(L)$ for its simple coordinate. The projection of
$Z\cap L$ contains the special or derived group on $V$,
by $C_{H_x}(t)\le H_t$ and the fixed lift of A2.
It contains also all $p$-elements supported on $V_0\oplus B$,
where $V_0$ is the unused summand in A2. Indeed these
elements have unique $p$-element lifts to $L$ through the
central 2-kernel and the lifts commute with the chosen
signs. This follows by conjugating and using uniqueness
since they commute on the simple coordinate. Thus they
belong to $Z$ by A2. Take $V_0$ from construction 2 in O.

Together the two sets generate $J$. Here are the details if
$B\ne0$.

* In linear type $V_0$ has a coordinate line. Elementary
  additions within each of $V$ and $V_0+B$ include all
  additions through that line. Commuting these gives the
  missing additions.
* In unitary type use orthonormal bases, so one common line
  again suffices. The special unitary plane operations are
  generated by $p$-elements. Signed exchanges give the plane
  operations on every pair of lines. They generate by the
  norm-one column argument of
  [FixedGeneration §6](../../HighRank/outer/FixedGeneration.md).
* In symplectic type $V_0$ contains a nonsingular plane.
  The two groups give all transvections whose directions
  are in the respective spaces. For a direction $v+b$ with
  $v\in V$ nonzero and $b\in B$, conjugate by the symplectic
  group on $V$ to put $v$ in that plane. This yields all
  transvections and hence the full group.
* In O take a hyperbolic pair $e,f$ in the spare of dimension
  at least three. The operations $T_e(u),T_f(u)$ on the two
  spaces give those on their sum by addition of the vector
  parameters. They generate by
  [FixedGeneration §3](../../HighRank/outer/FixedGeneration.md).
  In particular no rotation on a hyperbolic plane over three
  is required.

Consequently $L=(Z\cap L)Z(L)$, and perfectness gives
$L\le Z$.

In the paired case consider a signed block on just one
member. The lifted plane group there, or a single lifted
special linear group in a quadratic determinant block,
centralizes the selected diagonal signs. Use the $p$-elements
as above, since a sign is scalar on its own block.
The projection of $Z$ intersected with that member therefore
contains the corresponding plane operations. As the
decomposition varies it contains all conjugates of those
operations under that simple coordinate, by transport of
the diagonal identification. They are nonidentity and
generate the simple coordinate by normality. Perfectness
again gives the entire member in $Z$. Do this on both
members.

## A4. Changing the orbit

First suppose $g\in H_x$ preserves $\mathcal L$ as a set.
In construction 1 its conjugation gives the same sort
of ordered triple in each coordinate, up to permutation
of the coordinates. The automorphisms here preserve the
natural space action up to semilinearity and possible
linear duality by [FixedInvolutions §1](../../HighRank/outer/FixedInvolutions.md)
and the comparison used in EndpointBlocks. In particular
no eight-dimensional quadratic automorphism is involved.
Within each coordinate the triple can be moved to the
original triple by that component. For A or C the special
plane lift is unique by [FourAxes §1](../../HighRank/outer/FourAxes.md),
so the signs match after matching decompositions. For O
one may prescribe which of the left and right groups on
each split four-space is used. Transposition is an isometry
of determinant minus one interchanging them. The unused
space of dimension at least one allows correction of
the total determinant by a reflection. If the spinor sign
then needs correction, use two reflections of opposite
norm classes in one split four-space. Their product
preserves each of the two families of singular planes.
Indeed the determinant model of FourAxes §3 expresses
an isometry preserving the two families as left and right
matrix multiplication, whose determinant on the four-space
is one by taking the square of the product of determinants.
Transposition has determinant minus one. This proves
the claimed orientation correction. The unitary and
linear determinant corrections on the unused space are
those of Normalizer §4.

These conjugations belong to $Z$ by A3. Correct further
by $U_x$ as in A2. This gives an element preserving the
original $P$ and hence $D_*(P)=W$. Thus $g\in N$.

For disjoint supports we use the following comparison.
In $X_x$ consider two four-spaces, each made up of the
point $x$ and three disjoint signs in a component over
an ordinary space of dimension at least $h$, or on two
such components by matching signs. Use only coordinates
whose full label passes the mark and literal tests of
[T06 N2–N3](../T06/Numerical.md). This holds in A from
seven and O from thirteen by valuation, in C from eight
by valuation except at three, where the factor 41 and
the maximum suffice at dimension eight when $d=10$.
Here for C at three with $d\ge12$ the minimum is ten.
Suppose their coordinate sets are disjoint. Lift the
two four-spaces $P,P'$ simultaneously through $U_x$.
Then
$$
                         D_*(P)=D_*(P').
$$
Indeed for any hyperplane $A$ of $P$ and any $c\in P'^\#$
one has $C_{D(A)}(c)\le U_c$. At $c=x$ this uses F3
or $x\in A$. Otherwise $A$ contains a nonidentity pure
word on the first support. Since $c$ acts trivially
on that support, all its full components transfer by
F2 through the intersection at $x,c$. Thus C3 forces
receipt of at least one full label, excluded by the
tests just stated as in F4. The odd group $D(A)$
is normalized by $P'$, so generation by fixed groups
of hyperplanes gives $D(A)\le D_*(P')$. Interchange
$P,P'$ for the reverse inclusion. This argument does
not require either completion to be known odd in advance.
When one of them is already $W$, simultaneous choices
can be adjusted to any desired lift on the other side
since $U_x\le N$.

Apply this to the supports $\mathcal L,\mathcal L^g$.
If they are disjoint the result is $W=W^g$. Two different
pairs can also meet in one component. Choose a pure triple
on the member of the second pair outside the first, and
a pure triple on the member of the first outside the second.
Compare the first pair with the first chosen triple, those
two triples with each other, then the second chosen triple
with the second pair. Each step uses disjoint supports.
At each step the value already known to be $W$ is
independent of odd-kernel lifts, so the next comparison
can be made independently. This exhausts all cases and
proves (A1).

## A5. If the maximum recurs

If $X_x$ has a component over $S$ disjoint from the
transported support, the comparison in A4 applies to
a pure triple there with the point $x$. This four-space
determines $W(x)$ by C1 except in Ten. In Ten take
instead **four pure signs** on the new component, all
independent. The disjoint-support proof works unchanged
because every hyperplane has a nontrivial pure word and
every tested element acts trivially on the opposite
support. For the occurrence of $c=x$ on the reverse
test use F3.

A component over $S$ meeting the support must be the
singleton itself, since $|R|<|S|$. Here three ordinary
signs on $V$ with the point extend to the defining
system for $W(x)$ except in Ten. Indeed M1 and the
order comparison force dimension $d$ in the coordinate,
and in O the remaining dimension $d-12\ge5$ admits
one further split four-space. If two quadratic signs
at the same even dimension were different their orders
would differ by the factors $q^{d/2}\pm1$ and the possible
scalar divisor two, which cannot equalize them. In Ten
the complement $V$ has dimension eight. Use instead
all **four** signs on $V$, both at $t$ and at $x$.
In the actual common component their product has
nonidentity image on the $t$ side of the intersection,
since the sign on the whole eight-space remains nontrivial
in the ten-space. It survives the odd kernel. Hence all
four are independent there and lift simultaneously as
in A2. These four determine both completions. This proves
$W(x)=W$.

All operations use the bounds in Normalizer §8 and V2.
The disjoint-support comparison uses at most four
coordinate sets and elementary abelian lifts of bounded
rank. It uses only supplied indices on simple sections of
proper involution centralizers.
