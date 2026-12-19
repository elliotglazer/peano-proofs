# Two six-letter actions at degree ten

## 1. Statement

Let $G$ be finite nonabelian simple, $t$ an involution and
$H=C_G(t)$. Suppose $L=A_{10}$ is a normal subgroup of $H$
and
$$
             H/B=\langle\bar t\rangle\times A_{10},\qquad
                     B=O(H),
$$
where $L$ maps to the alternating factor. Thus
$H=\langle t\rangle\times L\times B$ by normality and
orders. Use additive notation on elementary abelian groups.

**Theorem TI.** Every double $d\in L$ admits a conjugation
interchanging $t,td$ and centralizing the alternating group
on the spare six letters. In particular [Overlap](Overlap.md)
at $s=7$ reduces this case to the fixed-group test of
[SevenClassical](SevenClassical.md).

The problem with the six spare letters is that their
alternating group may have automorphisms which do not
preserve the natural letters. We will first obtain an
interchange fixing a regular four on those letters.

## 2. The ten-point orbit

Take the regular fours $V_1,V_2$ on the letters $1,\dots,4$
and $5,\dots,8$, respectively. Put
$$
                    V=V_1\oplus V_2,\qquad
                    E=\langle t\rangle\oplus V .
$$
As in [SmallFusion §§1–2](SmallFusion.md), the group
$\mathcal A=\operatorname{Aut}_G(E)$ moves $t$. The proof
uses isolation and the three possible elementary groups
of rank four in $A_{10}$. Also
$\mathcal A_t=W$ is the full group on the two planes
of order $72$, correcting parity with the two spare
letters. No pure alternating involution in $H$ is
conjugate to $t$ by [Fusion §2](Fusion.md). Consequently
the orbit of $t$ lies in $t+V$. Its differences span
$V$, by the rotations of both planes and the interchange.

If a weight-one displacement occurs, the proof of
[SmallFusion §1](SmallFusion.md) gives all translations,
fixing $V$ pointwise. We finish this case below. Assume
for now that there is no such displacement **in the
normalizer**. Then the orbit has size ten, consisting of
$t$ and $t+v$ for $v$ nonzero on both planes. On the
complementary six labels
$$
              \mathcal B=\{t+v:0\ne v\in V_1
                                      \text{ or }0\ne v\in V_2\}
$$
the action of $\mathcal A$ is faithful, since they span
$E$. Hence $\mathcal A=S_6$ by its order. In this model
$E$ is the binary permutation space on the six labels
modulo the line of all ones. Indeed the six generators
sum to zero and this is their only relation. The ten
points of the orbit correspond to the partitions into
two triples, represented by the sum of the three labels
in either triple. In particular $t$ is the partition
given by the planes.

In fact none of the six labels is conjugate to $t$ even
in $G$. Otherwise all six are conjugate, and at any
such label $x$ the stabilizer in $\mathcal A$ has order
$120$. In the quotient at $x$, $E$ consists of the
central line and an elementary group of rank four in
$A_{10}$. Its normalizer action gives the entire stabilizer
at $x$, by lifting through the odd kernel. The possibilities
are as follows.

| Action on the ten letters | Order of the normalizer action |
| --- | --- |
| Two regular fours and two fixed letters | $72$ |
| One regular four and even flips on three pairs | $36$ |
| Even flips on five pairs | $120$ |

Indeed a block action on a regular four is the full $S_3$
on its three nonzero elements. Pair permutations are all
realized and the parity correction in the middle case is
an individual flip, which commutes with the even flips.
In each case the orbits on letters force these to be
the only actions. These lists are exhaustive by the orbit
and parity argument of [Fusion §2](Fusion.md).

Thus at $x$ we have five pairs. The five differences
$x+y$, $y\in\mathcal B-\{x\}$, form one orbit of length
five under its stabilizer. They are pure alternating
involutions at $x$ since $y$ is a conjugate. In the
even flips on five pairs the orbit of length five has
four flips. But for $y$ from the same plane as $x$,
the difference is a double on that plane in the
original coordinates. It centralizes together with $x$
the actual $A_6$ on the spare letters. This is impossible,
since the centralizer of four flips on ten letters is
solvable and the odd kernel is solvable by I. Thus no
double $d$ has $td\in t^G$ in the ten-point case.
All $ta$ with $a$ a product of four transpositions do
belong to $t^G$, by $L$-conjugacy.

We exclude this ten-point case in §§3–7.

## 3. A second six-letter action

Consider the five pairs
$$
       (1,2), (3,4), (5,6), (7,8), (9,10).
$$
Use $p_i$ as a formal notation for the flip of pair $i$.
Even sums are actual elements of $L$. Set
$$
 \begin{aligned}
   V'&=\langle p_i+p_j:i\ne j\rangle,\qquad E'=\langle t\rangle+V',\\
   u_1&=p_1+p_2,\qquad u_2=p_3+p_4,\qquad z=u_1+u_2,\\
   h_1&=p_1+p_5,\qquad h_2=p_3+p_5 .
 \end{aligned}
$$
In particular $E\cap E'=\langle t,u_1,u_2\rangle$.
The six members of $E'$ conjugate to $t$ are exactly
$$
     b_0=t,\qquad b_i=t+\sum_{j\ne i}p_j\quad(1\le i\le5).
$$
They sum to zero, and they span $E'$ by their pairwise
differences. At $t$ the action on the remaining five
is the full $S_5$.

We claim that $\operatorname{Aut}_G(E')=S_6$ on these
six labels. Let $x=t+z$. In the common centralizer
$F=C_G(t,x)$ one has
$$
         F/O(F)=\langle t\rangle\times(2^4:S_4).
$$
This is the group of the four moved pairs with parity
corrected on the fifth. Its odd core is trivial by
centralizing the normal flips, so $O(F)=B$. The image of
$E'$ is the characteristic normal elementary group of
rank five here. Indeed any normal elementary subgroup
of rank five would project trivially to $S_4$. The
only nontrivial possibility is the normal four, whose
fixed space on the four flips has rank one. That
projection gives total rank at most $2+1+1=4$.
This proves the assertion of characteristicity.

The involutions $t,x$ admit an interchange, since at
either involution every distinct commuting conjugate
has four flips. Transport one and adjust in the
centralizer of the target. This interchange preserves
$F$ and its characteristic subgroup modulo the odd
kernel. Adjusting by $B$ therefore gives an interchange
normalizing $E'$ itself. The claim follows by transitivity
and the order of the stabilizer.

Write $N=N_G(E)$, $N'=N_G(E')$. We have
$$
             C_G(E)=E\times B,\qquad C_G(E')=E'\times B.
$$
For the first, parity excludes the lone spare transposition.
For the second the action of five pair permutations on even
flips is faithful and the centralizer preserves the pairs
individually. Thus $|N|_2=|N'|_2=32\cdot16=512$.

## 4. A common Sylow subgroup

Let
$$
          s=(1\,5)(2\,6)(3\,7)(4\,8)
$$
and let $P=\langle E,h_1,h_2,s\rangle$. Its action on $E$
is the Sylow group of $W$ generated by one internal
transposition on each plane and the interchange.
Thus $|P|=256=|H|_2$. The same group normalizes $E'$.
On the first eight letters its alternating-coordinate
part is a Sylow group of $S_8$, with parity corrected
on $(9,10)$. In particular
$$
                        N_H(P)=P\times B .
$$
To verify the self-normalizer on letters, the orbits
of lengths eight and two are preserved. A Sylow group
on the first eight is the full binary pairing group.
Its center is generated by the flip of all four pairs,
so a normalizer preserves the pairs and acts on them
by a normalizer of the Sylow group of $S_4$. Repeating
at four letters gives just the Sylow group itself,
as can also be read from the successive wreath products.

Choose Sylow groups of $N$ and $N'$ containing $P$.
Each has $P$ of index two and lies in $N_G(P)$.
Here $Z(P)=\langle t,z\rangle$ by the same description
of the eight-letter Sylow center, and only $t,t+z$
are conjugate to $t$ there. Hence
$[N_G(P):N_H(P)]\le2$, with equality by either of
the chosen Sylow groups. In particular $N_G(P)$ is
generated by $P\times B$ and either Sylow group.
It normalizes both $E$ and $E'$. We can take a single
Sylow group $S$ of order $512$ normalizing both.

On the six labels of $E$, $S/E$ is the Sylow group of
$S_6$ containing the action of $P/E$. Name the three
pairs of labels as follows.

* The first two are the two transposed pairs of $h_1,h_2$
  on the respective triples. Denote their transpositions
  by $\alpha,\beta$.
* The last is $\{t+u_1,t+u_2\}$; denote its transposition by
  $\gamma$. The permutation $s$ exchanges the first two
  pairs and interchanges the last two labels.

Thus $S/E$ is generated by $\alpha,\beta,\gamma,s$.
To check that this is forced, $P/E$ has orbits of
length four and two on the six labels. A Sylow group
containing it must preserve both orbits since each
lies in an orbit of $2$-power length. On the four
labels the induced order-eight group is already Sylow,
and the order-sixteen product with the last
transposition is the only choice.

On the $b$ labels of $E'$ there is the corresponding
description. The action of $E$ contains the transpositions
$(b_1\,b_2),(b_3\,b_4)$ and $s$ interchanges these
two pairs. The action of $P/E'$ fixes $b_0,b_5$ and
is Sylow on the other four. Hence $S/E'$ contains
$$
                          \gamma'=(b_0\,b_5).
$$

## 5. The common Sylow group is Sylow in the ambient table

We show $N_G(S)\le N$. Suppose $F\triangleleft S$ is
elementary of rank five, and let $D=FE/E$ be its
permutation image on the six labels of $E$. We have
$$
                   [E,D]\le E\cap F\le E^D ,
$$
where the fixed-group and displacement notation uses
the action of $S/E$. Each orbit of $D$ has size at most
two. On an orbit of size four two independent translations
would have second difference on a basis label equal
to the sum of the four labels, nonzero modulo the
all-ones vector. This violates the display. A larger
elementary orbit does not fit. The normality of $D$
in $S/E$ now implies
$D\le\langle\alpha,\beta,\gamma\rangle$.
Indeed an element exchanging the first two pairs,
together with its conjugate by $\alpha$, generates
a transitive group on those four positions.

Let $r$ of the three transpositions be active in $D$.
The fixed space on $E$ has dimension $5-r$ unless
$D$ is generated by the triple transposition, when
it has dimension three. To check the exception, a
vector fixed modulo all ones is constant on every
active pair for an element having a fixed label.
If a triple transposition is present together with
another nonidentity element, the triple is itself
a product of two elements having fixed labels, so
the ordinary equations apply. For the triple alone
one may also take a vector changing on each pair.
The exceptional case cannot have total rank five.
It follows by counting ranks that $D$ is the whole
group of the $r$ independent transpositions and
$E\cap F=E^D$. By the interchange in $S/E$ the
possible active sets are empty, just the last pair,
the first two, or all three.

When $r=1,2$, some member $t_0$ of the ten-point
orbit in $E$ is fixed by $D$. Use a partition keeping
each active pair inside a triple, using different
triples for two pairs. Then $t_0\in F$. Transport
$t_0$ to $t$ by $N$. In this description $D$ uses
one or two internal transpositions, each on a
different triple of $W$. In the quotient at $t$,
the image of $F$ on letters replaces exactly those
regular four-orbits by pairs, and uses the spare
pair as well. Indeed it contains the fixed regular
double on each affected plane and an involution
acting on that plane by a transposition of its
three labels. The latter is an actual transposition
of two letters on this four-set. These two commuting
permutations give exactly two pair-orbits there.
On unaffected planes the full regular four remains.
The rank-four image modulo $t$ now requires use of
the spare pair and all even flips by parity. Thus

* for $r=1$ we have one regular four and three pairs.
  The stabilizer action at $t_0$ has order $36$.
  Exactly ten elements of $F$ are conjugate to $t$,
  namely $t_0$ and the nine choices combining a
  nonzero regular double with two of the three flips;
* for $r=2$ we have five pairs. The stabilizer
  action has order $120$, and exactly six members
  are conjugate to $t$.

Consequently neither $F$ is conjugate to $E$: for $E$
the stabilizer action at each of its ten conjugates
of $t$ has order $72$. Moreover the first type is
not conjugate to $E'$, by the different counts.

When $r=3$, take lifts in $F$ of $\alpha,\beta$,
writing them $h_1 v,h_2 w$ with $v,w\in E$.
Their orders force $v$ fixed by $\alpha$, $w$ by
$\beta$. Their commutation forces
$[v,h_2]=[w,h_1]=1$ since these two displacements
must agree and lie in the disjoint lines of $u_2$
and $u_1$. Thus $v,w$ lie in
$E^{\langle\alpha,\beta\rangle}=\langle t,u_1,u_2\rangle$.
Both lifts therefore belong to $E'$, as does
$E^D=\langle u_1,u_2\rangle$. Hence $F\cap E'$
has rank at least four, and exactly four since
$F\ne E'$ by the projection $D$.

If an element of $N_G(S)$ took $E$ to this $F$, its
inverse would take $E'$ to a normal elementary
subgroup of rank five meeting $E$ in rank four,
hence of the first type $r=1$. We just excluded
that conjugacy. The empty active set gives $F=E$.
This proves $N_G(S)\le N$, so $S$ is Sylow in $G$
by the normalizer condition applied to any larger
$2$-group.

## 6. A character on the first normalizer

In $N$ the subgroup $B=O(C_G(E))$ is normal. The
quotient
$$
                           N/BV
$$
is a central extension of $S_6$ by the line of $t$,
as $V$ is the span of the orbit differences. Every
involution in $S_6$ has involutive lifts in this
extension. Representatives of the three types are
$h_1,h_1h_2,s$ in $H$, and every other lift of the
same image differs by the central involution.

A Sylow group of this extension splits over that
line. Indeed choose a Sylow $D_8\times C_2$ on
four and two labels. Lift two reflection generators
whose product has order four downstairs. Their
product upstairs has fourth power one, since its
square lifts an involution. Thus they generate a
dihedral group of order eight. The further lifted
involution commutes with them because the products
of commuting involutions lift involutively. This
gives the required complement. The projection of
the Sylow group onto the central line transfers
to a homomorphism on the extension still nonzero
at $t$, since $t$ is central and the index is odd.
Inflate it to
$$
                   \lambda:N\longrightarrow\mathbf F_2,\qquad
                 \lambda(t)=1,\quad \lambda(BV)=0 .
$$

Every conjugate of $t$ in $N$ fixes at least one
of the ten positive labels, that is, a partition
into two triples. A single transposition can be
kept in a triple, two can be put one in each, and
three interchange the triples by placing one member
of each pair on each side. Conjugating inside $N$
we may thus arrange that the involution fixes $t$.
It then lies in $N_H(E)$ and is $t$ or $t$ times
a product of four transpositions. Its projection
on the six labels is one of only three kinds.

1. Identity, in which case $\lambda$ takes value one.
2. An internal transposition. This occurs for a
   transposition in one four-set, a double on the
   other, and the spare flip. The value is
   $1+\lambda(h_1)$.
3. A triple transposition, from exchanging the two
   planes of letters by an involutive matching.
   The value is $1+\lambda(s)$.

Indeed for a block-preserving involution the counts
on the two blocks and spare letters are $(2,2,0)$ or
$(1,2,1)$ up to order. In the exchange case the
matching moves all eight letters, and all matchings
are conjugate by permutations within the blocks,
with parity corrected on the two spares.
In the second case the two internal transpositions
are conjugate by $s$, and multiplying by $V$ does
not affect $\lambda$. In particular the projection
cannot be a double transposition on the labels.

## 7. The second normalizer forces the two values to agree

In $E'$ one has
$$
       h_1=b_1+b_5,\qquad h_2=b_3+b_5,\qquad
       h_1+h_2=b_1+b_3 .
$$
We claim there is an involution $x\in S$ inducing
$\gamma'=(b_0\,b_5)$ on $E'$ such that both $x$ and
$x h_1h_2$ are conjugate to $t$.

To see this work at the fixed label $b_2$. By the
transitive action of $N'$ on the six labels, $E'$
is the five-pair group at $b_2$ as well. The other
five labels index its five pairs: the label indexed
by a pair is $b_2$ times the even flip of all the
other pairs. Thus $b_1+b_3$ flips precisely pairs
$1,3$ in this indexing. We can interchange pairs
$0,5$ by matching their letters, and also flip
pairs $1,4$, leaving pair $3$ fixed. Multiply
this even permutation by $b_2$. The result induces
$\gamma'$ and is a conjugate of $t$ by the four
transpositions in the permutation. Multiplication
by $b_1+b_3$ changes the two extra flips to $3,4$,
giving another such conjugate. This takes place in
the actual alternating factor at $b_2$. Indeed the
five-pair model was transported by an element of
$N'$ carrying $t$ to $b_2$. The constructed
involution lies in $S$: the preimage in $N'$ of
$\langle\gamma'\rangle$ has quotient by the common
odd kernel $B=O(C_G(E'))$ of order $64$, covered
by the part of $S$ above that subgroup. Adjust the
involution into this Sylow group by $B$ if necessary.
This leaves $E'$ pointwise fixed and proves the claim.

The image of $x$ on the first six labels is outside
$P/E$, since $x$ moves $t=b_0$. It fixes $u_1,u_2$
individually, by their descriptions $b_1+b_2,b_3+b_4$.
Thus it lies in
$$
                      \gamma\langle\alpha,\beta\rangle .
$$
It cannot be a double transposition by §6. Multiplying
by $h_1h_2$ changes its image by $\alpha\beta$, so
one image is single and the other triple. But
$\lambda(h_1h_2)=0$ by conjugacy of the two factors.
The claim and the three possibilities in §6 give
$\lambda(h_1)=\lambda(s)$ as required.

Adding the permutation sign on the first six labels
if necessary makes both values zero, still with
$\lambda(t)=1$. We have now obtained $\lambda=1$
on every conjugate of $t$ in $N$. By §5 the index
$[G:N]$ is odd. Transfer at $t$ contradicts
perfectness. This rules out the ten-point case.

## 8. The remaining interchanges

We have the simultaneous translations fixing $V$
in §2. In particular for a double $d$ on the first
plane take an interchange of $t,td$ centralizing $V$.
It normalizes the terminal derived group of
$C_G(t,d)$, which is the actual $A_6$ on the
remaining six letters by the proof of [Nine §2](Nine.md).
It fixes the second regular four pointwise. We justify
that its action on the six letters is natural.

The two classes of fours in $A_6$ are the regular
fours on four letters and the even flips on three
pairs. This follows by counting orbits, and each
type is a single class by correcting parity in its
normalizer in $S_6$. The automorphism preserves
the regular class by the fixed four. Identify the three-cycles by
their action on the regular fours, indexed by the
complementary two-subsets. A single three-cycle
fixes three of these and a product of two disjoint
three-cycles fixes none. Hence the automorphism
preserves the three-cycles. The elementary recognition
of a permutation embedding preserving these cycles
in [Alternating §1](Alternating.md) now gives a letter
permutation. It can be corrected by a member of
$C_G(t,d)$ as usual, compensating parity with a
flip on the first four letters. This proves TI.

## 9. Checks of scope

The two label sets play different roles. The first
consists of six vectors outside the $t$-class and
the second of six vectors inside it. Only their
respective linear actions are identified with
symmetric groups. In using $N$ and $N'$ together
we passed through the common odd kernel only for
lifts of $2$-subgroups, never for identification of
two involutions in distinct kernels. Their images
on the first and second six labels are read in
the same Sylow table $S$. All ranks here are at
most five on the elementary groups. The Sylow
calculation, central quotients and two transfers
are the ordinary bounded group operations of
[I.1–2](../../OddOrder/02-solvable.tex).
