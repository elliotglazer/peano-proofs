# A common four and the Sylow two-group

## 1. The shared arrangement

Continue [SmallFive](SmallFive.md), with all its hypotheses.
Here we assume that **no** involution of $L$ is attached.
Thus we have case II, in which a four $V$ is shared
by different components. This is the case left open by
[PureFive](PureFive.md). Our first goal is to bound the
two-part of the order independently of all odd cores.

Take $U$ Sylow at two in $C_i$ and $V$ Sylow at two
in $L_i$, both of order four. Put $W=UV=U\times V$.
The description of SmallFive §5 applies to every such
choice, since it holds for one pair and $L_i\times C_i$
can conjugate the two Sylow groups independently.

In particular $W-V$ is partitioned by the nonidentity
parts of four planes, each a Sylow group in an attachment
centralizer. Each of the four corresponding components
contains $V$. These components are distinct since the
two-part of any attachment centralizer is four.
There is a group of four shears in the action of $N_G(W)$,
regular on these planes. It is normalized by an element
of $L_i$ acting as a rotation on $V$ and fixing $U$
pointwise. Identify $V$ with the additive group of
$\mathbf F_4$, writing $\omega$ for the scalar of this
rotation. Use one nonidentity shear to identify $U$
with this field too. By SmallFive §5 the shears and
the attached planes are now
$$
 (u,v)\longmapsto(u,v+ru),\qquad
 U_r=\{(u,ru):u\in\mathbf F_4\},\qquad r\in\mathbf F_4.
                                                                  \tag{1}
$$
Here $U=U_0$. Throughout this paper an element of
order two is called attached only in the sense of
SmallFive, without any choice of conjugate in a
particular Sylow subgroup.

## 2. Normalizer and parity

Write $B=N_G(W)$. Its action preserves $V$ as the
space of unattached vectors with zero adjoined.
It also permutes the four planes in (1), by transport
of their attachments. In particular
$$
 B/C_G(W)\ \le\
 \{(u,v)\mapsto (a u^\epsilon,b v^\epsilon+c u^\epsilon)
      :a,b\in\mathbf F_4^\times,\ c\in\mathbf F_4,\
         \epsilon=1,2\}.                                       \tag{2}
$$
Indeed after a shear the map preserves $U,V$ separately.
The six invertible binary maps on a field of order four
are the three multipliers and their composites with
squaring. Preservation of the graph $U_1$ as a member
of the list forces the same field automorphism on both
coordinates. In particular the subgroup of shears is
normal. We have
$$
                   C_G(W)=W\times T,\qquad
           T=O(C_{C_i}(U)).
                                                                  \tag{3}
$$
Here $O$ denotes the largest normal subgroup of odd order.
An element centralizing $W$ belongs to $N_i$. On the
letters of $L_i$ it centralizes the regular four $V$
so acts by a member of that four. The remaining factor
is in $C_{C_i}(U)$, where the central Sylow group $U$
has a normal odd complement by transfer.

We use two consequences.

* For $n\in N_i$ normalizing $U$, its sign on $U^\#$
  equals the sign on the five letters of $L_i$. Indeed
  adjust by $L_i$ so that $n$ normalizes $V$. The sign
  on the letters is then the sign on $V^\#$, since
  the kernel on the three doubles of the regular four
  is the four itself inside its four-letter stabilizer.
  Use (2).
* Suppose an attached involution $x$ commutes with a
  four $D$ consisting of unattached involutions off
  the identity, and that every member of $xD$ is
  attached. If $x$ has attachment $k$, then
  $D\le L_k$. In fact $D\le N_k$. Choose a Sylow
  four $U_*$ in $C_k$ through $x$ normalized by
  $D$, by taking a Sylow group of $C_kD$ through
  $\langle x,D\rangle$. If some $d\in D$ transposes
  the two other nonzero members of $U_*$, conjugating
  $d$ by one of those members gives $dx$, impossible.
  So $D$ centralizes $U_*$, and acts by inner
  automorphisms on $L_k$ by the sign assertion.
  Write its elements in $L_k\times C_k$. Their
  $C_k$ coordinates lie in $U_*$ by (3) at $k$,
  and their $L_k$ coordinates lie in some common
  Sylow four $V_*$. Within $U_*V_*$ all unattached
  involutions belong to $V_*$, proving the claim.

## 3. The group over the shears

Take $P$ Sylow at two in the inverse image of the
shears in $B$. Then
$$
              |P|=64,\qquad W\le P,\qquad B=T N_B(P).
                                                                  \tag{4}
$$
The last assertion is Sylow conjugacy since the inverse
image is $TP$. Elements of $T$ normalizing $P$ centralize
it, by normality of $T$ in $B$ and coprimality. We do
not initially assume that all of $T$ normalizes $P$.

Each representative of a nonzero shear has square in
$W$ fixed by that shear, hence in $V$. All squares
in $P$ therefore belong to the central subgroup $V$,
and $P/V$ is elementary abelian. Squares give a map
$q:P/V\to V$ with polar map the commutator. The
pairing between $P/W$ and $U$ is field multiplication
by (1), so $P'=Z(P)=V$.

Lift the rotation $(u,v)\mapsto(u,\omega v)$ of §1
in $N_B(P)$ by (4). On $P/V$ it acts trivially on
$W/V$ and by $\omega$ on $P/W$. Its cube acts trivially
since the cube belongs to $W C_T(P)$ by (3).
The displacement space of this rotation is a complement
to $W/V$. Write $r$ for the coordinate on this complement
given by its shear. The polar map on this two-dimensional
complement is zero. Indeed a binary alternating map on
a plane is invariant under its rotation, and the rotation
has no fixed vector in the target $V$. Thus $q$ there
is linear and commutes with multiplication by $\omega$.
We have coordinates on $P/V$ in which
$$
                    q(u,r)=ur+\gamma r,\qquad
                             \gamma\in\mathbf F_4.             \tag{5}
$$
The commutator of $(u,r),(u',r')$ is $ur'+u'r$.

If $\gamma\ne0$, the only elementary group of order
sixteen in $P$ is $W$. If $\gamma=0$ there are two,
$W$ and the inverse image $W'$ of $u=0$ in $P/V$.
Indeed the common zeros of the commutator with a
nonzero vector form its field line. Thus a commuting
subspace has binary dimension at most two, and a
commuting plane is a field line. Equation (5) is
identically zero just on the stated lines, since
on a line $(ar,r)$ with $r$ variable it becomes
$ar^2+\gamma r$. In every case the images of the
involutions outside $W$ are $(\gamma,r)$ with $r\ne0$.
They are a single orbit under $P$ and the rotation,
as conjugation by $W$ adds all of $V$ for fixed $r$.

## 4. Sylow enlargement

Write $B_0=N_B(P)$. If $\gamma\ne0$ then
$N_G(P)=B_0$. Also the action of $B_0$ on $W/V$
fixes $\gamma$, because all involutions outside $W$
have this coordinate. To justify the last assertion
independently of the complement in §3, the action
in (2) on $W/V$ and $P/W$ is respectively
$u\mapsto a u^\epsilon$ and
$r\mapsto(b/a)r^\epsilon$. Its action on $P/V$
might initially have a term from $r$ to $u$.
This term is linear and must take the same value
$\gamma+a\gamma^\epsilon$ for each of the three
nonzero $r$ by the involution description. It is
therefore zero.

When $\gamma=0$, $N_G(P)$ can also interchange
$W$ and $W'$. On $P/V$ any such map has the form
$$
             (u,r)\longmapsto(a r^\epsilon,d u^\epsilon),
                      \qquad v\longmapsto ad v^\epsilon
                                                                  \tag{6}
$$
on the center. This follows from the commutator
pairing by varying $u,r$ separately. A map preserving
the two planes individually has the same formula
without the exchange. The kernel of the action on
$P/V$ is $P C_T(P)$ by (1)–(4), since it centralizes
$V=P'$ and on $W$ induces a shear.

Let $S$ be Sylow at two in $N_G(P)$. We have $P\le S$
and $S/P$ embeds in the group of order four whose two
coordinates are field squaring and exchange. For
$\gamma\ne0$ only field squaring is possible, by
(2)–(4). All elementary subgroups of $S$ of order
sixteen are already in $P$.

To prove this, consider an elementary subgroup $D$
projecting nontrivially. If the projection includes an
exchange, the fixed space on $P/V$ has no nonzero
singular vector, since any such fixed vector would
have both coordinates nonzero. Thus $D\cap P\le V$,
and a projection of order four also forces the central
coordinate into a line. This gives rank at most three.
For a projection consisting of field squaring only,
the action on $V$ has fixed dimension one. On $P/V$
the fixed vectors have $u,r$ in two respective
binary lines. An independent pair in their sum
has nonzero commutator. Here the coordinate assertion
uses the vanishing off-diagonal term just proved
in the case $\gamma\ne0$, and preservation of $W,W'$
in the other case. Again $D$ has rank at most three.

It follows that $S$ is Sylow in $G$. If there are two
elementary groups of order sixteen, they generate $P$
and hence $N_G(S)\le N_G(P)$. If there is just one
then $N_G(S)\le B$, where $S$ is Sylow by (4).
Apply normalizer growth in either case.

## 5. The involutions outside $W$ and the parameter

If an involution $x\in P-W$ is attached, all of $xV$
is attached by §3. By §2, $V\le L_k$ at its attachment,
and there is a four $U_*$ in $C_k$ through $x$.
All the pairs $(U_*,V)$ and $(U,V)$ of this kind
are conjugate by $N_G(V)$. Indeed one first transports
the component and then adjusts in the product of
that component with its centralizer. In particular
$x$ is conjugate into $U$ under $N_G(V)$.

Suppose first $\gamma\ne0$. The group $P$ is Sylow in
$M=C_G(V)$ by §4, since the only allowed enlargement
acts nontrivially on $V$. The quotient $P/V$ is
abelian. Hence all conjugations between its elements
inside $N_G(V)/V$ are induced by $N_G(P)/V$. Indeed
$P/V$ and its transported group are Sylow subgroups
of the centralizer of the target in $M/V$, and can
be adjusted there. As $N_G(P)$ preserves $W$, this
excludes the preceding conjugacy. Thus no involution
of $P-W$ is attached.

An involution $h\in S-P$, if present, induces the
field parity in (2). Its action on the four planes
$U_r$ of (1) is an affine transformation of the
binary plane of indices, with linear part a transposition.
Such an involutory transformation fixes a point.
The translation term belongs to the kernel of the
linear part minus the identity, which is also the image
of that difference. Hence we may conjugate by a shear
to have $h$ stabilize $U$. Its action on $U^\#$ then
fixes $\gamma$ and transposes the two others.
It acts on $L_i$ by an odd involution.

If $h$ is attached at $k$, the involution $u$ of
$U$ with coordinate $\gamma$ normalizes $L_k$.
It normalizes a Sylow four of $C_k$ through $h$
by the same argument as in §2. It cannot centralize
this four, since otherwise the four would normalize
$L_i$ and act by a regular four by SmallFive §2,
though $h$ acts by an odd permutation there.
Therefore $u$ acts as a transposition on the four,
so is conjugate to $uh$ by one of its members.
Similarly $h$ is conjugate to $uh$ by a member of
$U$. In particular $h$ is conjugate to $u$.

For any fusion in $G$ between nonzero members of $U$
the conjugating element belongs to $N_i$. It can be
adjusted by $C_{C_i}$ of the target to normalize $U$
by Sylow conjugacy, and then adjusted in $L_i$ to
normalize $V$. Thus the action on $U$ comes from (2)
with $c=0$. By §4 it fixes $\gamma$. Every involution
of $W-V$ with a given $u$ coordinate is conjugate
to its representative in $U$ by (1).

It follows that all conjugates in $S$ of a member
of $U$ outside $\{0,\gamma\}$ lie in $W$ with
coordinate outside $\{0,\gamma\}$. The nontrivial
sign of $U/\langle\gamma\rangle$ extends to $S$.
On $P$ use the $u$ coordinate of $P/V$. If $S>P$,
take $h_1\in S-P$, not necessarily an involution.
Its action on the $u$ coordinate fixes $\gamma$
and is a transposition by §4, so preserves this
sign. The square $h_1^2$ has $u$ coordinate fixed
by the transposition and thus has positive sign.
We can give $h_1$ positive sign as well.
Transfer this character to $G$ and evaluate at
a member of $U$ outside $\{0,\gamma\}$. Every
fixed coset contributes $-1$ and every two-cycle
contributes $1$, contradicting odd index and
perfectness. This proves
$$
                              \gamma=0.                        \tag{7}
$$

## 6. The two choices at the second plane

Suppose $W'-V$ is attached. As above each such element
has attachment $k$ with $V\le L_k$. We first justify
that $W'$ itself is of the form $U_*V$ for a Sylow
four $U_*$ of some $C_k$. If $S/P$ involves no
exchange, $P$ is Sylow in $M$ and the fusion proof
of §5 again applies to an element of $W'-V$.
It forces an exchange in $N_G(P)$, a contradiction.
If there is an exchange then $W'$ is conjugate to
$W$ under $N_G(P)$, as required. Conversely an
exchange forces $W'-V$ to be attached. Thus exactly
one of the following occurs.

* Both $W-V,W'-V$ consist of attached involutions and
  $N_G(P)$ interchanges the two planes modulo $V$.
* All of $W'$ is unattached off the identity, and
  there is no exchange.

In both cases the image on $P/V$ includes both
independent multipliers of the two coordinates.
Indeed the rotation of §3 multiplies $r$ alone.
With an exchange this suffices. Without one, suppose
there is no rotation of the $u$ coordinate. If
there is a field parity in $S/P$, let $u_0$ be its
unique nonzero fixed vector on $U$ modulo $V$.
Otherwise choose any $u_0\ne0$. The argument in
§5 applies with $u_0$ in place of $\gamma$.
Here the $u$ coordinate is preserved up to the
transposition because $W'$ is preserved. There
are no attached involutions in $P-W$. The same
transfer contradiction proves the assertion.

## 7. Exact coordinates for $S$

There is a model
$$
     P=\{(u,r,v):u,r,v\in\mathbf F_4\},\qquad
     (u,r,v)(u',r',v')=(u+u',r+r',v+v'+ru').                   \tag{8}
$$
Choose complements to $V$ in $W,W'$ and collect
in that order. The multiplication follows from §3.
We can use coordinates in which $S$ splits over $P$
and its possible additional actions are generated by
$$
 \begin{aligned}
     \alpha(u,r,v)&=(u^2,r^2,v^2),\\
     \beta(u,r,v)&=(r,u,v+ur).
 \end{aligned}                                                  \tag{9}
$$
Specifically the complement is a subgroup of
$\langle\alpha,\beta\rangle$.

Here are details taking account of the odd kernel.
Work in $N_G(P)/C_T(P)$, whose Sylow two-subgroups
lift isomorphically. Let $D$ denote a complement
to $P$ in the preimage of the multiplier group of
order nine, by the soluble complement theorem
[I.2](../../OddOrder/02-solvable.tex). This preimage
is normal by (6), and the complements $D$ there
are conjugate under $P$. Also $C_P(D)=1$, first
on $P/V$ and then on $V$, where the multiplier
is the product. Thus the normalizer of $D$ maps
isomorphically onto the quotient by $P$. Its image
contains the pure field and exchange operations
corresponding to the allowed combinations, since
all multipliers are present. Choose $S$ using this
complement.

Each of $W,W'$ has a unique $D$-invariant complement
to $V$. Indeed the projection splits by averaging
and there are no nonzero $D$-maps from its quotient
to $V$ by independence of the multipliers.
Use these two complements in (8). The chosen lifts
preserve or exchange them, so collecting them in
the chosen order gives precisely (9). This proof
only chooses coordinates for the Sylow group.
The $D$-invariant complement inside $W$ need not
be the original attachment plane $U$ of (1).
One can make it that plane by choosing $D$ in
the stabilizer of $U$, since the action of $D$
on the four planes in (1) has a fixed point after
conjugating by shears. In detail, the action on the
indices is by affine maps, the sum of an odd orbit
is a fixed index, and any fixed index can then be
moved to zero by (1). For that choice $U$ is the
unique $D$-invariant complement. With an exchange,
the corresponding complement in $W'$ is also an
attachment plane.

## 8. Only one exchange is possible

Consider first the case with an exchange, so $W-V$
and $W'-V$ are both attached. We show that necessarily
$$
                         S=P\rtimes\langle\alpha\beta\rangle.
                                                                  \tag{10}
$$
In particular the two-part of $|G|$ will be $128$.

We give the elementary enumeration inside (8)–(9).
For each operation present in $S$, its coset has
just one conjugacy class of involutions under $P$.
For $\alpha$, the involution equations on the three
coordinates of the multiplying element are
$u,r\in\mathbf F_2$ and $v+v^2=ur$, giving eight.
For $\beta$ they are $u=r$, giving sixteen.
For $\alpha\beta$ they are $r=u^2$, $v=v^2$, giving
eight. These are exactly $[P:C_P(\sigma)]$ for the
three operations $\sigma$, with fixed groups as follows.
$$
\begin{array}{c|c|c}
 \sigma&C_P(\sigma)&\text{structure}\\\hline
 \alpha& u,r,v\in\mathbf F_2&D_8\\
 \beta &u=r=0&V\\
 \alpha\beta&r=u^2,\ v+v^2=u^3&Q_8
\end{array}
$$
The last fixed group has just one involution by (8).

The involutions over $\alpha\beta$ cannot be attached.
For an attached $x$ at $k$, every two-subgroup of
$C_G(x)$ has an elementary abelian subgroup of index
at most two, by intersection with $L_k\times C_k$.
This excludes a quaternion group of order eight.

The involutions over $\alpha$ cannot be attached either.
Use the two attachment planes chosen in §7 and their
nonzero fixed members $a=(1,0,0)$ and $b=(0,1,0)$.
If $\alpha$ were attached at $k$, it would act on the
component at $a$ by a transposition, and likewise at
$b$ by (9) and the sign assertion of §2. Choose a
Sylow four of $C_k$ through $\alpha$ normalized by
$a$. If $a$ centralized that four, the latter would
normalize the component at $a$ and act there by a
regular four by SmallFive §2, impossible. Hence $a$
acts on the chosen four by a transposition, and so
on $L_k$ with odd sign. Similarly $b$ has odd sign
there. Now $ab\in L_k\times C_k$ has order four
by (8), impossible.

To exclude attachment above $\beta$, write again
$M=C_G(V)$. In this case $P\langle\beta\rangle$ is
Sylow in $M$ by (9). If $\beta$ were attached, so
would its entire coset by $V$, and §2 would put
$V$ in its component. As in §5 this gives a
conjugation by $N_G(V)$ taking $\beta$ into $U$.
In $M/V$ the center of the indicated Sylow group
is the diagonal plane $(u,u)$ in $P/V$. All its
nonidentity members have lifts of order four
by (5). Thus the image of a nonzero member of $U$
cannot be central in any Sylow group of $M/V$.
Its centralizer in $M/V$ has full two-part sixteen,
attained by $P/V$.

In $M/V$, take the elementary abelian group of
order eight generated by the image of $\beta$ and
the diagonal plane. After the proposed conjugation
we can move it into $P/V$ by adjustment in the
target centralizer. The four elements over $\beta$
in this group have involution lifts, and each sum
of two distinct ones has lifts of order four.
Inside $P/V$ this is impossible. All the nonzero
vectors with involution lifts are on the two
coordinate planes, and no two such elements of
the same plane can have a sum of the stated type.

We have shown that all attached involutions in $S$
belong to $P$. If $\alpha$ is present, it cannot
be conjugate to an element of $V^\#$. Otherwise
choose its target central in $S$ by the rotation
of $V$ and adjust the conjugation to put
$\langle\alpha,a\rangle$ into $S$, using Sylow
conjugacy in the target centralizer. The image
of $a$ is attached and its component contains
$V$, since this is true at every attached member
of both $W$ and $W'$. Thus the image of $\alpha$
belongs to that component, though $\alpha$ acts
by an odd permutation on the component at $a$.

If both operations are present, $\alpha$ cannot
fuse with $\alpha\beta$ either. Their centralizers
in $S$ both have order thirty-two and are Sylow
in the respective group centralizers if such a
fusion occurs. Indeed all possible conjugates in
$S$ are in the three outside cosets by the preceding
paragraph, and their centralizers there have order
at most thirty-two. But $C_S(\alpha)$ contains an
attached involution and $C_S(\alpha\beta)$ contains
none by the table and the preceding exclusions.
Consequently all conjugates of $\alpha$ in $S$
are in $P\alpha$ or $P\beta$. Transfer the sign
taking both of these cosets to $-1$, evaluated at
$\alpha$. The fixed cosets all have negative sign
and their number is odd, impossible.

This leaves the possibility that the only operation
present is $\beta$. The elementary groups of order
eight in $S$ having no attached involutions are
exactly $E=V\langle x\rangle$ with $x$ an involution
above $\beta$. Indeed $V$ consists of all unattached
vectors of $P$ with zero adjoined. All these $E$
are $S$-conjugate. Thus $N_S(E)$ is Sylow in
$N_G(E)$, by placing a Sylow normalizer in $S$
and adjusting the resulting $E$ by $S$.
Its image on $E$ consists of the four shears
fixing $V$ pointwise. Here $V$ is central in $S$
and every member of $xV$ is conjugate to $x$
by $P$. A fusion of $x$ into $V$ gives a member
of $N_G(E)$ moving $V$, by adjusting the transporter
in the centralizer of the central target to take
$E$ into $S$, then using conjugacy of the groups
$E$ under $S$. The shear groups for two different
planes contain a two-group of order eight as in
[PureFive §3](PureFive.md), contradicting the
two-part four of this image. Thus $\beta$ cannot
fuse into $P$. Transfer of the quotient sign of
$S/P$ at $\beta$ is again impossible. This proves
(10).

## 9. What remains

We have reduced the common-four arrangement without
any proper-section assumptions to the following two
possibilities.

* In (10) the involutions of $P$ have unattached set
  $V^\#$ and attached set $(W\cup W')-V$. The eight
  involutions in $S-P$ are unattached. There is a
  single class of attached involutions in $G$, since
  the two powers of the multiplier on $U$ cycle
  its three nonzero members and every attached
  involution is conjugate into $U$.
* In the absence of an exchange, $S=P$ or
  $P\rtimes\langle\alpha\rangle$, and $W'$ has no
  attached involutions. We do not yet assert the
  type of the involutions over $\alpha$. The
  independent multipliers of §6 again imply a
  single class of attached involutions.

The calculations (1)–(9) have bounded size. They
require only the field table on four symbols and the
indicated Sylow, complement and transfer operations
on the finite group. They hold also when $T$ is
nontrivial. In particular no equality between
$C_G(W)$ and $W$ was used.
