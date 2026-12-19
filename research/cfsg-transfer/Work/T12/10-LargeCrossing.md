# From a large crossing to a reciprocal grid

## L1. Scope

Use the singleton occurrence hypotheses of
[T08 C](../T08/04-Singleton.md), with simple
$M=\operatorname{PSL}_2(q)$, $q$ odd,
$$
         q\equiv\eta\bmod4,\quad\eta=\pm1,\qquad
         n=(q-\eta)_2/2\ge4,\qquad q\ne9 .
$$
Thus $q=7$ or $q\ge17$. At the selected occurrences assume
$r_2(Q_i)\ge2$ throughout. The conclusion is that this
configuration is impossible, using the grid exclusions of
[T09 G](../T09/Grid.md) and [T09 H](../T09/FourGrid.md)
and the pair exclusion of [T08 H](../T08/06-Pairs.md).
There is no assumption about centrality of the odd kernels.

We use [07 §1](07-ReciprocalGrid.md), in particular its
full-preimage notation $K_i$, and the following properties
on the selected set $\Delta$.

1. It is nonempty and invariant under conjugation.
   The groups $M_i,K_i,Q_i,R_i$ are equivariant and normal
   in their respective groups.
2. All involutions of $R_i$ are in $\Delta$ and matched
   with $i$. The common-centralizer comparisons (C1) of
   T08 C §2 hold at these pairs. At a crossing the
   intersection of the kernels $R_i,R_j$ is odd.
3. Every $Q_i$ has rank at least two.

These statements are inherited upon restricting to any nonempty
conjugation-invariant subset closed under matching. The large
crossing conclusion of T08 C still applies on such a subset.
Indeed §2 supplies the comparisons and closure. In §§3–7 the
proof in the absence of a large crossing uses the selected set
only through these properties. In particular the square-root
step of §4 would give a nonidentity element of $Z(M_i)$ if
a small crossing occurred. With no crossings the two strongly
closed subgroups of §7 have odd intersection since $M_i$ is
simple, contradicting [T08 S](../T08/02-Separation.md).
No selection is repeated over the discarded occurrences.

## L2. Finding a reciprocal internal pair

Start with a large crossing $a,b$ with four
$F\le C_{R_a}(b)$ through $a$. The following procedure
produces an involution $u\in K_b$ matched with some member
of $F^\#$.

If the image of $F$ at $b$ is projective, take an inner
generator $u$ there. It belongs to $K_b$ by
[07 §2](07-ReciprocalGrid.md), including when the other
two members act by exterior determinant. If $g\in F^\#$
has field action, take the subgroup
$$
                       [C_{K_b}(g),F]\le R_g\cap K_b .
$$
Its image in $M_b$ contains $\operatorname{PSL}_2(\sqrt q)$
by the same section of 07. Here $\sqrt q\ge5$. It therefore
contains an involution $u$, which is matched with $g$.
In either case $u$ crosses $b$ since $M_b$ is simple
centreless and $B_b$ odd.

As $u\in K_b$, fixed lifting gives a surjection
$C_{R_b}(u)\to Q_b$. Hence choose a matched four through
$b$ in $C_{R_b}(u)$ and repeat the procedure, obtaining
an involution $d\in K_u$ matched with a member $g'$ of
that four. Now $u\in K_{g'}$ by the match of $b,g'$ and
(C1). Also $u$ commutes with $d$ since $d\in K_u$.
Thus $u\in K_d$ by the match of $g',d$ and (C1).
This is a reciprocal internal crossing. Relabel it
$b,f$ as in [07 (1)](07-ReciprocalGrid.md).

## L3. The two dihedral groups and the obstruction

Choose $S$ Sylow in $D=H_b\cap H_f$. Use
$$
       A=S\cap K_b,\quad B=S\cap K_f,\qquad
       P=S\cap R_b,\quad P'=S\cap R_f .
$$
The two actions $\alpha_b,\alpha_f$ are jointly injective
on $S$ and $Q_b,Q_f$ are two-groups by 07 (3).
We have $P\simeq Q_b$, $P'\simeq Q_f$ by odd lifting.
The argument of [08 S2](08-Swaps.md) before the choice of
a grid shows that $A,B$ are commuting normal dihedral
groups of order $2n$, meeting trivially, with central
involutions $f,b$ respectively. Also $[A,P]=[B,P']=1$
as the respective commutators lie in $S\cap B_b$ and
$S\cap B_f$.

If $A\cap P'$ and $B\cap P$ both contain reflections we
have a grid as in 07 (4), by adjoining $f,b$ respectively.
Suppose therefore, renaming the two coordinates if needed,
that $B\cap P$ contains no reflection of $B$.

Every reflection $x$ of $B$ acts by a **field involution**
on $M_b$. Indeed $\alpha_b(x)$ centralizes the whole inner
dihedral group from $A$. Its projective centralizer is
$\langle\alpha_b(f)\rangle$, by preserving the eigenline
pair and centralizing both a rotation of order at least four
and its inverter. A trivial action would give $x\in P$.
If $\alpha_b(x)=\alpha_b(f)$, then $xf\in P$. The four
$\langle b,xf\rangle$ is matched and acts by inner elements
at $f$. The displacement argument 07 (2) would give
$xf\in K_f$, contradicting $f\notin K_f$. This proves the
field assertion. In particular the obstruction is absent
in odd degree.

The reflection $x$ is conjugate to $b$ in $H_f$, since
in the inner group $M_f$ there is one involution class
and involutions lift uniquely up to conjugacy over an odd
kernel. Thus $Q_x$ is a two-group. We claim
$$
                         C_P(x)=\langle b\rangle .             \tag{5}
$$
In fact $H_x\cap H_b$ has a section
$\operatorname{PSL}_2(\sqrt q)$ from the fixed subgroup
at $b$, and is nonsoluble. Since the kernel at $x$ is
soluble, the action of $b$ there is also a field involution,
as projective involution centralizers are soluble even after
adjoining field changes. The image under $\alpha_x$ of
$C_{R_b}(x)$ is soluble normal in $\alpha_x(H_b\cap H_x)$.
It therefore centralizes the normal simple derived subgroup
of the smaller fixed projective group. The latter is normal
because it is the derived group of $C_{M_x}(b)$, which
is normal in this action image by odd lifting. Its full
automorphism centralizer has order two by the translation
test of [T09 G2](../T09/Grid.md). Since $R_x\cap R_b$ is
odd, this proves (5). The condition $\sqrt q\ge5$ is used
here again.

## L4. The exterior side and the pure side

No involution of $P$ has field action at $f$. To see this,
in a Sylow subgroup of the automorphism centralizer of the
half-turn $b$ write such an action as $h w$ with $w^2=1$
in the inner dihedral group $\alpha_f(B)$, allowing $w=1$.
Here $h$ is the signed involutory field change centralizing
that whole dihedral group, by
[32 §2](../../HighRank/projective/32-field.md).
The determinant of a field involution is a square, and all
lifts in this coordinate lie in the displayed Sylow group
after choosing it through $\alpha_f(S)$. The action
centralizes some inner reflection, taking $w$ itself if
it is a reflection. The corresponding $x\in B$ commutes
with our involution of $P$ by joint injectivity on $S$.
This contradicts (5).

Choose $y\in P$ an involution distinct from $b$ using
$r_2(P)\ge2$. Its action at $f$ is a projective reflection,
since $\alpha_f$ is injective on $P$ and the only
involutory rotation is the image of $b$. It cannot be
inner, since an inner reflection commutes with itself and
would again contradict (5), using the corresponding lift
$x\in B$. Thus it is an **exterior reflection**.
For any reflection $x\in B$, $[y,x]\in P\cap B$ projects
to a generating inner rotation at $f$. Indeed the two
reflection images have product of order $2n$ by opposite
rotation parity in the projective dihedral Sylow subgroup,
and the commutator is its square up to inversion.
Consequently $P$ is nonabelian.

On the other side $A\le P'$. Each reflection $t\in A$
commutes with $y\in P$. Its action at $f$ cannot have a
field part, since a field involution commuting with an
exterior projective involution would multiply it into the
impossible mixed involutory label of 32 §2. Thus it has
projective action centralizing $\alpha_f(B)$, and as in
L3 this action has to be trivial. If it were $\alpha_f(b)$
the same correction by $b$ and 07 (2) would contradict
$b\notin K_b$. The reflections generate $A$.

In fact
$$
                             P'=A .                            \tag{6}
$$
Take a reflection $x\in B$. The projection $\alpha_b(x)$
centralizes $\alpha_b(A)$, is a field involution, and is
the signed field change or its product with the half-turn
by [LineRoots §4 (10)](../../HighRank/standard/LineRoots.md).
The projected $P'$ centralizes this element since $[P',B]=1$.
In the semilinear Sylow group the centralizer of this
element lies in the product of the inner dihedral group
with the field group. Explicitly the signed field involution
changes a full rotation generator by the half-turn, and
fixes the inner rotations, an inner inverter and all the
coordinate field powers. The central half-turn factor makes
no difference in this centralizer. Hence if $\alpha_b(P')$
is larger than $\alpha_b(A)$ it contains the signed field
involution itself, by taking the field element of order two
in its cyclic projection and correcting by the contained
inner group. It then contains $\alpha_b(x)$. Take $u\in P'$
with this image. The element $u$ is an involution by
injectivity on $P'$, and $ux\in P$ is an involution
commuting with $x$ with image an inner reflection at $f$,
contrary to (5). This proves (6).

## L5. Restricting the selected set

By (6) every involution of $R_f$ is conjugate to $f$.
Indeed $P'$ is Sylow in $R_f$ by fixed lifting since
$b\in K_f$, and $P'=A\le K_b$ has all involutions
conjugate to $f$ in $H_b$. Thus $\Delta_0=f^G$ is closed
under matching.

On the other hand $y$ of L4 is matched with $b$ and
**is not conjugate to $b$**. We have $f\in K_y$ by (C1),
and $f,y$ are crossed since $\alpha_f(y)$ is nontrivial.
Thus $C_{R_y}(f)$ maps onto $Q_y$ and its Sylow two-group
injects under $\alpha_f$ into the automorphism centralizer
of the exterior reflection $y$ at $f$. Choose it through
$\langle b,y\rangle$, possible since $b,y$ are matched.
Its intersection in that image with the projective group
is exactly the indicated four. Indeed the exterior torus
has order $q+\eta$ with two-part two, and the projective
centralizer is its dihedral normalizer. In this four $b$
is the unique nonidentity inner point and $y$ is fixed.
Consequently the four is central in the two-group, and
its quotient is cyclic by field projection. This proves
the Sylow two-group of $Q_y$ abelian, whereas $Q_b\simeq P$
is nonabelian.

Apply now L1 and L2 on $\Delta_0$ if the obstruction of
L3 occurred. The argument of L3–L4 on this restricted set
would, if obstructed again, produce matched elements of
two different conjugacy classes in $\Delta_0$, impossible.
Thus we obtain a reciprocal internal grid, either directly
or after one restriction.

## L6. Exclusion at the grid

By [T09 G1–G5](../T09/Grid.md) and its order-four cases
including [T09 H1–H6](../T09/FourGrid.md), the mixed points
satisfy (1) or (1a) of [09](09-GridCompletion.md). Thus the
nine intersections of odd cores generate an odd group $W$.
When $q\ge11$, [LF §2](../../HighRank/standard/LineFour.md)
gives generation by the centralizers of the opposite
inner four. Apply [T08 G](../T08/05-Reciprocal.md)
and [T08 H](../T08/06-Pairs.md) as in 09. This is the
desired contradiction.

Here are details for $q=7$, where one four alone need
not generate by its fixed groups. Both dihedral groups
are independent, $A\le P'$ and $B\le P$, by
[07 §4](07-ReciprocalGrid.md). For either of these Sylow
eights the centralizers of **all** its involutions in the
corresponding line group generate that group. Indeed for
each of the two fours through its central involution these
centralizers generate the normalizer of the four, of order
$24$. They all normalize it since the four has index
two in each dihedral involution centralizer. The
centralizers are distinct by their centres, so the
generated group has order greater than eight. The
normalizer acts faithfully modulo the four on its three
nonzero points, since the projective centralizer of the
four is itself. Hence the order is $24$, and the two
normalizers are distinct. Indeed the induced full $S_3$ is
transitive on the three points so each normal four is
unique, as also follows from [LF §3](../../HighRank/standard/LineFour.md).
The two groups of index seven therefore generate the line.

For the rest of this paragraph use the **perfect canonical**
$K_i$ of T08 G. The two-groups just used still belong
to these preimages by odd index. At the pair $b,f$
each choice of a four in $A$ and a four in $B$ gives
(G1). Independence of $W$ through $b,f$ in G §3 uses
only (G1). Thus for $u$ any involution of $A$ the group
$H_b\cap H_u$ normalizes $W$, by choosing the four
containing $u$ and replacing $f$ by $u$. The same holds
on the other side. The centralizers $C_{K_b}(u)$
together generate $K_b$, by the preceding Sylow test
and fixed lifting to the perfect group with soluble odd
kernel. The subgroup generated maps onto the simple
quotient and contains the kernel by coprime generation
on either four. Therefore $K_b,K_f$ normalize $W$,
and (G6) follows as in G §3. G §4 now applies to all
the fours through $b,f$. The common derived subgroups
identify the images for matched pairs, and the
centralizers over the whole Sylow eight give mutual
normalization. The two quasisimple images commute.

Finally all involutions of $K_b W$ are conjugate to $f$
in $K_b W$ by the single involution class of the
line group and odd lifting. As this group normalizes
$K_f W$, (G7) follows by transport, and likewise
on the other side. G §6 gives the pair family. H §1
uses the generation property for **the whole Sylow
group** verified above, so T08 H again gives the
contradiction. This finishes L1.

Every choice above uses subgroups, elements and conjugation
in the original table, in its explicitly formed quotients
or in the two semilinear actions of III.8. The restriction
in L5 is a single orbit computation, with no indefinite
iteration over smaller selections. The Sylow comparison
in L6 at seven uses the two fours in a group of order
eight. All comparisons are consequently bounded uniformly
for the same $I\Sigma_1$ treatment as 07–09 and T08 G,H.
