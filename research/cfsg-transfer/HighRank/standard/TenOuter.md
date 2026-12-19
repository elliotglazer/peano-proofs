# The split outer case at degree ten

## 1. Hypotheses and charges to smaller sections

Assume throughout that $G$ is nonabelian simple, $t$ an
involution, $H=C_G(t)$ and $L=A_{10}$ normal in $H$ with
$$
        H/B=\langle\bar t\rangle\times S_{10},
            \qquad B=O(H),                                    \tag{1}
$$
the given $L$ mapping to the pure alternating group. Retain
the terms singleton and natural double interchange of
[SmallInterchanges](SmallInterchanges.md). An element in
$t^G$ with permutation a product of $k$ transpositions is
said to occur at $k$. Distinguish the two central coordinates
unless the splitting is explicitly chosen.

The following statements about proper sections will be used.
They keep the catalogue and data qualifications separate from
the local group arguments.

* **Seven.** For a simple nonabelian section $J$ of a proper
  subgroup with an involutory automorphism $\tau$, suppose
  $C_J(\tau)$ has the actual normal $A_7$ and the quotient
  in [SevenClassical §1](SevenClassical.md). Then $J=A_9$
  with $\tau$ a transposition.
* **Eight.** With an actual normal $A_8$ and quotient as in
  [EightClassical §1](EightClassical.md), assume in addition
  $\tau\sim\tau a$ in $\operatorname{Aut}(J)$ for some
  involution $a\in A_8$. Then $J=\operatorname{PSL}_4(4)$
  in the field case of that paper or $J=\mathrm{HS}$ with
  $\tau$ outer, $C_J(\tau)=S_8$ and the single-transposition
  conjugacy of §3 below.

Here and in the sequel a reference to the catalogue is only
for simple sections of **proper** subgroups. Seven follows
under that hypothesis from [SevenClassical](SevenClassical.md),
[AlternatingTest §6](../outer/AlternatingTest.md) and
[Normal §1](../balance/Normal.md), with their respective
matrix, exceptional and finite table hypotheses. Indeed
the conjugacy in SevenClassical is used only to exclude
the terminal alternating case. There the permutation
involution must be a transposition, since two or more
pairs give a normal $2$-subgroup exceeding $2$ as in
[NineClassical §2](NineClassical.md). Its fixed alternating
group determines the degree. Eight follows using
[EightClassical](EightClassical.md),
[AlternatingTest](../outer/AlternatingTest.md) and
[Normal §1](../balance/Normal.md). In the eight-letter
quotient test the order $40320$ for the remaining outer
involution forces the full $S_8$.

Under these tests we will prove the following reduction.

**Theorem TO.** A singleton occurs. There is a unique choice
of splitting in (1) for which every pure singleton occurs.
With this choice lift the group of five disjoint pair flips
and $t$ to
$$
         E'=\langle t,p_1,p_2,p_3,p_4,p_5\rangle .
$$
The induced action of $N_G(E')$ is $S_6\times C_2$, with
$S_6$ the ordinary permutations of the six displayed basis
vectors and the extra central involution complementing each
basis vector in their total sum. The members of $E'$ in
$t^G$ are either all odd words or just the words of weight
one and five. For $z=t+p_5$, $K=C_G(z)$, the group
$K$ contains an interchange of $t,p_5$ centralizing the
alternating group $A=A_8$ on the remaining letters. It also
contains a transporter
$$
                  t\longmapsto t+p_1+p_2+p_3+p_4 .             \tag{2}
$$
If a double occurs, no interchange on a double induces a
natural action on its six spare letters.

## 2. A three-cycle that must not be centralized

No natural double interchange exists. Otherwise by conjugacy
they all do, and [Overlap](Overlap.md) with $s=7$ gives a
section in Seven where $\tau$ is conjugate to $\tau a$ for
a double $a$. A transposition on the two extra letters of
$A_9$ cannot be conjugate to its product with that double.

In fact a conjugation from $t$ to $ta$ for a double $a$
cannot centralize even one three-cycle on its spare letters.
To see this, $F=C_G(t,a)$ has terminal derived group the
actual $A_6$ on the spare letters, as in
[SmallInterchanges §2](SmallInterchanges.md). At $ta$ this
is also the natural $A_6$ on the letters off the double
there. The given conjugation would show that the fixed
three-cycle is a single three-cycle in both descriptions
of the letters. Some interchange of $t,ta$ exists by
that same section. Its action on this $A_6$ therefore
preserves three-cycles, since it maps the natural class at
$t$ to the natural class at $ta$, and the classes meet.
By [Alternating §1](Alternating.md) this action comes
from a letter permutation. Correct it by $F$ to obtain
the prohibited natural interchange.

We also exclude a transporter
$$
   t\longmapsto y\in H\cap t^G
   \quad\text{centralizing a spare three-cycle, with $y$
          acting by three transpositions}.                   \tag{3}
$$
Here the three-cycle uses three of the four letters fixed
by the permutation of $y$. Take its centralizer $K_7$
and work in $Y=K_7/O(K_7)$ with $u$ the image of $t$.
Exactly as in [Nine §3](Nine.md), $C_Y(u)$ has normal
actual $A_7$ and quotient by its odd core $2\times S_7$.
The image of $y$ is conjugate to $u$ in $Y$ and acts on
that $A_7$ by three transpositions.

The proof of the unique minimal normal subgroup in Nine §3
applies. The only change to its inputs is that the
conjugate need not differ from $u$ by a member of $A_7$.
Any normal subgroup containing $u$ also contains the image
of $y$, so contains its commutators with the $A_7$.
These commutators are nontrivial in $A_7$, which is
simple, hence the subgroup contains that whole group.
This is exactly the observation needed there for normal
subgroups containing $u$. In the interchanged-factor case
$u$ is conjugate to $ud$ for every diagonal double $d$
by using one factor. This lifts to $t\sim td$ in $K_7$
by odd-kernel conjugacy, contrary to the preceding paragraph.
Otherwise $Y$ embeds into the automorphism group of the
single section from Seven, with $u$ acting as a
transposition. A commuting conjugate acting nontrivially
on its seven spare letters acts as a **single**
transposition there. This contradicts (3).

## 3. A spare transposition when no singleton occurs

Suppose no singleton occurs. If a double occurs,
[SmallInterchanges §4](SmallInterchanges.md) contradicts
§2. Thus $ta$ occurs for $a$ a full flip on eight letters,
by [PairFusion](PairFusion.md). There is an interchange
of $t,ta$. At $ta$ the difference $a$ has pure even image
by [SplitFusion §1](SplitFusion.md), hence still has four
flips, and we can adjust a conjugator in the second
centralizer to obtain the interchange.

In $F=C_G(t,a)$ the odd core is $B$. In fact
$$
            F/B= \langle t,p\rangle\times(2^4:S_4),
$$
where $p$ is the spare flip on the two remaining letters
and the symmetric group permutes the four moved pairs.
The latter group has no normal odd subgroup by centralizing
its normal flips. The center of the display is precisely
$\langle t,p,a\rangle$. An interchange fixes $a$ and
has square in $F$. On the center it thus sends $p$ to
$p+\delta a$. Indeed invertibility forces a nonzero
$p$ coordinate and a further $t$ coordinate would
give a nontrivial change on squaring. Hence it fixes
$p+\delta t$. Lift this whole central elementary group
and adjust the interchange by $B$ to normalize the
lift. This preserves $t,a$ and fixes an involution
$c$ over the singleton $p+\delta t$.

Take
$$
           K_8=C_G(c),\qquad
           Y=K_8/(\langle c\rangle O(K_8)),\qquad
           u=t\langle c\rangle O(K_8).
$$
There is no enlargement of the centralizer of $u$ here.
Indeed modulo the odd kernel, carrying the image of $t$
to the image of $tc$ would imply $t\sim tc$ in $K_8$,
contrary to absence of singletons. A transporter fixing
the image of $t$ can be adjusted to centralize $t$.
Since $C_{H}(c)$ modulo its odd kernel is the product of
$\langle t,c\rangle$ and $S_8$, we obtain $C_Y(u)$
with actual normal $A_8$ and quotient by its odd core
$2\times S_8$. The group $Y$ has no normal odd subgroup:
one in the quotient by the central involution after
removing $O(K_8)$ would lift to a normal group with
a central Sylow group of order two. The characteristic
normal odd complement given by transfer would contradict
removal of the odd core.

The conjugacy $u\sim ua$ in $Y$ gives the same two
possibilities as in [Eleven §4](Eleven.md). In the
switched product or in the field case of Eight, each
double $d$ of this $A_8$ has $u\sim ud$ by a conjugator
centralizing all of $C_{A_8}(d)$. For the product use
one coordinate of the double, and in the field case
use the polynomial matrix in
[EightClassical §2](EightClassical.md).

Here are lifting details for these two cases. Put
$I=O(K_8)$. It centralizes $A_8$ by the fixed-group
argument of [Nine §2](Nine.md), using $t,ta$ and
the generation of $A_8$ by the class of $a$.
Thus $\langle c\rangle I$ centralizes the actual $A_8$.
For a lift of the displayed conjugator the displacement
of $C_{A_8}(d)$ lies in this kernel and centralizes it,
since the original group and its conjugate centralize it.
The displacement is therefore a homomorphism to the
center of the kernel. It kills the alternating group on
the four spare letters: in its abelian image the
three-cycles are inverted by a spare transposition
corrected by one flip of $d$, hence vanish.
Adjusting by $I$ to lift the involution conjugacy
still fixes these spare letters as an alternating
group. The result is a transporter from $t$ to
$td$ or $tcd$, centralizing this $A_4$. The first
is forbidden by §2 and the second by (3).

In the remaining case $J=\mathrm{HS}$ and
$Y=\operatorname{Aut}(J)$ by the outer-index hypothesis.
For a transposition $b$ of $S_8=C_J(u)$ the element
$ub$ is conjugate to $u$ in $Y$ by the divisibilities
in [Eleven §6](Eleven.md). Namely its centralizer contains
the common centralizer of order $2880$, which excludes
the second outer involution centralizer of order $3840$.
Lift $b$ to an involution $b_0\in C_H(c)$ by the
centralizer description above. Its permutation on
the eight letters is a transposition, because its
action on the actual $A_8$ is that transposition and
the letter action there is faithful. It may act
on the extra pair as well. The conjugacy lifts to
$t\sim tb_0$ or $t\sim tcb_0$. Either a singleton
or a double occurs, impossible. This proves the
existence of a singleton.

## 4. The action on the other singletons

By [MixedFour §1](../balance/MixedFour.md) the two
orientations of a singleton cannot both occur.
Choose the splitting making the occurring singleton
pure. All pure singleton lifts are then conjugate
to $t$. The interchange of $t,p_i$ is available.
To check symmetry, the common centralizer at $t$
has terminal derived group the actual $A_8$ on the
remaining letters. In the quotient at $p_i$ no
other permutation type has a centralizer with
this section. For two flips the largest such
permutation factor is $S_6$, for three and four
the groups are solvable, and for five the symmetric
factor is $S_5$. Thus the type is also singleton
at $p_i$, with the transported choice of splitting,
and we adjust as before.

An interchange normalizes the indicated $A_8$.
Correct its action to the identity by the common
centralizer, as all automorphisms come from letters.
On the quotient of the common centralizer by its odd
core, namely $\langle t,p_i\rangle\times S_8$,
the interchange therefore acts identically on the
last projection. Its central displacement there is
constant on transpositions, and invariant under the
swap of $t,p_i$ by squaring. Adjust by the odd kernel
to preserve $E'$. We have proved that its action is
$$
      t\leftrightarrow p_i,\qquad
      p_j\longmapsto p_j+\epsilon(t+p_i)\quad(j\ne i).          \tag{4}
$$
If $\epsilon=1$, conjugate to obtain such interchanges
at all indices. The product at distinct indices $i,j$
interchanges $t,t+p_i+p_j$ and fixes all even sums
of pair flips, as direct substitution shows.
Here $p_i+p_j$ is the actual double of $L$ by odd
order and the direct product $B L$. In particular
the interchange fixes the four of even flips on the
other three pairs in the six spare letters.
Consequently it preserves the two classes of fours
in the complementary $A_6$ and acts by letters there,
by [TenInner §8](TenInner.md). This gives a natural
interchange, contrary to §2. Thus $\epsilon=0$.

Together with the pair permutations at $t$ this
gives the natural $S_6$ action on the displayed basis
of $E'$. No proper nonempty even word is conjugate
to $t$, since it can be permuted off $t$ and then
is a pure even permutation. The total word
$r=t+\sum p_i$ cannot be a conjugate either.
Its stabilizer on $E'$ already contains $S_6$,
whereas at a conjugate of $t$ the action would be
that of the normalizer of an elementary rank-five
subgroup of $S_{10}$. The only possibilities are
five pairs, three pairs and a regular four, or
one pair and two regular fours, with orders
$120,36,72$, respectively. This follows by the
orbit bound and full independent actions on
nontrivial orbits, as in [Outer §2](Outer.md).
Hence the conjugates among the words are precisely
a union of odd weight classes including weight one.

## 5. Complementation in the six coordinates

Weight five occurs. If weight three is absent this
follows from [PairFusion](PairFusion.md). Suppose
weight three occurs, so that $x=t+p_1+p_2$ is a
conjugate. By §2 the complementary $A_6$ on the
remaining six letters changes its natural class of
fours when passing from $t$ to $x$. Indeed any
interchange normalizes the common actual $A_6$
and cannot preserve its regular class. The four of
even flips on the three spare pairs therefore
becomes regular at $x$. Hence at $x$ the group
$E'$ is no longer the group of five pairs.
If just weights one and three occur, the number
of conjugates in $E'$ is $6+20=26$. But on a
regular four and three pairs at $x$ the count
would be
$$
                        1+3+6+10=20,
$$
and on two regular fours and a pair it would be
$1+1+6+6=14$. The summands count $x$, singletons,
shifted doubles and pure triples of transpositions.
For example on three pairs and one regular four
a triple uses either all pairs or one pair and a
nonidentity element of the regular four. This proves
the assertion.

The entire weight-five orbit is in the orbit of $t$
under the normalizer of $E'$. For $x=t+a$ with
$a$ the flip on four of the five pairs, use an
interchange as in §3. It preserves $F=C_G(t,a)$,
and the group of all flips together with $t$
is characteristic in
$F/O(F)=\langle t,p\rangle\times(2^4:S_4)$.
Indeed any normal elementary group projecting
nontrivially to $S_4$ projects to its normal four
and has total rank at most $2+1+2=5$ by the fixed
space of that four on the flips. The rank-six
group is unique. Adjusting by $O(F)$ therefore
gives an interchange preserving $E'$ itself.
The permutation action supplies all six weight-five
words.

The weight-three words, if present, lie in a
different orbit since their stabilizers cannot
have order $120$ by the preceding complementary
four argument. Thus the full action on $E'$ has
order $12\cdot120=1440$ and contains $S_6$ as
a normal subgroup of index two. Every normalizing
linear transformation induces an inner automorphism
of this $S_6$. It preserves the transpositions
since they are precisely its rank-one displacements.
A permutation of transpositions preserving
commutation preserves the six stars of incident
edges, characterized by five pairwise intersecting
edges. It thus acts on them by a permutation of
the six letters. Finally the centralizer in
$\operatorname{GL}_6(2)$ has just the identity and
$$
               w\longmapsto w+\left(\sum w_i\right)r .
$$
A commuting matrix is constant on the diagonal and
constant off it, and the displayed two choices
are the invertible ones. This proves the action
asserted in TO. Complementing and exchanging $t,p_5$
as basis positions fixes $z=t+p_5$ and gives (2).

## 6. Scope

Only the smaller-section tests Seven and Eight
depend on the catalogue, and the sporadic rows
retain the explicit table hypotheses of the linked
papers. The quotient by $\langle c\rangle$ in §3
is used only under absence of **both** singleton
orientations. With a fused singleton one must
keep track of the possible interchange before
passing to such a quotient. All remaining arguments
are on the original table and the indicated
subgroups of at most ten letters.
