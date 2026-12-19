# Symplectic and unitary recognition from one stabilizer and its involutions

## P1. Conditional theorem

Assume the B7 hypotheses on $G$. The structural proof below uses only
nonabelian simplicity, characteristic two type and connected commuting
involutions. Let $q=2^f$, and let $K$ be one of
$$
      \mathrm{Sp}_6(q)\ (q\ge4),\qquad
      \mathrm{Sp}_8(2),\qquad
      \mathrm{PSU}_5(q),\qquad \mathrm{PSU}_6(2).
$$
Use the natural alternating or hermitian space over $k=\mathbf F_q$ or
$\mathbf F_{q^2}$ respectively, with $B$ linear in the second entry and
$\bar a=a$ or $a^q$ respectively. All points are singular 1-spaces,
including every 1-space in the alternating cases. For singular $v\ne0$ put
$$
        T_v(s)u=u+s B(v,u)v,\qquad T_v=\{T_v(s):s\in\mathbf F_q\}.
$$
Use projective images throughout. Fix a hyperbolic pair $e,f_0$ with
$B(e,f_0)=1$, and let $W$ be its perpendicular complement. Write $P_e$
for the point stabilizer in $K$.

**Theorem.** Suppose there is an isomorphism of $P_e$ onto a subgroup $P$
of $G$. Use it to name the images of elements and subgroups of $P_e$.
Set $X=T_e$, $t=T_e(1)$ and $D=t^G$. Assume

1. $C_G(t)\le P$,
2. every member of $D\cap P$ is a transvection in this chart.

Then $G\cong K$ with the indexed answer given in P9. In the second test it
is equivalent to check the involutions of one Sylow 2-subgroup of $P$.
In the unitary case the test uses the rank of the difference from the identity
of the **unique involution lift**. The projective kernel is central of odd
order, so the preimage of a 2-subgroup is the product of its unique Sylow
2-subgroup and those scalars. Every rank-one unipotent isometry of order
two is of the displayed type. Its image line for the difference is singular
and perpendicular to its fixed hyperplane by preservation of $B$ and
square zero of the difference. The shear parameter relative to $B$ then
lies in $\mathbf F_q$ by substitution.

Both tests hold on the actual models, since a transvection determines its
axis uniquely. The proof will not prescribe a second stabilizer map,
its overlap, or any braid relations.

## P2. Charts at all conjugates

We record the finite linear facts used here. In $P_e$ the flag kernel
acts by
$$
 n(a,c)e=e,\qquad n(a,c)u=u+B(a,u)e\ (u\in W),\qquad
 n(a,c)f_0=f_0+a+ce ,
$$
where $a\in W$ and $c+\bar c=B(a,a)$ (no restriction in the alternating
case). Write $U$ for this group. It is a normal 2-group since its parameters
$a$ add and the central kernel is $X$. The block diagonal subgroup $M_0$
scales $e,f_0$ by $\lambda,\bar\lambda^{-1}$ and acts by an isometry of
$W$, with total determinant one in the unitary case. Reading the images
of $e$ and $f_0$ and comparing pairings shows
$P_e=U\rtimes M_0$, passing to the scalar quotient in $M_0$.
In particular conjugation on $X$ scales the parameter by
$\lambda\bar\lambda$. This covers $\mathbf F_q^\times$ by taking
$\lambda\in\mathbf F_q^\times$ and using the bijectivity of squaring.
It also proves $|C_P(t)|=|P|/(q-1)$.

In a nondegenerate alternating or hermitian space of the dimensions used
here, a singular vector extends to a hyperbolic pair by choosing a partner
pairing to one and adjusting it by the first vector. In the hermitian case
this uses surjectivity of trace. Perpendicular complements of equally many
pairs are isometric, by alternating pair reduction or orthonormalization
in the hermitian case. For the latter a nondegenerate nonzero space has
a vector of nonzero norm, by varying a scalar in a sum and using trace,
and that norm can be scaled to one by the norm map. The multiplicative
groups are cyclic by the polynomial root bound applied to their exponents
and multiplication of elements realizing its prime-power factors. These
give the norm and trace facts directly. A unitary map matching a specified
singular vector in $W$ can be corrected to determinant one on a residual
nonsingular coordinate, since $\dim W\ge3$. In particular the special
isometries of $W$ are transitive on its nonzero singular vectors. These
vectors span $W$, since any residual vector occurs in a singular sum with
a hyperbolic pair. The maps $n(a,c)$ adjust the $e$-coefficient of a vector
with nonzero $W$ component arbitrarily.

As $P$ acts transitively on $X^\#$, test 1 gives
$N_G(X)=P$ and distinct conjugates of $X$ intersect trivially, by adjusting
a conjugator within $P$ and using the centralizer. Call these conjugates
**points**. Every member of $D$ lies in a unique point, whose stabilizer
contains its centralizer. A chart at a point is the conjugate of the
one at $X$. If two involutions of $D$ commute, their points centralize
one another. Indeed each involution normalizes the other point and acts
trivially on it since the automorphisms induced by its stabilizer have odd
order. Apply this to every member in turn. Join distinct commuting points
in a graph.

A Sylow 2-subgroup $S$ of $P$ contains $U$ and centralizes $X$.
The only transvections in its center are in $X$, since any other axis
in $e^\perp$ can be moved by $U$. A transvection in $P$ must have its
axis in $e^\perp$ by the shear formula. Hence $Z(S)\cap D=X^\#$ by
test 2. The normalizer of $S$ preserves $X$ and lies in $P$, so $S$ is
Sylow in $G$ by the normalizer condition. The graph on $D$ is connected
by [T28, N1](../T28/Normalizer.md), applicable since each involution
centralizer is a full 2-local. The point graph is therefore connected
and it has more than one point by simplicity.

A neighbor of $X$ belongs to $P$ as a subgroup. Its nonidentity elements
are all transvections by test 2 and have a common axis, as the product of
two commuting transvections with distinct axes has difference of rank two.
In fact their axes are perpendicular by conjugation, and the two coefficient
functionals are independent. The odd scalar quotient does not affect this
calculation by the lift observation in P1. The subgroup has order $q$,
so it is the full transvection group of its axis. Since a neighbor exists
and $P$ is transitive on the singular lines in $e^\perp$ other than $e$
by the linear facts above, the closed neighborhood of $X$ is **exactly**
the set of such groups in $e^\perp$, including $X$. The graph there is
given by perpendicularity. All of this holds in every point chart; charts
have not been assumed to agree outside these intrinsic descriptions.

## P3. Lines and opposite points

For neighboring points $X,Z$, take the set of points commuting with both,
allowing equality, and then the set commuting with all of the resulting
set. This double perpendicular is the ordinary projective line $XZ$
in the chart at $X$, and equally in the chart at $Z$. Indeed all points
in the second set commute with $X,Z$ and may be tested in the first chart.
The common perpendicular of the two independent axes is spanned by its
singular vectors if it has a hyperbolic pair modulo the span of the axes.
Then take its perpendicular again. In the unitary five-space the quotient
is anisotropic of dimension one and the common singular set already is the
line. This proves the assertion in all cases. In particular the lines
through $X$ are indexed by the singular directions of $W$ under projection
from $e$.

Call nonadjacent points with a common neighbor **opposite** for now. For
such $X,Y$ and a common neighbor $Z$, the chart at $Z$ represents $X,Y$
by a hyperbolic pair of axes. Their transvection groups generate the
ordinary $\mathrm{SL}_2(q)$ on that pair, with the identity on its
orthogonal complement. Indeed after normalizing the pairing to one the
two groups are the upper and lower elementary groups over $\mathbf F_q$,
and elimination gives the claim also in the hermitian case. This subgroup
is unaffected by projectivization. The stabilizer $P_Z$ is transitive
on ordered nonperpendicular singular lines in its neighborhood. Match
hyperbolic pairs in the residual space, correcting determinant if needed
by a unit scalar on a remaining nonsingular line, and adjust the two
coefficients along the center independently by the flag kernel. Since
$P_X$ is transitive on neighbors, all ordered opposite pairs in the graph
are conjugate.

Write $C$ for the common neighbors of $X,Y$. They project injectively to
the singular directions of $W$ in the chart at $X$. Indeed if two lie on
one line through $X$, the intrinsic line rule forces $Y$ to commute with
$X$. Also $C$ is closed under joining two of its adjacent points by their
whole line. Each of $X,Y$ belongs to the first perpendicular for such a pair.

## P4. Every direction occurs

In the symplectic cases and the unitary six-space the residual polar space
on $W$ has rank at least two. Fix $Z\in C$. The number of other elements
of $C$ commuting with $Z$ equals the number of singular directions
perpendicular to its projected direction in $W$, excluding that direction
itself. Indeed in the chart at $Z$ remove the hyperbolic pair $X,Y$.
Its complement is a copy of $W$ containing the axis of $Z$. The singular
lines in this complement perpendicular to that axis, except the axis
itself, give exactly the count. By injectivity and preservation of
perpendicularity all such directions are obtained. The graph of singular
directions of $W$ is connected since a nonorthogonal pair leaves a
hyperbolic pair in its perpendicular complement. Iterating proves
surjectivity.

In the unitary five-space the rank-one obstruction is real in this
count, which gives zero other commuting points. By
[UnitaryFive, U1–U3](UnitaryFive.md), $C$ contains a second point $Z'$
besides $Z$. In the chart at $Z$ take the flag kernel $R$ at $Z$ in the
three-space perpendicular to $X,Y$, extended by the identity on that pair.
It has order $q^3$, lies in $P_X\cap P_Y$, and has center $Z$.
In fact the commutator on its one-dimensional parameter space is
$B(a,b)+B(b,a)$, nonzero for some $b$ for each nonzero $a$.

In the chart at $X$, $R$ maps injectively into the group induced on the
residual **projective** space $W$. Its kernel is normal in $R$ and intersects
$Z$ trivially, as the members of $Z^\#$ induce nontrivial transvections
there. A nontrivial normal subgroup of a finite 2-group meets its center
by orbit counting. The image therefore has order $q^3$, fixes the projected
direction of $Z$, and is a Sylow 2-subgroup of its stabilizer in the full
projective unitary three-space. The latter stabilizer has flag kernel of
order $q^3$ and odd diagonal quotient. That kernel is transitive on the
other singular directions, whose representatives are exactly
$f_0+a+ce$ in a hyperbolic pair for that three-space, with the usual trace
equation. Acting on the projection of $Z'$ now gives every direction.

## P5. The common neighbors form a linear section

For each nonzero singular $v\in W$ write the unique member of $C$ above
its direction as $\langle v+\ell(v)e\rangle$, and set $\ell(0)=0$.
The function is homogeneous over $k$. On orthogonal singular pairs it is
additive, by P3. As the root group of each member of $C$ preserves both
endpoints it preserves $C$. Its action in the chart at $X$ gives
$$
 \ell(w+s B(v,w)v)=\ell(w)+s B(v,w)\ell(v),\qquad s\in\mathbf F_q          \tag{1}
$$
for singular $v,w$. We show that $\ell$ is the restriction of a linear
functional.

* In an alternating space all vectors are singular and (1) supplies
  additivity for nonorthogonal pairs.
* In the unitary three-space choose a hyperbolic pair $a,b$ and a
  perpendicular unit vector $h$. Subtract the restriction of a linear
  functional making the values at $a,b$ zero. The resulting function is
  invariant under the $\mathrm{SL}_2(q)$ generated on that pair by (1).
  It vanishes on the singular vectors of the pair since the singular
  directions there have coordinate ratio in $\mathbf F_q$ or infinity.
  For singular $h+ca+db$ one has $c\bar d+\bar c d=1$.
  Thus $(c,d)$ is a basis of $k$ over $\mathbf F_q$, and two such bases
  differ by a determinant-one change, since the displayed alternating
  form on $k$ scales by that determinant. Hence the function is constant
  on these vectors. Homogeneity gives the desired linear functional on
  the $h$ coordinate.
* In the unitary four-space $k=\mathbf F_4$. Normalize to zero on the
  two hyperbolic pairs $a_i,b_i$, $i=1,2$, meaning on their four basis
  vectors. The perpendicular singular vectors $a_1+c a_2,b_1+c b_2$
  for each $c\ne0$ have value zero. Adding and regrouping in the two
  perpendicular pairs gives
  $\ell(a_1+b_1)+c\ell(a_2+b_2)=0$, so both values vanish. This covers
  every singular vector supported on one pair and hence sums for which
  the two pair components are singular. Otherwise both pair norms are
  one. Write the coefficients as $(u_i,v_i)$ and
  $d_i=\bar u_i v_i$. Both $d_i$ have trace one, hence are equal or
  conjugate. In the first case group the two $a$ coordinates against the
  two $b$ coordinates. In the second group the $a_1,b_2$ coordinates
  against $b_1,a_2$. In either case these are perpendicular singular
  summands of value zero. This proves the claim.

Applying an element $n(a,c)$ of $P_X$ to $Y$ and $C$ we may now assume
that $C$ is exactly the singular point set of $W$, by nondegeneracy of
$B$ on $W$. The equation required of $c$ is always soluble.

## P6. The stabilizer of the opposite pair

Put $H=P_X\cap P_Y$. The subgroup in $P_X$ preserving $C$ is
$X\rtimes M_0$, since the singular vectors span $W$. Also $H\cap X=1$
by the two-dimensional calculation in P3. We show $|H|=|M_0|$.

The subgroup generated by the root groups in $C$ lies in $H$ and is
transitive on $C$. For nonorthogonal singular directions the two-dimensional
calculation interchanges them. For distinct orthogonal directions extend
to hyperbolic pairs and take the sum of the two partners for an intermediate
singular direction nonorthogonal to both. Such extension follows by solving
for the first partner with its other pairing zero, correcting its norm by
the first vector and continuing in the complement. Thus
$|H|=|C|\,|P_X\cap P_Y\cap P_Z|$ for $Z\in C$. The second factor is the
order of the stabilizer of an ordered nonorthogonal pair of neighbors in
the chart of $P_Z$. By transitivity in P3 it is exactly the same as in the
model, and the first factor is also the same by P4. In the model the
stabilizer of the opposite points $e,f_0$ is $M_0$ and is transitive on
their common neighbors by the same transvections. This proves equality.

Thus $H$ is a complement to $X$ in $X\rtimes M_0$. For $q>2$, $M_0$ has
a central element scaling the two vectors by $s,s^{-1}$,
$1\ne s\in\mathbf F_q^\times$, and fixing $W$ pointwise. It acts on $X$
by $s^2\ne1$. By conjugating $Y$ with an element of $X$, which fixes its
common neighborhood, we can arrange that the lift of this element in $H$
is itself. Its centralizer in $X\rtimes M_0$ is precisely $M_0$, and it
is central in $H$ by projection, so $H=M_0$.

When $q=2$, $H$ is the graph of a homomorphism $M_0\to X$ which kills
all root transvections on $W$ by the preceding paragraph. For the alternating
space these generate the whole group by
[Classical, §4](../../B7/Classical.md). For the hermitian spaces the group
$M_0$ is an image of the full unitary group on $W$, with determinant
corrected by a unique pair scaling since squaring is bijective on the
three-element norm-one group. This unitary group is generated by diagonal
rotations, coordinate swaps in an orthonormal basis, and the transformations
of order three multiplying a unit vector by a primitive cube root and
fixing its perpendicular space. Indeed a unit vector has odd support.
On three supported coordinates, the indicated rotation in the direction
$(1,1,1)$ sends the first coordinate unit vector to one of full support,
whose three entries can be adjusted independently by diagonal rotations.
Reversing reduces support by two. Move the resulting singleton to the
required coordinate and repeat on the remaining columns in the orthogonal
complement. The swaps are transvections in the sums of the two coordinate
vectors, and the other generators have odd order. The homomorphism is
therefore trivial also in this case.

## P7. The point set and the one remaining exchange

The graph has diameter two. For an opposite pair $X,Y$ and any neighbor
of $Y$, the line joining that neighbor to $Y$ contains a common neighbor
of $X,Y$ by P4 applied at $Y$. Hence every vertex within one step of
a distance-two vertex is still within two steps of $X$. Use connectivity
to finish. There are opposite points since in a point chart two neighboring
directions can be nonperpendicular.

Identify the neighbors and $X$ by the chart at $X$, and the opposite
points by
$$
                  gYg^{-1}\longleftrightarrow g\langle f_0\rangle
                   \qquad (g\in P_X).
$$
This is a bijection by the transitivity of P3, the stabilizer equality in
P6 and the flag kernel formula in P2. It is $P_X$-equivariant on the full
point set. We will check that one element $w$ acts as the swap of $e,f_0$
fixing $W$.

Put $t=T_e(1)$. In $\langle X,Y\rangle$ there is a unique $t'\in Y$ such
that $w=t t't$ interchanges $X,Y$. In any common-neighbor chart normalize
a vector $e'$ on the first axis to give the specified transvection $t$ at
parameter one, and its partner $f'$ on the other axis by $B(e',f')=1$.
The elementary two-by-two calculation gives $t'=T_{f'}(1)$ and the asserted
swap on the pair, with identity on its complement. In particular $w$ fixes
all common neighbors. We next prove that for nonzero singular $a\in W$
it carries the point labeled by $e+a$ to the one labeled by $f_0+a$.
This check requires some control of parameters on a shared line.

### P7a. Projection on a common line

For two adjacent points $X,V$, in the chart at $V$ take the action of
its stabilizer on the projective residual space $V^\perp/V$, using the
axis for $V$ in the notation. On the subgroup generated by all root groups
on the line $XV$ this action has image the transvection group induced by
$X$ and is injective on $X$. Thus it gives a projection $\pi_X^V$ of the
subgroup to $X$. Choose the charts by transporting the initial chart by
conjugation. Different choices at $V$ differ by an element of $P_V$,
so the projection is intrinsic and equivariant under conjugation of the
ordered pair. In coordinates, for a vector $x$ on the $X$ axis and $v$
on the $V$ axis as seen at $V$, it sends $T_{x+v}(s)$ to $T_x(s)$.

The same rule holds in the other chart. Write $V=T_a$ in the chart at
$X$ with $a\in W$ nonzero singular. We claim
$$
                 \pi_X^V(T_{e+a}(1))=T_e(1).                          \tag{2}
$$
The left side is nonidentity by its residual direction, and is independent
of $a$ since the special isometries on $W$ are transitive on its nonzero
singular vectors and centralize $X$. For $q=2$ this proves (2). Otherwise
choose $b\in\mathbf F_q\setminus\{0,1\}$. The three transvections of
parameter one in the directions $e+a,e+b a,e+(1+b)a$ multiply to $T_e(1)$:
the mixed coefficients vanish by addition, and so does the sum of the
three squared coefficients. All use the same $V$, hence applying the
projection proves (2). The argument works for any choice of initial
vector $e$ and perpendicular splitting at the chart center, as the
transitivity and the product calculation did not depend on the choice.

### P7b. Exchange on the two neighborhoods

Now take the chart at $V=T_a\in C$. The pair $e',f'$ in that chart is
perpendicular to its central axis. Choose a hyperbolic pair through that
axis perpendicular to both. In the chart at $V$, the involution
$T_{e+a}(1)$ is $T_{e'+a'}(1)$ for some nonzero vector $a'$ of the
central axis. Indeed its direction is on the line $XV$ off both endpoints,
and (2) fixes its coefficient after normalizing the $e'$ coordinate to one.
Also $T_a(1)=T_{a'}(1)$ as group elements, by applying (2) with $V,X$
interchanged: projection to $V$ modulo $X$ in the first chart is the
former, in the second the latter. Consequently the element
$$
                   n(a,0)=T_{e+a}(1)T_e(1)T_a(1)
$$
of the first chart sends the $Y$ axis $f'$ in the second chart to $f'+a'$.
The equality follows by expansion using perpendicularity and characteristic
two. But $w$ sends $e'+a'$ to the same vector. This proves the required
point correspondence, since $n(a,0)Y n(a,0)^{-1}$ is labeled $f_0+a$.

Together with the common neighbors and the endpoints this verifies the
exchange on the closed neighborhood of $X$ and by inversion on that of
$Y$. In particular the neighborhood of $Y$ is exactly the model one.
The bijection preserves adjacency everywhere. It does so at $X,Y$, hence
at every opposite of $X$ by $P_X$-transitivity, and between any two
neighbors of $X$ by P2.

## P8. Uniqueness of the action

In the model graph a graph automorphism fixing both closed neighborhoods
pointwise is the identity. A point outside their union is represented by
$f_0+a+ce$, $c\ne0$, $a\in W$, $c+\bar c=B(a,a)$. Its neighbors in the
first neighborhood determine $a$ by the equations
$B(a,v)+\lambda=0$ for the vectors $v+\lambda e$ with $v\in W$ singular.
Those in the second determine $a/c$ by using the representative with
$e$-coefficient one. Singular vectors span $W$, so if $a\ne0$ this determines
$c$ too. If $a=0$, then $c\in\mathbf F_q^\times$. The point
$f_0+v+ce$ for a fixed nonzero singular $v\in W$ is already fixed, and
among the remaining candidates $f_0+c'e$ it commutes with exactly the one
having $c'=c$. This proves uniqueness. Applying it to the action of $w$
followed by the model swap shows these coincide everywhere.

The images of $P_X,w$ in the permutation group therefore generate exactly
the model action. To check generation on **both** sides, their subgroup
already reaches every opposite of $X$. It reaches a neighbor as well,
by taking an opposite labeled $f_0+a$ with $a$ nonzero singular and
applying the swap. The point stabilizer is transitive on the neighbors.
Thus the generated subgroup is transitive and contains the whole stabilizer,
giving equality in each ambient group. The $G$ action is faithful by
simplicity. The model action is faithful since fixing every singular line
forces scalar action: on a hyperbolic basis compare sums of perpendicular
basis vectors, and for a residual vector $v$ use a singular line represented
by $v+e+c f_0$ with a suitable norm correction. The scalar disappears on
projectivization. This finishes the recognition.

## P9. Indexed output, measured primes and arithmetic

The map sends each element of $G$ to its unique model permutation.
Use the following parameters and exactly the indicated local support and
full ranks, by [LocalRanks, §§1–6](../../B7/LocalRanks.md).

| Model | Tag-2 tuple | Odd primes of local rank three | Full rank there |
|---|---|---|---|
| $\mathrm{Sp}_6(q)$ | $(2,3,2,f)$ | $p\mid q-1$ | 3 |
| $\mathrm{Sp}_8(2)$ | $(2,4,2,1)$ | $3$ | 4 |
| $\mathrm{PSU}_5(q)$ | $(1,4,2,f)$ | $p\mid q+1$, with $25\mid q+1$ required at $5$ | 4 |
| $\mathrm{PSU}_6(2)$ | $(1,5,2,1)$ | $3$ | 4 |

Thus the unbounded symplectic row uses Part I at $f\ge3$, Part II at $f=2$.
The five-dimensional unitary row uses Part I at $f\ge4$, Part II at
$f=1,3$. At $f=2$ the local-rank-three set is empty, contradicting B7.
In particular a prime dividing $q+1$ but excluded by the scalar-kernel
condition is never silently selected.

For the matrix conversion use [Classical, §§1–4](../../B7/Classical.md).
In the unitary case the determinant-one fixed carrier preserves the
antidiagonal hermitian form, taken to the chosen form by the explicit
orthonormalization. In the symplectic case use the **$B$** spin charts.
Their action on the span of exterior insertions, deletions and identity
modulo the last line preserves the alternating form and has scalar kernel.
The terminal parameters give all transvections in the last pair by
squaring; together with the contragredient linear subgroup they generate
the symplectic image. Both comparisons give surjections from the fixed
group onto the given simple model with central kernel. On the derived
group the image is still the full group by perfection, and the kernel is
exactly the center since the image is centerless. Enumerate the resulting
isomorphism on the derived central quotient and invert its label list.
Compose with the permutation map **from** $G$. This supplies the bijection
and product checks of [v2, §3](../../../../releases/cfsg-v2.0.0/cfsg.tex).

All the conditions on a proposed chart are finite tests, including the
whole class intersection by at most $n=|G|$ conjugations. The parameter
bound $q\le n$ follows from $|X|=q$. For the chart proofs there are at most
$(q^2)^8$ vectors, $(q^2)^{64}$ natural matrices, and at most $n$ point
subgroups since their nonidentity sets are disjoint. In the spin conversion
the maximum matrix size is 16. Subgroup masks below $2^n$ suffice on $G$.
Connectedness arguments and orbit generation require at most the number
of vertices or group elements many strict enlargements. The smallest
classical spaces, the field of two elements and the odd scalar lifts were
included explicitly above. Linear systems, simultaneous eigenvectors in U1,
and the lists of point maps are found by finite enumeration. These are
primitive recursive bounds with the finite-list inductions of v2 §§2–4.
Thus this is a paper implication over $I\Sigma_1$. The existence of the
one chart and the validity of the two fusion tests on an arbitrary B7
table remain separate obligations.
