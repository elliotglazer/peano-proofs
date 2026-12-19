# Fusion before lifting in the first paired case

## 1. The case and the four-space

Assume [CommonCentre §6](CommonCentre.md). Thus for
$z\in\mathcal Z$ the two marked factors $A_z,B_z$ of
$X_z=H_z/O_z$ have common central involution $zO_z$
and are interchanged by some other member of
$\mathcal Z$ commuting with $z$. Put $D_z=A_zB_z$
and $C_z=C_{X_z}(D_z)$, both in the quotient. Use
the same conventions at each point of $\mathcal Z$.
The sign $\sigma_z$ records the interchange on the two
factors at $z$. We call a pair of distinct commuting
members of $\mathcal Z$ stable if both signs are zero,
and swapping otherwise. In the latter case both signs
are one by reciprocity.

An involution of $H_z$ *in* $D_z$ means one whose image
belongs to $D_z$. These involutions other than $z$
form one $H_z$-class. They are the products of the
two roots of order four in the quotient, transitive
under the two factors as at the start of
[19-fusion](../quaternion/19-fusion.md), followed by
Sylow conjugacy in the odd fibers. We assume in this
note that the class is contained in $\mathcal Z$.

Choose a swapping pair $z,x$. Write $E=\langle z,x\rangle$.
The common quotient of $H_z\cap H_x$ by its odd core
contains a simple diagonal $\Delta$ of the two factors,
the same from either end by CommonCentre. Lift a four
$W=\langle v,t\rangle$ of this diagonal to the common
centralizer. Every nonidentity member of $W$ belongs
to $D_z$ and $D_x$ by CommonCentre §2 item 2, and hence
to $\mathcal Z$. For $v$ the pairs $z,v$ and $x,v$
are stable. The two exchanges of CommonCentre §6 give
the full permutation group on a stable line. Thus
$z,x$ belong to $D_v$ and likewise to $D_w$ for all
$w\in W^\#$. In particular $zx\in\mathcal Z$. It
differs from $v$ by its swap action at $z$. The
three points of $E$ are pairwise swapping, with
the same simple diagonal, since $x,zx$ have the same
action at $z$. We have $U=E\times W$ of order sixteen
and $U^\#\subseteq\mathcal Z$. Indeed $W$ is disjoint
from $E$ by its diagonal image at $z$, and for
$e\in E^\#,w\in W^\#$ one has $ew\in D_w-\langle w\rangle$.

Put $b(i,j)=\sigma_i(j)$ on $U$, with $b(1,j)=0$.
This form is alternating and symmetric by reciprocity,
hence bilinear. We have $E\perp W$. In $X_z$ choose
roots $a,c$ in one factor giving $v=aa^x,\ t=cc^x$,
so $a^2=c^2=[a,c]=z$ in quotient notation. The
quaternion subgroup, its mate and the interchange
generate a 2-group in the quotient. Lift it in
$H_z$ through $U$. Thus these relations and
$$
                  x^a=xzv,\qquad t^a=tz
$$
hold exactly on the lift. Now
$b(x,t)=b(xzv,tz)$ forces $b(v,t)=1$ as in
19-fusion §1. In particular $b$ is nondegenerate.

We make one further **choice of $z$**. At $v$ the
element $t$ interchanges factors and centralizes $E$.
In $D_v$ the fixed group of $t$ is
$\Delta'\times\langle vO_v\rangle$ for its simple
diagonal $\Delta'$. Indeed under the interchange a
pair can differ from its reverse by only the common
sign. Some point of the four $E$ belongs to
$\Delta'$ at $v$. Call this point $z$ and another
one $x$, relabeling if necessary. The description of
$W$ as lying in the simple diagonal at $z,x$ still
holds as established above. Consequently for this
choice we can arrange **both** pairs of equations
$$
        a^2=z,\quad aa^x=v,\qquad d^2=v,\quad dd^t=z .
                                                             \tag{1}
$$
Here $a$ is on one factor at $z$ and $d$ on one at $v$.
The two roots can be chosen in a single Sylow subgroup
$R$ of $C_G(z,v)$ containing $U$. To see this in
detail, the individual roots of $v$ in its two
coordinates at $z$ lie in the image of such a Sylow
subgroup. The fixed group of $v$ in each factor has
cyclic Sylow 2-subgroups, and the root is central
there. The factors are subnormal, so their intersections
with the fixed group are subnormal there. The analogous
argument applies at $v$. Each respective quotient
map on $R$ is injective, which gives (1) on the same
actual 2-group. Moreover $t$ inverts $a$ and $x$
inverts $d$. On the first side this follows from the
two distinct axes giving $v,t$ in the original simple
diagonal. On the second, the two commuting involutions
$z,x$ of $D_v$ have distinct commuting nonidentity
projections on both simple coordinates, since
$zx\ne v$. Otherwise one pair of roots would commute,
so both pairs would commute and give the same axes,
by cyclicity of the fixed Sylow subgroups. Distinct
commuting simple involutions lift to anticommuting
roots in a quaternion group.

## 2. The action of a root on the opposite factors

Write $m=(q-\epsilon)_2$ for the special linear factors
with $\epsilon\equiv q\bmod4$, $\epsilon=\pm1$, and
$m=8$ for the alternating covers. We prove that $a$
preserves the two factors at $v$ and acts on each as
an order-four projective linear element, or as an
inner element of order four for the alternating covers.
In the special linear case the action is inner when
$m\ge8$. Only the 2-subgroups and the two quotient
actions are needed here.

### Larger quaternion groups

Suppose $m\ge8$. We spell out the part of
19-fusion §3 which precedes the centralizer order
argument, with $v,z$ exchanged. Intersections of
$R$ with subgroups in $X_h$ mean preimages on $R$.
Put
$$
 T_{h,1}=R\cap A_h,\qquad T_{h,2}=R\cap B_h,\qquad
 T_h=T_{h,1}T_{h,2}\qquad(h=z,v).
$$
These individual axes are cyclic of order $m$, by
the fixed-group description and Sylow intersection.
One has
$$
 R\cap D_z=T_z\rtimes\langle t\rangle,\qquad
 R\cap D_v=T_v\rtimes\langle x\rangle
$$
with inversion. Indeed the two signs on the roots
must agree for the product to be fixed, and the
indicated element inverts each root. It normalizes
each cyclic axis, hence inverts it by the quaternion
Sylow presentation on each coordinate.

Choose a generator $e$ of $T_{v,1}$. Its conjugate
$e^t$ generates $T_{v,2}$. Then $e^{-1}e^t$ belongs
to $R\cap D_z$ because $t$ lies in $D_z$ and $e$
normalizes that product modulo $O_z$. This element
has order $m/2\ge4$ by the common involution relation.
It therefore lies in $T_z$, and every generator $f$
of $T_{z,1}$ centralizes it. The action of $f$ on
the two cyclic axes at $v$ either fixes both or
interchanges them. In the former case the exponents
on $e,e^t$ are both $1\bmod m/2$, so their squares
are one modulo $m$. In the latter case write
$e^f=(e^t)^u$ and $(e^t)^f=e^{u'}$. The equality
on $e^{-1}e^t$ gives $u,u'\equiv-1\bmod m/2$
with the two residual central signs equal. Thus
$u=u'\bmod m$ and $u u'=1\bmod m$. In either case
$f^2$ fixes both axes pointwise. The root $a$ is
such an even power after choosing the label at $z$.

Its actions have order four since $a^2=z$ acts by
a nonidentity inner involution. In the projective
case centralization of an actual torus generator
of order $m$ excludes a nontrivial field projection
of 2-power order. Its order-two power would make
$q=b_0^2$ with $m\mid b_0\pm1$, impossible since
$m=(b_0-1)_2(b_0+1)_2$. Thus the action belongs
to the preserving projective torus, where elements
of order four are squares for $m\ge8$. In the
alternating case the centralizer in $S_7$ of the
projected generator consists of the powers of a
four-cycle and a disjoint transposition. The odd
coset negates the lifted generator by the vector
calculation of 19-fusion §3, so the action is inner.

### The two quaternion eights

Now $m=4$, hence the factors are special linear
and the field degree is odd. Suppose $a$ interchanges
the factors at $v$. Then $at$ preserves them and
is an involution since $t$ inverts $a$. Its action
at $v$ fixes $z$ and sends $x$ to $xzv$. On each
simple coordinate it interchanges two of the three
involutions of the four induced by $E$. This action
is outer diagonal. Indeed there is no field part and
an inner involution normalizing a four would lie in
it since the four is already Sylow. Such an inner
involution could not make a transposition.

As $at$ fixes $z$, it takes $d$ to itself or its
inverse by the two root coordinates of $z$. The first
is impossible since the fixed subgroup of the outer
diagonal involution has 2-part two on the special
linear factor. Therefore $d^a=(d^t)^{-1}$ and
$$
                       [d,a]=(dd^t)^{-1}=z.               \tag{2}
$$
Here the choice of $z$ in §1 is essential. It follows
that $d$ preserves the factor of $a$ at $z$ and
inverts $a$. But its projective action there has order
four, with square the action of $v$. It must belong
to the preserving torus of this involution, since
a projective interchange has order two. Thus it fixes
the root $a$ itself, contrary to (2). This proves the
claim on $a$ also when $m=4$.

## 3. The centralizer of the two factors

Suppose $u$ is an involution commuting with $z,v$
and centralizing one of the two factors at $z$ in
$X_z$. We claim $u=z$. By [CommonCentre §2 item 4](CommonCentre.md)
the image $zO_u$ is central in $X_u$. Thus the image
of $z$ is central in
$$
         (H_v\cap H_u)/O(H_v\cap H_u)
              \cong C_{X_v}(uO_v)/O(C_{X_v}(uO_v)).
                                                             \tag{3}
$$
We may assume $u\ne z,v$. If $u$ interchanged the
two factors at $v$, their simple diagonal in this
centralizer would be centralized by $z$ by (3),
since it embeds modulo the odd core. This is impossible
because $z$ is noncentral on each coordinate. Thus
$u$ preserves both factors at $v$.

On each factor $F$ at $v$ its action is nontrivial
by CommonCentre §2, applied to $z,v$ and the common
involution $u$. It cannot be a field involution or
an outer alternating action. Indeed a Sylow 2-subgroup
of $C_F(u)$ invariant under $z$ exists by oddness of
the Sylow count. It centralizes $z$ by (3), since
the commutators lie both in it and in the odd core.
But those two action types have a quaternion eight
in their fixed subgroup by [01-crossings §2](../quaternion/01-crossings.md),
whereas $C_F(z)$ has cyclic Sylow 2-subgroups.

We now use the root calculation precisely where
centralization modulo odd order would otherwise
leave an outer diagonal possibility. Choose $R$
through $u$, transporting the choices of §1 into
it by conjugacy in $C_G(z,v)$. The element $u$
centralizes $a$ or $a^x$ according to the factor
it centralizes at $z$. This commutation is exact
in $R$ by its injection into $X_z$. Since
$a^x=a^{-1}v$ and $[u,v]=1$, it centralizes $a$.
On each factor at $v$ the projective linear action
of $u$ therefore centralizes a projective element
of order four. Its centralizer in the linear group
is the preserving cyclic torus, with sole involution
the square. For the alternating alternative the
centralizer in $A_7$ of the order-four action is
cyclic of order four by the cycle types in §2.
In every case $u$ acts as $z$ on the simple
coordinates, hence on the two factors by perfectness.
If $uz\ne1$, it would centralize a marked factor
at both $z$ and $v$, excluded by CommonCentre §2.
This proves the claim.

Consequently $C_z$ has just the one involution:
in the quotient any of its involutions commutes
with $vO_z$ and lifts through $v$. Nor can it have
an element $c$ with $c^2=zO_z$. Otherwise multiplying
by the root $aO_z$ gives an involution distinct from
$zO_z$, centralizing the other factor and commuting
with $vO_z$. Again lift through $v$. Thus $|C_z|_2=2$.
Its Sylow subgroup of order two is central, so its
normal odd complement is characteristic and normal
in $X_z$. As $O(X_z)=1$, we have proved
$$
                           C_z=\langle zO_z\rangle.       \tag{4}
$$

## 4. Sizes, signs and involutions

We record the remaining uses of [19-fusion §§3–4](../quaternion/19-fusion.md)
and [20-tori §§1–2](../quaternion/20-tori.md) to specify
their scope before lifting.

If $m\ge8$ then by §2 the root $a$ has inner action
at $v$, so belongs to $D_v$ by (4). But $t^a=tz$
and $t^d=tvz$ by (1) and the inversion formulas.
Thus $t$ and $tv$ would be conjugate under $D_v$
in $X_v$, impossible for a swap of
$(L\times L)/\langle(-1,-1)\rangle$. In coordinates
identified by $t$, the commutator giving $v$ would
require $(q_1,q_2)$ to be interchanged to
$(-q_1,q_2)$ or $(q_1,-q_2)$. Both equations are
impossible. This proves $m=4$.

The simultaneous determinant sign of 19-fusion §4
now applies. To make explicit the uses of quotients,
the sum of determinant signs $\lambda_i$ is defined
on $X_i$ and inflated to $H_i$. For a swapping pair
its two restrictions to the common centralizer vanish
by identifying the coordinates via the swap. At a
stable pair, if one action is inner, the order-four
root centralizing the other endpoint is chosen in its
fixed factor in the quotient and lifted by a Sylow
subgroup of the common centralizer. Its square gives
equal determinant signs at the opposite endpoint
whether the root interchanges the factors there or
preserves them. The six permutations on the stable
line give equality of the two signs at both ends.
If both actions are outer they already have equal
signs. Thus $\lambda_i(j)=0$ for all commuting
$i,j\in\mathcal Z$.

For the comparison on the whole common centralizer
of a stable pair $i,j$, use an exchange $s$ over
one factor with $s^2=i$, $j^s=ij$. For $g$ in the
common centralizer, $s^{-1}s^g$ lies there as well.
Take its 2-part before applying the signs. If $g$
swaps factors at $i$, this 2-part maps to a
noncentral involution of $D_i$, hence is a member
of $\mathcal Z$. Otherwise it maps to a 2-element of
the indicated fixed factor, of order at most four.
At order four its square is $i$, the other endpoint
has inner action, and its signs vanish at all three
points by the square calculation of 19-fusion §4:
an individual order-four projective transformation
has nonsquare determinant since the inner Sylow
subgroup is a four, while for an interchange the
sign sum is the determinant sign of the square on
one coordinate. This proves equality on the common
centralizer by the exchanges. Comparison on arbitrary
2-elements and transfer in that section use only
the odd index from CommonCentre §6 and the conjugacy
class in $G$. Hence $\lambda_z=0$.

The root $a$ now preserves both factors at $v$ and
acts by the nonsquare determinant on both. By conjugacy
there is a preserving nonsquare at $z$ too. The two
field degrees are odd and the action kernel is given
by (4), so $[X_z:D_z]_2=4$.

One can read the final fusion calculation directly
at $v$. The preserving nonsquare $a$ satisfies
$(xa)^2=v$ by (1), since $x$ interchanges its
two coordinates at $z$ and $aa^x=v$. Here $x$ lies
in $D_v$, and $xa$ acts as an outer involution on
each simple coordinate at $v$. Every preserving
involution at $v$ with nonsquare determinant would
give two such actions, conjugate to those of $xa$
by the two factors independently. The remaining
kernel has order two by (4), so the square would
still be $vO_v$, impossible. Thus preserving involutions
at $v$ belong to $D_v$. For an interchanging involution
identify the two coordinates at $v$ using $t$. Work
in a Sylow subgroup containing $t,a$ after conjugacy.
Its actions have no field part since $at$ has no
field part in this identification and the preserving
subgroup has odd field image. The two maps on the
simple coordinates are inverse to one another.
According to their common determinant sign an inner
correction on one side conjugates them to the maps
of $t$ or $at$. By (4) the only possibilities up to
conjugacy are $t,tv,at,atv$ in the quotient. All four
are actual involutions belonging to $D_z$, hence to
$\mathcal Z$. This proves by Sylow conjugacy and odd
lifting that **every involution of $G$ belongs to
$\mathcal Z$**. The stable pairs are precisely the
distinct pairs $i,j$ with $jO_i\in D_i$. They form
a single orbit on ordered pairs.

## 5. Consequences and bounds

Every stable pair is thus contained in a conjugate of
the four-space of §1. Its stable graph is connected
by 20-tori §2, since each swapping pair has a common
stable neighbor from its diagonal, and the full
commuting graph is connected by Part II. The
centralizers cannot be soluble as they have the
indicated nonabelian simple sections. No odd kernel
has yet been removed. The centralizer conclusion (4)
concerns the quotient exclusively.

All chosen 2-subgroups are lifted inside their actual
preimages. Every sign calculation on arbitrary
elements of a common centralizer uses the 2-part
of its input when evaluating a homomorphism to
$\mathbf F_2$. Thus no action on an odd element
has been inferred from the action on a Sylow
subgroup alone. The searches involved are finite
subgroup, conjugacy, matrix and quotient tests in
the tables of the given groups and Parts I–III.
