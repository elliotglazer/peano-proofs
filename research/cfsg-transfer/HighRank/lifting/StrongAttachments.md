# Separated involutions and a proper fusion subgroup

## 1. An obstruction inside the subgroup controlling fusion

Let $G$ be finite nonabelian simple, $M<G$ a subgroup containing
a Sylow 2-subgroup $P$ of $G$. Assume $M$ controls fusion of
elements of $P$, meaning $x,x'\in P$ conjugate in $G$ are
conjugate in $M$. Put $W=O(M)$, $X=M/W$ and identify $P$
with its image. The following conclusions use
[StrongGuide](StrongGuide.md).

Suppose $X$ admits a nonidentity abelian subgroup of $P$
strongly closed for its own fusion. Its inverse image in
the identified $P$ is strongly closed in $G$ by hypothesis.
It therefore equals $\Omega_1(Z(P))$ and contains all the
involutions of $P$. In particular the following two tests
suffice to give this conclusion.

1. $O_2(X)\ne1$. Take the subgroup of elements killed by two
   in $Z(O_2(X))$, normal in $X$.
2. $X$ has a component whose simple quotient belongs to the
   list of StrongStructure §1. If $O_2(X)=1$, all component
   centers are trivial. Take the product of the orbit of
   this component under $X$. It is a normal direct product
   of isomorphic simple groups. Inside its intersection
   with $P$ take the elements of square one. They form an
   elementary group since this intersection is Sylow in
   the product. Normality of the product and preservation
   of orders give strong closure.

There is no assumption here that $M$ contains centralizers
of all its involutions. If it contains the centralizers of
the involutions of one nonempty $G$-class meeting $P$, the
conclusion above makes $M$ strongly embedded. Indeed the
models of StrongGuide have one involution class, hence all
involutions of $M$ are conjugate in $M$ by fusion control.
If $t\in M\cap M^g$ is an involution, the two representatives
$t,t^{g^{-1}}$ in $M$ are therefore $M$-conjugate and
$C_G(t)\le M$, so $g\in M$. By Part II, $M$ is then a
soluble model point stabilizer. Thus in this situation
test 2 is impossible and test 1 requires that stabilizer.

## 2. A separated family

Let $G$ act transitively on a set of at least two points,
with point stabilizers $M_i$. Let $C_i\triangleleft M_i$
be a transported family of even subgroups. Suppose
distinct $C_i,C_j$ have odd intersection and **no** involution
from one commutes with an involution from the other.
For $t$ an involution of $C_i$ we then have $C_G(t)\le M_i$
by uniqueness of its attachment.

Each $M_i$ contains a Sylow subgroup and controls fusion of
all its 2-subgroups in $G$. Here are the details. The
involutions in $C_i$ form a set of odd size by pairing
inverses, so every 2-subgroup of $M_i$ centralizes one of
them. If $T$ is Sylow in $M_i$ and $T^g=T$, the attached
involutions of $T$ from $C_i$ lie also in $M_{i^g}$.
An attached involution in $M_j$ fixes an involution of
$C_j$ by parity and is thus attached to $j$. Hence $g\in M_i$
and normalizer growth shows $T$ is Sylow in $G$.

The product of two involutions of distinct attachments
has odd order. Otherwise its involution power $w$ commutes
with both, and multiplication by $w$ takes each to a
conjugate of one of them in the dihedral subgroup. These
new involutions are still attached and commute with their
respective starting involutions. Thus $w$ belongs to both
centralizers $C_i,C_j$, impossible. For $B,B^g\le T$ take
involutions $s,t$ in $C_i$ centralizing $B,B^g$ respectively.
If $g\notin M_i$ then $s^g,t$ have odd product and can
be conjugated one to the other inside $C_G(B^g)$. This
adjusts $g$ into $M_i$ preserving the map on $B$.

Consequently if $M_i$ is nonsoluble, then $O_2(M_i/O(M_i))=1$
and none of its components has the simple types of
StrongStructure §1. The same conclusions apply in
$C_i/O(C_i)$. Indeed $O(C_i)=C_i\cap O(M_i)$ by normality,
so this is a normal subgroup of $M_i/O(M_i)$. A normal
two-subgroup of the former characteristic there is normal
in the latter, and the components of the former are
subnormal in the latter. In particular the separated case
is impossible if $C_i$ is soluble and $M_i$ nonsoluble,
since an even soluble group modulo its odd core has
nontrivial normal 2-subgroup.

Another sufficient test is that the involutions with
identity of a Sylow subgroup of $C_i$ form an elementary
abelian subgroup. Take that Sylow as $T\cap C_i$. Its
elements of square one are strongly closed for $M_i$
because $C_i$ is normal, and hence strongly closed in
$G$. The same strong embedding conclusion follows even
if these elements are not the full Sylow subgroup.

## 3. A commuting normal factor

In fact if $M_i$ is nonsoluble under the hypotheses of
§2 then $C_{M_i}(C_i)$ has **odd** order. This conclusion
does not require any component hypothesis.

Write $D_i=C_{M_i}(C_i)$, likewise at each other point.
First $C_i\cap D_i=Z(C_i)$ has odd order by §1 since
its subgroup of elements killed by two is normal in $M_i$.
Also $C_i$ has 2-rank at least two by the last test of
§2. Suppose $a$ is an involution of $D_i$. It is not
conjugate to any attached involution, as otherwise it
would be attached at $i$ and in $C_i\cap D_i$. Whenever
a conjugate of $a$ lies in $M_j$, it belongs to $D_j$
by §2, transporting $i$ to $j$ first and using normality.

Choose an attached $y\in C_j$ not commuting with $a$,
possible since the conjugates of any attached involution
generate $G$. Put $|ay|=2e$ and $w=(ay)^e$. If $e$ is
even, $yw$ is conjugate to $y$ and commutes with it,
so $w\in C_j$. Hence $a\in M_j$ and $a\in D_j$, contrary
to choice. Thus $e$ is odd, $wy\sim a$ and $aw\sim y$.
Here $wy\in M_j$ since it centralizes $y$, so $wy\in D_j$.
The member $aw$ is attached at a point different from
$j$, since otherwise $a$ centralizes an attached member
there and belongs to $M_j$.

Take a four $F\le C_j$ through $y$, possible by taking a
different central involution of a Sylow subgroup through
$y$, or if $y$ is central, another involution of that
Sylow subgroup. Every $b\in F^\#$ commutes with
$w=(wy)y$. Thus $b$ and $aw$ are conjugate inside
$C_G(w)$ by their odd product. It follows that $wb$
is conjugate to $a$ and lies in $M_j$, so $wb\in D_j$.
Taking two different $b$ gives an involution in
$C_j\cap D_j$, impossible.

Equivalently $C_i$ is self-centralizing modulo its odd
part in the following precise sense: the full centralizer
in $M_i$ is odd. No claim about centralizers after
factoring out an arbitrary odd group is needed.

## 4. Consequence for a standard component

Use [Four](../standard/Four.md), including its canonical
variant §6, with the stated noncentral involution. Its
alternative 2 is impossible. Indeed its attached group
is exactly $V_i=\Omega_1(Z(K_i))$, elementary abelian.
By §2 that group is strongly closed in a Sylow subgroup
through it and must contain all its involutions. But
a noncentral involution of $K_i$ commutes with $V_i$
and belongs with it to some Sylow subgroup, a contradiction.

More directly, for a separated family in Four one can
stop its argument in §3 immediately after proving every
attached involution central in its own component. Even
the existence of one central involution of the component
would suffice, since $\Omega_1(Z(K_i))$ would be a
nonidentity normal abelian subgroup of $M_i$. The coset
condition and count of §4 are unnecessary for this use.
This covers a perfect canonical lift with arbitrary odd
kernel, with no determination of a central cover or
outer automorphism group.

Even without the noncentral involution hypothesis,
separation is impossible for *any* transported family
of even perfect $K_i\triangleleft M_i$ with
$C_i=C_G(K_i)$ even and $M_i=N_G(K_i)$: the group
$M_i$ is nonsoluble and $K_i\le C_{M_i}(C_i)$, contrary
to §3.

Thus for an actual standard component of 2-rank at least
two in its centralizer, admitting a noncentral involution,
there must be a four-group in $C_i$ normalizing a different
component. For a canonical lift under the conditions of
Four §6 the same follows unless the residual commuting
crossing in its (5) occurs. This application does not
exclude such a crossing by itself.

The fusion test and the constructions use only subgroup
and conjugacy-class masks on the given group. No new
induction or catalogue input enters.
