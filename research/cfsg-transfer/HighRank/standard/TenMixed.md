# An extraspecial group from the mixed six-dimensional subgroup

## 1. The coordinates and result

Continue under [TenKernel](TenKernel.md), including the
hypotheses of that paper and [TenOuter](TenOuter.md).
We choose a splitting as in TO. Thus at $t$, among
involutions of $H=C_G(t)$, membership in $t^G$ is detected
by the sum modulo two of the central coordinate and
the permutation sign. This follows by the six-coordinate
calculation of TK, since every permutation involution can
be put on the five pairs and all odd-kernel lifts of an
involution are conjugate under the kernel.

Retain three singletons $p_1,p_2,p_3$ from that basis
and take the regular four $Q$ on the other four letters.
Define
$$
 \begin{aligned}
 E&=\langle t,p_1,p_2,p_3\rangle\oplus Q,\qquad
 P=\langle p_i+p_j:1\le i<j\le3\rangle,\\
 u&=t+p_1+p_2+p_3,\qquad z=t+p_3,\qquad a=p_1+p_2,\\
 V&=\langle u\rangle\oplus P\oplus Q.
 \end{aligned}                                                    \tag{1}
$$
The odd labels $E-V$ are the $32$ members conjugate to $t$.
We may take the singletons and all usual letter permutations
in one actual symmetric subgroup of $H$. Indeed $p_i p_j$
for distinct indices lies in $L$: its image is pure even
and the lift has order two in $L\times B$. Thus all the
$p_i$ lie in $\langle L,p_1\rangle$, which acts as $S_{10}$
and maps isomorphically to the chosen symmetric factor.
This observation is used for normalizer lifts only.

Put $N=N_G(E)$, $B_0=O(C_G(E))$ and
$\mathcal A=\operatorname{Aut}_G(E)$. Here and below
$O$ without subscript denotes the normal odd core.

**Theorem MX.** There is an actual subgroup $R$ normal
in $N$, extraspecial of order $512$ with center
$\langle u\rangle$, such that
$$
                 R\cap E=C_R(t)=V,\qquad [R,B_0]=1 .
$$
The space $\mathcal V=R/\langle u\rangle$, with the
quadratic form given by squares, is split of dimension
eight. The image of $N_G(R)$ on this space has kernel
$R C_G(R)$ on the group side, where
$C_G(R)=\langle u\rangle\times O(C_G(R))$.
In this image the centralizer of the operation of $t$
is exactly the image of $N$ and has order $144$.
Its action is described in §6.

## 2. The two even classes

The normalizer of $E$ at $t$ induces
$$
                      \mathcal A_t=S_3\times S_3
$$
on the three pairs and on $Q$ respectively. It fixes $u$
and the two actions on $P,Q$ are the full independent
linear groups. Also $C_G(E)=E\times B_0$ by the
centralizer on the letters and odd order.
Every odd label $x$ projects in its own centralizer to
the central line, with $E$ projecting to rank five on
the ten letters. It is again of mixed type there.
Otherwise $E$ would be conjugate to the five-pair group
$E'$ of TO. Indeed its projection would use either five
pairs or two regular fours and one pair. Both occur for
$E'$: at a weight-three label of $E'$ the stabilizer
has order $72$, by the natural $S_6$ and complement
action on the twenty such labels. This is exactly
the two-regular-four type by the normalizer orders
in TO. But on $E'$ a stabilizer of order $36$ is
impossible, since its orbit of size $1440/36=40$
would exceed the number of conjugates in $E'$.
As the mixed types are conjugate on the letters and
lift by odd-order adjustment, $\mathcal A$ is transitive
on the odd labels. Hence
$$
                      |\mathcal A|=1152,\qquad |N|_2=8192.       \tag{2}
$$

In $E'$ the even words of weight two lie in the class of
$z$. So does the total word. For this last assertion,
in the description at a weight-three label $x$ the
stabilizer fixes just a two-dimensional space in $E'$.
It is the span of $x$ and the total word $r$, by the
independent permutations on the two triples. On the
letters at $x$ this space consists of the central line
and the singleton on the spare pair. Its other odd label
is $x+r$, so $r$ is the product of $x$ and that fused
singleton. The product is therefore conjugate to $z$.
The words of weight four form the class of $u$ in $E'$.

In (1) the class assignments on $V$ now have the form
$$
 \begin{array}{c|c}
 \text{vector}&\text{class}\\\hline
 u & u^G\\
 d,\ u+d,\quad d\in P^\#\ \text{or}\ Q^\# & z^G\\
 d+e,\ u+d+e,\quad d\in P^\#,\ e\in Q^\# & u^G .
 \end{array}                                                   \tag{3}
$$
Here nonidentity elements of $Q$ are doubles, and
$d+e$ is a full flip. The other entries use a
singleton, three flips, or five flips as read at $t$.
Thus every entry follows by elementary pair conjugacy.

In fact $u^G\ne z^G$. A Sylow $2$-subgroup of $N$ fixes
some nonzero vector of $V$ by the odd count $31$.
Equality of the classes would contradict
$|C_G(z)|_2\le4096$ from TK and (2). In the distinguished
class of twelve vectors in (3), translation by $u$
preserves the class and is its unique nonzero period.
On the quotient by $u$ the six labels are the union of
the two punctured planes, which has no nonzero period:
translation by a member gives zero, and translation by a
mixed vector sends some member outside. Consequently
$\mathcal A$ fixes $u$ and preserves the pair of planes
on $V/\langle u\rangle$.

## 3. The kernel on the four-dimensional quotient

Identify $W=V/\langle u\rangle=P\oplus Q$ using (1).
The induced action on $W$ is all of
$$
             \Pi=(\operatorname{GL}(P)\times
                   \operatorname{GL}(Q)):2 .
$$
We already have the two linear groups. For $d\in Q^\#$
take a transporter in $N$ between $t$ and $t+d$ using
(2). At $t+d$, the even flips $P$ on the six spare
letters have become a regular four, since by
[TenOuter §2](TenOuter.md) an interchange on this double
must switch the two classes of fours. More explicitly
the common complementary $A_6$ is the terminal derived
group of the common centralizer. The natural versus
regular distinction on it is independent of the chosen
transporter, since any two differ at source by a letter
action. The only four in the mixed projection acting
regularly on a four-set and trivially elsewhere is
the given regular plane there, as the three remaining
orbits have size two. Thus $Q$ at $t$ is carried to
$P$ at $t+d$. This proves the assertion.

Let $D_0$ be the kernel on $W$, of order $16$.
The induced translations of $t$ modulo $u$ give a
homomorphism $D_0\to W$. It is equivariant for $\Pi$:
a change of the origin by a vector in $V$ does not
change the translations on this quotient. If the
image were zero then $D_0$ could move $t$ only
within $\{t,t+u\}$, whereas $D_0\cap\mathcal A_t=1$.
The image is all of $W$ by the two independent
linear groups and the interchange. Thus $D_0$ is
elementary and the map an isomorphism.

For $w\in W$ let $d_w$ be the unique such operation
with $d_w(t)=t+w\bmod\langle u\rangle$. Write its
action on $V$ as
$$
                    d_w(b)= b+f_w(\bar b)u .
$$
Then $(w,\bar b)\mapsto f_w(\bar b)$ is a
$\Pi$-invariant bilinear form, alternating since
$d_w^2=1$. In fact this is the orthogonal sum of
the nonzero alternating forms on $P$ and $Q$.
The two crossed pairings vanish by the independent
rotations, and the two plane forms agree under the
interchange. To see nonvanishing, the permutations
of the four labels $t,p_1,p_2,p_3$ occur in
$\mathcal A$ fixing $Q$. Use (4) of TO, whose
interchange centralizes the actual alternating
group on the remaining eight letters. A double
interchange $(t\,p_1)(p_2\,p_3)$ acts trivially
on $W$ but adds $u$ to $p_1+p_2$.
In particular the form is nondegenerate.

## 4. A normal extraspecial subgroup before quotienting

The inverse image of $D_0$ in $N$ has a **normal**
Sylow $2$-subgroup $R_0$ containing $E$, and this
subgroup centralizes $B_0$. Here is the odd-kernel
check. The group $B_0$ centralizes $L$ and $p_1$
and hence the symmetric copy at (1). Thus
$C_N(B_0)$ induces a normal subgroup of $\mathcal A$
containing $\mathcal A_t$. Its image contains $D_0$
since $[D_0,\mathcal A_t]=D_0$ by the two rotations
in §3. On restricting to the inverse image of $D_0$
inside $C_N(B_0)$ the odd kernel is $Z(B_0)$ and
central. A Sylow $2$-subgroup is normal, since the
group is the product of that Sylow subgroup and the
central kernel. This gives $R_0$, of order $1024$,
characteristic there and normal in $N$.

Now $R_0/V$ is elementary. First it is a central
extension of $D_0$ by $E/V$ of order two. Its
commutator pairing to that line vanishes. To see this
work modulo $\langle u\rangle$, where $V/\langle u\rangle$
is central in $R_0/\langle u\rangle$. If lifts of
$v,w\in W$ have commutator with $t$ coordinate one,
commuting that commutator with a lift of $y\in W$
gives $y$ in $W$ by the translation formula. The
three cyclic triple commutators have product one,
as follows by collecting three elements in reverse
order in the two possible sequences of adjacent
swaps. Indeed the ordinary commutators lie in the
abelian $E$ and the triple commutators are central
in this quotient. Thus for the proposed binary
pairing $c$,
$$
                c(v,w)y+c(w,y)v+c(y,v)w=0 .
$$
Taking $y$ independent of $v,w$ proves vanishing
for independent pairs, which suffices. The square
map from the resulting abelian extension to the
kernel line is linear in $D_0$ and invariant under
$\mathcal A_t$, so vanishes by the two rotations.

The action of $N$ on $R_0/V$ now factors through
$\Pi$, since $B_0$ centralizes $R_0$. For the normal
group $J=C_3\times C_3$ of the two plane rotations in
$\Pi$, define $R$ by
$$
                         R/V=[R_0/V,J].
$$
This is an invariant complement to $E/V$. Indeed
averaging over the odd group $J$ splits off its
fixed space, which is just the line $E/V$ since
$D_0^J=0$. It follows that $R\triangleleft N$,
$|R|=512$, $R\cap E=V$ and $C_R(t)=V$, the last by
the nonzero translations modulo $u$.

The commutator of $R/V$ with itself into
$V/\langle u\rangle$ is an alternating bilinear
$\Pi$-map $W\times W\to W$. It is zero. On either
plane an alternating map factors through its
one-dimensional exterior square on which the
linear groups act trivially. For crossed terms
the projection to either plane vanishes by the
rotation on the other. Thus $R'\le\langle u\rangle$.
On the other hand the form in §3 pairs $R/V$
and $V/\langle u\rangle$ nondegenerately by their
commutators. Hence $Z(R)=R'=\langle u\rangle$.
All squares are central since the commutators
are central of order two. This gives an extraspecial
group of plus type: the square form on
$\mathcal V=R/\langle u\rangle$ is nonsingular
with totally singular four-space $V/\langle u\rangle$.

## 5. The full normalizer

Put $M=N_G(R)$, $C=C_G(R)$ and let
$X\le O(\mathcal V)$ be the image of $M$.
Its kernel is $R C$. Indeed an automorphism trivial
on $\mathcal V$ has central displacements given by
a linear functional, which is inner by the
nondegenerate commutator form.

We have $C_C(t)=\langle u\rangle\times B_0$.
An element there centralizes $E=\langle t,V\rangle$
and hence belongs to $E\times B_0$. The factors
centralizing $R$ inside $E$ are exactly the line
of $u$. In fact $V$ is the kernel on $V$ inside
$R$, and multiplying $t$ by a member of $V$ does
not remove its nontrivial action on $\mathcal V$.
If a $t$-invariant Sylow $2$-subgroup of $C$ exceeded
$\langle u\rangle$, a nontrivial fixed coset modulo
this line would yield an element interchanging
$t,tu$ and centralizing $V$. Such an element would
act through $D_0$ on $E$ with zero translation
modulo $u$, impossible by §3. Therefore the central
Sylow group of $C$ is $\langle u\rangle$ and
$C=\langle u\rangle\times O(C)$ by transfer.

Let $T_0$ be the action of $t$ on $\mathcal V$.
Its fixed space and displacement space are both
$W=V/\langle u\rangle$, by §3. We claim
$$
                       C_X(T_0)=\text{image of }N .             \tag{4}
$$
Certainly $N$ acts there, since all the images of
$t$ in $E$ are $t$ times members of $V$. Conversely
a lift in $M$ of an element centralizing $T_0$
sends $t$ to an element of $tR O(C)$. Modulo the
normal odd group the displacement in $R$ lies
over a fixed vector in $\mathcal V$, since the
new element is an involution. Thus it belongs to
$V$. Adjust by $O(C)$ to obtain a conjugate in
$tV$ itself, by Sylow lifting through this odd
kernel. Since $V$ is abelian,
$C_R(tv)=V$ for every $v\in V$, using also that
the action on $\mathcal V$ has fixed space $W$.
Consequently the adjusted lift normalizes $E$,
proving (4).

The kernel on $N$ has $2$-part $512$ and odd part
$|B_0|$. To verify the latter, if an odd-order
element of $N$ belongs to $R C$, it belongs to
$O(C)$ since $R C$ is their direct product.
It centralizes $V$ and acts through $D_0$ on $E$,
hence fixes $E$ and belongs to $B_0$. Conversely
$B_0\le C$. We obtain
$$
                   |C_X(T_0)|=64\cdot1152/512=144 .
$$

## 6. Binary coordinates

On $W$ the centralizer (4) induces $\Pi$ with
kernel $\langle T_0\rangle$. The two order-three
groups of rotations lift to the unique odd subgroup
of their inverse image of order $18$, since its
Sylow $2$-subgroup is central. Take displacement
spaces $U_1,U_2$ on $\mathcal V$ of the two respective
order-three generators. On $W$ and $\mathcal V/W$
the two actions are the natural two-plane actions
of §3, identified by $T_0-1$. Averaging therefore
gives
$$
                 \mathcal V=U_1\perp U_2,\qquad
                       \dim U_1=\dim U_2=4 .
$$
Indeed each rotation fixes the displacement space
of the other pointwise by its trivial action on
both sections there and its odd order. Orthogonality
then follows by invariance of the form. Each
$U_i$ has the fixed plane of $T_0$ in it totally
singular, respectively $P,Q$.

On each $U_i$ use binary matrix coordinates $(b,c)$
consisting of two columns of height two. The first-column
plane is the indicated $P$ or $Q$, the quadratic form
is $\det(b,c)$, and
$$
                        T_0(b,c)=(b+c,c).
$$
To construct these coordinates, choose a complementary
totally singular plane by the hyperbolic-pair
construction of [Triangle §5](Triangle.md) over
the binary field. Identify its coordinates by
the isomorphism $T_0-1$ to the first plane.
The pairing between the two planes in these coordinates
is alternating since $T_0$ preserves squares. It is
nondegenerate, hence the unique binary plane
determinant.

In these coordinates the independent rotations
are the simultaneous left order-three maps on the
two columns of their block and the identity on the
other block. More generally an isometry preserving
one block and its first plane has form
$$
             (b,c)\longmapsto (g b+\epsilon g c,g c),
                         \qquad g\in\operatorname{GL}_2(2).
$$
For an operation commuting with $T_0$ the two diagonal
blocks agree, and the other entry after removing $g$
must carry each vector into its own line by the
determinant equation. This gives exactly the displayed
form. In particular the order-three case has
$\epsilon=0$. An element interchanging the two
blocks always exists in (4), and swaps their fixed
planes as well. We will not need a choice of the
right-hand binary shears on the order-two lifts.

Finally we record the classes in the ambient group.
A nonzero singular vector of $\mathcal V$ represents
two involutions of $R$ which are conjugate in $R$
by nonsingularity of the commutator form. We may
therefore assign it the class of either lift. By
(3) the six nonzero vectors in the two first-column
planes are of class $z$, while the nine sums of
one from each plane are of class $u$. This is the
input used in the next step. The operations in this
proof take place on the actual table, elementary
quotients of rank at most eight and lifts through
the indicated odd and central kernels.
