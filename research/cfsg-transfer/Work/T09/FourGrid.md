# Mixed centralizers at rotation order four over a square

## H1. Statement

Use [G1](Grid.md) with $n=(q-\eta)_2/2=4$ and $q$ a square
other than nine. Then $\eta=1$ and the field group has two-part
two. Keep $S\in\operatorname{Syl}_2(D)$ through the grid and
write $L$ for the direct product of the two grid fours. Thus
$V=\langle b,f\rangle\le L$, $v=bf$, $H=C_G(v)$,
$D=C_H(b)$, $X_v=H/O(H)$ and $L$ has order sixteen.

**Theorem.** For each $w\in L-\langle v\rangle$,
$$
                 C_{X_v}(wO(H))\quad\text{is a two-group}.          \tag{1}
$$
This is sufficient for the mixed-point argument of
[T12 09](../T12/09-GridCompletion.md), as explained in H6.
The proof leaves open whether $X_v$ itself must be a two-group
in the nonisolated case. There is no assumption of odd extension
degree or a trivial odd kernel here. We use the order-four
interchange test of [T12 08](../T12/08-Swaps.md) at this parameter.

## H2. The two dihedrals

Use $D_1=S\cap K_b$ and $D_2=S\cap K_f$. Each is dihedral of
order eight and projects isomorphically onto the corresponding
inner dihedral, by [T12 07 §3](../T12/07-ReciprocalGrid.md).
Write $p_i,s_i$ for its generating rotation and the specified
grid reflection. Thus $p_1^2=f,\ p_2^2=b$,
$s_1\in R_f,\ s_2\in R_b$. On the two projective coordinates
we freely identify $b,f$ with their images when nontrivial.
Letters with a single coordinate argument below denote projections.

The two groups $D_1,D_2$ commute. Indeed $s_i$ centralizes
the opposite dihedral by its kernel membership. On the opposite
coordinate each $p_i$ centralizes the inner grid four and has
order at most two. Thus its projection belongs to the product
of that four with $\langle h\rangle$, where $h$ is the signed
field involution of [32 §2](../../HighRank/projective/32-field.md).
Indeed $h$ centralizes the inner dihedral and the projective
centralizer of the four is the four. It follows that $[p_1,p_2]$
projects in each coordinate to at most the half-turn. By joint
injectivity it belongs to $\langle b,f\rangle$. But it belongs
also to $D_1\cap D_2$ since both are normal in $S$, and
$D_1\cap V=\langle f\rangle$, $D_2\cap V=\langle b\rangle$.
Thus the commutator is trivial. Now the intersection of the
dihedrals lies in both their centers, so they give a direct product.

Since the opposite projection of each $p_i$ now centralizes the
whole opposite dihedral, it belongs to $\langle h,z\rangle$ with
$z$ the corresponding half-turn. If it has trivial field part it is
trivial by T12 07 §4 on the reflection $p_i s_i$, or by the argument
in G3. Call $p_i$ linked when its opposite projection has field part.
This describes an abstract direct product inside $S$ even when its
two projective images are not independent.

## H3. The only possible additional commuting labels

Suppose $y\in b^H\cap S$ differs from $b,f$ and write $y'=yv$.
These give another reciprocal grid pair. G2 applies since
$\sqrt q\ge5$. All four cross actions are projective or all four
are field actions. In the first case G3 still excludes an inner
reflection. Its only use of $n\ge8$ can be replaced by the fact
that the derived group of a semilinear centralizer of a projective
involution lies in the projective rotations. To see this, extend
the semilinear actions to the quadratic field over which the two
eigenlines are defined. Record the field automorphism upstairs
and the permutation of those eigenlines. Both target groups are
abelian. A commutator of two lifts is projectively linear and fixes
the two lines separately, hence induces a rotation. Thus $p^2$
in the dihedral test of G3 has image trivial or the marked
half-turn even at $n=4$.

For exterior reflections on both sides,
[E2–E6](Exterior.md) apply as written with $r=u$ in E5. In
particular E2 gives all the independent inner rotations here by
commutation with an exterior reflection, and the two reverse
quarter rotations are supplied the same way. The signed field
generator in E6 has order at most $n/2=2$. This excludes the
projective alternative.

Thus (2) of G2 holds on the four crossings. On each coordinate the
field projection of $y$ has the form $h p_i^{j_i}s_i$ with $j_i$
odd. Indeed the involution label cannot be mixed with determinant,
and a field involution times a rotation or an available inner
reflection would centralize an available inner reflection and
produce a four in the forbidden kernel centralizer. This uses
only the grid reflections and the two half-turns, as in G4.

Both rotations $p_i$ must be linked. If either had trivial opposite
projection all its inner reflections would be available independently,
again contradicting (2) of G2. There is also no determinant in either
projection of $S$. Otherwise the commutator of such an element with
the pure grid reflection on that coordinate belongs to the corresponding
$D_i$ and to the opposite kernel. Its projection is an odd power of
the inner rotation. In fact the signed field action changes an inner
reflection by an even rotation, whereas the odd exponent of a full
projective rotation gives an odd displacement in inner rotation units.
This would give an independent generating rotation, impossible.

Consequently the projections of $S$ lie in the two products of
an inner dihedral with its centralizing field involution. Write
$$
                            W=\langle b,f,y\rangle .
$$
The action of $S$ preserves $W$, fixing $b,f$ and multiplying $y$
by members of $V$, by the group law of the dihedral of order eight.
On the first coordinate $C_S(W)$ has image of order at most eight,
the centralizer of the prescribed reflection in the dihedral times
the field involution. Its projection kernel has order at most two
by G2 (2). Thus
$$
             |S|\le4\cdot16=64,\qquad S=D_1\times D_2.           \tag{2}
$$
In particular $C_S(W)$ has order sixteen. All possible further
conjugates of $b$ in $S$ lie in $yV$. Indeed on each coordinate
the two odd exponents in the field-reflection description differ by
the half-turn, and joint injectivity leaves just this coset.

## H4. A strongly closed eight

The two quarter rotations $p_1,p_2$ normalize $W$, sending $y$
to $yf,yb$ respectively. Their opposite projections centralize
the whole opposite dihedral by H2, hence also the marked field
reflection. The same argument at the pair $y,y'$ supplies
quarter rotations fixing $y,y'$ and sending $b$ to $by,by'$.
Here move a transported grid into a Sylow of $H_y\cap H_{y'}$
through $W$, so H2 applies there too. Thus $N_H(W)$ induces all
of $\operatorname{GL}(W)_v\simeq S_4$ by E2. In particular there
is an involution $g$ interchanging $b,f$ and fixing $y$. Multiply
the product of the last two quarter rotations by $b$ to obtain it,
since their squares multiply to $v$ and they commute.

Put $N_0=N_H(V)$. We have $[N_0:D]=2$. In a Sylow $P$ of $N_0$
through $S$, take the representative of $g$ modulo $O(D)$.
It still interchanges $b,f$ and fixes $y$, since the images of
all three belong to $S$ and $P$ maps isomorphically onto
$N_0/O(D)$. Thus $P$ is the semidirect product of the two
dihedrals in (2) by their interchange. The two dihedrals are
interchanged because their defining component lifts are intrinsic.
We have
$$
                 Z(P)=\langle v\rangle,\qquad Z_2(P)=V .
$$
In fact an interchange cannot centralize $b$ or act trivially
on a single factor modulo $v$, as seen on a reflection. On the
direct product a commutator with any member of just one factor
belongs to that factor, so if in $\langle v\rangle$ it is trivial.
Thus $Z_2(P)$ is precisely the product of the two centers, and
the interchange fixes just $\langle v\rangle$ there.

The characteristicity of $V$ puts $N_H(P)$ in $N_0$. Normalizer
growth now makes $P$ Sylow in $H$. By the interchange exclusion
of T12 08, no member of $b^H$ lies in $P-S$. By H3,
$b^H\cap S\subseteq W$. Since $N_H(W)$ is transitive on
$W-\langle v\rangle$, this proves strong closure of $W$ in $P$
with respect to $H$. The one remaining nonidentity vector $v$
is central in $H$.

## H5. The image of the eight is normal

Apply [T05 local form N1 and N1a](../T05/02-closure.tex) to
this abelian strongly closed group with ambient group $H$ and
quotient $X=X_v=H/O(H)$. Identify $P,W$ with their images there.
For a component $J$ moved by $W$, the group $W\cap J$ is the
elementary group of **all** elements of square one in a Sylow
subgroup $P\cap J$. The acting group $W$ normalizes each component.
A nonsimple moving component can only be a cover of
$\operatorname{Sz}(8)$ with nontrivial central two-group.
Its order has two-part at least $2\cdot8^2=128$, the full order
of $P$. This would force $P\le J$ and every involution of $P$
to belong to $W$, impossible by the noncommuting reflections
of either dihedral factor.

For a simple moving component the group $W\cap J$ has rank at
least two by [T05 Theorem S](../T05/01-statements.tex) as used
in N1a. Two distinct such components commute with trivial
intersection, impossible in rank three. A unique one would be
preserved by $N_X(W)$. Then $W\cap J$ would be an invariant
subspace containing a vector outside $\langle v\rangle$, so
would contain all of $W$ by H4. This would place the central
involution $v$ in a centerless component, impossible.
There are no moving components. Therefore $W\triangleleft X$
by N1.

## H6. The centralizers used in the mixed-point argument

The action on $W$ has image exactly $\operatorname{GL}(W)_v$
by H4. The kernel $C_X(W)$ is a two-group. Indeed it is normal
in $X$, and lies in $C_X(b)$, the image of $D$ by odd lifting.
Since $D/O(D)$ is a two-group, its intersection with the image
of $O(D)$ is the odd core of the kernel, trivial by characteristicity
and $O(X)=1$.

For $w=b,f$ the point stabilizer in the action on $W$ has order
four. For $w\in L-V$ its action on $W$ is a nonidentity involution,
since $s_1,s_2$ change $y$ by the independent factors $f,b$
and fix $V$. Every involution in this order-$24$ group has
two-group centralizer. Indeed on $W/\langle v\rangle$ the image
group is $\operatorname{GL}_2(2)$ with kernel the dual four.
A nonidentity image of an involution has centralizer of order
two there, and a nonidentity element of the kernel has stabilizer
of order two under the dual action. This
proves (1) in the nonisolated case. If H3 has no such $y$,
every commuting conjugate can be placed in $S$ by conjugation
in $D$ and hence is $b$ or $f$. The interchange test and G5
give $X$ itself a two-group.

To apply (1) at a mixed $z$ in T12 09, repeat the result at
the corresponding grid pair by 07 §3. An odd subgroup on the
first or second line of 09 (2) centralizes a pure point as well
as $z$, so its image in $X_z$ is trivial. On the last line
the displacements centralize $ef$ as well as $z$. If $ef\ne z$
use (1) at $w=ef$. Otherwise the displacements already belong
to $B_z$. This proves all mixed-target tests there.

The group and subspace tests here concern finite tables and the
binary four-space $L$. All parameter-dependent field arguments
use at most the quadratic splitting field of G3 and the one
order-two field power in H2. The T05 application uses its finite
strong-closure test and its theorem for arbitrary ambient tables.
With G5 and T12 08 these operations give the argument uniformly
in $I\Sigma_1$.

