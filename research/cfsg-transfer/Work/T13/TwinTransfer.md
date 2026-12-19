# Transfer from the two sets of regular fours

## 1. The assertion and the fixed group

**Theorem TT.** In [RP](Planes.md) with $k\ge3$
the interchanged case is impossible. Consequently with
(M), $X_t=\langle\bar t\rangle\times T_m$ is impossible
for all $m\ge16$, by RP §5 and [LSg](LargeSingleton.md).
The interchanged case itself needs no bound (M).

Assume this case. By (2) of RP it holds for every $i$.
The group $R$ there is elementary of rank $4k$.
Use additive notation on $R$ and write
$$
           L=N_G(R)/C_G(R)\le\operatorname{GL}(R),
           \qquad u=t|_R,\qquad C_R(u)=(u-1)R=V .
$$
One has
$$
       C_G(R)=R\times O(C_G(R)).
$$
Indeed $C_G(R)/R$ has no even order. Otherwise take
a nonidentity $t$-fixed element of order two there,
by invariant Sylow and parity. Its lift centralizes
$t$ after adjustment by $R$, since its displacement
is inverted by $t$, hence lies in $V=(u-1)R$.
This puts it in $C_G(E)=E\times B_0$ of RP §4.
Here $C_G(R)\cap C_G(E)$ has Sylow subgroup $V$,
since $t$ acts nontrivially on $R$ and $E$ contains
all 2-elements of $C_G(E)$. The lift has a nontrivial
image of order two modulo $R$, impossible by taking
its 2-part. The displayed product follows by transfer.

Every element of $C_L(u)$ lifts to an element of
$N_G(R)$ centralizing $t$. Work first modulo
$O(C_G(R))$, where the same displacement argument
over $R$ applies, then use the invariant odd fiber.
Such a lift normalizes $V$ and $E$. An element of
$C_G(E)$ normalizing $R$ acts there by $1$ or $u$.
Its odd part induces the identity by the two layers
$V,R/V$ identified by $u-1$. Thus
$$
    C_L(u)/\langle u\rangle=W_*\text{ on }V,\qquad
    C_L(u)\text{ permutes the }R_i\text{ as the }V_i,          \tag{1}
$$
by the actual realizations in RP. In particular the
only elements here fixing $V$ pointwise are $1,u$.
The rotations $a_i$ from RP are used also for their
induced actions, supported on $R_i$. Each has order
three by the two layers. In (2) of RP set
$\epsilon=1$ if $W_*=W_0$, $\epsilon=0$ otherwise.
With $\nu=\nu_2$,
$$
   \nu(|C_L(u)|)=1+k+\nu(k!)-\epsilon,\qquad
   \nu(|H_t|)=2k+\nu(|C_L(u)|).                                \tag{2}
$$
This uses $\nu((4k+r)!)=3k+\nu(k!)+[r\ge2]$
and the specified allowed $T,r$.

## 2. Actions omitting one four

For a given $i$ the kernel on $R_i$ and $R/R_i$
in the stabilizer of $R_i$ in $L$ is trivial.
It is a $u$-invariant elementary 2-group of maps
from the second space into the first. A nontrivial
one has a nonidentity element commuting with $u$,
which is impossible by the block preservation in (1).

The normalizer of the image of $R$ in $Y_i$ lifts
to $N_{K_i}(R)$, since the preimage of that image
is $R O(K_i)$ and Sylow conjugacy applies. The
actions obtained in $L$ fix $R_i$ pointwise and
preserve its complement $\bigoplus_{j\ne i}R_j$.
Indeed they commute with $a_i$ by the trivial kernel
just proved, and the complement is $C_R(a_i)$.
Thus on this complement we have the exact actions
of the normalizers in both copies of $A_\ell$ in
RP §6. For $j\ne i$ this splits
$$
       R_j=P_{j,+}\oplus P_{j,-}
$$
into two independent binary planes exchanged by $u$.
For the moment they depend on $i$. On the $k-1$
planes of each side we obtain separately at least
$W_0(k-1)$, the even internal sign subgroup of
$S_3\wr S_{k-1}$. These act trivially on the other
side and on $R_i$. In particular there are rotations
of each individual plane. The whole group of rotations
on $R_j$ so obtained has order nine, contains $a_j$
and is normalized by $u$. In fact $a_j$ acts on
the two planes by the same rotation by its action
on the diagonal in RP §6.

For fixed $j$ this order-nine subgroup is independent
of $i$. Use
[OS §3](OuterSylow.md) for the elementary identification
$\operatorname{GL}(R_j)=A_8$. The element $a_j$ is a
single three-cycle since fixed-point free, and
$u_j=u|_{R_j}$ a double transposition. Thus
$C_{\operatorname{GL}(R_j)}(a_j)=\langle a_j\rangle
\times A_5$, with $u_j$ in the second factor. Each
order-nine subgroup projects on an order-three
subgroup there normalized by $u_j$. Its triple
must be the one fixed letter and one of the two
interchanged pairs of $u_j$. Two different ones
generate $A_5$ by overlapping triples and so would
supply $u_j$ **supported on $R_j$ alone** in $L$.
This contradicts (1). The two planes are determined
as the two nonzero fixed planes of nonidentity
rotations in that order-nine subgroup. Hence they
too are intrinsic as an unordered pair.

## 3. The two sides

Let $U$ be the product of the $2k$ independent
rotation groups and $N=N_L(U)$. The centralizer
$C_L(u)$ lies in $N$. Indeed it permutes blocks by
(1), transporting the subgroups of rotations
supported on single blocks. On each block the
transported order-nine subgroup contains the
designated $a_j$ up to inversion. To check this
last point, the transported diagonal rotation agrees
on $V$ with $a_j$ or its inverse, and lies in
$C_L(u)$ with odd order, so agrees on $R$ by (1).
Apply uniqueness in §2. Any element of $N$ permutes
the $2k$ planes. They are exactly the difference
images of elements of $U$ of difference rank two.
Choose bases so that $u$ interchanges the two
planes over each $j$ with matching coordinates.
Thus $N\le S_3\wr S_{2k}$.

On these $2k$ labels join two by an edge whenever
their transposition occurs in the permutation image
of $N$. For every two distinct $j,h$ choose a third
$i$. By §2 there are two disjoint edges pairing their
two sets of labels. Hence either the graph is connected,
or there are two connected components of size $k$
exchanged by $u$, each containing one label over
each $j$.

If connected, the image contains $S_{2k}$ since
transpositions on the edges of a connected graph
generate the symmetric group. The kernel of this
permutation action contains the rotations and the
simultaneous inversions on any two planes. Indeed
§2 supplies such inversions on a pair and conjugating
gives every pair, using the rotations to correct
specific transpositions of the binary planes.
Thus all pure even permutations of the labels in
our bases lie in $N$. Lift them by commutators,
which have even total internal sign, and correct
the internal coordinates by the kernel. Here the
three-cycles are commutators of transpositions and
generate the even permutations. Now exchange the
two labels over exactly two indices and no others.
This centralizes $u$ and fixes $V$ pointwise, yet
is neither $1$ nor $u$ since $k\ge3$, contrary to (1).

Therefore the two components give two sides. Every
element of $N$ preserves or interchanges them by
invariance of the graph. We have, in the matched bases,
$$
      (W_0\times W_0)\rtimes\langle u\rangle
        \ \le N\le\
      (W\times W)\rtimes\langle u\rangle .                      \tag{3}
$$
To verify the lower bound, for any pair on the
same side we have simultaneous inversions as above,
now directly by choosing an omitted $i$. Also the
transposition of these two planes from §2 can be
taken to be an interchange by mutually inverse
linear maps, identity elsewhere. This is the
letter interchange of two four-sets in one factor.
Its internal signs are equal in any bases, hence
can be corrected to give the pure interchange.
This proves the lower bound.

The side-preserving subgroup is now $W_0^2$, the
subgroup of $W^2$ of equal internal signs, or $W^2$.
Indeed take the subgroup of the two binary signs,
invariant under the swap. The centralizer of $u$
in $N$ is $\langle u\rangle$ times the diagonal
of $W_0,W,W$ respectively. By (1) this diagonal
is the group $W_*$ in each case.

## 4. Red involutions and the Sylow groups of $L$

Write $\widehat N$ for the inverse image of $N$ in
$N_G(R)$. Every red $x\in\widehat N$ interchanges
the sides. To prove this, $x$ cannot belong to $R$
because $|R|=2^{4k}$ and $H_x$ has rank at most
$1+2k$. For the latter bound use the elementary
orbit count in [Fusion §2](../../HighRank/standard/Fusion.md),
subtracting one for parity when a pair orbit occurs
in the alternating case. With no pair orbit the rank
is at most $2k$ on the letters since only orbits
of size a multiple of four contribute. In the
symmetric case $r\le1$. Thus
$$
       \dim C_R(x)=2k,\qquad C_R(x)=(x-1)R.
$$
The upper bound uses $C_R(x)\langle x\rangle$,
and the lower bound follows from $(x-1)^2=0$.
The image $b$ of $x$ in $N$ therefore has order two.
The same displacement correction and odd lifting as
in §1 maps $C_{\widehat N}(x)$ onto $C_N(b)$.
Consequently
$$
             \nu(|C_N(b)|)\le 1+k+\nu(k!)-\epsilon.             \tag{4}
$$

If $b$ preserves both sides, let $s_i$ be its number
of transpositions on labels of side $i=1,2$, and
$q_i=k-2s_i$. Every fixed plane must have a nonidentity
internal involution by the fixed dimension, since
each exchanged pair contributes two fixed dimensions
and each fixed plane contributes at least one.
On that side its centralizer in $W$ has 2-valuation
$$
                        k+\nu(q_i!)+\nu(s_i!).
$$
Indeed normalize bases for the exchanged pairs
and the internal involutions. Each fixed plane allows
a group of order two, each exchanged pair allows
the diagonal $S_3$ and an interchange, and equal
blocks permute freely. Hence the lower bound in
$N$ is the sum of these valuations minus $2,1,0$
respectively for the three possibilities of §3.
If $k\ge4$, each $\nu(q_i!)+\nu(s_i!)\ge1$ and
$\nu(k!)\le k-1$. This contradicts (4) in all three
cases. For $k=3$, $W_0^2$ is impossible since each
side has odd internal sign. The other cases give
a contradiction except possibly for equal signs
with $s_1=s_2=1$ in the middle group. In that case
the two side actions are conjugate in $W$ and the
centralizer also has a swap with mutually inverse
adjustments, giving another factor two. This proves
the assertion.

Let $P_0$ be Sylow in $N$ at two through $u$.
We show $P_0$ is Sylow in $L$. Each $L$-conjugate
$b$ of $u$ in $P_0$ is the image of a red involution
in $\widehat N$, by lifting its conjugator. So it
is a swap, of the form $u(w,w^{-1})$. In the first
case of §3, $w\in W_0$. In the other cases $w\in W$.
Conjugation by $(w,1)$ or its inverse in the upper
group of (3) preserves $N,U$ and identifies $b$ with
$u$. In particular $C_N(b)$ has the order of $C_L(u)$
and thus equals $C_L(b)$.

We recover $U$ from this centralizer inside $L$.
Put $A_b=O_3(C_L(b))$. In the coordinates for $b$
it is exactly the diagonal product of $k$ rotation
groups. Indeed after dividing by the rotations the
group $W_*$ acts by a binary sign subgroup and $S_k$.
The permutation action on those signs is faithful,
even for the even sign subgroup since $k\ge3$.
A normal 3-group in the quotient centralizes the
sign subgroup and hence is trivial. Now
$$
                  U=O(C_L(A_b)).                              \tag{5}
$$
In fact $C_L(A_b)$ contains $U$ and embeds on
the $k$ four-spaces in
$\operatorname{GL}_2(4)^k$, since the separate diagonal
rotations define the blocks and the field actions.
Its centralizer of $b$ is $A_b\times\langle b\rangle$
by the description of $C_L(b)$. A Sylow 2-subgroup
through $b$ therefore has order two, by normalizer
growth. Thus it has a normal odd complement by
transfer. On each block the centralizer of the
diagonal rotation is $C_3\times A_5$ as in §2.
An odd subgroup of $A_5$ containing a three has
order three. Order fifteen is impossible since both
Sylow groups would be normal and no order fifteen
occurs. Hence the odd complement has order at most
$9^k$, proving (5).

Applying (5) to $u$ and its conjugates by $N_L(P_0)$
gives $N_L(P_0)\le N$. Normalizer growth proves the
Sylow assertion.

## 5. Abelian subgroups of the Sylow lift

In $N$ choose $P_0$ inside the group of label
permutations at two and internal flips, using the
same fixed order-two subgroup of $S_3$ on each plane.
This is possible by taking Sylow permutation groups
of $S_k$ matched on the two sides, all permitted
binary signs and $u$, giving full 2-part. Let $P$
be a Sylow lift over $R\times O(C_G(R))$ through
$t,R$ in $\widehat N$. Then $P$ is Sylow in $N_G(R)$
by §4.

We bound abelian subgroups $B\le P$. Let $c$ be the
number of orbits on the $2k$ labels of the permutation
image of $B$, and $d$ the number on which the kernel
of that permutation action in the image of $B$ on $R$
induces some nonidentity flip. Because this image
is abelian, pure flips are constant over each orbit.
The permutation image has binary logarithm of its
order at most $2k-c$, by regularity on each orbit
after taking the faithful quotient there, and
$\log_2 h\le h-1$ at length $h$. Consequently
$$
     \log_2|B/(B\cap R)|\le 2k-c+d,\qquad
     \dim(B\cap R)\le 2c-d .
$$
For the second inequality a fixed vector is determined
on each orbit by its value in one plane, restricted
to a line if a flip acts. Thus $|B|\le |R|$, with
equality only if $c=2k$ and the image contains
every individual flip active in it.

In the first two possibilities of §3 an individual flip
is forbidden. Thus $R$ is characteristic in $P$.
Then $P$ is Sylow in $G$, by normalizer growth.
Transfer to $\widehat N$ followed by the action on the
two sides is nonzero at $t$ by §4 and the odd index,
as in [SC §5](Singleton.md). This is impossible.

## 6. The full sign group

Now $N=W^2\rtimes\langle u\rangle$. Put
$B_1=O(C_G(R))$, so $\widehat N/B_1$ is an extension
of $N$ by $R$. This extension splits. Indeed take
a Sylow three of the inverse image of $U$ in the
extension. It maps isomorphically onto $U$ and
has normalizer surjecting onto $N$ by Sylow conjugacy.
The normalizer intersects $R$ in $C_R(U)=0$.
By conjugating the complement by $R$ we can take
$tB_1$ to be the pure swap in that complement, since
$C_R(u)=(u-1)R$. In this model the image of $P$
is the full inverse image of $P_0$.

Inside $P$ the inverse image of the pure flips is
$$
                  D=D_8^{\,2k}
$$
where $D_8$ has order eight and is generated by
a binary plane and its flip. This follows in the
split model, valid on $P$ by odd kernel. Here $t$
interchanges matched factors with corresponding
coordinates. The subgroup $D$ is characteristic
in $P$. Indeed §5 puts every abelian subgroup of
order $|R|$ inside $D$, and these generate $D$.
In each factor use its plane or the four generated
by the flip and the fixed line, independently.

Put $M=N_G(D)$. Its subgroup $C_G(D)$ is
$Z(D)\times O(C_G(D))$ since it lies in
$C_G(R)=R\times B_1$ and its 2-elements are exactly
$Z(D)$. Write
$$
              \bar M=M/(D\, O(C_G(D))) .
$$
It acts on the $2k$ central involutions of the
individual factors, with a 2-group as kernel.
Indeed in $D/Z(D)$ a nonzero vector supported on
$h$ factors has commutators generating an $h$-space
in $Z(D)$, by the independent nondegenerate plane
pairings. Thus the individual planes and corresponding
central lines are intrinsic. When these labels are
fixed the action on each plane preserves the square
map, which has just one nonzero nonsingular vector.
Its group has order two. The remaining central
displacements form a binary group of linear maps,
and dividing out inner automorphisms preserves
the kernel bound.

The permutation image contains
$(S_k\times S_k)\rtimes\langle \bar t\rangle$ in
the labels just used. Indeed in the split model
over $B_1$ the pure permutations of the two sides
normalize the indicated product of dihedral groups.
Lift to $N_G(R)$ and adjust by $B_1$ to normalize
$D$ itself by Sylow conjugacy in $DB_1$. This
does not change the actions on the central lines
inside $R$.

We claim
$$
             |C_{\bar M}(\bar t)|\le 2 k! .                     \tag{6}
$$
First every such centralizing element lifts to
$C_M(t)$. Modulo the odd kernel, a displacement lies
in $D$ and is inverted by $t$. In the matched halves
it has form $(d,d^{-1})$ and can be removed using
$(d,1)$ or its inverse. Then use the invariant
odd fiber. The subgroup $\Delta=C_D(t)$ is a
diagonal product of $k$ dihedral groups, of order
$8^k$, normalized by $C_M(t)$. In the letters at
$t$, $\Delta$ acts faithfully since $t\notin D$,
$B_t$ is odd and $t$ centralizes $B_t$. It contains
the regular fours $V_i$. It acts on them by $k$
independent transvections, by the split plane model.
Thus it preserves their individual supports and
projects there onto independent Sylow groups
$D_8\le S_4$. Its image in the product of these
Sylow groups is onto, since it contains all the
fours and the independent actions modulo them.
In particular this projection is an isomorphism.
For $T=A$ here $r=2,3$ by (1) and the full sign
case. The spare action supplies the sign correction,
with image generated by a transposition. For $T=S$
there is at most one spare letter.

A letter normalizer of this $\Delta$ permutes
the $k$ four-orbits and normalizes the indicated
Sylow actions between matched orbits. Each Sylow
group of $S_4$ is self-normalizing by its unique
central double, so there are at most $8^k k!$
actions on those letters. The kernel on the remaining
letters contributes nothing. In the alternating
case a permutation supported there normalizing
$\Delta$ centralizes the spare transposition by the
faithful projection, and is even. The central
coordinate at $t$ therefore gives an upper bound
$2\cdot8^k k!$ in $X_t$ for the image of $C_M(t)$.

We must also account for the odd kernel $B_t$ in
(6). The subgroup $B_t\cap C_M(t)$ centralizes
$\Delta$, since it normalizes it and is normal of
odd order in $H_t$ before intersection. Thus it
fixes each diagonal product of matching central lines.
In the permutation action this allows only swaps
within individual pairs. Its image there, and then
in the 2-kernel of $\bar M$, is trivial by odd order.
Since $\Delta$ is killed in $\bar M$, division by
$8^k$ now proves (6).

The bound is attained in the permutation image by
the diagonal permutations and $\bar t$, provided
the lifts centralize $\bar t$ in $\bar M$. We check
this explicitly. Use the pure diagonal permutations
in the split model modulo $B_1$, and adjust their
lifts by $B_1$ to normalize the Sylow group
$D\langle t\rangle$ in $D\langle t\rangle B_1$.
Then they preserve $D$ and fix $t$ by injectivity
on the indicated Sylow group and their prescribed
action modulo $B_1$. Thus (6) is attained already
in the image of the actual centralizer. The 2-kernel
of the permutation action of $\bar M$ is now trivial,
since otherwise it has a nonidentity fixed element
under $\bar t$.

It follows that $\bar M$ is exactly the group of
permutations preserving the unordered pair of sides.
Any further permutation would conjugate a within-side
transposition to a crossing one, generating the full
symmetric group with the known permutations. This
would give additional independent swaps in the
centralizer of $\bar t$, contrary to (6).
Consequently
$$
       |M|_2=|D|\cdot 2\,(k!_2)^2=|P|.
$$
Here $P$ lies in $M$ and $D$ is characteristic
in $P$, so normalizer growth proves $P$ Sylow
in $G$. Every red involution in $M$ is $M$-conjugate
into $P$, where its action on the central lines is
the label permutation of §4, hence interchanges
the sides. Transfer to $M$ followed by the permutation
of the sides is again nonzero on $t$, a contradiction.
This finishes TT.

## 7. Arithmetic scope

Every action in §§1–6 is obtained from genuine
subgroups of $G$ or subquotients in their action
on $R,D$. The linear groups have maps enumerable
by at most $n^n$ words on $n=|G|$ entries. The
edge graph uses $2k\le n$ labels and connectivity
uses paths of length at most $2k-1$. The valuations
in §§1,4–5 use bounded factor counts and orbit
lengths, and the single large normalizer in §6
only Sylow, subgroup and quotient searches on the
given table. The order-threes argument uses explicit
groups of degrees five and eight by OS §3. All
transfer maps are the finite coset products of
[Part I](../../OddOrder/02-solvable.tex). No step
in TT requires an indexed proper-section hypothesis.
Together with RP and LSg this gives the stated
uniform contradiction in $I\Sigma_1$.
