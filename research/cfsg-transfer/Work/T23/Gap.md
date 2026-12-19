# The three-halves bound and its possible exceptions to doubling

Use the hypotheses of [TC](TorusCrossing.md), assuming strict
displacement on $E$ for nontrivial elementary subgroups of
$W=T/R$. This strengthens the bound of
[the earlier Gap](../../HighRank/three/Gap.md) for this
application.

**Lemma G.** We may take $\mu=3/2$ in [F](Factor.md).
In fact every elementary $B\le W$ has $d_E(B)\ge2r_2(B)$
except possibly for the following primitive groups $X/R$.

1. $\operatorname{PGL}_2(7)$ with $B$ a four-group.
2. $\operatorname{SL}_3(2^n)$ extended by the graph coset,
   $n\ge3$ odd, on a natural plus dual pair. Then $B$ lies
   in an inner root plane of rank $2n$, and violation of
   doubling requires $r_2(B)>3n/2$.

For $X/R=\operatorname{SL}_2(2^n)$, $n$ odd, equality in
doubling at nonzero $B$ requires $B=W$ and two active
natural factors. If this equality occurs in the application
of [F3](TwoCopies.md), then $E$ itself is a sum of two
natural modules and $D_2=UR/R=W$.

## Proof

Put $b=r_2(B)>0$ and suppose $d_E(B)<2b$.
Then $b\ge2$ by strictness. As in TC §1, $E$ is simple,
since it has no trivial submodule or quotient and the
inequality permits only one active factor. Use the
pre-displacement tests of TC §1 with the following extra
checks at ranks two and three. No normality of $B$ is
assumed. In the solvable case the primitive normal
prime-power group has prime at least five. Indeed $W$
acts faithfully on its Frattini quotient, which would be
cyclic at three. Thus the action has $3'$-image with
trivial 2-core as in
[ExcessRows, §1](../../HighRank/three/ExcessRows.md),
so [Binary](../../HighRank/three/Binary.md) gives doubling.
That estimate applies also to the Suzuki rows as there.
The first Janko row costs at least nine on every involution.

In odd field dimension three an inner involution occurs and
costs at least eight by ExcessRows §4, with $b\le3$.
In odd field dimension two first take field degree two.
The order nine parameter has noncyclic Sylow three.
At all larger parameters $p^2$, $B$ has a projective
linear involution inverting a torus of order $(p^2+1)/2$.
This costs at least six by
[Hyperplane, §2](../../HighRank/three/Hyperplane.md)
at 25 and 49 and the order bound $(p^2+1)/2<2^{d+1}$
at larger parameters for an alleged cost $d\le5$.
Again $b\le3$.

At odd prime parameter we have $b=2$. Use the overgroup
tests and (2) of ExcessRows §3 with the bound three on
individual involutions. This leaves the projective
extension at seven and possibly the inner groups at
thirteen and nineteen. The latter two require a separate
test since $W$ need not be nonabelian. Every involution
costs at least three by the inverted seven at thirteen
and (2) at nineteen. Thus any two distinct commuting
involutions have identical fixed spaces, since they
generate a Sylow four, conjugate to $B$.
For one such involution all involutions in its centralizer
therefore have the same fixed space on $E$. They commute
as operators since their differences have images in that
space. But its projective centralizer contains the dihedral
normalizer of a torus of order $(p-1)/2=6$ at thirteen
or $(p+1)/2=10$ at nineteen. The involution is the central
torus involution and two reflections do not commute.
The group acts faithfully since the odd central kernel
was removed by cyclic odd Sylow groups and the core
condition holds. This is a contradiction.

For the even linear group in dimension three use the bounds
of TC §1. An elementary group meeting the graph coset has
rank at most $n+1$ and costs at least $3n\ge2(n+1)$.
Inside the linear group it lies in a root plane. A
nontrivial absolute constituent on the inner group other
than a natural or dual digit would contribute at least
$4n$ on an inner involution after including the Frobenius
orbit. Indeed an adjoint digit costs four, two digits
have full period and cost at least four each, and for
$l\ge3$ use $(3^l-1)/2\ge4l$ and orbit length at least
$n/l$ as in
[B6, ThreeModules §4](../../B6/ThreeModules.md).
Thus all constituents are natural or dual. They occur
in matched pairs by the graph action, and there can be
only one such binary pair by the bound $d_E(B)<4n$.
The group is semisimple on restriction to its inner
normal subgroup by the socle argument of TC §1.
For $b\le n$ the rank $2n$ on one inner involution
suffices. Otherwise $B$ spans its root plane over the
field. The two fixed codimensions there are one and two
over the field, by the two transposed actions. Thus
$d_E(B)=3n\ge3b/2$, as asserted.

In even linear dimension two the action is by
$\operatorname{SL}_2(2^n)$ with $n$ odd and $b\le n$.
For a nontrivial absolute digit set of size $u$, use
the orbit of length $\ell$ and parameter span $v$ in
[B, §5](Modules.md). Any nonzero translation group here
is identified with its image on this orbit by simplicity.
For $u\ge2$ one has
$$
   d_E(B)\ge (2^u-2^{u-v})\ell,\qquad b\le v\ell .
$$
For $u\ge3$ this is strictly above $2b$ since
$2^u-2^{u-v}>2v$. For $u=2$ the period is $n$, giving
at least $2n$. At $b=n$ the two distinct twists give
$v=2$ by interpolation, so the inequality is again strict.
A single natural orbit as the only active factor would make
$E$ natural by absence of trivial submodules and quotients,
contrary to strictness on $W$. Therefore this row always
has doubling, with equality possible only at $B=W$ and
two active natural factors.

Finally in the case of F3, (F6) gives equality at the
nontrivial subgroup $H_0\le D_2$. Thus $H_0=D_2=W$.
The action on $E$ is quadratic by the proof of F3 §2.
The two opposite fixed spaces have intersection zero
since the translations generate with their opposites.
Each has codimension $2n$, so $\dim E\le4n$, already
accounted for by the two natural factors. In particular
the fixed spaces are complementary. In the two axes,
upper and lower translations act by shears since their
differences lie in their own fixed spaces. The calculation
of [R, §3](Return.md) now supplies the field coordinates
and the assertion about $E$.

At seven the integer strict inequality $d_E(B)>2$
suffices for the three-halves assertion. The bounds on
degree, Frobenius orbits and translation parameters in
the other cases are finite linear calculations of the
prior sections. The pre-displacement exclusions cited
in TC remain conditional inputs here.

