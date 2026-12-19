# Linear recognition from a single affine subgroup

## L1. Statement

Let $G$ be a nonabelian simple table of characteristic two type with connected
involution graph. Let $q=2^f$. Take $m=3$ and $q\ge4$, or $m=5,6$ and
$q=2$. Suppose there is **one** subgroup

$$
 P=V\rtimes\mathrm{GL}(V)\le G,\qquad V=\mathbf F_q^m
$$

with its indicated natural action, and $C_G(t)\le P$ for **one** nonzero
translation $t\in V$. Then
$G\cong\mathrm{PSL}_{m+1}(q)$, with the indexed answer at $(0,m,2,f)$
of tag 2. No second parabolic, overlap or braid data, order of $G$, maximality
of $P$, or assumption on fusion of involutions outside $V$ is needed.

The centralizer hypothesis here is equivalently the numerical equality
$|C_G(t)|=|P|/(q^m-1)$. It holds in the indicated models. In a point
stabilizer of projective space take the shears into that point. A nonidentity
shear determines the point by the image of its difference from the identity.
The projective linear group is the special linear group here, as
$\gcd(m+1,q-1)=1$. After fixing the first coordinate vector by scalar
normalization the matrices have first row $(1,b)$ and remaining diagonal
block $M\in\mathrm{GL}_m(q)$. The conjugation action on the shear rows is
$b'\mapsto b'M^{-1}$, the full linear group on the space of rows. This
verifies each hypothesis concerning $P$.

## L2. Two nearby conjugates

Write $A$ for the translation subgroup of $P$ and identify $A$ with $V$.
Then $N_G(A)=P$ and two distinct conjugates of $A$ intersect trivially.
Indeed, $P$ acts transitively on $A^\#$ (nonidentity elements). Centralizers
of all these elements lie in $P$. Thus any conjugator sending one member of
$A^\#$ into $A^\#$ belongs to $P$, after adjusting the target by $P$.

A Sylow 2-subgroup $S$ of $P$ is Sylow in $G$. It contains $A$, so
$Z(S)\le C_P(A)=A$. Its normalizer lies in $P$ by the preceding paragraph.
A larger 2-group through $S$ would enlarge this normalizer by the normalizer
condition, impossible. Thus the class $D=t^G$ meets a Sylow center and its
commuting graph is connected by [T28, N1](../T28/Normalizer.md). The required
condition there holds since $C_G(u)=N_G(\langle u\rangle)$ for every involution
$u$. In particular, whenever two members of $D$ centralize the same involution
they are joined in that involution's centralizer by a path of length at most
three.

Regard conjugates of $A$ as points, with neighbors those distinct points
having a commuting pair of nonidentity elements. This graph is connected by
the graph on $D$, each element of which is in a unique point. It has more
than one point by simplicity. For a neighbor $Y$ of $A$ write
$$
  P_Y=N_G(Y),\qquad B=A\cap P_Y,\qquad X=Y\cap P .
$$
Both $B,X$ are nontrivial, and $[B,X]\le A\cap Y=1$. For each
$x\in X^\#$ and $a\in B^\#$,
$$
 C_A(x)=B,\qquad C_Y(a)=X,                                             \tag{1}
$$
since the centralizer of a nonidentity member of a point normalizes that
point. In particular $B$ is an $\mathbf F_q$-subspace of $A$, the fixed
space of the linear part of $x$.

For $x\in X$ write $x=(u_x,1+J_x)$ in affine coordinates, using composition
of functions with the right factor applied first. For $x\ne1$ its linear
part is nonidentity by $A\cap Y=1$, and
$$
 \ker J_x=B,\qquad J_x^2=0,\quad u_x\in B,\quad \operatorname{im} J_x\le B.
$$
The last three assertions follow by squaring. Thus projection identifies $X$
with an additive subgroup $\mathcal M$ of $\operatorname{Hom}_{\mathbf F_q}(A/B,B)$,
all of whose nonzero maps are injective. Indeed $J_xJ_y=0$ and $J_xu_y=0$.
Evaluation at any nonzero vector in $A/B$ is injective on $\mathcal M$, so
$|X|\le |B|$. Interchanging $A,Y$ gives the opposite inequality. Therefore
$$
       |X|=|B|,\qquad \mathcal M(v)=B\quad(0\ne v\in A/B).             \tag{2}
$$

## L3. A restriction from the centralizer of one affine involution

Put $r=\dim(A/B)$, $b=\dim B=m-r$. We have $1\le r\le b$.
Fix $0\ne J=J_x\in\mathcal M$ and choose a complement to $B$ in $A$.
For a linear $h$ preserving $B$ and commuting with $J$ as an endomorphism of
$A$, if $hu_x-u_x\in\operatorname{im}J$, choose $c$ with
$Jc=hu_x-u_x$. Then $(c,h)$ centralizes $x$. Hence it normalizes $P$ and
$Y$ and thus $X$. Conjugation by $h$ preserves $\mathcal M$.

Suppose $r>1$. If $b>r$, take $h$ equal to the identity on the chosen
complement, and a transvection on $B$ whose difference from the identity has
image in $\operatorname{im}J$ and vanishes on $\operatorname{im}J$.
For example use $w\mapsto w+\ell(w)v$ for $0\ne v\in\operatorname{im}J$
and $\ell\ne0$ annihilating this image. The preceding test applies. For
every $K\in\mathcal M$ the difference $hKh^{-1}-K=(h-1)K$ belongs to
$\mathcal M$ and has rank at most one. Thus it vanishes. This contradicts
(2) since $h$ is nonidentity on $B$.

If $b=r$, the only case left in our ranges is $m=6$, $r=b=3$.
Identify the complement with $B$ by $J$. Every simultaneous change of basis
on $B$ and the complement satisfies the test, since $\operatorname{im}J=B$.
Under the identification, $\mathcal M$ is therefore invariant under linear
conjugation. For an elementary transvection $h$ on the identified space the
difference $hKh^{-1}-K$ has rank at most two, by expanding as
$(h-1)Kh^{-1}+K(h^{-1}-1)$. It again vanishes. Commuting with all elementary
transvections forces a linear endomorphism to be scalar, by comparing the
entries of $KE_{ij}$ and $E_{ij}K$ for $i\ne j$. Scalars contradict (2).
This proves $r=1$.

## L4. All lifts are scalar

Write $B=\ker\phi$, $0\ne\phi\in V^*$. By (2) the elements of $X$ have
the form
$$
 x_v=(f(v),1+v\phi),\qquad v\in B
$$
for an **additive** map $f:B\to B$, where $v\phi$ denotes the outer product.
We do not assume field linearity. For every transvection $h$ of $B$ with
direction $v\ne0$, extend $h$ as the identity on our complement. It commutes
with $v\phi$, and $hf(v)-f(v)=\mu v$ for some $\mu\in\mathbf F_q$.
By L3, $(c,h)$ with $\phi(c)=\mu$ normalizes $X$. Conjugating each $x_w$
gives
$$
                f(hw)=h f(w)+\mu\,h w .                              \tag{3}
$$

For the group generated by elementary transvections on $B$, the assignment
$h\mapsto h^{-1}fh-f$ thus takes values in scalar maps and is an additive
homomorphism. Indeed conjugation by any linear map fixes every scalar map,
so the identity for a product follows by subtraction and addition. Each
elementary transvection is a commutator in this group. Use a third index to
commute $1+aE_{ik}$ and $1+E_{kj}$ when $b\ge3$. When $b=2$ we have
$q\ge4$. The matrix $\operatorname{diag}(s,s^{-1})$ for $s\ne0,1$ is
a product of elementary transvections, by multiplying
$(1+sE_{12})(1+s^{-1}E_{21})(1+sE_{12})$ by the same expression at $1$.
Commuting this diagonal with an upper or lower elementary transvection
multiplies its parameter by $s^{\pm2}-1\ne0$. Thus the homomorphism vanishes.

In particular $f$ commutes with all elementary transvections, hence with
every transvection. For the latter implication use row elimination to
generate the determinant-one group by elementary operations (the same
paired scalings and swaps on coordinate pairs suffice). The transvections
fixing $w\ne0$ have common fixed space exactly $\langle w\rangle$,
since for any vector outside that space one can choose a functional
annihilating $w$ and nonzero there and shear into $w$. Consequently
$f(w)\in\langle w\rangle$. Additivity on independent pairs and then use of
a third vector independent of each of two proportional vectors gives one
scalar $\lambda$ with $f(w)=\lambda w$ throughout. We have proved
$$
          X=X(\lambda,\phi)=
             \{(\lambda v,1+v\phi):v\in\ker\phi\}.                     \tag{4}
$$

## L5. Obtaining the whole point set

The subgroup (4) determines the point $Y$ since any nonidentity element of
it does. It determines the label $[\lambda,\phi]$ up to common nonzero
scalar, by recovering $\ker\phi$ and then using the translation coordinate
for a nonzero $v$. Conversely simultaneous scalar multiplication does not
change the subgroup. The action of $(c,h)\in P$ by conjugation on labels is
$$
          [\lambda,\phi]\longmapsto
           [\lambda+\phi h^{-1}c,\ \phi h^{-1}].
$$
This is transitive on all such labels with $\phi\ne0$. Since $A$ has a
neighbor, we obtain every label. Distinct neighbors $Y,Z$ of $A$ are
neighbors of one another. Choose $v\ne0$ in the intersection of their
two kernel hyperplanes, possible since $m\ge3$. The two elements (4)
with this parameter commute. By transitivity on points every neighborhood
is complete, so a shortest path between distinct vertices has length one.
By connectivity, adjoining $A=[1,0]$ gives all points of the graph and
identifies them with the projective points of $\mathbf F_q\oplus V^*$.

We recover lines by an invariant relation. For three distinct points impose
the existence of nonidentity elements in the three points whose product is
one. This is symmetric because the product of any two is an involution,
so they commute. For $A,Y,Z$ this relation holds exactly when the labels
of $Y,Z$ have proportional functionals. Indeed the members of $Y,Z$ in a
relation commute with the member of $A$, hence belong to $P$. Their
linear parts must be identical, forcing equal kernel hyperplanes. For the
converse take a common functional, then a common $v\ne0$ in (4). The
product is a nonzero translation. Thus the relation picks out projective
lines through $A$. For **any** two points it supplies exactly $q-1$
further points by transitivity.

For $Y,Z$ with independent functionals $\phi,\psi$, every third point
on their ordinary projective line has a representative
$(a\lambda+b\mu,a\phi+b\psi)$ with $ab\ne0$. Choose $v\ne0$ in their
common kernel. Multiply the elements (4) with parameters $av,bv$ at
$Y,Z$ respectively. The result is the element (4) with parameter $v$
at the third point. For proportional functionals write the two labels
with the same functional. The third point $A$ was treated above. Any
other third point is represented by the same combination with $ab\ne0$
and $a+b\ne0$, and the same calculation works. Counting the $q-1$ points
now proves the relation gives exactly collinearity. Thus all of $G$ acts
on this projective space preserving lines.

## L6. Recovering matrices and the certificate

The action is faithful by simplicity and its degree. A nonzero translation
in $A$ fixes every line through $A$ setwise and fixes the whole hyperplane
$\phi(c)=0$ pointwise for its parameter $c\ne0$. Every conjugate thus has
a center and a pointwise fixed hyperplane through that center, and preserves
each line through the center. Here hyperplanes map to hyperplanes since
spans are obtained by successively joining points by lines, and a hyperplane
is a maximal proper span.

Such a permutation preserving lines is a linear transvection if nonidentity.
Choose coordinates with the center $[1,0]$ and the hyperplane given by a
linear equation $\ell(\phi)=0$ on the remaining coordinates. In the affine
chart $\ell(\phi)=1$ it has the form
$(\lambda,\phi)\mapsto(\lambda+c(\lambda,\phi),\phi)$.
For two chart points with different second coordinates, the line through
them meets the fixed hyperplane at their projective difference. The
difference of the second coordinates is unchanged and nonzero, so equality
of the projective differences forces equality of the increments. A third
point deals with equal second coordinates. Thus the increment is constant
and the transformation is induced by the linear shear adding that constant
times $\ell(\phi)$ to the first coordinate.

The conjugates of $A$ generate $G$ by simplicity. We conclude that its
image lies in $\mathrm{PGL}_{m+1}(q)$. On the other hand the displayed
label action of $P$ gives the whole projective point stabilizer, by
normalizing the first diagonal entry to one and varying $c,h$. Transitivity
therefore gives equality. As noted in L1, projective linear, projective
special linear and special linear agree here.

Use [Classical, §§1–2](../../B7/Classical.md) on the untwisted $A$ row.
Specifically the integral determinant equation descends to the carrier,
and elementary adjacent operations, their opposites and commutators
give the full finite special linear group by elimination. It is perfect
by elementary commutators and its center is trivial by the scalar test and
$\gcd(m+1,q-1)=1$. Thus the required derived central quotient is the same
group. Match each permutation of the action with its unique determinant-one
matrix and then the corresponding quotient label. This constructs the
multiplication-preserving list **from** $G$ at tag 2. The indices are allowed
since $m=3$ uses $q\ge4$, and $m=5,6$ here use $q=2$.

## L7. Internal bounds and branch consequences

All statements use finite tables. Subgroups are masks below $2^n$,
$n=|G|$. Sylow choices, conjugation, normalizers, generation and simple
paths use the finite tests of [v2, §§2–4](../../../../releases/cfsg-v2.0.0/cfsg.tex).
For a path bound one may take $n$ points, since the points partition a
conjugacy class into nonempty sets. In the model search $q^m\le n$ already
by $A$. All linear and additive maps can be found by listing their values,
all vector spaces have dimension at most seven, and field isomorphisms are
obtained by matching a root of the chosen defining polynomial. A basis
change, the choice of a complement and elimination take bounded row or
tuple searches. Projective point permutations and matrix-to-label comparisons
are finite lists, using at most $q^{(m+1)^2}$ matrices. These bounds and
induction on finite lists give a uniform $I\Sigma_1$ argument, with no
search for words in an abstract presentation.

For $m=3$ a rank-three elementary subgroup at an odd prime requires
$p\mid q-1$ by the character dimension bound in
[LocalRanks, §§1–2](../../B7/LocalRanks.md). The determinant-one diagonal
subgroup then realizes rank three in a 2-local. The full rank is three.
For $m=5,6$ over the binary field only $p=3$ works and the full rank is
three, attained locally on three rotating binary planes by the same source.
The $m=3$ case at $q=4$ and both binary cases therefore lie in Part II,
and $m=3$ at $q\ge8$ in Part I. In each case the selected graphs must be
connected by [ModelCores, §1](../../B7/ModelCores.md). The argument here
does not assert that B7 supplies $P$ or the centralizer equality.
