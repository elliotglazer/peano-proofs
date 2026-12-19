# W. Three local obstructions at literal position 25

## W1. Statement and catalogue

Let $J$ be a nonabelian simple table accepting the presentation
at zero-based index 25. No subgroup has a quotient by a central
subgroup isomorphic to any of
$$
 \operatorname{P}\Omega_9(3),\qquad
 \operatorname{P}\Omega_{10}^+(3),\qquad
 \operatorname{PSp}_8(3).                                       \tag{W1}
$$
In particular the quasisimplicity test before application in W6
matters.

Use [T11 Orders O2](../T11/Orders.md), including the signed arm
comparison, and [T11 Checks](../T11/Checks.md). The fixed presentation
is Ivanov's $Y_{443}/\langle f_{312}\rangle$. The isomorphism on
p. 431 identifies its group with the Fischer–Griess Monster $M$,
of 3-valuation 20. The additional local input below is confined
to this note. The maximum result [R1](ShortOrthogonal.md)
does not require it.

## W2. Fixed local data

Use R. A. Wilson,
[*The odd-local subgroups of the Monster*](https://doi.org/10.1017/S1446788700031323),
J. Austral. Math. Soc. Series A **44** (1988), 1–16,
[final journal PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/53F4B3C736DA55C8D5EF99449E343AB6/S1446788700031323a.pdf/div-class-title-the-odd-local-subgroups-of-the-monster-div.pdf).
The page numbers below are printed page numbers. We need facts
about the named group and small centralizers, without invoking
a classification of maximal subgroups.

* In §11, p. 15, the normalizer of a subgroup of order 41 has order
  $41\cdot40$, prime to three.
* In §2, pp. 2–3, there are three types of order-three lines, denoted
  $A,B,C$. By Proposition 2.1 **and its proof**, an elementary
  abelian 3-group $Y$ of rank at least two containing a $C$ line
  has a proper nonzero subspace invariant under its normalizer,
  namely the index-three subgroup free of $C$ lines. The first
  centralizer table on p. 3 gives $3^2\times O_8^+(3)$ for the
  pointwise centralizer of a plane all of whose four lines are
  $A$. In particular its 3-valuation is 14.
* For a $B$ element $x$, the group $C_M(x)$ has a normal extraspecial
  subgroup $X$ of order $3^{13}$, with center $\langle x\rangle$,
  normalized by $N_M(\langle x\rangle)$. Put $D=C_M(x)/X=2Suz$
  and $V=X/\langle x\rangle$. The commutator on $X$ gives $V$ a
  nondegenerate alternating form preserved by $D$. See §2, pp. 2–4,
  and §3, pp. 4–5. In particular $v_3(|D|)\le7$.
* The list and cases a–c in §4, pp. 6–7, give the following data
  for $t\in D$ of order three. Write $I=(1-t)V$.

|Type|$C_D(t)$|$\dim I$|Form on $I$|
|---|---|---:|---|
|a|$6U_4(3)$|6|totally isotropic|
|b|$2\cdot3^{2+4}(2A_4\times2)$|6|not totally isotropic|
|c|$3^2\times2A_6$|8|unused|

For a, the displayed spanning vectors on p. 6 are mutually
orthogonal for the alternating form on p. 5. The action on
$V/I$ is given as $2\cdot O_6^-(3)$, of 3-valuation six.
For b, the inverse image of $I$ in $X$ has a nonabelian
extraspecial factor. Wilson's $U_4(3)$ in the centralizer
shape denotes the projective special unitary group. Its order
has 3-valuation six, so $v_3(|C_D(t)|)=7$ in a. For b and c
the 2-valuations are five and four respectively. These are
centralizers of elements in the quotient $D$, distinct from
the tables for their various lifts in $M$.

The relevant statements and proof passages were read in the
journal version, comparing also the
[second Cambridge rendering](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/53F4B3C736DA55C8D5EF99449E343AB6/S1446788700031323a.pdf/oddlocal_subgroups_of_the_monster.pdf).
A search for corrections by title, author and local subgroup
found no correction affecting these data. The correction on
p. 8 of Wilson's paper concerns orbit counts in an earlier
paper and is not used here.

### Consequences

First, $D$ has elementary abelian 3-rank at most six. Otherwise
an elementary abelian group of order $3^7$ would be Sylow,
whereas $C_D(t)$ in case a already has a nonabelian Sylow
3-subgroup. For the latter assertion use the unitary quotient
on two hyperbolic pairs. The shears on a skew-Hermitian matrix
of size two are normalized nontrivially by a unit upper
triangular change of the two positive coordinates. For example
take a nonzero trace-zero entry in position $(2,2)$ and add
the second coordinate to the first. This semidirect product is
a 3-group and survives scalar projection.

Second, $C_V(t)=I^\perp$ in all cases by invariance of the
alternating form. In case b this six-space is not totally
isotropic, since otherwise it would be its own perpendicular.
In case a it is $I$ itself, and the action of $C_D(t)$ on $I$
is dual to that on $V/I$, so its kernel has 3-part three.
It preserves a nondegenerate symmetric form. Indeed, writing
$N=1-t$ we have $N^2=0$ and $N^*=-N$ for the alternating
pairing $b$. Then
$$
             (Nv,Nw)\longmapsto b(Nv,w)
$$
is well defined, symmetric and nondegenerate on $I$. A 3-subgroup
of its isometry group fixing a four-space pointwise has order
at most three. For each member $g$ the operator $g+1$ is invertible.
The map $g\mapsto (g-1)(g+1)^{-1}$ is injective and has skew-adjoint
values vanishing on the four-space. The corresponding alternating
bilinear forms descend to a two-dimensional quotient, giving at
most three choices. This works even for a degenerate four-space.

Finally if $y\in C_M(x)$ has order three and $y\notin X$, with
image $t$ in $D$, then
$$
 |C_X(y)|\le 3^{1+\dim C_V(t)}\le3^7,\qquad
 v_3(|C_M(x,y)|)\le7+7=14.                                   \tag{W2}
$$
Also if $v_2(|C_M(x,y)|)\ge6$, then $t$ has type a, by the
2-valuations in the table.

## W3. Matrix subgroups and central extensions

Suppose $K\le M$ has a central subgroup $Z$ giving a quotient
in (W1). Each displayed group has factor 41 from $3^4+1=82$.
By Cauchy an element of $K$ of order 41 centralizes $Z$, so
$3\nmid|Z|$ by W2. In the ten-dimensional orthogonal case
restrict to the subgroup on the perpendicular of a nonsingular
line, fixing that line. This embeds the nine-dimensional
group, since fixing the line pointwise excludes the nontrivial
scalar, and products of commutators extend by the identity.
Take the preimage in $K$. We need only the other two labels.

Each 3-subgroup of the quotient lifts isomorphically and
uniquely to a 3-subgroup over it. Indeed a Sylow subgroup of
its preimage maps onto it isomorphically and the preimage
is the product with $Z$, so the Sylow subgroup is normal.
All normalizing and centralizing actions lift on these
3-subgroups. In particular the full preimage of any subgroup
fixing a given ordered tuple of their elements fixes the
tuple of unique lifts.

Let $F=\mathbf F_3^4$ with ordered basis $e_1,\ldots,e_4$.
In either label we have a 3-group $A$ of order $3^{10}$ and
a central elementary abelian subgroup $Y$ of $A$. A copy or
image of $\operatorname{SL}(F)$ normalizes both.

* In the orthogonal group use two dual totally singular
  four-spaces, with a middle line of Gram entry one and
  cross pairing the identity. The elements of $A$ are
  $$
    \begin{pmatrix}
       1&v&C-vv^{\mathsf T}/2\\
       0&1&-v^{\mathsf T}\\
       0&0&1
    \end{pmatrix},\qquad C^{\mathsf T}=-C,\quad v\in F .
  $$
  These preserve the form by multiplication, and their products
  replace $v$ by the sum and change $C$ by the sum and an
  alternating cross term. They lie in $\Omega$ by odd order.
  Take $Y$ with $v=0$, identified with $\Lambda^2 F$.
* In the symplectic group use dual totally isotropic
  four-spaces. Here $A=Y$ is the additive group of symmetric
  upper-right shears, identified with $\operatorname{Sym}^2 F$.

In both cases $g\in\operatorname{SL}(F)$ acts by the diagonal
blocks $g,g^{-\mathsf T}$ and the identity on any middle line.
The action on $Y$ is $C\mapsto gCg^{\mathsf T}$. In the
orthogonal case this group lies in $\Omega$ by elementary
generation. In the symplectic case only the two scalar matrices
are lost in the projective action of this diagonal subgroup.
In either case the embedded unitriangular subgroup of order
$3^6$ has trivial intersection with $A$. Use the same letters
for the 3-groups in $K$.

The normalizer acts irreducibly on $Y$. For alternating
matrices a first difference under $1+E_{ij}$ produces
$E_{ij}C+CE_{ji}$, a decomposable bivector, nonzero by
choosing a nonzero row $j$ and $i$ distinct from $j$ and
a nonzero column of that row. Its conjugates span all the
basis bivectors. For symmetric matrices move a nonzero
diagonal value to position $j$ by a change of basis, using
polarization and adjusting determinant on a spare coordinate.
The second difference under $1\pm E_{ij}$ gives
$2C_{jj}e_i e_i^{\mathsf T}$. The conjugates span all
symmetric matrices, again by polarization. Thus W2 excludes
$C$ lines from $Y$.

## W4. Orthogonal dimension nine

Write $e_{ij}=e_i\wedge e_j$. Let $x=e_{12}$ and $y=e_{13}$.
They are centralized by $A$ and by the unit upper triangular
matrices with $(2,3)$ entry zero, giving 3-valuation at least
15 in $C_M(x,y)$. All lines of their plane consist of
decomposable bivectors and are conjugate by changes of basis
of determinant one. They cannot all be $A$ lines by W2.
Thus $x$ is of type $B$.

Take $X$ as in W2 for this $x$. By (W2) we have $y\in X$.
In fact for any basis bivector with exactly one index in
common with $x$ the same bound applies. Use a signed
permutation preserving the line of $x$, correcting determinant
on the spare coordinate. Hence
$$
       Y_0=\langle e_{12},e_{13},e_{14},e_{23},e_{24}\rangle
                 \ \le X .
$$
It is impossible that $Y\le X$. Otherwise conjugation by
$X$ on $Y$ gives every transvection adding a multiple of
$x$ by a linear functional on $Y/\langle x\rangle$. This
uses the nondegenerate commutator on $V$. Conjugating by
the diagonal changes of basis gives the corresponding
transvections into each of the six basis directions of $Y$.
The image of $N_M(Y)$ on $Y$ would contain the unit upper
triangular group of order $3^{15}$, while its kernel contains
$A$ of order $3^{10}$. This exceeds $v_3(|M|)=20$.

It follows that $y'=e_{34}\notin X$. The two independent
determinant-one changes on the index pairs $12,34$ give
$\operatorname{SL}_2(3)^2$ in the orthogonal quotient
centralizing $x,y'$, of 2-valuation six. Thus the image
$t$ of $y'$ in $D$ is of type a by W2. The group $A$
centralizes $x,y'$ and $Y_0$. It intersects $X$ in order
at most $3^7$ by (W2), and its image in $C_D(t)$ fixes
the four-space $Y_0/\langle x\rangle$ pointwise in $I$.
By W2 this image has order at most $3\cdot3$, including
the action kernel. The resulting $|A|\le3^9$ contradicts
W3.

## W5. Symplectic dimension eight

Let $x=e_1 e_1^{\mathsf T}$ and $y=e_2 e_2^{\mathsf T}$.
Their common centralizer has 3-valuation at least 15,
using $Y=A$ and the upper triangular unipotents with
$(1,2)$ entry zero. If $x$ has type $B$, (W2) gives
$y\in X$. Varying $e_2$ over the vectors independent
of $e_1$ shows that $Y\le X$, since the rank-one matrices
span. But an elementary abelian subgroup in $X$ has rank
at most seven, by the alternating form on $V$. Hence
$x$ and $y$ have type $A$. Their plane cannot be pure
$A$ by the same centralizer bound. Consequently one of
$z=x\pm y$ has type $B$.

Now use W2 with $z$ as the distinguished element and
put $D_0=Y\cap X$. This is invariant under the diagonal
subgroup stabilizing the **line** of $z$, since that
subgroup normalizes $X$. We have
$$
       4\le\dim D_0\le7.
$$
The upper bound follows as before. For the lower bound,
$Y/D_0$ embeds in $D$ with elementary rank at most six.

Write $F=U\oplus W$ on the first and last two coordinates.
The space $D_0$ contains a matrix with zero lower-right
block and nonzero mixed block. Indeed, if some lower-right
block $R$ is nonzero, subtract the two transforms by
$\left(\begin{smallmatrix}1&\pm B\\0&1\end{smallmatrix}\right)$
for $B:W\to U$ with $BR\ne0$. Otherwise the dimension
bound suffices since $\dim\operatorname{Sym}^2 U=3$.

The projection of the members with zero lower-right
block onto the mixed block is the whole matrix space
of size two. It is stable under right multiplication by
$\operatorname{SL}(W)$ and therefore by all matrices,
since the transvections give the off-diagonal matrix
units by subtraction and their products give the rest.
On $U$ both an individual sign change and interchange of
the two coordinates preserve the line of $z$, even for
$z=x-y$ when interchange negates $z$. Correct their
determinants on $W$ and undo that right action on the
mixed projection by the preceding observation. Thus
we can separate the two rows by a sign change and
interchange them. A nonzero row gives all rows, proving
the assertion.

Applying the upper block shears once more, the differences
on a matrix with mixed block $T$ and zero lower-right block
give $BT^{\mathsf T}+TB^{\mathsf T}$ supported on $U$.
These span every symmetric matrix on $U$. Hence
$\dim D_0\ge4+3=7$, giving equality. The elementary group
$Y/D_0$ of rank three now fixes the totally isotropic
six-space $D_0/\langle z\rangle$ pointwise in $V$.
Each nonidentity $t$ in that group must have type a by
W2. Then the whole group belongs to $C_D(t)$ and fixes
$I=C_V(t)$ pointwise. Its order $3^3$ contradicts the
kernel bound three. This completes (W1).

## W6. Consequences for the frames

In [Six O1–O6](Six.md) drop the exclusion of index 25 at
orthogonal dimensions thirteen and fourteen plus over
three. This applies to the pure system in [H1](EqualPlanes.md)
as well. Likewise [Ten X1–X6](Ten.md) holds at every occurrence
over $\operatorname{PSp}_{10}(3)$, without the exclusion
of index 25 in [Y5](Thirteen.md). This concerns the frame,
including matching, independence and displacement, and leaves
the maximum hypothesis of X7 unchanged.

Indeed a receiving coordinate at 25 for a positive
nine-space or ten-space in O3, or for an eight-space
in X3–X6, would receive a **quasisimple subgroup** by
[Seven Q5](Seven.md) or [Three P4](Three.md), respectively.
Those arguments bound the action on odd chief factors of the
projected lift before applying the present exclusion. A
paired orbit already has the entire simple label. Thus (W1)
rules out the required receipt.

In O3 the weight-four test at 25 uses the same centerless
argument as at fourteen minus, including the second negative
receipt on a matched system. In Ten at weights two and three
use Y5 for 19 and 24 and X3 for 20. At 25 use
[T10 Perfect](../T10/Perfect.md) as in O3. A singleton
receiving the negative lift contains the negative word.
For a matched row $c=x_1x_2$, if $x_1$
belongs to the centerless singleton $L$, its nontrivial
inner action forces the other negative receipt. By (F2)
the other negative word $x_2$ then also belongs to $L$.
Thus $1\ne c\in L\cap Z(X_c)$, impossible. This avoids
a numerical bound of seventeen against twenty.

## W7. Arithmetic scope

W2 concerns one fixed table. The facts used there reduce to
bounded statements about its subgroups, lines, action kernels
and finite forms, with orders checked by the displayed
calculations. As in T11 O2, transport by the fixed finite
presentation and transition lists identifies any accepting
table at position 25 with this one. For this fixed table the
bounded statements have proofs by numeral evaluation, using
the checked published statements to establish the fixed
truths externally. This does not assert uniform reflection
or the extraction of a variable bound from Wilson's paper.
In W3–W5 all new matrix spaces are fixed, of dimension at
most twelve over the field of three or over the indicated
quadratic extension. Lifting and taking images and inverse
images in W6 use the mask bounds of C4 and the chief-factor
bounds of Q5 and P4. No step invokes classification of
arbitrary simple groups.
