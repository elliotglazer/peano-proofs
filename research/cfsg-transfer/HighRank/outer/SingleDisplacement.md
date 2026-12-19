# Detecting odd displacement on one marked component

## 1. Statement

Use [MarkedPairs §§1–2](../lifting/MarkedPairs.md) and
[RootFrame](../lifting/RootFrame.md). We use only the
construction of $W(t)$ and mark test 1 in this note. Suppose
a component $M$ of $X_t=H_t/U_t$ has odd classical simple
quotient $S$ in the ranges of
[MarkedClassical §1](../lifting/MarkedClassical.md).
Here $H_t=C_G(t)$, $U_t=O(H_t)$ for the odd core $O$, and
$K$ denotes the canonical lift of $M$ in $H_t$. We prove
$$
                         [U_t,K]\ \le\ W(t).                   \tag{1}
$$
This uses the RootFrame premises on the marks used below
and the simple section test of §2. In particular $W(t)=1$
implies $K$ quasisimple, by [LocalTransfer (8)](LocalTransfer.md).
No bound on $C_{X_t}(M)$, assumption on the number of
components at $t$, or maximality at another involution
is needed in this step. Indeed the same deduction works
for an individual marked component with its own odd group
if that group is normalized by $K U_t$ and agrees on the
marks used here.

Recall that on a lifted triple $e_1,e_2,e_3$ the group
$E=\langle t,e_1,e_2,e_3\rangle$ is elementary of order
sixteen. Each $e_i$ belongs to a canonical lift of
$H_E=C_G(E)$, and
$$
               \bigcap_{x\in V^\#}U_x\le W(t)
                       \qquad(V\le E,\ |V|=4).                 \tag{2}
$$
We will use only four of these local subgroups at a time.
Every involution in an odd extension of a component which
projects into the component belongs to its canonical lift
provided the extension in question is the full preimage
of the component. Indeed this preimage modulo its terminal
derived group is odd. In particular our actual signs
lifting the signs of $M$ belong to $K$.

## 2. The simple test and the marks

Write $d,q$ for the dimension and parameter of $S$. Choose
small block size $a$ as follows:
$$
\begin{array}{c|cc}
  &q\ge5&q=3\\ \hline
 \text{linear, unitary, symplectic}&2&4\\
 \text{orthogonal}&4&8
\end{array}
$$
For $i=1,2$ let $R_i$ be the projective simple quotient on
the orthogonal complement of $i$ such blocks in the formed
cases, or on the remaining coordinates in the linear case.
The quadratic blocks taken out are split. The dimensions
$d-ia$ are at least five, six and nine respectively in
linear or unitary, symplectic and orthogonal type. At
three they are at least nine, ten and seventeen. The
order of each $R_i$ is divisible by five. This follows
from the defining prime part when that prime is five,
and otherwise from $q^4-1$ in the natural orders. In
linear and unitary type with a scalar divisor containing
five, one of the distinct factors at degrees two and four
can absorb the full five-part of the scalar divisor,
which divides $q-1$ or $q+1$.

Here is the only simple test beyond RootFrame. Let $J$
be the simple quotient of a component of $X_c$ for one
of the involutions $c$ used in §3. Take an automorphism
$v$ of order dividing two and an elementary abelian group
$T\le\operatorname{Aut}(J)$ at two of rank at most three
containing $v$. Suppose $T$ has a nontrivial inner element
in a canonical lift in $C_J(T)$. Require that any canonical
lift over $R_i$ in $C_J(v)$ be quasisimple. By
[MarkedAction](MarkedAction.md) the test holds for every
alternating and Lie row. See §4 for numerical restrictions
on the remaining rows. In particular the test is restricted
to **one component over a specified large block**, not the
whole fixed group of every involution on every section.

Start with the three blocks of size $r$ of MarkedClassical
§2. Inside each choose a block of size $a$ with its specified
quaternion. Replace the three signs one by one by the signs
on the smaller blocks, omitting vacuous replacements. At
each stage the fixed nonzero remainder is at least as large
as the original one. Every current block has dimension
less than $d/2$, so the proof of MarkedClassical §1 gives
the three canonical witnesses even with unequal sizes.
Each step keeps the other two quaternions literally
unchanged. In a perfect central cover their commutator
lifts are unchanged. Through $U_t$ use odd adjustment on
the common four. Thus each step retains an eight containing
$t$ and has the same $W$ by RootFrame (3). Here we use
the RootFrame test on **these mixed triples as well**.
We have proved (2) on the resulting small triple.

## 3. Common complements

Put $A=\langle e_1,e_2\rangle$. Fix $f\in A^\#$ with
support on $i$ of the two small blocks. The third sign
belongs to a canonical lift $P$ in
$$
                      H_t\cap H_f=H_t\cap H_{tf}
$$
over $R_i$, and projects noncentrally on its simple
quotient. We detail this point, since a block may have
a scalar kernel on passing to the given cover.

In $S$ take the natural special or derived group on the
full $d-ia$ complementary space, embedded by the identity
on the removed space. It is quasisimple and subnormal
in the centralizer of the image of $f$. Indeed an element
centralizing projectively either preserves the eigenspaces
or exchanges them, so the preserving subgroup has index
at most two. The complement group is normal there.
The third quaternion lies in that group by construction.
In $M$ take the terminal derived group of its preimage.
This group maps onto the natural group by perfectness,
has central kernel and centralizes the image of $f$ by
the central displacement homomorphism. It contains
the third sign by the quaternion commutator prescription.
It is subnormal in $C_{X_t}(f)$ by intersection with a
subnormal chain for $M$, since the preimage of the block
is subnormal under the centralizer in $M$. Its image
is a component modulo the odd core. The third sign
is noncentral on that block since the block contains
both its negative space and a nonzero positive space.

The fixed projection from $H_t\cap H_f$ onto $C_{X_t}(f)$
is surjective with odd kernel by parity on the fibers.
It identifies the quotients by the odd cores. Thus the
component just found gives $P$, and $e_3\in P$ by the
odd index argument of §1.

For each $c=f,tf$ consider the same group in the projection
to $X_c$. Its image $P_c$ is a canonical lift over $R_i$
in $C_{X_c}(t)$, by the same fixed projection argument.
By [LocalTransfer (2)–(5)](LocalTransfer.md) it lies in
the layer and is supported on one orbit of components
under $t$. On a paired orbit it is quasisimple, since
the stabilizer acts trivially and the corresponding
canonical lift in a simple group is that group itself.
In the singleton case let $L$ be the supporting component,
$J=L/Z(L)$, and $v$ the action of $t$ on $J$. The map
from $P_c$ to a canonical lift in $C_J(v)$ has central
2-kernel. The image of $e_3$ is nontrivial, since
the image in $P_c$ is noncentral. Every sign lies in
$E(X_c)$ by LocalTransfer (2) at $H_E$, so $E$ preserves
$L$. Its induced action $T$ on $J$ has rank at most
three since $c$ acts trivially. The canonical lift
of $H_E$ containing $e_3$ maps to a canonical lift of
$C_{X_c}(E)$ nontrivial on this coordinate. Formula (3)
of LocalTransfer gives a canonical lift of $C_J(T)$
containing the nontrivial inner image of $e_3$. Thus the
test of §2 applies. It proves $P_c$ quasisimple also in
this case.

The image in $X_c$ of $C_{U_t}(f)$ lies in
$O(C_{X_c}(t))$, since $C_{U_t}(f)$ is normal in
$H_t\cap H_f$ and the projection to that fixed group
is onto. Therefore it centralizes the actual component
$P_c$. Applying this at both choices of $c$ gives
$$
          [C_{U_t}(f),e_3]\le U_t\cap U_f\cap U_{tf}
                                \le W(t).                       \tag{3}
$$
Coprime generation by the three fixed groups of $A$ and
normalization of $W(t)$ by $U_t$ give $[U_t,e_3]\le W(t)$.
The $K$-conjugates of $e_3$ generate $K$. Indeed the
normal closure maps onto the quasisimple $M$ because
the sign is noncentral. The remaining quotient is odd
and perfect. Since $K$ normalizes $W(t)$, conjugating (3)
and multiplying proves (1).

## 4. The literal presentation tests

In the test of §2 each $R_i$ is in the range of
[OddBinary](OddBinary.md), so (2) there gives at the
defining prime $p$ of $S$ the lower bounds $9$ at
$p\ge5$, $18$ at $p=3$. In particular $R_i$ is excluded
as a section at indices $0$ through $12$ and $22$ by the
numerical multiples proved in
[Orders §2](../projective/45-orders.md). At $13,14,18,21$
use [Lines §§1–2,4–5](../projective/47-lines.md). For
example $k\in\{32,64,96,128\}$ in its §1 gives odd
valuations at most five. The other orders there are
$448345497600$, $3510\cdot2816\cdot1680\cdot243\cdot16$
and $273030912000000$ respectively, all with 3-valuation
less than 18 and valuation at any prime at least five
less than nine. For the last three elementary checks one
can discard the factors $2,3$ first and compare the
remainder with each ninth power up to its integer root.

At $15,16,17,23$ use the literal matrix witnesses
of [SporadicLifts §2](../large/SporadicLifts.md).
The canonical lift in $C_J(v)$ is an actual subgroup of
the binary linear group of degree at most $248$. OddBinary
therefore proves it quasisimple, which suffices even if
the section is present.

Only the literal indices
$$
                              19,20,24,25
$$
remain for the simple test of §2. The proposed multiples
in Orders §2, **if established**, suffice even at these
indices. By (2) of OddBinary only index $25$ can remain.
Its proposed exponents are $20$ at three, $9$ at five,
and at most $6$ at all other odd primes. Thus $p$ is
three or five. For $p=3$ the field is $q=9$ since
at $q=3$ the valuation is at least 25 and at $q\ge27$
at least 27. For $p=5$ one must have $q=5$ and
$R_i=\operatorname{PSp}_6(5)$.
Suppose $P$ is a canonical lift with $I=O(P)$ and
$[I,P]\ne1$. Choose a $P$-invariant chief series inside
$I$. Some elementary factor is acted on nontrivially,
since the subgroup of automorphisms acting trivially on
all its factors is soluble. To see this last assertion
induct down the series using the action on the first
elementary subgroup and the induced series of its quotient.
Automorphisms trivial on both the subgroup and quotient
are given by displacements into the subgroup, an abelian
group of functions under pointwise addition. The factors
are elementary by solubility of $I$. A nontrivial action
by $P$ has $R_i$ as a section by perfectness, as in
OddBinary §3. The factor has odd characteristic different
from $p$, since $v_p(|I|)\le 2$ and $|\mathrm{GL}_2(p)|$
has $p$-valuation just one. At $q=9$ use the section
$\mathrm{PSL}_2(81)$ of OddBinary §1. At $q=5$ take
$\mathrm{PSL}_2(125)$ by tracing the alternating form
from the cubic extension on six coordinates. Thus
[Orders §5](../projective/45-orders.md)
forces factor dimension at least $40$, whereas every
odd prime exponent in the proposed multiple is at most
$20$. This contradiction proves the conditional assertion.
No identification of the four residual presentations is
assumed in (1).

The RootFrame tests on the triples are additional inputs
as specified in §§1–2. The action test of this note has
rank at most three since the four independent operators
at each use contain one central operator. All group searches
and lifts occur in subgroups of the supplied finite table
or its sections, with the bounds of LocalTransfer §7,
MarkedAction and OddBinary.
