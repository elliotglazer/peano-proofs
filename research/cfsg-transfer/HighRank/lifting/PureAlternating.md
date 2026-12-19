# A common odd subgroup for large alternating sections

## 1. The normalization theorem

Let $G$ be finite nonabelian simple. Put $H_t=C_G(t)$,
$O_t=O(H_t)$ and $X_t=H_t/O_t$ for each involution $t$.
Choose integers $m,c$ with
$$
                 40\le c\le m/64,\qquad 4\mid c .
$$
Use the two tests of [FlipModules §1](FlipModules.md)
for each simple quotient $S$ of a component at any $X_t$
and all degrees $h\ge c$. No maximal-order assumption
is needed. For example these tests follow from the
proper-section witnesses in
[AlternatingLift §1](AlternatingLift.md), where the
witness comparison uses no normalization conclusion.

Suppose $X_t$ has a component $M$ with simple quotient $A_d$,
$d\ge m/2$. We construct an odd subgroup $W(t)$, the same
for **all** such components at $t$. It has these properties.

* $H_t$ normalizes $W(t)$. If $K$ is the canonical lift
  of any such $M$, then $[K,O_t]\le W(t)$.
* Suppose $d\ge m/2+6c$ and $v$ is an involution of $H_t$
  with image in $M$ and letter permutation a product of
  $c,2c$ or $3c$ transpositions. Then $X_v$ has a component
  with alternating simple quotient of degree at least $m/2$,
  and
  $$
       W(v)=W(t),\qquad H_v\le N_G(W(t)),\qquad
                     C_{W(t)}(v)=O_v.                         \tag{1}
  $$
* If there is at least one such $M$ of degree
  $d\ge m/2+6c$ at $t$, then for $N=N_G(W(t))$ we have
  $O(N)=W(t)$. In particular $C_{N/W(t)}(vW(t))\cong X_v$
  in (1).

These assertions apply to a central double cover as well as
the simple component. They require no assumption on the
2-rank of either centralizer of the component, no fusion of
$t$ with a translate, and no normality of $M$ in $X_t$.
With $W(t)\ne1$ the conclusion is a proper normalizer
containing the indicated centralizers. For $d\ge15m/16$
[AlternatingLift](AlternatingLift.md) rules this out under
the proper-section tests stated there.

## 2. The matchings in one or two components

In any component of degree at least $m/2$ the center has
order at most two, by [Covers §2](../standard/Covers.md).
We use two consequences there. A lift of a double in a
nontrivial cover squares to the central involution. Also
preimages of even permutation groups on disjoint sets of
at least three letters commute, by the central displacement
homomorphism and generation by three-cycles. Thus a product
of $n$ disjoint transpositions with $4\mid n$ lifts to
an involution, by grouping its transpositions in pairs.
Lifts on disjoint sets commute. All these facts allow either
choice of a central sign.

Here and below a matching means the product of the indicated
disjoint transpositions. Use the following elementary eights
in $H_t$, first described modulo $O_t$.

1. In one component choose three matchings on disjoint
   sets, each with $c$ pairs, or with one length replaced
   by $2c$ or $3c$. Choose any lifts in the component.
2. In two components choose three elements, each a
   matching of $c$ pairs in one component or a product
   of one such matching in each. Within each component
   choose disjoint supports for all the matchings used
   there. Use again arbitrary lifts of the indicated
   matches. There is no factor from a component not used
   in a given product.

In both constructions the elementary group lifts through
$O_t$ by Sylow conjugacy. Write $A$ for the resulting eight
and $v,u$ for distinct nonidentity members. They commute
with $t$, and $\langle t\rangle\cap A=1$ since $t$ acts
trivially on the components and each nonidentity member of
$A$ gives a nontrivial permutation.

We first prove
$$
              C_{O_v}(u)\le O_u,\qquad
                  [C_{O_t}(v),u]\le O_v.                     \tag{2}
$$
At a coordinate where $v$ has $n$ pairs, call the $d-2n$
remaining letters spare. On the pairs of $v$, the element
$u$ acts only by **even flips**. Its additional permutations
on spare letters, or on a second component where $v$ has
trivial support, are even and fix at least four letters
there. We will apply the tests of [FlipModules](FlipModules.md)
in $X=X_v$. In this quotient take the image of $t$ for
the involution of that note. Write $C=C_X(t)$, $J=O(C)$.
There is a common quotient
$$
    C/J \cong C_G(t,v)/O(C_G(t,v))
             \cong C_{X_t}(v)/O(C_{X_t}(v)),                 \tag{3}
$$
by odd-order lifting of centralizers.

## 3. The two families of subgroups in (3)

At $X_t$ an element centralizing $v$ preserves or interchanges
the one or two components involved in its support, since
the nontrivial coordinates modulo the layer center are
exactly those components. Let the subgroup fixing each
be the subgroup of index at most two used for $C_0$ in
FlipModules, by transport through (3). Every normal odd
subgroup is contained in it.

At one of these components consider the permutations on
the moved letters of $v$. The even flips and even
permutations of the $n$ pairs give $R_n=B_n:A_n$, as in
FlipModules. The preimage in the component centralizes its
coordinate of $v$. Indeed its possible central displacement
is a homomorphism to the center and factors through the
perfect $R_n$. The full preimage of $R_n$ is perfect
even in the double cover. To check this last point take
the flips on the first two and on the last two of three
pairs. The elements and their product are doubles, whose
lifts square to the same nontrivial central sign. Their
commutator is that sign. This also proves that the central
kernel is the commutator group on the lifted even flips.
The entire even-flip subgroup lifts to a 2-group.

Likewise the alternating group on the spare letters has
a perfect preimage. Normality of the two perfect subgroups
under the component stabilizer follows from their definition
on the pairs and on the spare set, since every automorphism
induces a letter permutation on the simple quotient. The
groups commute by disjoint support. They each have trivial
odd core and embed after division by the odd group in (3),
since its intersection with each subgroup is normal and
odd there. Thus the requirements on the flip
and spare labels of FlipModules are satisfied. In particular
the total all-ones element at every used coordinate can
be chosen to be its actual representative in the product
giving $v$. The product maps in (3) to the central involution
of $X_v$, as required by (1) of that note. In the
two-coordinate case the pair counts have ratio at most
three.

If a component not used by $v$ is used by $u$, its whole
group centralizes $v$ and is a component of $C_{X_t}(v)$,
by intersecting a subnormal chain. It survives as a
component in (3). This is the subnormal alternative of
FlipModules §8. All degrees used by the comparison are
at least $c$, since there are at most $5c$ pairs in any
one coordinate and $d\ge m/2$.

In this description the image of $u$ belongs to the product
of the lifted even flips and the spare groups just listed.
An extra central sign on a used coordinate belongs to the
even-flip preimage, or to the unused full component if that
is where the coordinate occurs. The spare permutations have
at least $m/2-10c$ fixed letters. By FlipModules conclusion
3 we obtain
$$
                      O(C_{X_v}(u))=1.                     \tag{4}
$$
Applying the same argument with $u,v$ interchanged proves
the first inclusion in (2), since $C_{O_v}(u)$ maps into
the odd core of $C_{X_u}(v)$.

For the other inclusion in (2), $C_{O_t}(v)$ maps into $J$
by (3). Each spare label in $C$ is a component by conclusion
2 of FlipModules, so it centralizes $J$. The 2-elements
above the even flips act trivially on every component of
$X_v$ by conclusion 1. Their commutator with $J$ therefore
acts trivially there too, since $J$ normalizes every
component individually. It lies in $J$ and centralizes the
normal 2-subgroup, hence is trivial by self-centralization
as in [Frames §4](Frames.md). To apply this calculation
to $u$ itself lift the commuting factors of its image in
(3) together using a Sylow subgroup through $u$ in their
preimage. This proves (2).

## 4. The common group and the odd lifts

Apply [OddSpan](../../B4/OddSpan.md) to the seven values
$O_v$ on $A^\#$. The first part of (2) verifies all ordered
inclusions. We obtain an odd group
$$
                W_A=\langle O_v:v\in A^\#\rangle,
                \qquad C_{W_A}(v)=O_v.                      \tag{5}
$$
It is generated by the three values on **any** four
in $A$, by four-group generation of an odd group.
An important point is that $O_t$ normalizes $W_A$.
Indeed $O_t$ is generated by the subgroups $C_{O_t}(F)$
over the fours $F\le A$, by twice applying four-group
generation, or by OddSpan §2. Each such subgroup
normalizes the three values generating $W_A$ at $F$.
Thus the group (5) depends only on the elementary
eight modulo $O_t$, by Sylow conjugacy over the odd
kernel. Two eights of the indicated kinds sharing a
four modulo $O_t$ give the same group, by adjusting
their lifts to agree on that four.

Fix a component and first use triples of matchings of
length $c$ on disjoint sets. Every two such triples
are connected by successive replacements of a single
member. One may insert an intermediate triple disjoint
from the entire support of the given two triples, since
$d\ge m/2>18c$. This argument also permits the change of
one central sign. Consequently they all give the same
group, and the first construction of §2 with a longer
matching retains it, by the two unchanged members.
In particular it is generated by the groups $O_v$ on
such triples and their products, and (5) holds for
every matching of any of the three prescribed lengths
in this component.

For two different components at $t$ change the three
members one by one to disjoint matchings of length $c$
in the second component. The second construction of §2
permits every step. The same argument changes a triple
to a triple of products supported on both components.
Thus there is a single group $W(t)$, and triples of
products give the very same group. Even if the two
components have a common central involution the
independence and commutation of the three chosen products
follow from the disjoint supports in the simple projections.
These changes use just two components at a time.

Transporting the construction by $H_t$ proves
$H_t\le N_G(W(t))$. For a chosen lift $u$ of a length-$c$
matching take a disjoint second lift $v$ inside an
eight of the first kind. By [Cross §3, (6)](Cross.md)
applied to the odd group $O_t$ and by (2),
$$
          [O_t,u]=\langle[C_{O_t}(v),u],
                            [C_{O_t}(vu),u]\rangle
                   \le\langle O_v,O_{vu}\rangle\le W(t).      \tag{6}
$$
A lift of $u$ can be chosen in the canonical $K$ by
odd lifting there. Its $K$-conjugates generate $K$,
since their image normally generates the quasisimple
component, and the residual quotient is solvable and
perfect. Thus (6) proves $[K,O_t]\le W(t)$ by the
normalization already proved.

## 5. Transport to the second centralizer

Let $d\ge m/2+6c$ and $v$ have one of the three pure
lengths of §1 in that component. Use an eight generated
by $v$ and two further length-$c$ matchings $b,e$ on
spare letters, as in §2. The simple degree of the spare
group is at least $d-6c\ge m/2$. The last derived lift
of the spare label in $C_{X_v}(t)$ is, by FlipModules
conclusion 2, a perfect subgroup acting on one component
on that many letters, or diagonally on a pair of
components of that degree.

The subgroup lies in the product of those one or two
components because it is in $E(X_v)$ and projects
trivially on all other simple coordinates. The extra
coordinates could only be central, and perfectness
removes them on quotienting by the stated product.
The two matching lifts on the spare letters may be
taken inside this subgroup at $X_v$. Indeed their images
in the common quotient (3) lie in its image there.
The preimage of that image is the product of the
subgroup and $J$, and the subgroup is normal there
by its terminal derived definition. Thus every
2-element in this preimage lies in the subgroup.
We did not need to choose lifts simultaneously in
two unrelated Sylow groups.

On the one or two components at $X_v$ their simple
coordinates are disjoint matchings of $c$ pairs, by
the letter action in FlipModules §5, with arbitrary
central signs allowed. Even for a pair of double covers
the actual elements are products of lifts in these
two factors by containment in their product. We can
complete them to a triple as in §2 at $v$, on either
one or both factors as appropriate. Equality of the
groups determined by the common four $\langle b,e\rangle$
now gives $W(t)=W(v)$, proving (1).

Finally, if $N=N_G(W(t))$ then $W(t)\le O(N)$. Take an
eight of the first kind with all lengths $c$ in the
component of degree at least $m/2+6c$. Every nonidentity
member $v$ has $H_v\le N$ by (1). Thus
$C_{O(N)}(v)\le O_v\le W(t)$. Four-group generation
gives $O(N)=W(t)$, and the centralizer assertion follows
by lifting and (1).

The comparisons are finite subgroup, matrix and permutation
tests. The eights have just seven nonidentity members.
The changes of matching triples have a bounded number of
steps with all letters in the original alternating models.
OddSpan is applied on precisely an eight, with no closure
axiom on unbounded systems of subgroups. The rest of the
arithmetic bounds are as in FlipModules and LargeAlternating.
