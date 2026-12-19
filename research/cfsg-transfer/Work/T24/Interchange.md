# The two end subgroups cannot be interchanged

## I1. Hypotheses

Continue [Affine, A1–A6](Affine.md) in the irreducible case of A6.
We prove a contradiction using characteristic two type. Write
$l=m+1=d+2$, so $l=4$ with $q\ge4$, or $l=6,7$ with $q=2$.
The group $P=N_G(A)$ is the affine group on $A=k^m$ with $k=\mathbf F_q$.
At $t\in A^\#$ the two end groups $A,B$ of A1 are interchanged in
$H=C_G(t)$, whose index over $C_P(t)$ is two. At an arbitrary
$v\in A^\#$ the second group is
$$
         B_v=\{(c v,1+v\phi):c\in k,\ \phi\in A^*,\ \phi(v)=0\}
              \ \le P,\qquad A\cap B_v=k v .
$$
Indeed this is the conjugate under $P$ of the end group at $t$.
It depends just on the line $kv$. Every member of $t^G$ lies in exactly
two conjugates of $A$, by transitivity of $P$ on $A^\#$ and orbit
stabilizer in its centralizer.

Form the graph on conjugates of $A$ joining those meeting nontrivially.
The neighbors of $A$ are exactly the $B_v$, indexed by the lines of $A$.
Any two different ones intersect trivially by the image direction of
their shears and the translation lines. Put $P_Y=N_G(Y)$ for any vertex
$Y$. The neighbor groups of $Y$ all lie in $P_Y$ as subgroups.
These assertions use no connectedness assumption on this new graph.

## I2. Agreement on an edge

For adjacent $A,B$, put $X=A\cap B$ and $Q=AB$. Their joint stabilizer
is in either affine chart the stabilizer of the line $X$, with flag
kernel $Q$. In the chart at $A$ it is
$$
                P_A\cap P_B=Q\rtimes D,\qquad
                       D=k^\times\times\mathrm{GL}_d(k),
$$
using block diagonal linear changes on $X$ and a complement. The
description in the other chart gives another complement. The two
are conjugate by $Q$.

Here is the complement argument. Modulo $X$, the two complements
differ by a cocycle of $D$ on $Q/X$, with its two summands the natural
and the dual module, one scaled by the first coordinate of $D$.
If $q>2$ choose a scalar $s\ne1$ on the $d$-space and scalar one
on $X$. Both its differences from the identity on the two summands
are invertible. On an additive module a cocycle $b_{gh}=b_g+g b_h$
is a coboundary in this situation. Subtract a coboundary to remove
the value at this central scalar, then commute it past every element.
For $q=2$, $d\ge4$, every cocycle on the natural module is a coboundary
as well. For $r_{ij}=1+e_i e_j^*$ its value $b_{ij}$ has zero $j$
entry by squaring. For $h\ne i,j$ take a fourth index $k$.
Commuting $r_{ij},r_{kh}$ gives
$(b_{ij})_h e_k=(b_{kh})_j e_i$, so $b_{ij}=c_{ij}e_i$.
The equation $r_{ij}r_{jk}=r_{ik}r_{jk}r_{ij}$ gives
$c_{jk}=c_{ik}$. This is the coboundary of the vector with these
common entries at the source indices. The dual follows by inverse
transpose. Elementary changes generate by elimination. Thus we can
align the complements modulo $X$. On the remaining central subgroup
$X$ of $Q$ use the first-coordinate scalar of $D$ when $q>2$,
and use perfection of $\mathrm{GL}_d(2)$ by elementary commutators
otherwise. This proves the assertion.

Now take two distinct neighbors $A,Y$ of $B$. In the chart at $B$
let the two directions be $t,s\in B$ respectively. Then
$$
            Y\cap P_A=\{(c s,1+s\phi):\phi(t)=\phi(s)=0\},             \tag{1}
$$
since stabilizing the line of $t$ requires this condition. Each
nonidentity member of (1) is a **pure affine transvection** in the
chart at $A$. Here this means that the linear difference has rank one
and the affine transformation has a fixed point, or equivalently its
translation lies in the image of that difference.

For $\phi=0$ the element belongs to $B\setminus X$, giving the claim
by I1. Otherwise conjugate by a translation of $B$ to remove $c$,
then take a complement to $kt$ in $B$ containing $s$. The linear
transvection fixes $kt$ pointwise and preserves this complement,
so belongs to the block diagonal complement in that chart.
By the argument above it is conjugate inside $P_A\cap P_B$ into
the block diagonal complement at $A$. There it fixes $X$ pointwise
and acts by a transvection on $A/X$. Indeed the actions on $A/X$
and $B/X$ are dual by the commutator pairing into $X$. Even without
a field identification between charts, composing that pairing with
a nonzero binary functional on $X$ gives a perfect binary pairing
by A1. Thus the binary ranks of the two differences agree, giving
rank one over $k$ on the other side. This proves purity without
postulating compatibility of the affine coordinates.

## I3. A projective incidence graph on one component

Write
$$
                D_0=(q^m-1)/(q-1),\qquad D_1=(q^{m-1}-1)/(q-1).
$$
For $A,Y$ as in I2 each nonzero member of (1) is contained in one
neighbor $B_v$ of $A$ by purity, using its image direction. This
neighbor is also adjacent to $Y$ since $Y$ is not a neighbor of $A$.
Conversely every such common neighbor contributes its full intersection
line with $Y$. By (1) there are exactly $D_1$ common neighbors. They
are indexed by a hyperplane in $A$. Indeed if $B_v$ is common then
$v\in P_Y$ since $B_v\le P_Y$. Conversely $A\cap P_Y$ is a hyperplane
in $A$, since its members are exactly the elements fixing $s$ in the
chart at $B$. This follows by preserving $ks$ and the fact that these
are 2-elements. On $A$ this is the fixed group of conjugation by $s$,
a linear transvection since $s\in B\setminus X$. Counting its lines
gives equality with the indicated common neighbors.

Equality or having a common neighbor is an equivalence relation.
Two hyperplanes of $A$ intersect in a nonzero vector since $m\ge3$,
so any two vertices related to $A$ have a common neighbor. There are
no triangles by I1. In the connected component of $A$ the equivalence
classes therefore give two parts, alternating at each step of a path.
There are
$$
                  1+D_0(D_0-1)/D_1=1+qD_0
$$
vertices in each part, by counting two-step paths without backtracking.

Identify the part of $A$ with the points of the projective space
of $k\oplus A^*$. Label $A$ by $[1,0]$. For every other vertex
$Y$ of this part we have in the chart at $A$
$$
            Y\cap P_A=\{(\lambda v,1+v\psi):v\in\ker\psi\},\qquad
                           0\ne\psi\in A^* .                           \tag{2}
$$
Indeed all nonidentity elements are pure transvections by I2.
Their linear images have the $D_1$ different directions proved above,
and projection is injective since $Y\cap A=1$. The linear differences
multiply pairwise to zero. For two distinct directions this follows by
commuting the linear parts, since the two products have disjoint image
lines. For equal directions it follows by square zero and the common
line. The differences thus add. Two such maps with different directions
must have proportional functionals, or their sum has rank two.
Using a third element with a different direction when needed gives
one common functional $\psi$. Each direction belongs to its kernel,
and order gives all the maps in (2). The translation parameter is
additive in $v$, since all values lie on the respective image lines
and the shears fix the kernel. Such an additive map is a single scalar
by comparison on independent vectors and their sums. This proves (2).
The label $[\lambda,\psi]$ is well defined and distinct for different
$Y$ by the disjointness within a part. Counting proves bijectivity.

Every $B_v$ corresponds to the hyperplane $\psi(v)=0$ by (2), including
the point $A$. On these labels $P_A$ acts as the whole projective point
stabilizer, faithfully. Explicitly $(c,h)$ sends the label in (2) to
$[\lambda+\psi h^{-1}(c),\psi h^{-1}]$ by conjugation. The component
stabilizer $M$ in $G$ is transitive on its vertices, since a transporter
in $G$ between vertices of this component preserves the component.
Write $M^+$ for its subgroup preserving the two parts. It is transitive
on each, contains $P_A$, and has index two.

Each element of $M^+$ preserves projective lines. Indeed the intrinsic
triple relation of [Linear, L5](Linear.md) still works on this part.
If three nonidentity involutions from three different point groups
multiply to one then they commute. When one lies in $A$, each other
one normalizes $A$. It preserves the two parts since it belongs to
its own point group, and it permutes the two vertices containing the
first involution, so fixes both. Thus (2) applies exactly as in L5.
For triples through $A$ the condition is proportionality of functionals,
giving $q-1$ possible third points on each pair by transitivity.
For a line through two labels not equal to $A$ the product with
parameters $av,bv$ at those labels for $v$ in the common kernel
gives the third label by the same calculation, treating $A$ separately.
Hence all projective lines are obtained.

Now the point groups act by transvections with their prescribed centers
by the fixed-hyperplane argument of [L6](Linear.md). Each group has
order $q^m$, so gives **all** transvections at that center with identity.
They generate $\mathrm{PGL}_l(q)=\mathrm{PSL}_l(q)$ by elimination
and $\gcd(l,q-1)=1$. The action is faithful since $P_A$ already acts
faithfully. The group order from point transitivity and the stabilizer
order is the projective order, proving $M^+=\mathrm{PGL}_l(q)$.
Every opposite-part vertex now gives a hyperplane by transitivity
from the $B_v$. They are distinct since different ones have only $D_1$
common neighbors, and their number is the number of hyperplanes. Thus
the component is the ordinary incidence graph.

## I4. The extra coset and the ambient Sylow order

Composition of an element of $M\setminus M^+$ with ordinary point
hyperplane duality is a collineation. We recall why it is semilinear.
By composing with a projective transformation, fix the basis points
and the point of all ones, since a projective frame maps to a frame
by preservation of spans. Intersecting spans also fixes the sums of any
two basis vectors as points. In the affine chart with first coordinate
one, parallel lines map to parallel lines and coordinate directions
are fixed. Thus each coordinate transforms by its own permutation
of $k$ fixing zero and one. Lines in directions that are sums of two
coordinate vectors make these functions equal. The line of slope one
with intercept $b$ gives $f(x+b)=f(x)+f(b)$ for their common function.
Lines through zero of slope $a$ give $f(ax)=f(a)f(x)$. This proves the
claim on the affine chart and hence on its directions as well.

Consequently the outer coset consists of the correlations with one
field automorphism $\sigma$, whose square is identity since the square
of the coset belongs to $M^+$. A projective map inducing just a field
automorphism after fixing the frame is identity, so this condition is
on $\sigma$ itself. Every such correlation occurs since $M^+$ is full.
It acts on $M^+$ by inverse transpose after $\sigma$ and a linear
conjugation. Its involutions correspond to nonsingular matrices of
forms with $J^{\sigma,t}=\lambda J$, where $t$ in this superscript
means transpose. For $\sigma=1$ this gives symmetric forms since
$\lambda^2=1$. Otherwise scale to a hermitian form since
$\lambda^\sigma\lambda=1$ and the image of $s\mapsto s^\sigma/s$
is the norm-one group by cyclicity. The centralizer in $M^+$ is the
projective group of isometries. A similitude can be scaled to an
isometry by bijectivity of squaring or by surjectivity of norm.

Choose an outer involution $b$ as follows and put $J_b=C_{M^+}(b)$.
The entries give the largest possible 2-part of the inner centralizer
of any outer involution.

| Case | Choice | $J_b$ | $\lvert J_b\rvert_2$ |
|---|---|---|---|
| $l$ even, $\sigma=1$ | alternating | $\mathrm{Sp}_l(q)$ | $q^{l^2/4}$ |
| $l=7$ | symmetric nonalternating | $\mathrm{Sp}_6(2)$ | $2^9$ |
| $\sigma\ne1$, $l=4$, $q=q_0^2$ | hermitian | $\mathrm{SU}_4(q_0)$ | $q^3$ |

For the last line $k^\sigma$ has order $q_0$ by the finite field
automorphism description. Projective unitary and special unitary agree
because $q_0+1$ is odd and fourth powers on these scalars are bijective.
The alternating order follows by counting hyperbolic pairs. For the
unitary order in dimension four the exact formula needed here is
$q_0^6(q_0^2-1)(q_0^3+1)(q_0^4-1)$. To see it let $u_j$ count unit
vectors in an orthonormal basis of length $j$. Separating the last
coordinate using its possible norms gives
$u_j=(q_0+1)q_0^{2j-2}-q_0u_{j-1}$ with $u_0=0$,
so $u_j=q_0^{j-1}(q_0^j-(-1)^j)$. Multiply the four counts and
divide by $q_0+1$ for determinant.

For a symmetric nonalternating form $F$ let $z$ be its distinguished
vector with $F(z,x)^2=F(x,x)$. If $z$ is nonsingular it has norm one
and the complement is alternating nondegenerate, so $l$ is odd.
Otherwise $z^\perp/\langle z\rangle$ is alternating nondegenerate
and $l$ is even. The isometry group fixes $z$ and in this latter
case its kernel on the quotient has order at most $q^{l-1}$.
Choose a partner to $z$ and an alternating complement to the pair.
The image of the partner differs from itself by a vector of $z^\perp$
and fixes the remaining shear parameters by the pairings. The bound
$q^{l-1}q^{(l-2)^2/4}=q^{l^2/4}$ follows. In every line $O_2(J_b)=1$
by the fixed-vector argument in the natural representation. For the
unitary case use transitivity on nonzero singular vectors and the
fact that the difference under some transvection of any nonzero
vector is a nonzero singular vector, as in
[UnitaryCentral, C2](UnitaryCentral.md).

The subgroup $M$ contains a Sylow 2-subgroup of $G$. Indeed take a
Sylow 2-subgroup $S^*$ of $M$ containing $S$ of A1. Its center
centralizes $A,B$ and so lies in $X$, since each end centralizes
only itself in $G$. Every nonidentity element of $X$ has exactly
the two incident vertices $A,B$. Thus $N_G(S^*)$ stabilizes this
pair and lies in $M$, proving the claim by the normalizer condition.
In particular
$$
                             |G|_2=2q^{l(l-1)/2}.                      \tag{3}
$$

## I5. A forbidden conjugate of the correlation

Choose a Sylow 2-subgroup of $C_G(b)$ and conjugate it into $S^*$.
Call the corresponding conjugate of $b$ by the name $v$. Thus
$C_M(v)$ contains a Sylow 2-subgroup of $C_G(v)$ and
$$
        R=O_2(C_G(v))\le O_2(C_M(v)),\qquad C_{C_G(v)}(R)\le R.        \tag{4}
$$
If $v$ is outer in $M$, the maximality in I4 gives
$|C_G(b)|_2\le 2|J_b|_2=|C_M(b)|_2$. Therefore (4) also holds
at $b$. But $C_M(b)=J_b\times\langle b\rangle$ with trivial
2-core on the first factor, contradicting self-centralization.

We may thus take $v\in M^+$. Use the unique determinant-one matrix.
It is $1+N$ with $N^2=0$ and positive rank $r$ of $N$.
For $r=1$ the element is a transvection in the projective chart,
so a conjugate of $t$. Its whole centralizer has order
$2|Q|\,|\mathrm{GL}_d(q)|$ by I1. The order of $J_b$ does not
divide this. In dimension four the odd parts of the symplectic
and unitary orders exceed that of $\mathrm{GL}_2(q)$ by factors
$(q+1)(q^2+1)$ and $q_0^3+1$, respectively. In the two binary
dimensions $\mathrm{Sp}_6(2)$ has 3-part $3^4$ whereas both
$\mathrm{GL}_4(2)$ and $\mathrm{GL}_5(2)$ have 3-part $3^2$.
This contradicts conjugacy to $b$.

For $r\ge2$ we will use the bound
$$
                             |R|\, |J_b|_2\le |G|_2.                 \tag{5}
$$
Indeed a conjugate of $J_b$ lies in $C_G(v)$ and intersects its
normal 2-core trivially since $O_2(J_b)=1$. Take its Sylow
2-subgroup and multiply by $R$.

Write $s=l-2r$. In the basis with successive blocks of sizes $r,s,r$
put the only nonzero block of $N$ at the top right, equal to $I_r$.
By multiplication the centralizer in $M^+$ consists of block upper
triangular matrices with diagonal $D,E,D$ modulo scalars. Use
$\mathrm{GL}_0=1$ when $s=0$. Its 2-core $U$ is the unitriangular
block kernel and
$$
 |U|=q^{r^2+2rs},\qquad
 C_{M^+}(v)/U=(\mathrm{GL}_r(q)\times \mathrm{GL}_s(q))/\text{scalars},
$$
where scalars are simultaneous. For the 2-core statement the quotient
by the full diagonal scalar groups maps to the two projective groups,
each with trivial 2-core. This follows by lifting a normal 2-subgroup
to the unique Sylow 2-subgroup of its inverse image under the central
odd kernel, then using the linear fixed-vector test. The remaining
scalar quotient is odd. For $s>0$ the center $Z$ of $U$ consists
of the arbitrary $r$-square top right block, by the commutators of
the two neighboring blocks. For $s=0$ use $Z=U$. We have
$R_0=R\cap M^+\le U$ by (4).

An outer element centralizing $v$ is given by inverse transpose
after $\sigma$ and exchange of the first and last blocks. All the
others differ by $C_{M^+}(v)$. Thus on the two linear factors the
outer action is inverse transpose after $\sigma$ up to inner
conjugation. On $Z$ it is
$$
                              Y\longmapsto D Y^{\sigma,t} D^{-1}
$$
for some $D$, and on $U/Z$ it exchanges the two off-diagonal blocks.
If $R$ contains such an outer element, its action on the quotient
$C_{M^+}(v)/U$ must be trivial, since its commutators there before
factoring belong to $R_0$. This is impossible on a
$\mathrm{GL}_3(2)$ factor. The natural and dual modules are inequivalent,
as the stabilizer of a nonzero vector fixes no nonzero functional.
It is also impossible on $\mathrm{PGL}_2(q)$ with nontrivial $\sigma$.
Use the invariant $\operatorname{tr}^2/\det$, unchanged by inverse
transpose, projective scaling and conjugation. Matrices of determinant
one and arbitrary trace, for example companion matrices, give all
values, not all fixed by $\sigma$.

Suppose first $R=R_0$. Then $Z\le R$ by (4). For $s>0$ the image
of $R$ in $U/Z$ is nonzero, since otherwise $U$ centralizes $R$.
The two blocks there are irreducible under the two linear factors
in the binary cases. For example left and right elementary differences
from a matrix with a nonzero entry give a matrix unit, and its
translates span. When a factor has dimension one use just the other
factor. So this image has dimension at least $rs$. For $l=7$ one
factor has dimension three. The two blocks are inequivalent, since
restriction to this factor gives sums of natural modules in one block
and duals in the other. The image is also invariant under the
outer exchange, so both projections are onto and inequivalence gives
the whole $U/Z$.

Suppose instead $R>R_0$. The only possibilities left by the factor
test are $l=4,r=2,\sigma=1$ or $l=6,r=2$. The fixed group on $Z$
of an outer element in $R$ has order $q^3$. Indeed the square of
the action is identity on $Z$ since $R_0\le U$. Thus
$D(D^t)^{-1}$ is scalar, forcing $D$ symmetric by transposing twice
in characteristic two. The fixed equation is that $YD$ be symmetric.
This fixed group centralizes all of $R$ and lies in $R_0$ by (4).
If $s>0$, commutators of the outer element with $U$ also give
dimension at least $rs$ in the image of $R_0$ on $U/Z$, by the
exchange of the blocks.

Substituting these bounds gives the following contradictions to (5).

| $l,r$ | Lower bound on $\lvert R\rvert$ | $\lvert J_b\rvert_2$ | $\lvert G\rvert_2$ |
|---|---:|---:|---:|
| $4,2$, $\sigma=1$ | $2q^3$ | $q^4$ | $2q^6$ |
| $4,2$, $\sigma\ne1$ | $q^4$ | $q^3$ | $2q^6$ |
| $6,2$ | $2^8$ | $2^9$ | $2^{16}$ |
| $6,3$ | $2^9$ | $2^9$ | $2^{16}$ |
| $7,2$ | $2^{16}$ | $2^9$ | $2^{22}$ |
| $7,3$ | $2^{15}$ | $2^9$ | $2^{22}$ |

For the first line $q^4\ge2q^3$ when $R=R_0$. For $6,2$ the lower
bound comes from $4+4$ dimensions if $R=R_0$ and $3+4+1$ otherwise.
In every case the product exceeds the displayed 2-part of $G$.
This completes the contradiction.

All component and Sylow choices in I1–I5 use masks in $G$ and orbits
of size at most $|G|$. Matrices have sizes at most seven over the
given field. Testing incidence, fitting semilinear maps and counting
centralizers use bounded operations on the same lists as
[Linear, L7](Linear.md). In particular we never assumed the full
component was invariant in $G$, or that a Sylow subgroup of a proper
subgroup was automatically Sylow in $G$. This proves the exclusion
over $I\Sigma_1$.
