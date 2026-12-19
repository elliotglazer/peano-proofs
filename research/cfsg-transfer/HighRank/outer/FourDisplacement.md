# Displacement using rank-three intersections

## 1. What the completion must supply

Take $H_t=C_G(t)$, $U_t=O(H_t)$ for the odd core,
$X_t=H_t/U_t$, and a component $M$ of $X_t$ with odd
classical simple quotient $S$ in the ranges of
[MarkedClassical §1](../lifting/MarkedClassical.md).
Let $K$ be its canonical lift. This note gives the
four-sign variant suggested in the lifting argument.
The proof needs no hypothesis about $C_{X_t}(M)$.
Use the simple tests in
[SingleDisplacement §§2,4](SingleDisplacement.md).
The ordinary odd-completion assumption there is replaced
by the following weaker containment on larger subgroups.

Use four signs on disjoint blocks of any common even
dimension $a$ with $4a<d$. Require $a$ at least the
minimum in SingleDisplacement §2, a multiple of four
in quadratic type, and all the removed quadratic blocks
split. Use exactly the witnesses of MarkedClassical §1.
In the simple tests take the two complementary spaces
of dimensions $d-a$ and $d-2a$ for this choice. Both
dimensions exceed $d/2$, so are at least five in
linear and unitary type, six in symplectic type and
nine in quadratic type. At three these bounds are nine,
ten and seventeen respectively. Thus all the simple
tests and numerical estimates of SingleDisplacement
apply unchanged.
Take a quaternion witness on each block, lift the signs
by commutators in $M$, then choose a simultaneous Sylow
lift through $U_t$. Denote the four signs in $K$ by
$e_1,e_2,e_3,e_4$, and put
$$
              A=\langle e_1,e_2,e_3\rangle,\quad
              E=\langle t,A,e_4\rangle .
$$
The signs are independent in $S$ and $E$ has order $32$.
Their actual membership in canonical lifts in $H_E$
follows directly from [MarkedPairs §2](../lifting/MarkedPairs.md),
which works for arbitrary mark rank.

Suppose $W$ is normalized by $K U_t$ and
$$
    D(\langle t,F\rangle)
       =\bigcap_{1\ne x\in\langle t,F\rangle}U_x\ \le W        \tag{1}
$$
for the following four choices of $F$:
$$
  \langle e_1,e_2\rangle,\quad\langle e_1,e_3\rangle,\quad
  \langle e_2,e_3\rangle,\quad
  \langle e_1e_2,e_1e_3\rangle .
$$
These are exactly the planes in $A$ avoiding $e_1e_2e_3$.
We prove
$$
                           [U_t,K]\le W.                       \tag{2}
$$
In particular (1) only uses intersections indexed by
subgroups of rank **three**. The normalizer assertion and
the construction of such a $W$ are separate inputs.
If $W=1$, (2) gives an actual quasisimple lift as in
LocalTransfer (8).

## 2. A fixed vector calculation for an odd group

We use the following elementary fact. Let $L$ act on an
odd group $U$ and let $A=\langle e_1,e_2,e_3\rangle\le L$
be elementary abelian of rank three with its indicated
basis. Assume the normal closure in $L$ of $e_1e_2e_3$
contains $A$. With $F$ ranging over the four planes of
§1 we have
$$
                   U=\langle C_U(F)^l:\ F,\ l\in L\rangle .   \tag{3}
$$
No coprimality is required between $L$ and $U$.

Indeed denote the group on the right by $D$. Take a
descending $L$-invariant subnormal series of $U$ with
elementary abelian factors irreducible for $L$. Such
a series exists because $U$ is soluble by Part I. Refine
the derived series first by characteristic layers at
each prime, then refine the elementary layers by
$L$-invariant subspaces. Normality of each term in
the preceding one suffices.

If $D<U$ there is a factor $V=U_i/U_{i+1}$ for which
$D\cap U_i$ has proper image. Indeed surjectivity at
every step gives equality by ascending from the bottom.
The proper image is zero by $L$-irreducibility, since
$D$ is $L$-invariant. For each $F$ of §1, every fixed
vector in $V$ lifts to a member of $C_{U_i}(F)$, by
the odd size of its fiber. Thus $C_V(F)=0$.

The three commuting involutions are simultaneously
diagonalizable with signs in the odd prime field.
Each occurring sign triple has at most one plus sign by
the first three planes. Three minus signs would give
a vector fixed by the last plane. Thus each occurring
triple has exactly one plus sign. Its product is one,
so $e_1e_2e_3$ acts trivially on $V$, and hence so does
all of $A$ by the normal closure assumption. This
contradicts $C_V(F)=0$ and proves (3).

## 3. The complementary component

Take the natural special or derived group on the
complement of the fourth block in $S$. As in
[SingleDisplacement §3](SingleDisplacement.md) it supplies
a canonical lift $L$ in $H_t\cap H_{e_4}$ over the simple
group on this complement. It contains $e_1,e_2,e_3$.
Indeed their three defining quaternions are in that
group, so their commutator signs belong to its perfect
lift in $M$; fixed lifting and odd index give the claim
for our simultaneous representatives. The image of
$e_1e_2e_3$ on the complement is noncentral. It has
negative space of dimension $3a$ and positive space
of dimension $d-4a>0$. Thus its normal closure is all
of $L$. This follows first on the quasisimple quotient
and then on $L$ by perfectness and odd solvability.
In particular (3) applies to $U=U_t$.

For $f\in F^\#$ in any of the four planes the support
consists of one or two blocks. The calculation of
SingleDisplacement §3 with third sign replaced by
$e_4$ gives
$$
                [C_{U_t}(f),e_4]\le U_t\cap U_f\cap U_{tf}.    \tag{4}
$$
To be explicit about the rank bound in the simple test,
use the two individual signs in a coordinate plane
containing $f$, together with $e_4$. If $f$ has weight
two these are its two positions, and at weight one take
either other position. With $t$ they give rank four.
The common fixed group of these four operators contains
the fourth sign in its canonical witness, by the mark
calculation on the three disjoint small blocks. At $X_f$
and $X_{tf}$ the induced stabilizer action on a simple
coordinate has rank at most three. Thus the same
[MarkedAction](MarkedAction.md) test applies. This use
of a smaller collection of signs needs **no** completion
or intersection hypothesis on the smaller collection.
It uses only the canonical lift at its common fixed group.
The complement of the support of $f$ has dimension
$d-a$ or $d-2a$ as required.

Intersect (4) for the three nonidentity $f$ in each
specified $F$. By (1),
$$
                         [C_{U_t}(F),e_4]\le W .
$$
Here $L$ centralizes $e_4$ and normalizes $W$: for the
latter, $L$ projects into $M$ by the complementary-block
construction, so $L\le K U_t$. Conjugate by $L$ and
use (3) and normalization of $W$ by $U_t$. This yields
$[U_t,e_4]\le W$. The $K$-conjugates of $e_4$ generate
$K$ by the same perfect quotient argument as for $L$.
Conjugation and multiplication now prove (2).

All new linear calculations use an elementary odd section
of a subgroup of the given table. Its subnormal refinement
has at most the table order many strict steps, and (3)
uses only four fixed groups and their translates. No
search over arbitrary representations or over new field
characteristics is required.
