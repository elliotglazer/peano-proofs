# Recovering projective three-space

## 1. Result and entry data

**Theorem SP6.** Let $G$ be finite nonabelian simple
with a standard component $L$ as in [ShortRoots](ShortRoots.md),
$L/Z(L)=A_6$, $|Z(L)|$ odd, $C=C_G(L)$ of two-rank one
and $|C|_2\ge4$. Then
$$
                    G\cong\operatorname{PSL}_4(3),\qquad
                          L=A_6,\qquad C=C_4 .                 \tag{1}
$$

In fact we now need just the local conclusions already
proved. By [SixRoots](SixRoots.md) and
[SixCentral](SixCentral.md), $|G|=6065280$, and
neither involution centralizer has order divisible
by thirteen. We use the elementary group $D$ of order
$81$ from [SixThree](SixThree.md), in the matrix
coordinates of its §5. Its normalizer $N$ satisfies
$$
 C_G(D)=D,\qquad
 N/D=\{a\mapsto U a V^{-1}:
       U,V\in\operatorname{GL}_2(3),\ \det U=\det V\}
$$
on $D$. The thirty-two rank-one matrices are single
elements in the terminology of SixThree, all conjugate
in $N$. For such an element $x$ we have by (6) there
$$
          |C_G(x)|=8\cdot3^6,\qquad |C_N(x)|=2\cdot3^6 .        \tag{2}
$$
All our spaces in the next four sections are over
$\mathbf F_3$. We use addition in elementary groups.

We will recover two families of subgroups of order
$27$ from the centralizers in (2). In the resulting
geometry they are the point and hyperplane translation
groups. The construction precedes the identification
of the geometry.

## 2. The action at a rank-one matrix

Write
$$
        x=e_{11},\qquad u=e_{12},\qquad v=e_{21},\qquad
        w=e_{22},\qquad X=\langle x\rangle .
$$
Put $J=C_G(x)$ and $\Omega=O(J)$. By SixThree §4,
$J=\Omega C_{H_z}(x)$, $\Omega\cap C_{H_z}(x)=X$,
where $z$ is a nonred involution centralizing $x$.
One may first choose this involution and then use
the transitivity in $N$ to obtain the displayed
coordinates. We have
$$
            |\Omega|=3^5,\qquad J/\Omega\simeq
                    Q_8\rtimes C_3\simeq\operatorname{SL}_2(3).
                                                                  \tag{3}
$$
In fact $C_{H_z}(x)/X$ is the preimage of $A_4$
over its central involution, with quaternion Sylow
subgroup and a rotation on its three order-four
subgroups. To see the last identification directly,
the matrices
$$
 I_1=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 I_2=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$
generate a quaternion eight in $\operatorname{SL}_2(3)$.
The upper unit shear normalizes it and cycles those
three subgroups, as follows by multiplication.
Both groups have order $24$. To match the rotations
for a given cyclic order choose
the signs of the first two quaternion generators
so the second is the image of the first and the
third image is their product. Changing both signs
reverses the possible discrepancy at this last
step. In (3) the central involution acts by inversion
on the abelian group $M=\Omega/X$, as proved in
SixThree §4.

Let $P$ be the inverse image in $C_N(x)$ of the
nine transformations in $N/D$ given by
$$
 g_{a,b}:
 \begin{pmatrix}h&k\\l&m\end{pmatrix}
   \longmapsto
 \begin{pmatrix}h+a l+b k+ab m&k+a m\\ l+b m&m\end{pmatrix}.
                                                                  \tag{4}
$$
These are left upper and right lower unit shears.
By (2), $P$ is Sylow in $J$ and so contains
$\Omega$. We have
$$
      P=D\Omega,\qquad D\cap\Omega=[D,\Omega]
                         =\langle x,u,v\rangle .               \tag{5}
$$
Indeed $D$ has nontrivial image of order three in
(3) since it contains the other single coordinate in
the nine centralizing $z$ from SixThree §4. In
particular choose $z$ as there before changing
coordinates, so $C_D(z)$ contains two independent
singles. This gives $P=D\Omega$ by orders and
$|D\cap\Omega|=27$. Now $[D,P]=[D,\Omega]$ is the
displayed three-space by (4), proving equality.

Choose an involution $h$ of $N$ acting as the
negative identity on $D$, possible by (8) of
SixThree and Sylow lifting. It normalizes $J,\Omega$
since it inverts $x$, and normalizes $P$ by (4).
On $M$ it acts as minus one on
$F=(D\cap\Omega)/X$ and trivially on the quotient
$M/F\simeq P/D$. Splitting into the two eigengroups
of this involution on the abelian three-group gives
$$
                  M=F\oplus F^+,\qquad
             F^+=C_M(h)\simeq P/D\simeq\mathbf F_3^2 .          \tag{6}
$$
In particular $M$ is elementary of rank four.
Also $\Omega$ has exponent three. For $g\in\Omega$
we have $g^3\in X$ and $g^z\in g^{-1}X$.
Since $z$ centralizes $X$, we have $g^3=g^{-3}$,
giving the assertion.

## 3. Two natural modules

The group in (3) acts on $M$, since $M$ is abelian.
The element $w$ has nontrivial image of order three,
and its operator on $M$ satisfies
$$
             (w-1)^2=0,\qquad (w-1)M=C_M(w)=F.                  \tag{7}
$$
Indeed its displacement is in $F$ by (5), and
in (4) the displacement of $w$ by $g_{a,b}$ modulo
$X$ is $a u+b v$. Reversing the commutator only
changes a common sign. The operators here and below
use left conjugation.

For clarity we verify the representation consequence
of (7). The matrix algebra generated by the normal
quaternion eight on $M$ is the full two by two
matrix algebra acting with multiplicity two.
Indeed its central involution acts by minus one,
so the two generators square to minus the identity
and anticommute. The abstract algebra on these
relations is spanned by $1,I_1,I_2,I_1 I_2$,
independent in the matrices of §2. A unital
representation of this matrix algebra has zero
kernel, as a nonzero ideal contains every matrix
unit. The diagonal matrix units split the module
into two equal spaces identified by the off-diagonal
units. Thus
$$
            M=U\otimes W,\qquad \dim U=\dim W=2,
$$
with the quaternion action the natural one on $U$
and trivial on $W$. Its commuting operators act
on the second factor alone.

Under (3) the action of $w$ is therefore
$J_0\otimes J_1$, where $J_0$ is a nontrivial
unipotent on $U$ and $J_1^3=1$ on $W$. Indeed
dividing out the natural action of $w$ leaves an
operator centralizing the quaternion group.
If $J_1\ne1$, writing $N_i=J_i-1$ gives
$(J_0\otimes J_1-1)^2=2 N_0\otimes N_1\ne0$,
contrary to (7). Hence the whole action in (3)
is natural on the first factor alone, and
$F=C_U(J_0)\otimes W$.

The involution $h$ normalizes this action, so also
acts by a tensor product of operators. For example
an automorphism of the full two by two matrix
algebra comes from a basis change using the two
one-dimensional images of the new diagonal units
whose bases are matched by the new off-diagonal units.
Removing that change leaves a commuting operator.
Since $h$ acts as a scalar on $F$, the second
tensor factor is scalar. Thus $F^+$ too has
the form of a line of $U$ tensored with $W$.

Take $g_u,g_v\in\Omega$ with images in $F^+$
corresponding respectively to $g_{1,0},g_{0,1}$
by (6), (4). By (7), (4) the two spaces
$$
  \langle uX,g_u X\rangle,\qquad
  \langle vX,g_v X\rangle
$$
are natural two-dimensional submodules of $M$.
Indeed $w-1$ sends the last vector of each pair
to the first up to sign, without changing its
$W$ direction. Their full inverse images in
$\Omega$ are
$$
         T=\langle x,u,g_u\rangle,\qquad
         T'=\langle x,v,g_v\rangle .                            \tag{8}
$$
They are normalized by $J$, meet in $X$, and
are elementary abelian of order $27$. For the
last assertion $g_{1,0}$ fixes $u$ and $g_{0,1}$
fixes $v$, and we have already proved exponent
three.

## 4. The normalizers

Write $E=\langle x,u\rangle$ for the first of
the two maximal singular planes in $D$ containing
$x$. We claim
$$
             C_G(E)=D\langle g_u\rangle=:K,\qquad
             C_G(T)=T,\qquad N_N(E)\le N_G(T).                 \tag{9}
$$
Indeed the image of $C_G(E)$ in (3) fixes the nonzero
vector $uX$ in a natural module, so has order at most
three. Its kernel inside $\Omega$ has order $81$,
since commuting with $u$ requires $b=0$ in (4).
The displayed subgroup has order $243$ and centralizes
$E$, proving equality. In this group an element of
$D$ commutes with $g_u$ precisely when in $E$, by
(4). This proves the second assertion.

The group $K/E$ is elementary abelian of order
$27$ by (4), since $[D,g_u]=E$ and $g_u$ has
order three. On this quotient $h$ is minus one
on $D/E$ and fixes $g_u E$ by (6). Any element
of $N_N(E)$ normalizes $K$, and centralizes the
action of $h$ on $K/E$ since its commutator with
$h$ is in $D$ by the scalar action on $D$. Thus
it normalizes the inverse image $T$ of the fixed
line. This proves (9).

By (8) of SixThree the group $N_N(E)$ acts on
$E$ as $\operatorname{GL}_2(3)$. Indeed $E$ is
the space of matrices with only the first row
possibly nonzero. Take arbitrary $V$ on the
right, correcting its determinant by the diagonal
map with entries $1,\det V$ on the left. Also
$J=C_G(x)$ acts as $\operatorname{SL}_2(3)$ on
$T/X$. Hence $N_G(T)$ is transitive on $T^\#$.
Starting from $x$, first obtain all elements of
$E^\#$ and then use that linear action on the
quotient, which moves the three representatives
of any fixed nonzero coset together to the
three representatives of every other coset.

By (2), (9) and this transitivity the normalizer
has order $26\cdot8\cdot3^6=151632$, and the
induced action is of order $5616$, index two
in $\operatorname{GL}_3(3)$. It is exactly
$\operatorname{SL}_3(3)$, since every elementary
shear has order three and they generate the
determinant-one group by elimination. The same
proof for $T'$ uses the plane $\langle x,v\rangle$
and the other operation in (4), or transposes
the matrix calculation. Thus
$$
 \begin{gathered}
        [G:N_G(T)]=[G:N_G(T')]=40,\qquad
           N_G(T)/T,\ N_G(T')/T'\simeq\operatorname{SL}_3(3).
 \end{gathered}                                                 \tag{10}
$$
Every nonzero member of either group in (8) is
a single by the proved transitivity.

## 5. The two sets of forty subgroups

Let $\mathcal P$ consist of all conjugates of $T$
and $\mathcal H$ of all conjugates of $T'$.
There is exactly one group from each family
containing a given single element. For example
if $x\in T^g$, first use transitivity in $N_G(T)$
to adjust $g$ to centralize $x$. But $C_G(x)$
normalizes $T$, giving $T^g=T$. Existence and
the general assertion follow by conjugating $x$.
This also proves that the two families are distinct
since $T\ne T'$ both contain $x$. Within each family
the groups have pairwise trivial intersection.
Across families a nontrivial intersection has
order three by transporting to $x$ in (8).

Call members of $\mathcal P$ points and members
of $\mathcal H$ hyperplanes. Incidence means
nontrivial intersection. Each point is incident
with thirteen hyperplanes, one for each line
in its three-space, and dually each hyperplane
contains thirteen points.

Both actions of $G$ are doubly transitive.
To prove this take a point $T$, using the same
notation for its group and its label. The
subgroup $T$ fixes no other point. Otherwise
it would embed into the quotient in (10) at a
different point by trivial intersection. But
the Sylow three-groups of $\operatorname{SL}_3(3)$
are nonabelian of order $27$, by the upper
unitriangular matrices. The remaining $39$
points are therefore partitioned into orbits
of lengths $3,9,27$. An orbit of length nine
would require at least thirteen such orbits,
since its stabilizer is a line of $T$ and
$N_G(T)$ is transitive on lines. An orbit of
length three likewise requires at least thirteen
such orbits since its stabilizer is a plane.
The number $39$ is not divisible by $27$, so
there are exactly thirteen orbits of length
three, one for each plane. Their normalizer
action and the transitive action within each
give double transitivity. The same reasoning
works on the hyperplanes.

Every single element thus fixes exactly thirteen
points and thirteen hyperplanes. In the group at
its own point it fixes the point and four orbits
of length three, one for each plane through its
line, and dually at its hyperplane. For a hyperplane
$U$, every element of $U$ fixes all its incident
points. Indeed if $P$ is incident then $U$ centralizes
a single element in $P$, so preserves the unique
point carrying that element. Consequently each
nonidentity element of $U$ fixes **exactly** those
points. The same assertion holds for a point group
on the set of hyperplanes.

## 6. Affine coordinates and recognition

Distinct hyperplanes have four common points.
Indeed for a fixed hyperplane the sum of the
intersection sizes with all others is $13\cdot12$,
and the $39$ intersections have equal size by
double transitivity. Fix a hyperplane $U$.
Its elementary group of order $27$ acts regularly
on the $27$ points outside it by §5. After choosing
an origin these points are the affine space of the
additive group $U$.

For another hyperplane $U'$ its nine points off
$U$ form a coset of its stabilizer in $U$.
This stabilizer is a plane of order nine by the
dual orbit calculation in §5 and acts freely on
those nine points. Distinct hyperplanes give
distinct cosets since intersections have only
four points. There are $13\cdot3=39$ such cosets,
so every affine plane occurs.

The thirteen points on $U$ are the directions,
labeled by their lines of intersection with
the group $U$. A direction belongs to $U'$ if
and only if the corresponding line of $U$ lies
in the stabilizer of $U'$ just used. This is
the fixed-hyperplane assertion of §5 applied
to a generator of that line. Thus we have the
ordinary incidence of points and hyperplanes
of the projective space of a four-dimensional
ternary vector space. In homogeneous coordinates
the affine points are the lines on $(1,a)$,
the directions those on $(0,b)$, and the planes
are given by a single homogeneous linear equation.

We recall why a permutation of the points and
hyperplanes preserving this incidence and their
types is induced by a projectivity here. First
compose with a projectivity taking the image of
$U$ back to $U$ and the image of the origin back
to the origin. Such maps are obtained by changing
a vector-space basis. The resulting permutation
preserves affine lines as intersections of two
planes and preserves parallelism by their common
point at infinity. Thus it preserves addition
of independent vectors by the parallelogram
construction. It preserves negation because
$0,a,-a$ are the three points on an affine line
through the origin. This proves additivity also
on dependent pairs, hence linearity over the
prime field. The directions are determined by
the affine lines. This proves the assertion.

The point action is faithful by simplicity and
nontriviality, so $G$ embeds in
$\operatorname{PGL}_4(3)$. The determinant modulo
squares has kernel $\operatorname{PSL}_4(3)$ and
is trivial on the perfect $G$. Counting ordered
bases and dividing by the determinant and scalar
indices gives
$$
        |\operatorname{PSL}_4(3)|
           =\frac{(81-1)(81-3)(81-9)(81-27)}{4}
           =6065280 .
$$
Equality of the subgroup orders proves the first
conclusion of (1). Since $B_t=1$ by SixCentral §7,
the odd central kernel of the original component
vanishes by ShortRoots §1 and $C_C(t)=C_4$.
To determine $C$, take $d$ and $A_t=C_{L_t}(d)$
from SixRoots (4). Since $B_t=1$ we have $L=L_t$,
so $C\le H_d$ and $C$ centralizes $A_t$. A generator
of the rotation group of $A_t$ has form $q_d t$
with $q_d$ generating $Q_d$, by SixRoots (6), (12).
It induces the same action on $L_d$ as $t$.
Every member of $C$ therefore centralizes the
image of $t$ in $\operatorname{Aut}(L_d)$. Since
$t$ belongs to the normal subgroup $L_d$ of $H_d$
and its action is faithful there, these elements
centralize $t$ itself. This proves $C=C_C(t)=C_4$.

All coordinates used here have at most four
entries over the ternary field, except for the
fixed matrices defining the linear operators.
The two sets of forty subgroups, their incidence,
the orbits and the final projectivities are found
by finite table operations. In particular the proof
does not use an external projective-space recognition
theorem or infer an isomorphism from the order
alone. Its smaller-section input is specified at
[SixCentral §6](SixCentral.md), prior to the
recognition of the groups with abelian Sylow
two-subgroups of order eight.
