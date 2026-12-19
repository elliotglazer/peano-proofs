# Separating two dihedral groups at the second class

## 1. The base and its two central products

Assume [LineSylow](LineSylow.md). Thus $t,d$ are red,
$z=td$ nonred, $m=(r-\delta)_2\ge4$, and, writing
$D=D_{2m}$ with central involution $c$,
$$
 S=(D\times D)\rtimes\langle\rho\rangle,\qquad
                 d=(c,1),\quad t=(1,c).
$$
Here $\rho$ interchanges the factors. The two copies of
$D$ are $A_t,A_d$ respectively. Write
$D=\langle R,x\rangle$ with $|R|=m$ and $x$ a reflection.
The parity conventions agree between the two copies
as in LineSylow §6. Set
$$
 H=C_G(z),\qquad Z=\langle z\rangle,\qquad
 X=H/Z,\qquad T=S/Z .
$$
A bar denotes projection modulo $Z$. Call an involution
in $X$ **pure** if its lifts square to $z$, **paired**
if both lifts are red involutions, and **single** if
exactly one lift is red. We keep distinct also the
involutions with two nonred lifts.

Inside $S$ take
$$
 \begin{aligned}
  M_1&=\langle (R,R),\ t\rho(x,x)\rangle,\\
  M_2&=\langle (R,R^{-1}),\ t\rho\rangle,\qquad
                  M=M_1 M_2 .
 \end{aligned}                                                  \tag{1}
$$
The rotation generators have order $m$ and half-turn
$z$. The other generators square to $z$, invert their
own rotations and centralize the opposite rotations.
The two other generators commute, since $(x,x)$
commutes with $t,\rho$. Thus $M_1,M_2$ are generalized
quaternion of order $2m$. Their intersection is $Z$
by their centers. In particular
$$
        A=M/Z=A_1\times A_2,\qquad
                 A_i=M_i/Z\simeq D_m ,
            \qquad [S:M]=4.                                  \tag{2}
$$
Here $D_4$ means a four-group. The symbols $A_1,A_2$
refer to factors in $X$, distinct from the two base
factors before quotienting.

The subgroup $M$ is the inverse image of the diagonal
in $D/D'\times D/D'$ extended by $\rho$. Indeed the
displayed elements lie in this group of order $2m^2$.
In particular $M\triangleleft S$, $S/M=C_2^2$.
A representative $(x,1)$ interchanges $A_1,A_2$.
On the rotations it takes one to the inverse of the
other, and on the two remaining generators in (1)
it interchanges them. Here $t\in M$ by $m\ge4$.

The following are the involutions of $A$ and only these.

* Those in exactly one factor are the pure ones.
* Products of involutions in distinct factors are paired.

The square criterion inside $A$ follows from (1).
To check both exhaustions, consider lifts in the base.
Square roots of $z$ there have both coordinates rotations
with square $c$. The exponents agree modulo two.
Red involutions in the base are, by LineSylow §§3–4,
the nonidentity involutions
of either coordinate group and the products of two
reflections of matching parity. Among them the paired
ones are $t,d$ and those products. An element
$(a,b)\rho$ has square $1$ or $z$ precisely when
$b=a^{-1}$ or $a^{-1}c$, respectively. All such elements
lie in $M$, and all the involutions of this form are
paired by LineSylow §6. These checks prove the assertions.

## 2. A subgroup of index four

There is a normal subgroup $K\triangleleft X$ with
$$
                 X/K=C_2^2,\qquad T\cap K=A .                  \tag{3}
$$
Use transfer from $T$ to $T/A$. It kills all involutions
in $A$ since conjugation among elements of $T$ preserves
the pure and paired tests. These involutions generate
$A$. For the two cosets of $A$ represented by $(x_i,1)$,
with $x_i=R^i x$, $i=0,1$, the only involutions are
single. Each such coset has just one $T$-class of
involutions. Indeed the unique red lift is a single
reflection in either coordinate with the specified
parity, all conjugate by $S$. The remaining coset has
no single involution.

We must distinguish these first two classes even in
$X$. Suppose a transporter exists. Lifting to $H$ and
using the unique red lifts, we may take it to send
$y_0=(x_0,1)$ to $y_1=(x_1,1)$. Each $C_S(y_i)$ has
order $8m$ and is Sylow in $C_H(y_i)$. For the upper
bound project into $X_{y_i}$ as in LineRoots. The
action of $z$ on $L_{y_i}$ must be outer, since both
$z,zy_i$ are nonred and the inner coset of the cyclic
kernel at $y_i$ has only $y_i$ and involutions over
the simple group and their products with $y_i$.
It is a field involution by LS. The fixed subgroup of
the cyclic kernel has order two by LineRoots (5). On
the large line the projective linear fixed group is
$\operatorname{PGL}_2(r)$ of two-part $2m$, with
at most a further factor two from fields. This proves
the bound.

Adjust the transporter in $C_H(y_1)$ to identify the
two Sylow centralizers. The elementary subgroups of
order sixteen in $C_S(y_i)$ project on the first factor
to the four $\langle c,x_i\rangle$ and on the second
to arbitrary fours. Choose one with ten red members.
Its transported group has ten red members too. By
LineSylow (4) the transporter may now be corrected in
the target normalizer in $G$ to fix $t$, since all ten
red members are conjugate there. In $X_t$ the images
of these spaces meet $L_t$ in the respective fours
of the first factor. Indeed all reflections of the
second have field action, and $t$ is outside $L_t$.
This would interchange two different types of inner
fours, impossible for the determinant-free image
of $H_t$.

Here is a direct check of that last distinction.
The subgroup of the projective line interchanging
the two fours by conjugation includes $c_*$, a
generator of the full two-part of the split torus,
with $c_*^2$ generating the rotation group of $A_t$.
It has nonsquare determinant. The inner normalizer
of a four already induces its full six permutations
and its projective linear centralizer is the four
itself, by the two independent quaternion axes or
by diagonal coordinates. Thus its whole projective
linear normalizer is inner. The coordinate field
operation preserves the two reflection parities and
hence the two types separately. This proves the
distinction, also when there are many fours of each
type.

Every conjugate in $T$ of either single representative
therefore has the same image in $T/A$ as that
representative. Transfer on the two representatives
gives their own images, since there are oddly many
fixed cosets and all other cycles have length two.
They generate $T/A$. The kernel gives (3).

## 3. Separation of the pure classes

Write $\mathcal P_i$ for the union of the $K$-classes
of the involutions in $A_i$. These two sets are disjoint.
For $m=4$, the subgroup $A$ is abelian and its normalizer
in $K$ controls fusion by the usual Sylow adjustment in
a centralizer. The two pure triples are distinguished as
an unordered pair by the product test. In particular two
distinct pure involutions of $A$ commute and multiply to
a pure involution if in the same factor and to a paired
involution otherwise. The normalizer cannot interchange
the triples since its image has odd order.

For $m\ge8$ the two central involutions of the individual
factors are not conjugate under $K$. A transporter between
them could be adjusted in a centralizer to normalize $A$.
Its normalizer preserves the pair since these are the
pure involutions of $Z(A)$, and fixes them individually
since $A$ itself fixes both and has odd index in its
normalizer. Now if a pure class met both factors,
choose a representative $v\in A$ of that class with
$|C_A(v)|$ maximal. Thus $C_A(v)$ is Sylow in $C_K(v)$,
by transporting a Sylow group of the latter through $v$
into $A$. A transporter to $v$ from an involution in
the opposite factor can be adjusted to carry its whole
centralizer in $A$ into $C_A(v)$. Assume $v\in A_1$
and the source is in $A_2$. Every involution of $A_1$
at the source commutes with that source involution,
and their product is paired. Thus its image belongs
to $A_2$. The involutions generate $A_1$, so this
maps $A_1$ onto $A_2$ and interchanges the two central
directions, a contradiction.

All paired involutions in $X$ are conjugate under $K$.
Indeed for a paired lift $x$ the ordered pair $x,zx$
is a commuting red pair with nonred product. By
[LineRoots §6](LineRoots.md) all such ordered pairs
are conjugate under $G$. The transporter from $t,d$
to $x,zx$ fixes their product $z$, so is in $H$.
Moreover $X=T K$ and $T$ fixes $\bar t$, giving
conjugacy in $K$ itself. In particular $\mathcal P_i$
is a single $K$-class for each $i$. For the last
assertion, a paired involution in $A$ has a unique
expression as product of one involution of each
factor there. A transporter taking this product to
$\bar t\in Z(A)$ can be adjusted in $C_K(\bar t)$
to put the two images in $A$, since $A$ is Sylow
there. The already proved separation and uniqueness
of coordinates give the assertion.

## 4. What the actual lift supplies

From here assume $L_t$ is the image of a normal
quasisimple subgroup $\mathcal L_t$ of $H_t$ with
odd center. In particular this holds for the standard
component application in LineRoots §1. The same is
true at each red involution. Then
$$
 C_X(\bar t)=N_G(E)/Z,\qquad
 O(C_X(\bar t))=\overline{O(F)}.                               \tag{4}
$$
Indeed centralization permits the interchange of
$t,d$, and $N_G(E)$ fixes their product since it
is nonred. The second claim uses the two-group
quotient in LineRoots and the index two of $F$ in
$N_G(E)$.

We need exact identities in this centralizer.
Since $[B_t,\mathcal L_t]=1$ by perfectness and
$\mathcal L_t\cap B_t=Z(\mathcal L_t)$, every
involution projecting into $L_t$ has its unique
involution lift in $\mathcal L_t$. Indeed a lift
exists there and conjugating it by $B_t$ accounts
for all involution lifts. Likewise the Sylow
subgroup projecting to the inner dihedral group
lies in $\mathcal L_t$. Thus $A_t\le\mathcal L_t$,
$A_d\le\mathcal L_d$, and $B_t,B_d\le F$.

The two rotations $(R,1),(1,R)$ centralize $O(F)$.
To check the first, its image at $t$ is a two-primary
rotation in the linear centralizer of $d$. The image
of $O(F)$ preserves the two eigenlines individually
up to a possible field change, since the interchange
is a quotient of order two. On the unique two-primary
subgroup of the rotation group its action is trivial,
since its order is odd and the automorphism group of
that cyclic subgroup is a two-group. Hence the
commutators lie in $B_t\cap\mathcal L_t$. As this
kernel is central of odd order and the rotation has
two-power order, each commutator is trivial. The other
point gives the second rotation.

There is therefore exactly one element $a_i$ in
$\mathcal P_i$ such that $a_i\bar t$ lies in the
opposite $\mathcal P_j$. Indeed in $A$ the two
coordinates of $\bar t$ are
$$
   a_1=\overline{(R,R)^{m/4}},\qquad
   a_2=\overline{(R,R^{-1})^{m/4}} ,
                                                               \tag{5}
$$
since their product lifts to $(c,1)=d$. For any
such expression in $K$, the two involutions commute
since their product is an involution. Their group
can be moved into $A$ by conjugation in $C_K(\bar t)$,
giving (5) there. But the conjugation may be made
by $O(C_X(\bar t))$. In fact $C_X(\bar t)$ is the
product of that group and $T$ by (4), and $T$ normalizes
$A$. The odd group is in $K$ by (3). By the rotation
calculation it already fixes both elements of (5).
This proves uniqueness **before** taking an odd-core
quotient.

## 5. Two commuting normal subgroups

We claim that
$$
 D_i=\langle\mathcal P_i\rangle\triangleleft K,\qquad
                  [D_1,D_2]=1 .                               \tag{6}
$$
Take $a\in\mathcal P_1$, $b\in\mathcal P_2$. Their
product has even order $2e$, since otherwise $a,b$
are conjugate in their dihedral subgroup. Write
$u=(ab)^e$. If $e$ is even then $au$ is conjugate
to $a$ and $bu$ to $b$. These claims follow by
rotating a reflection, which changes the rotation
exponent by two. Put the commuting pair $a,au$ in
$A$ by conjugation in $K$. Both coordinates belong
to $A_1$, by separation. Their product $u$ therefore
belongs to $\mathcal P_1$. Similarly $u$ belongs
to $\mathcal P_2$, impossible.

Thus $e$ is odd, so $au$ is conjugate to $b$, and
$bu$ to $a$. Putting $a,au$ in $A$ now shows
$u$ paired. By §3 we may conjugate in $K$ to take
$u=\bar t$. Uniqueness in (5) gives $a=a_1$,
$b=a_2$. In particular $a,b$ commute. This proves
(6) without an assumption on normal odd subgroups
at noncentral involutions.

The group $X$ preserves the unordered pair $D_1,D_2$
and $\bar y$ for $y=(x,1)$ interchanges its members.
Indeed $X=TK$ and $T$ preserves the two pure sets
in $A$ up to interchange. This last assertion also
follows immediately from the generators of (1).
We have $D_i\cap A=A_i$. If $D_1$ met $A_2$
nontrivially it would contain an involution of
$A_2$, hence the whole $D_2$ by §3 and normality.
By interchange this would give $D_1=D_2$ abelian.
Both are then elementary, since generated by
involutions, and contained in $A$ by normality in
$K$. But then $\mathcal P_i$ consists of involutions
of $A_i$ alone, giving the contradiction
$D_i=A_i$. This proves the assertion since
$A_i\le D_i$. Consequently $A_i$ is Sylow in $D_i$.

## 6. Identifying the two factors

From here suppose $r\ge5$. The parameter $r=3$
is treated in [SixCentral](SixCentral.md) and
[SixSpace](SixSpace.md). Put $\widehat X=X/O(X)$
and use hats for its images. Then
$$
        \widehat D_1\widehat D_2
             =\widehat D_1\times\widehat D_2,\qquad
              \widehat D_i\cong\operatorname{PSL}_2(r).
                                                               \tag{7}
$$

First $O(D_i)$ is contained in $O(K)=O(X)$ by
normality and characteristicity. The equality
here follows since $[X:K]=4$. Thus $O(\widehat D_i)=1$.
The intersection of the two images is odd by their
Sylow groups and (6), and is central, so trivial.
More explicitly the product has Sylow subgroup
$\widehat A_1\times\widehat A_2$ by the Sylow
orders proved in §5. The group
$J=\widehat D_1\times\widehat D_2$ is normal in
$\widehat X$. The element $y=(x,1)$ interchanges
its factors. Hence
$$
                  C_J(\widehat{\bar y})\cong\widehat D_1
$$
is a diagonal group, normal in $C_{\widehat X}
(\widehat{\bar y})$.

Here is a precise target for this last centralizer.
Since $y$ is red and $zy$ is nonred, its centralizer
in $X$ is $C_G(y,z)/Z$. As in §2, $z$ acts on
$L_y$ by a field involution. The projection of
$C_G(y,z)$ to $C_{X_y}(z)$ is onto. Its induced
action on $L_y$ contains the whole fixed subgroup
$\operatorname{PGL}_2(r)$ from $L_y$ itself. In
coordinates making the involution the field
change $h$, the action is contained in the product
of $\operatorname{PGL}_2(r)$ with the group of
field changes and contains $h$. Indeed any matrix
part centralizing $h$ is over the small field up to
scalar. The field projection has two-part two.
Deleting $\langle h\rangle$ therefore gives an
epimorphism
$$
   C_X(\bar y)\ \longrightarrow\
           W=\operatorname{PGL}_2(r)\rtimes\Gamma,\qquad
                      |\Gamma|\text{ odd},                    \tag{8}
$$
for a subgroup of the field changes on the small
field. Its kernel has two-part two, represented
by $\bar y$, since $C_{Q_y}(z)=\langle y\rangle$
by LineRoots (5) and $Z$ has already been removed.

The group $W$ has no normal odd subgroup. Any
such subgroup would centralize the simple projective
subgroup, whose centralizer in the semilinear group
is trivial. Hence (8) kills $C_{O(X)}(\bar y)$.
Centralizers lift over the odd kernel, so we have
the same epimorphism on $C_{\widehat X}(\widehat{\bar y})$.
Its kernel there meets $\widehat K$ in an odd
subgroup, since $\bar y\notin K$ by §2. The diagonal
group embeds into $W$, since this odd kernel would
be normal in it and $O(\widehat D_1)=1$.
Its image is nontrivial and normal, hence contains
$\operatorname{PSL}_2(r)$ by the same centralizer
argument. The image is generated by involutions,
so has trivial field projection. Its Sylow order
is $m$, half the Sylow order of $\operatorname{PGL}_2(r)$.
This proves (7).

## 7. The two covers and the outer action

Put $B_z=O(H)$, $Y=H/B_z$. We have $Y/Z=\widehat X$,
continuing to write $Z$ for its image. Indeed the
preimage of $O(X)$ has central Sylow group $Z$, so the
normal odd complement there is characteristic and is
exactly $B_z$. The full preimages $J_i$ of $\widehat D_i$
in $Y$ give
$$
              J_1 J_2\triangleleft Y,\qquad
       J_i\cong\operatorname{SL}_2(r),\quad
       J_1\cap J_2=Z,\quad [J_1,J_2]=1 .                        \tag{9}
$$
The two Sylow preimages are the quaternion groups in
(1). Comparison of central extensions over a dihedral
Sylow group by [Quaternion §§1–2](../../B5/Quaternion.md)
gives the two identifications. The commutators are in
$Z$, hence vanish by perfectness.

The conjugation action of $\widehat X$ on $J$ is
faithful. To check this it suffices to check its
centralizer at two, since a normal odd subgroup is
trivial. On $A=A_1\times A_2$ the quotient $T/A$
acts faithfully modulo inner automorphisms. One
generator $(x,1)$ exchanges the factors. The other
$\gamma=(R,1)$ preserves both and fixes their
rotations. It changes the reflection lifts of (1)
by odd rotation powers. In fact conjugation takes
$t\rho(x,x)$ to $(R^{-1},R^{-1})\,t\rho(x,x)$ and
$t\rho$ to $(R^{-1},R)\,t\rho$. These are outer
dihedral shifts even at $m=4$. Thus a two-element
in the centralizer can, after conjugation, be taken
in $\widehat A\le J$. Since $J$ is centerless it
must be trivial.

Identify the two factors by the interchange $(x,1)$.
The action of $\gamma$ on the two projective factors
has no field part. Indeed it centralizes the actual
order-$m$ torus generators $(R,R)$ and $(R,R^{-1})$
in (1), now in $Y$. An automorphism of the special
linear group injects into the projective automorphism
group and the latter's semilinear representative
acts on the special linear group by the same rule,
since central displacements are trivial. A nontrivial
two-part field image would give by a power the
subfield change of degree two, with $r=b^2$.
At an actual torus generator its eigenvalues have
order $m=(b-1)_2(b+1)_2$, so this would require
$b\equiv\pm1\bmod m$, impossible. The projective
linear action is outer on each side by the odd
shift. Indeed an inner automorphism normalizing
a Sylow group acts there by an inner operation up
to an odd-order factor, and the shift gives a
nontrivial two-part in that quotient. Thus
$\gamma$ induces simultaneous nonsquare determinant.

Consequently in $\widehat X/J$ there is an odd
normal group of field pairs, with quotient generated
by the simultaneous determinant and the interchange,
a four-group. To see this, $\widehat K/J$ has odd
order by the Sylow orders in (2), (3). It preserves
both factors, and its image in their outer groups
is therefore in their odd field groups. The kernel
of that outer action is $J$ by faithfulness. This
proves the assertion.

## 8. Centralizing the odd core

In the actual group one has
$$
                         [B_z,t]=1 .                           \tag{10}
$$
Take $y=(x,1)$ or $(cx,1)$. Both are single red
involutions and both are in $\mathcal L_t$. Thus
$t\in\mathcal L_y$ by LineRoots (2) and the actual
lift in §4. We claim $C_{B_z}(y)\le B_y$. Indeed
$C_{B_z}(y)$ is normal odd in $C_G(y,z)$. In $X_y$
its image in the action on $L_y$ is trivial by the
calculation of (8). More explicitly this action group
before deleting $h$ has central $\langle h\rangle$
with quotient $W$ of trivial odd core. The remaining
action kernel in $C_{X_y}(z)$ is a two-group.
The centralizer of $z$ lifts through $B_y$ as
before. This proves the claim. Therefore
$C_{B_z}(y)$ centralizes $t$ by actual normality
and perfectness of $\mathcal L_y$.

The third involution of the four formed by the two
choices of $y$ is $d=zt$. It too has fixed group
in $B_z$ centralized by $t$, since $z$ centralizes
$B_z$. Generation over the three fixed groups for
the coprime action of this four proves (10).

It follows that **all lifts of paired involutions
centralize $B_z$**, by conjugacy in §3. Here the
lifts are the actual involutions of $H$ lying over
paired involutions of $X$. Their generated group
maps onto $J_1J_2$ in $Y$. Indeed the images modulo
$Z$ lie in $J$ by (2), (3), (7) and conjugacy,
and their normal closure contains both simple
factors by (5). The image also contains $z$ by
using both lifts. Thus the terminal derived group
of the preimage of $J_1J_2$ in $H$ centralizes
$B_z$, since this preimage is the product of that
generated group and $B_z$, the latter soluble.
This is a conclusion about the lift. Triviality
of $B_z$ would not follow, and is not asserted.
