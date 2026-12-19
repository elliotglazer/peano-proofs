# The alternating component of degree eleven

## 1. The result

Let $L\cong A_{11}$ be standard in a nonabelian simple $G$
and $r_2(C_G(L))=1$. Choose $t\in C_G(L)$ an involution.
Write $H=C_G(t)$ and $B=O(H)$.

**Theorem E11.** There is a simple nonabelian section $J$ of a
proper subgroup, with an order-two automorphism $\tau$ and
a normal $A\cong A_8$ in $C_J(\tau)$ satisfying (1) of
[EightClassical](EightClassical.md). For some nonidentity
involution $a\in A$, the automorphisms $\tau,\tau a$ are
conjugate in $\operatorname{Aut}(J)$. This section is neither
an alternating nor a classical simple group. Under the table
and outer-group hypotheses in
[Sporadic §§4–5](../balance/Sporadic.md), it cannot be sporadic
either.

The statement isolates an exceptional-family test. In
particular the conjugacy just asserted may concern an
involution on all eight letters. One cannot silently assume
it concerns a double.

## 2. At least one even permutation

The rank-one centralizer argument of
[NonSplit §4](NonSplit.md) and [Roots](Roots.md) still
applies in degree eleven. Thus the possibilities for $H/B$
are $2\times A_{11}$, $2\times S_{11}$, and the cyclic
quotient of order four over $A_{11}$.

The cyclic quotient is impossible already in degree eleven.
Use the product $V$ of two regular fours with three spare
letters and $E=\langle t\rangle\times V$ as in NonSplit.
At $t$, the group $C_G(E)/O(C_G(E))$ has the unique nontrivial
square $t$ by [NonSplit §3](NonSplit.md). But a different
conjugate $x$ of $t$ in $E$ exists by isolation and the
derived-group exclusion of pure alternating involutions,
as in [Fusion §3](Fusion.md), using the map to $C_4$.
At $x$ the image of $E$ is the central line times a rank-four
elementary group in $A_{11}$. Its alternating normalizer fixes
no nonzero vector of the rank-four group. To check the size
explicitly, an eight-orbit would leave only three letters and
at most one pair, which cannot contribute any further rank by
parity. With smaller orbits the possibilities are two regular
fours, one regular four and even flips on three pairs, or
even flips on five pairs. Rotations of the fours and all
permutations of each odd number of pairs give the claim as
in [Fusion §2](Fusion.md). This action lifts to $N_G(E)$ and
cannot fix $t$, contrary to the square. No three-plane
argument is used here.

Hence
$$
            H/B=\langle\bar t\rangle\times T,\qquad
                         A_{11}\le T\le S_{11}.                 \tag{1}
$$
Identification with the actual $L$ is by faithful projection.
There is an involution $a\in L$ with $ta\in t^G$.
For $T=A_{11}$ this follows from isolation and the same
derived-group exclusion. For $T=S_{11}$ apply
[PairFusion](PairFusion.md) and adjust by the odd kernel.

For any such $a$ there is a conjugation interchanging $t,ta$.
Indeed $a$ belongs to the derived group of its alternating
permutation centralizer, so at $x=ta$ the element $t$ has
pure central coordinate times a nontrivial even involution,
by (2) of [SplitFusion](SplitFusion.md), also valid in
the inner case. In the common centralizer $C_G(t,x)$ the
terminal derived group is $A_7$ for a double $a$ and trivial
for four transpositions. In the first case this is the
argument of [Nine §2](Nine.md) with seven spare letters.
In the second the permutation groups involved are solvable,
namely the group on four pairs and the group on three spare
letters. The odd kernel is solvable in either case by I.
This intrinsic distinction proves that the permutation type
at $x$ is the same as at $t$. Any element sending $t$ to $x$
can therefore be adjusted in $C_G(x)$ to send $x$ back to
$t$, by permutation conjugacy and odd-kernel adjustment.
For a double we can further centralize the whole spare $A_7$
by the letter automorphism argument in [Nine §2](Nine.md).

## 3. Keeping the cyclic group on the three spare letters

Choose eight letters $S$ supporting $a$ and write $R=A_{S^c}$
of order three, $K=C_G(R)$. If $a$ is a double, the conclusion
of §2 gives an interchange inside $K$. Suppose henceforth in
this section that **no double** $b$ has $tb\in t^G$. Thus $a$
has four pairs, and we still have an interchange $g$, which
normalizes $F=C_G(t,x)$ and fixes $a$. We show that an
interchange exists inside $K$ in this case also.

In $F$ the odd core is $B\times R$. In fact the action on
the moved letters contains the full group of flips and
permutations of the four pairs, correcting parity on spare
letters if needed. It has trivial odd core, since any normal
odd subgroup centralizes the normal group of flips and their
centralizer consists of flips. On the three spare letters
the normal odd group is the $A_3$, and the central $2$-line
cannot contribute. This proves the assertion by lifting and
$[B,L]=1$.

In $Z(O(F))=Z(B)\times R$, the action on $R$ is by the
sign $\rho$ on the three spare letters. The action on $Z(B)$
factors through the total permutation sign $\eta$ since
$t,L,B$ centralize $Z(B)$. These actions distinguish $R$ as
follows. Its conjugate $R^g$ is normal in $F$ with action
a nontrivial sign. If its projection to $R$ is nonzero,
this sign equals $\rho$. But $\rho$ is nontrivial already
on the kernel of $\eta$, by a spare transposition paired
with a flip of one moved pair. The projection of $R^g$ to
$Z(B)$ must then be trivial, giving $R^g=R$. In this case
one may correct the action of $g$ on $R$ by that same
permutation in $F$, obtaining the required element of $K$.

Otherwise $R^g\le Z(B)$ and its nontrivial action is necessarily
by the total sign. Since $g^2\in F$ we also have $R\le Z(B^g)$,
with the action of $F$ on $R$ nontrivial. In particular $L^g$
centralizes $R$. In $C_G(x)=H^g$ the subgroup $R$ is
centralized by $x,L^g,B^g$, and some element of $F$ inverts
it. The product of these three centralizing subgroups has
index at most two in $H^g$ by (1), so
$$
                 C_K(x)=\langle x\rangle\times L^g\times B^g .
                                                                  \tag{2}
$$
On the other hand $C_K(t)$ modulo its odd core has shape
$2\times A_8$ or $2\times S_8$, by restricting (1) and
deleting the central $R$. Thus $x,t$ are not conjugate in
$K$.

Every commuting conjugate of $x$ in $K$ different from $x$
would, by (2) and odd-kernel adjustment, be conjugate under
$C_K(x)$ to $x$ times an involution of $L^g$ on eight
letters. Indeed pure even permutations are excluded, and
doubles are excluded by our assumption transported to $x$.
All such products are conjugate under $L^g$ to $t=xa$,
since $g$ fixes $a$. This is impossible as $x,t$ are not
conjugate in $K$. Hence $x$ is isolated in $K$. By
[III.1, r01:isolated](../../RankTwo/01-isolation.tex) it is
central modulo $O(K)$, and $K=O(K)C_K(x)$ by conjugacy of
involution lifts.

Now $C_K(t)$ has solvable image in $K/O(K)$. Indeed (2)
maps onto this quotient, the central element $x$ remains
central, and the image of $L^g$ is faithful. The image of
$t=xa$ has centralizer coming from the centralizer of $a$
in $L^g$ times the solvable factors. To verify this directly,
the commutator of a member of $L^g$ with $a$ lies in $L^g$
and cannot be killed by the odd kernel unless it is trivial.
The permutation centralizer of $a$ there is solvable by the
four-pair calculation. This contradicts the faithful image
of $A_S\le C_K(t)$. The interchange in $K$ is proved.

## 4. The smaller simple group

Let $I=O(K)$, $Y=K/I$ and $u=tI$. As in
[Nine §3](Nine.md), $C_Y(u)$ has normal $A=A_S$ with
quotient by its odd core $2\times A_8$ or $2\times S_8$.
We can apply the proof of that section using just the one
class of $a$ for which $u,ua$ are conjugate in $Y$. In
detail this class under $A$ still generates $A$, by
simplicity. Its conjugacy is used to exclude $u\in O_2(Y)$
and to put $A$ inside any normal subgroup containing $u$.
The argument about minimal normal subgroups is otherwise
identical. Thus $Y$ has a single minimal normal subgroup,
either simple $J$ as in (1) of
[EightClassical](EightClassical.md), or two copies of
$A_8$ interchanged by $u$ with diagonal $A$.

In the latter case $u$ is conjugate in $Y$ to $ub$ for
**every** double $b$ in $A$. Simply conjugate by the
corresponding involution in one direct factor, labeling
the two factors by their diagonal. Odd-kernel adjustment
gives $t\sim tb$ in $K$. Thus the double case of §2 applies.
The rest of [Nine §§2,4–6](Nine.md) applies with $s=8$,
$m=11$. To make the lower threshold explicit, conjugators
for doubles centralize the whole spare $A_7$, so all are
available in $K_S$ and the seven-letter centralizers.
Generation by their class gives (3) of Nine, the lifts and
restrictions (5) and (6) use only $s\ge8$, and the last
rank inequality is $2\cdot5-2>1+5$. The swapped case is
therefore impossible.

We are left with $Y\le\operatorname{Aut}(J)$ containing
$J$, with $u$ inducing $\tau$. In particular we have the
conjugacy $\tau\sim\tau a$ from §3. The section is proper
since $K$ centralizes the nontrivial $R$.

## 5. Eliminating classical sections

By [EightClassical §§1–2](EightClassical.md) the only case to
check is the field automorphism of $\operatorname{PSL}_4(4)$.
We may use the coordinates there with $C_J(\tau)=A_8=A$.
In particular every double $b$ gives $\tau\sim\tau b$ in
$Y$ by (2) of that proof. Thus $t\sim tb$ in $G$ for
the original double as well, using odd-kernel adjustment.

Remove one letter from $S$ to leave seven letters $S_0$.
Take $M$ to be the image in $Y$ of
$K_0=C_G(A_{S_0^c})\le K$. We have $\tau,A_{S_0}\le M$
and $M\cap A=A_{S_0}$. For the last equality, if a member
of $K_0$ maps into $A$, adjust it in $K_0\cap I$ to
centralize $t$. This is possible because its conjugate
of $t$ agrees with $t$ modulo this odd kernel. It acts
on $A_S$ by the same permutation as its image in $A$,
since it belongs to $H$, centralizes $R$ and $A_S$
projects faithfully. On the eleven letters it centralizes
$A_{S_0^c}$ and hence fixes those four letters individually.
The faithful permutation action on $A_S$ therefore identifies
its image as a member of $A_{S_0}$.

Finally for each double on $S_0$ the adjusted interchange
of §2 centralizes the spare $A_7$. It lies in $K_0$ and
centralizes the alternating group on the four remaining
letters of $S$ as well. This supplies exactly the hypotheses
of [EightClassical §§3–4](EightClassical.md). The
transvection contradiction there excludes the field case.

## 6. The conditional sporadic check

Use the order, power-map and outer-group data specified in
[Sporadic §§4–5](../balance/Sporadic.md). The order test
at $s=8$ leaves only $\mathrm{McL}$ with inner involution and
$\mathrm{HS}$ with outer involution. The former fails the
square test in that paper. In the latter case the hypotheses
give
$$
      Y=\operatorname{Aut}(J),\quad |Y:J|=2,\qquad
      C_J(\tau)=S_8,\qquad C_Y(\tau)=\langle\tau\rangle\times S_8 .
$$
Here $Y$ already contains $J$ and the outer involution.
If a double is available, the order-three argument in
Sporadic applies directly. We give an argument which
works even without that hypothesis.

Take a single transposition $b$ in this $S_8$ and put
$v=\tau b$. Then $v$ is an outer involution and
$$
                       |C_Y(\tau,v)|=2\cdot2\cdot6!=2880 .
$$
The two outer involution centralizer orders in $Y$ are
$80640$ and $3840$, by the
[order list](../balance/sporadic_nine.tsv), where the
orders are recorded in $J$. Only the first is divisible
by $2880$. Thus $v$ is conjugate to $\tau$ in $Y$. Also
there is a conjugation interchanging them. At $v$ the
involution $\tau$ again differs from $v$ by a transposition
of its $S_8$, since the other involution types on eight
letters have centralizers of orders $192,96,384$ in $S_8$,
all different from $2\cdot6!$. Adjust the conjugator
inside $C_Y(v)$ as in §2.

Lift the elementary pair to $\langle t,y\rangle\le K$ and
adjust the interchange of the pair by $I$ to normalize
the lift. We obtain $g\in K$ interchanging $t,y$. In
the original eleven letters, $y$ induces the transposition
$b$ on $S$, after labeling via the given alternating
group. It centralizes $R$, so the action on the three
spare letters is trivial, since it has order dividing two
and centralizes their three-cycle. In particular (1) has
the full symmetric action. The common centralizer
$C_G(t,y)$ has terminal derived group the actual $A_9$
on the nine letters outside that transposition, by projection
in (1) and odd solvability. The image contains the pure
$A_9$ because the lifted $y$ acts on $L$ just by that
transposition. Hence $g$ normalizes this $A_9$, acting by
an ordinary letter permutation there. Since $g$ centralizes
$R$, it preserves the six letters of $S$ outside $b$.

Take a three-cycle $c$ on these six letters. Adjust $g$
by a member of their $A_6$ to centralize $c$, using
conjugacy of three-cycles. This adjustment is in $K$ and
fixes $t,y$. Its image still moves $\tau$ to $v$ while
centralizing the image of $c$ of order three in $Y$.
But
$$
             |C_Y(\tau,c)|=2\cdot3\cdot5!=720=|C_Y(c)|
$$
by the order-three data in [Sporadic §4](../balance/Sporadic.md).
This is a contradiction. The use of the larger $A_9$
prevents an unjustified claim that an automorphism of an
abstract $A_6$ must preserve three-cycles.

## 7. Boundaries

This gives the asserted reduction of degree eleven. The
sporadic conclusions have exactly the data dependencies
indicated in §6. The reduction for exceptional groups
retains the case of a fused involution moving all eight
letters, even if a proposed test for them uses doubles.
All centralizer, odd-core and projection arguments are on
subgroups and sections of the original table. The only
new numerical data in the conditional test are the integer
divisibilities in §6. The other table bounds are as in
[Nine §7](Nine.md).
