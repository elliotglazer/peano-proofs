# A four in the centralizer of an even projective line

## 1. Entry and fixed subgroups

Let $G$ be finite nonabelian simple and $L$ a standard
component with $r_2(C_G(L))\ge2$ and
$L/Z(L)\cong\operatorname{PSL}_2(q)$, $q=2^f\ge8$.
For $q=4$ see the [separate five-letter argument](SmallFive.md).
Use the points of [Four](Four.md), so $L_i$ are the
conjugates, $C_i=C_G(L_i)$ and $N_i=N_G(L_i)$. An
involution in $C_i$ is attached to $i$. Its unique
attachment is preserved by its centralizer.

First $L$ has trivial center. For any odd prime the
Sylow subgroup of the quotient is cyclic, by the two
tori of orders $q-1,q+1$ and $|\operatorname{SL}_2(q)|
=q(q-1)(q+1)$. Its central preimage has abelian Sylow
group, so transfer from the perfect cover kills the
corresponding part of the center. At two the Sylow
group of the quotient is the additive group of the
field. Commutators of two lifts give an alternating
binary bilinear pairing with image generating the
derived subgroup of the lifted Sylow group. They
have order at most two by centrality and the exponent
of the quotient. Transfer places the full central
two-part in this derived subgroup. Multiplication
by all nonzero field elements preserves the pairing,
since the normalizer on the projective line induces
these maps and their lifts preserve the unique
Sylow group above the translations.

A nonzero pairing composed with a suitable binary
linear functional and included in $\mathbb F_q$
is represented uniquely by
$$
             \sum_{0\le i,j<f} c_{ij}x^{2^i} y^{2^j}.
$$
Indeed the univariate linearized polynomials are
distinct by the root bound and give every binary
linear map by counting. Apply this in both variables.
Alternation kills the diagonal coefficients, by symmetry
and evaluation at $x=y$. For distinct $i,j$ invariance
requires $q-1\mid 2^i+2^j$, whereas
$2^{f-1}+2^{f-2}<q-1$ for $f\ge3$. This proves the
claim by the two transfer facts in
[Quaternion §1](../../B5/Quaternion.md).

We recall elementary line facts to fix the action
conventions. Write $S=\operatorname{SL}_2(q)$, identical
with the projective group. The Sylow two-groups
are exactly the $q+1$ full translation groups, each
fixing one projective point and equal to its own
centralizer. The stabilizer of the point is the
translation group by the nonzero scalars. Distinct
full translation groups generate $S$ by conjugating
their points to infinity and zero and using row
reduction. The involutions are the nonzero translations
in these groups, each in just one. They are conjugate.

The automorphism group is the projective semilinear
group. For an elementary verification use the faithful
conjugation action on the Sylow groups. An automorphism
induces a permutation normalizing the projective action.
If that permutation is the identity then the automorphism
is trivial by faithfulness of the projective action.
Adjust the permutation by a projectivity to fix infinity,
zero and one. It now normalizes both the translations
and the multipliers, so is additive and multiplicative by
evaluating at zero and one respectively. Thus it is a
field power. The comparison uses only that every
determinant is a square.

A four $U\le C_i\cap N_j$, $i\ne j$, exists by
Four, Theorem F, and for every such four we have
$$
 U\hookrightarrow\operatorname{Aut}(L_j),\qquad
 M_j=L_j\cap N_i<L_j,\qquad C_{L_j}(u)\le M_j
                                      \quad(u\in U^\#).        \tag{1}
$$
Properness follows from Four §5 since the outer
order $f$ is smaller than $|S|$. The same proof
of properness works if just one involution
$u\in C_i\cap N_j$ is known. If $L_j\le N_i$
then $L_j$ acts on $L_i$ by the full inner group
by noncommutation and the outer order bound.
The involution $u$ fixes some involution of $C_j$
by parity. That fixed involution lies in $N_i$
and centralizes $L_j$, hence centralizes $L_i$,
contrary to odd intersection.

The action of $U$ on $L_j$ consists of translations
in a single Sylow group $P_j$. To prove this suppose
one element acts by a nontrivial field part. It acts
as the coordinate involution for $q=r^2$ after
a projective change of coordinates. Indeed if a lift
on the natural two-space has square a scalar, that
scalar is in the fixed field. Rescale by the norm
to obtain a semilinear involution $b$. The vectors
$x+b(x)$ span the whole two-space over the large
field. Otherwise a nonzero linear functional kills
them all, and replacing $x$ by $c x$ with $c^r\ne c$
shows it kills every $x$. A fixed basis therefore
exists. The other nonidentity element of $U$ in
the field kernel is now a translation over $\mathbb F_r$
after a subfield projectivity. Its full translation
centralizer and the subfield group fixed by the
field involution generate $S$, contradicting (1).
Consequently $U$ is inner, proving the assertion.
In particular $P_j\le M_j$ and
$$
           P_j\le M_j\le N_{L_j}(P_j)=P_j\rtimes
                                      \mathbb F_q^\times .     \tag{2}
$$
Indeed $M_j$ contains no second full translation
group. This also proves uniqueness of $P_j$ for
the pair.

We will use the elementary bound
$$
              r_2(\operatorname{Aut}(S))=f .                  \tag{3}
$$
An elementary abelian group with nontrivial field
image has at most $2\sqrt q$ elements by the
fixed-basis argument, since the field image has
order two and its kernel lies in the subfield group.
For $q\ge8$ this is strictly less than $q$. Thus
equality requires a full translation group.

## 2. When one translation is attached

Suppose an involution of $L_i$ is attached. Then
every involution of every $L_i$ is attached by
conjugacy. Write $i\to j$ if $L_i\cap C_j$
contains an involution, necessarily $i\ne j$.
For such a pair we have $C_i\le N_j$. Indeed
$C_i$ centralizes the indicated involution.
Thus (1)–(2) apply to $M_j$. They also apply
in the reverse direction as far as (2) is
concerned, since $C_j\cap N_i$ contains the
given involution in $L_i$, and its centralizer
in $L_i$ is a full Sylow subgroup $P_i$.
In particular $P_i,P_j$ are each normal in
$N_i\cap N_j$.

Write $s=|P_i\cap C_j|$. It is independent
of the arc by transitivity of $L_i$ on its
involutions and conjugacy of the points.
For a fixed Sylow group $P_i$ its nonidentity
elements partition into the nonidentity parts
of $(q-1)/(s-1)$ subgroups $P_i\cap C_j$,
one per attachment occurring there. Two
distinct Sylow groups cannot have elements
with the same attachment, by properness of
$M_i$ and generation by the two full translation
groups. Thus the total outdegree is
$$
               \frac{q^2-1}{s-1},\qquad |M_i|=q(s-1).          \tag{4}
$$
For the latter count $L_i$ is transitive on
these attachments with stabilizer $M_i$.
By point transitivity the indegree is the
same as the outdegree.

We first show $s\ge4$. More generally if $s<q$
then every elementary abelian two-subgroup $U$
of $C_i$ has order at most $s$. Work in the
elementary group $P_i\times U$. It belongs to
$N_j$ for each of the $(q-1)/(s-1)$ attachments
$j$ on $P_i$. By (3) its kernel there, namely
$$
                  (P_i\times U)\cap C_j ,
$$
has order at least $|U|$ and intersects $P_i$
in order $s$. The projection of that kernel to
$U$ is the same subgroup for all these attachments,
since the scalars in $L_i$ permute them transitively
and centralize $U$. For any nonzero member of
the projection the fiber in $P_i\times U$ would
therefore contain $(q-1)/(s-1)$ disjoint sets
of size $s$, by unique attachment. This exceeds
$q$ when $s<q$. Thus the projection is trivial
and $|U|\le s$. As the rank is at least two
this gives $s\ge4$ in all cases.

In fact $j\to i$. Otherwise $L_j\cap C_i$ is
an odd normal subgroup of $M_j$. It centralizes
$P_j$ by (2), hence is trivial. Consequently
$M_j$ acts faithfully on $L_i$ and its subgroup
$P_j$ acts as the full translation group $P_i$
by (3) and normalization of $P_i$. Here a full
translation group normalizing another one must
coincide with it. Now $M_j$ centralizes $P_i\cap C_j$
pointwise. Any element of $M_j-P_j$ acts without
fixed points on $P_j^\#$ by (2), so cannot
centralize a nonidentity member of $P_i$ in
its faithful action just obtained. Thus $M_j=P_j$.
The orbit of $i$ under $L_j$ would give $q^2-1$
incoming arcs at $j$, contrary to (4).
This proves reciprocity.

## 3. A parity restriction on subspaces

Along an arc the subgroup
$$
                       V_j=P_i\cap C_j
$$
consists exactly of all the involutions of $C_j$
together with one. To check this, every involution
of $C_j$ lies in a four there. For a noncentral
involution of a Sylow group take a central involution,
and for a central one use that the rank is at least
two. By reciprocity $C_j\le N_i$, so each such
four acts as translations in $P_i$ by (1)–(2).
It centralizes $V_j$ pointwise. When $s<q$ use
the rank bound in §2. When $s=q$ the same bound
holds by (3) since $C_j$ acts with odd kernel
on $L_i$. Thus no involution of $C_j$ lies
outside $V_j$. In particular $V_j$ is intrinsic,
and $N_j=N_G(V_j)$ by attachment. The same
applies at each point.

Fix $P_i$ and a neighbor $j$ with $V_j\le P_i$.
We have
$$
        P_i=V_j\times (P_i\cap P_j),\qquad
        P_j=V_i\times (P_i\cap P_j).                           \tag{5}
$$
Indeed every nonzero member of $P_i$ belongs
to some $V_k\le P_i$. For $k\ne j$ that entire
group centralizes $V_j$ and thus normalizes $L_j$.
Its action consists of translations by (1) applied
to its fours. These translations belong to $P_j$
because $V_k\le N_i\cap N_j$. Therefore any such
member is a product of one element of $P_j$ and
an element of $C_j$ of order at most two, since
the two factors commute. This gives $P_i\le V_j P_j$.
As $V_j\le P_i$ we get (5) by symmetry.

On the $(q-1)/(s-1)$ neighbors occurring in $P_i$
form a graph with $j,k$ adjacent when $V_k\le P_j$.
This relation is symmetric. If $V_k\le P_j$ then
$j\to k$. Conversely reciprocity gives $V_j\le L_k$,
and since $V_k$ commutes with $V_j$ and $V_j\le P_i$
we have $V_j\le N_i\cap L_k=M_k$, hence $V_j\le P_k$.
There are no loops. By (5) all the nonzero elements
of $P_i\cap P_j$ are partitioned into the $V_k^\#$
for neighbors of $j$ in this graph. Indeed if
one of their elements is attached to $k$, the
entire $V_k$ belongs to both Sylow groups by the
first paragraph of this section. The valency is
therefore
$$
                              (q/s-1)/(s-1).
$$
If $s<q$ this integer is odd, yet the number of
vertices is also odd. Counting the two ends of
each edge gives a contradiction. We have proved
$s=q$.

## 4. Exact neighboring groups

Along every edge $i,j$ we now have
$$
          P_i=V_j,\qquad P_j=V_i,\qquad
          N_{L_i}(P_i)\le C_j,\qquad |C_j|_2=q.                \tag{6}
$$
Indeed $N_{L_i}(P_i)=M_i$ by (4). Its action on
$L_j$ centralizes $V_i=P_j$ pointwise, so consists
of translations. This follows by writing a
semilinear map preserving infinity as
$x\mapsto a x^\sigma+b$. The group $M_i$ is
generated by odd-order elements, since a nontrivial
scalar and its conjugates give all translations,
and the scalar group is odd. Thus its action is
trivial. Conversely $C_j$ acts on $L_i$ with
odd kernel and preserves $P_i=V_j$. Its image
contains the full affine linear group just obtained.
If the field projection were even then the image
would contain the involutory coordinate field map
after removing an affine map. Lifting an involution
through the odd kernel contradicts that every
involution in $C_j$ belongs to $V_j=P_i$. This
proves (6). In particular $V_j$ is the unique
Sylow two-subgroup of $C_j$.

Each $N_i$ acts on $V_i$ by semilinear maps in
the field coordinates on $V_i=P_j$. Indeed adjust
a given member by $L_i$ to fix $j$, since $L_i$
is transitive on its neighbors, and then use
the action on $L_j$. An involution of $N_i$
acting by an inner automorphism on $L_i$ centralizes
$V_i$ pointwise. It is the product of commuting
elements of $L_i,C_i$ of order at most two, and
the second belongs to $V_i$.

## 5. Which commuting involutions are attached

Let $u\in V_i^\#$ and $v\in V_j^\#$ commute,
with $i\ne j$. Then $v\in N_i$ and $u\in N_j$.
We claim $V_i,V_j$ centralize one another.
Indeed $v$ acts on $V_i$ as a semilinear involution
or trivially. A nontrivial involution has a fixed
space of size $\sqrt q$ by (6) and the scalar
norm equation, or by using the nonzero fixed
element $u$ as the field unit. This case requires
$f$ even, hence $q\ge16$. In either case a four
in $V_i$ centralizes $v$. This four normalizes
$L_j$ and acts by translations on it, so centralizes
$V_j$ by §4. Thus $V_j$ normalizes $L_i$ and
all its involutions centralize $V_i$ by the same
argument applied to its fours.

The faithful action of $V_j$ on $L_i$ is the
full translation group of some point, say $P_i$.
Every element of $V_j$ is a translation times
a commuting member of $C_i$ of order at most two,
so
$$
                          V_j\le E=V_i\times P_i.
$$
Suppose any element of $E$ nonzero in both
coordinates is attached. Then all nonzero members
of $E$ are attached, since both independent
multiplicative groups are realized by (6), taking
the neighbor for $P_i$.

For every attachment $k$ represented in $E$ we
have $E\le N_k$. By (3) and (6) its kernel on
$L_k$ has order exactly $q$, giving
$E=V_k\times P_k$ with $P_k$ a Sylow subgroup
of $L_k$. For this equality use again the decomposition
of an involution projecting to a translation, so the
translations themselves belong to $E$. The $q+1$
attachments partition $E^\#$ into their sets $V_k^\#$.
For each $k$ the other coordinate $P_k$ is itself
one of the $V_l$ by (6), and $P_l=V_k$ since
$V_k\le L_l$ lies in $E$. This pairs an odd number
of objects without fixed points, impossible.

Consequently the only attached members of $E$
are the two nonzero axes. In particular $V_j=P_i$
and $i,j$ are neighbors. We have shown
$$
     u\in V_i^\#,\ v\in V_j^\#,\ [u,v]=1,\ i\ne j
       \quad\Longrightarrow\quad
            u\in L_j,\quad v\in L_i,\quad uv\text{ unattached}.
                                                                    \tag{7}
$$

## 6. The Sylow group at an edge

Fix an edge $i,j$ and $E=V_i\times V_j$.
The normalizer $N_G(E)$ preserves the unordered
pair of axes by §5. It has an element interchanging
them by point transitivity and neighbor transitivity.
Its subgroup preserving the axes separately is
$N_i\cap N_j$. Its centralizer of $E$ has Sylow
group $E$ by (6). Indeed the action of a member
on $L_i$ is a translation in $V_j$ since it fixes
$V_j$ pointwise, leaving a factor in $C_i$.

Take $S$ Sylow in $N_G(E)$ and $Y=S/E$, acting
faithfully on $E$. The subgroup $A$ fixing the
axes separately has index two and embeds in
the cyclic field group on **each** axis. Indeed
an element in the kernel on $V_j$ acts by a
translation on $L_i$ and after removing it lies
in $C_i$. If its order is a power of two this
remaining part also has two-power order since the
two factors commute, so belongs to $V_i$. The
image on $V_j$ is semilinear with odd scalar kernel,
so the field projection is injective there.
The other direction follows by symmetry. Write
$e=|A|$, a power of two dividing $f$.

In particular every involution of $Y$ fixes a
subspace of dimension $f$ in $E$. For an interchange
this is a graph and for a nonidentity involution
in $A$ it is the direct sum of two subfield spaces.
For the latter description use the scalar norm
equation in each coordinate. Every elementary
subgroup of $S$ outside $E$ therefore has rank
at most $f+2<2f$, by its intersection with $E$
and the cyclic subgroup of index two in $Y$.
Thus $E$ is characteristic in $S$, making $S$
Sylow in $G$ by normalizer growth.

All involutions of $S$ outside $E$ are unattached.
For one preserving both axes, its action on $V_i$
is nontrivial yet fixes a nonzero member. If
attached at $k$ it must be outside $V_i$ and
by §5 centralize $V_i$, a contradiction.
For an interchanging involution $\sigma$ the
fixed graph $D=C_E(\sigma)$ is the whole image of
$1+\sigma$ on $E$. Hence $\sigma D$ consists of
commuting involutions conjugate to $\sigma$, with
every pairwise product of distinct members nonzero
on both axes. If $\sigma$ were attached at $k$,
all the other members would belong to $L_k$ by
(7), as two different involutions with that unattached
product cannot be attached to the same point.
Choose any four of $D$. Multiplying the three
translates of $\sigma$ by its nonzero elements
puts $\sigma$ in $L_k\cap C_k=1$, impossible.

## 7. Transfer excludes this arrangement

First suppose $e=1$. The group $Y$ has order two.
Take a lift $\sigma$ of its generator. Its square
is in the fixed graph $D$ of §6, and the image
of $1+\sigma$ is $D$, so it can be corrected by
$E$ to an involution. All such lifts are conjugate
under $E$. The group $D\langle\sigma\rangle$
is the unique elementary group of order $2q$
without attached involutions. Indeed a space of
that size in $E$ meets a coordinate axis, and
outside $E$ equality requires its intersection
with $E$ to be $D$. All the possible involution
lifts are in the same group.

If $\sigma$ fused into $E$, its image could be
chosen in $D^\#$ by transitivity on the vectors
nonzero on both axes. Then the image is central
in $S$. Adjust the transporter in its centralizer
to put the entire $D\langle\sigma\rangle$ in $S$.
By uniqueness we have an element of its normalizer
moving the hyperplane $D$. But $S$ normalizes
this elementary group, inducing the full group
of order $q$ of shears fixing $D$ pointwise,
so that group of shears is Sylow in the induced
automorphism group. Two distinct hyperplanes
are impossible. In a basis with these hyperplanes
given by omitting respectively the last and
penultimate vectors, both groups contain together
the upper triangular elementary additions in
the last two columns. Those generate a two-group
of order $2^{f+(f-1)}>q$. This contradiction
excludes fusion. Transferring the sign of $Y$
at $\sigma$ now gives $-1$, since the odd number
of fixed cosets have negative sign and all other
cycles contribute one.

Suppose $e>1$. Every lift of a generator of $A$
can have its $e$-th power prescribed arbitrarily
in its fixed space on $E$ by multiplying by a
member of $E$. Indeed for its linear action $b$
we have $(1+b)^e=0$ and $(1+b)^{e/2}$ has rank
$f$ by §6. In a decomposition into nilpotent
chains each chain of length at most $e$ contributes
at most half its length to that rank, with equality
only at length $e$. Thus all chains have full length
and the norm $1+b+\cdots+b^{e-1}=(1+b)^{e-1}$
maps onto the fixed space. The power formula for
a lift is exactly addition by this norm.

If $Y$ is noncyclic choose a sign of $Y$ which
is negative on a generator of $A$. This is
possible since the square of a member outside $A$
belongs to $A^2$, or that member would generate
$Y$. In fact $Y/A^2$ is an elementary four.
Take a lift $b_0$ of the chosen generator with
$b_0^e$ a nonzero element of $V_i$, by the norm
argument. Its square-power conjugates in $S$
always have their corresponding final involution
power attached and hence on an axis. They cannot
interchange the axes since they commute with that
power. Thus every conjugate of $b_0$ in $S$
projects to a generator of $A$ by its order $2e$
and the elementary kernel. Every conjugate of
$b_0^{2^l}$ in $S$ for $l\ge1$ projects into $A^2$,
since its $e/2^l$ power when $2^l\le e$ is an
attached involution in $E$. Consequently the
transfer sign at $b_0$ is $-1$.

If $Y$ is cyclic of order $2e$, a lift $b_0$ of
a generator can be taken of order $2e$ by the
same chain argument with $2e$ replacing $e$.
The middle power in $Y$ still fixes a subspace
of dimension $f$. The involution $h=b_0^e$ lies
over that middle power and does not fuse into
$E$. Otherwise, since it is unattached, take
its image to be a central mixed vector of $S$
by axis transitivity. Such a vector exists by
the action of the two-group $S$ on $E$, since
an interchange precludes a nonzero fixed vector
on a single axis. Choose $x\ne1$ in $V_i$ fixed
by $h$. Adjust the transporter in the target
centralizer to take $x$ too into $S$. Its image
is attached and therefore on an axis. The image
of $h$ would centralize the entire axis belonging
to that attachment, although $h$ acts nontrivially
on $V_i$. This is impossible.

Thus every conjugate of $b_0$ in $S$ must project
to a generator of $Y$, or its $e$-th power would
lie in $E$. Every conjugate of a proper square
power projects into the index-two subgroup by
order. Once more transfer gives $-1$.

In these three applications the formula is the
ordinary coset transfer of
[I.2, c02:transfer](../../OddOrder/02-solvable.tex).
The fixed cosets of the chosen two-element are
odd in number since $[G:S]$ is odd, and every
longer cycle contributes the sign of the
corresponding power after transport into $S$.
The nontrivial sign on $G$ contradicts perfectness.

**Conclusion EFT.** For $q\ge8$ even, no involution
in a component $L_i$ is attached. There still exists
a four $U\le C_i\cap N_j$ for different points,
and its action is by translations as in §1.
