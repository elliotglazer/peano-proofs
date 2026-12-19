# Overlapping central products and the odd covering kernels

## 1. Statement

Suppose $G$ is nonabelian simple, $m\ge9$ and $L=A_m$.
Assume $t$ is an involution, $H=C_G(t)$ normalizes and
centralizes the indicated factors as in (1) of [Nine](Nine.md),
namely $L\triangleleft H$, $[L,t]=1$ and
$$
        H/O(H)=\langle\bar t\rangle\times T,\qquad A_m\le T\le S_m
$$
with $L$ mapping isomorphically onto the alternating factor.
Retain $K_S=C_G(A_{S^c})$ and $D_S=\langle A_S^{K_S}\rangle$.

**Theorem OP.** Let $6\le s\le m-3$. Suppose for every double
$a$ of $L$ there is a conjugation interchanging $t,ta$ and
centralizing the whole $A_{m-4}$ on the spare letters.
Then a smaller centralizer $K_S$ for $|S|=s$ cannot have
the interchanged pair of simple factors of [Nine §3](Nine.md).
Consequently that section gives a single simple group $J$
with normal $A_s$ in its involution fixed group and the
displayed quotient and conjugacy properties of Theorem N9
at $s$. At $s=6$ the action of $S_6$ on this $A_6$, when
present, is the one inherited from the original permutations.

The added range $s=6,7$ requires care with possible odd
central extensions of the two factors. No assertion about
their Schur multipliers will be needed. In particular one
must not transport a preferred lift of a three-cycle through
a hypothetical triple cover without justification.

## 2. Copies of double transpositions

Suppose the interchanged alternative holds, hence holds on
all $s$-subsets by conjugation in $L$. For each such $S$,
[Nine §2](Nine.md) and the hypotheses give
$$
              D_S/Z_S=A_S\times A_S,\qquad
              Z_S=I_S\cap D_S\le Z(D_S),\quad |Z_S|\text{ odd},
                                                                 \tag{1}
$$
where $I_S=O(K_S)$ and the coordinates use projection of
the actual diagonal $A_S$. The group $D_S$ is perfect.
It is a central product of the terminal derived groups
of the inverse images of the two factors. Indeed these
groups project onto the factors and commute with each other,
since commutators between them are central and each is
perfect. They generate $D_S$ by (1) and perfectness.
For each double $a\in A_S$ there is exactly one involution
above each of $(a,1)$ and $(1,a)$. This follows by lifting
through an odd central kernel. These two copies commute,
their product is $a$ by uniqueness of the lift of the
diagonal involution, and $t$ interchanges them.

Let $R\subset S$ have $s-1$ letters. Then $D_R\le D_S$
since $A_R\le D_S$, $K_R\le K_S$ and $D_S$ is normal in
$K_S$. Its image in (1) is precisely
$$
                           A_R\times A_R .                      \tag{2}
$$
Here is the argument with the two small-degree points
made explicit. Both projections contain the maximal point
stabilizer $A_R$, and $t$ interchanges them. Thus they are both
$A_R$ or both $A_S$. If the image is a graph it is the
identity graph. For projections onto $A_S$, an automorphism
fixing $A_R$ pointwise fixes every point stabilizer:
it fixes $A_R$, and for a point $i$ of $R$ the point
stabilizer at $i$ contains the subgroup of $A_R$ fixing $i$.
One must justify here that the automorphism preserves the
natural point stabilizers in degree six. It fixes the one
given stabilizer $A_R$, so it preserves its entire conjugacy
class, which is exactly the natural stabilizers. Its induced
permutation fixes the point off $R$ and centralizes $A_R$
on $R$, hence is the identity. Equivariance and faithfulness
give the assertion in all degrees here. In the smaller
projection case the diagonal on $A_R$ itself suffices.

The graph alternative would make $t$ act trivially on the
image, and hence on the perfect group $D_R$, as its
displacements would be central. Normality in $K_R$ and
the conjugacies $t\sim ta$ for doubles of $A_R$ contradict
this. The full larger product is impossible too. Its
diagonal involutions would lift to the actual doubles of
$A_S$ in $D_R$, by odd centrality and a Sylow lift.
Then $A_S\le K_R$, contradicting the noncommutation on
the single letter common to $S$ and $R^c$. The remaining
possibility is (2), by the direct product or graph argument
for subgroups projecting onto two simple groups.

In (2) the kernel on $D_R$ is precisely $Z(D_R)$, since
the image is centerless. Thus the unordered pair of
copies of each double on $R$ is intrinsic there. The
two simple factors modulo the center are the minimal
normal subgroups. Choose their coordinates by the given
diagonal. Odd centrality then determines the two involutions
themselves. Therefore the unordered pair of copies of any
fixed double is independent of $S$, by moving between
$s$-subsets containing its four letters through single
replacements.

## 3. Choosing the two signs

For each four-set $P$ let $V_P$ be its regular four.
Its three nonidentity doubles lift coherently to the two
factors in (1). Indeed involutions from the same four have
central commutators of odd order and commute, since an
involution with central commutator has commutator of order
dividing two. Their products are the unique involution lifts.
Write these two lifted fours as an unordered pair over $P$.
They are independent of $S$ by (2).

For adjacent four-sets, differing by one letter, match the
two lifted fours by being in the same factor over an
$s$-set containing their union. This matching is
unambiguous. Such an $s$-set can be changed through
adjacent sets retaining the union of five letters, and
(2) identifies the two factors over the common $s-1$
letters. For three pairwise adjacent four-sets the
matchings are consistent, since their union has size
at most six. More generally inside any chosen $s$-set
they all agree with the two factors by construction.

For completeness one may orient each four-set with signs
$+,-$ consistently along every edge as follows. Fix a base
four-set and an orientation there. The distance to the base
is the number of letters not in the base. A shortest path
inwards consists of replacing each such letter by one
missing base letter. Two choices of first step either
give adjacent successors, or use two independent
replacements. In the first case the triangle is consistent.
In the second the two orders of the replacements give a
square on at most six letters, also consistent. Induction
on distance proves that transport on shortest paths is
independent of the choices. For an edge with equal
distance at its ends, the differing letters are either
both off the base or both on it. In the first case
replace each by the same missing base letter to get a
common nearer neighbor. In the second replace one common
off-base letter by the missing differing base letter at
each end. This again gives a common nearer neighbor.
The triangle proves consistency on this edge too.
The choices of signs now agree with factor signs within
each $s$-set, since its graph of four-sets is connected.

## 4. Commuting opposite signs without a presentation

Write $V_P^+,V_P^-$ for the oriented copies, and
$L^\pm=\langle V_P^\pm:P\text{ a four-set}\rangle$.
We show $[L^+,L^-]=1$. Opposite copies commute whenever
the union fits in one $s$-set. For the rest, fix $P$
and induct downwards on $|P\cap Q|$. Choose $i\in P-Q$
and look at the five-set $Q\cup\{i\}$. For two different
$j,l$ in $Q-P$, the four-sets obtained from $Q$ by
replacing $j$ or $l$ by $i$ have larger intersection
with $P$. The two negative copies therefore centralize
$V_P^+$. They generate a subgroup containing $V_Q^-$.
To verify this, place the five-set inside an $s$-set and
project to its negative simple factor in (1). Two distinct
regular fours on four-subsets of five letters generate
$A_5$. They are transitive together, since their fixed
points differ, and their group has order divisible by
$20$ and dividing $60$. Index three is impossible by
simplicity. The generated subgroup upstairs therefore
contains the unique involution lifts from every four-set
on those five letters, by Sylow lifting through its
intersection with the central odd kernel. This proves
the induction step.

Both global groups $L^\pm$ are perfect. Each generating
involution belongs to the terminal derived group over a
simple factor in (1), and the involution lifts of its
doubles generate that whole perfect group: they project
onto the factor, so together with its center generate the
group, and perfectness removes the center. Equivalently,
inside each chosen $s$-set the copies with a given sign
generate the associated perfect factor. They are contained
in the corresponding global group. Conjugation by $t$
interchanges the two global groups.

The map
$$
                    L^+\to L,\qquad z\longmapsto zz^t
$$
is a homomorphism by commutation and maps the generating
involutions to the original doubles. Hence it is onto
and its kernel is central, since $zz^t=1$ implies
$z\in L^+\cap L^-$. By [Covers §2](Covers.md) at the
**ambient degree $m$**, its kernel is trivial. A
nontrivial kernel would make every lift of a double square
to the nonidentity central element, whereas the constructed
lifts are involutions. The two global factors are thus
copies of $A_m$ and their product is direct. In particular
each smaller $D_S$ has now become an actual direct product,
with its two factors the natural restrictions to $S$.
This follows from the generators and the displayed
isomorphism. No odd central kernel survives.

## 5. Canonical reconstruction and exclusion

We have $D=L^+\times L^-=\langle D_S: |S|=s\rangle$,
interchanged by $t$ with diagonal $L$. The normalizer argument
of [Nine §6](Nine.md) applies. We give the detail which
avoids any assumption on outer automorphisms in degree six.
For $x=t^g\in N_G(D)$ the rank inequality still gives an
interchange, since $2\lfloor m/2\rfloor-2>1+\lfloor m/2\rfloor$
at $m\ge9$. Thus $L^g=C_D(x)$ as there. Adjusting by $D$,
we can take $L^g$ to be the graph of the identity or
a single transposition on the $m$ letters. Whenever $S$
contains the support of this graph permutation, the
subgroup on $S^c$ and hence $K_S$ are unchanged.
The new diagonal on $S$ is inside the old $D_S$ and
surjects on its two simple factors. Its normal closure
in $K_S$ is exactly $D_S$: it is contained there by
normality, and its normal closure under $D_S$ already
contains both factors. These $D_S$ generate $D$ since
any four letters and two extra letters fit in an $s$-set.
The transport $D^g$ is therefore $D$. The odd index and
transfer contradiction in Nine finish OP.

The proof uses only subsets of the original letters and the
actual table. Choosing signs uses paths of length at most
four from the base and tests on subsets of at most six
letters. Passage through a hypothetical odd cover uses
only involutions and their products and commutators. This
removes both a multiplier input and any requirement to
control the orientation of lifted three-cycles.

## 6. The degree-five boundary

When $s=5$ and $m\ge8$, (1) is an actual product of two
$A_5$ groups. To see that no perfect central odd kernel
is possible, for each odd prime $p$ the Sylow group of
$A_5$ is cyclic or trivial. The inverse image of this
Sylow group in a central extension is abelian, so has
an abelian Sylow $p$-subgroup. Transfer from the perfect
cover to that subgroup on a central element of order $p$
would be its prime-to-$p$ index power, a contradiction.

For $R$ of size four and $S$ of size five containing it,
$D_R$ still lies in $D_S$ by normality. Its two projections
contain $A_R$ and are equal in size. The larger possibility
gives a diagonal or full product of $A_S$ and is excluded
as before. In the smaller possibility the kernels of
projection contain the normal fours in the two $A_4$
groups. Indeed a graph would be the diagonal and contradict
the conjugacies for the noncentral doubles of $A_R$.
Every nontrivial normal subgroup of $A_4$ contains its
normal four. Thus $D_R$ contains both individual regular
fours. Their unordered pair is independent of $S$: a member
of $A_{R^c}$ taking one possible fifth letter to another
centralizes $D_R$ pointwise.

If the edge matchings are consistent around triangles on
six letters, the rest of §§3–5 works at $s=5$ too. For
the square comparison in §3 insert a four-set adjacent
to all four vertices of the square. On their four varying
letters the square uses $ab,ac,cd,bd$, and one can insert
$ad$. This reduces to triangles. At the end, a five-set
containing the prescribed two letters and any given
**three** letters suffices, since the resulting direct
products of copies of $A_5$ contain the natural lifts of
three-cycles. Consistency on triangles over six letters
is an additional condition at this boundary. Sections
1–5 do not assume it in any of the applications with
$s\ge6$.
