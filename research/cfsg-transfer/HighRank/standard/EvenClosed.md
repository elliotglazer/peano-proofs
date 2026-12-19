# The case preserving both axes

Assume [EvenSylow](EvenSylow.md) with no exchange
in the normalizer of $Q$. Recall
$$
       V=Z(Q),\quad E=U\times V,\quad
       Q/V=A\oplus K,\quad |A|=h=2^d\ge4,\quad
       K=\mathbb F_q,\quad q=2^f\ge8 .
$$
In these coordinates the square map takes $(u,x)$
to $(u+\gamma)x\in V=K$. The Sylow group $S$
satisfies $S/Q$ cyclic of order $e$ dividing
$f$ by EvenSylow §4. We prove this case impossible.

We use one general transfer result. By
[StrongGuide, steps 1–5](../lifting/StrongGuide.md)
a nonidentity elementary abelian subgroup of $S$
strongly closed in $G$ is central in $S$ and
contains every involution of $S$. We need only
this assertion for a nonabelian simple ambient
group. Strong closure of an elementary subgroup
means that every conjugate of each of its
members that belongs to $S$ still belongs
to that subgroup. In particular it suffices here
to exhibit a nonzero strongly closed elementary
subgroup disjoint from $U$.

## 1. Field involutions

The only attached involutions of $Q$ are $E-V$
by EvenSylow §5. Every involution $y\in S-Q$
has nontrivial field projection of order two,
so is possible only when $f$ is even, $f\ge4$.
After conjugation by a member of $Q$ we may take
$y$ to normalize $U$. Indeed the induced action
on the indices of (3) in EvenSylow is affine
with linear part $c\mapsto b c^{\sqrt q}$.
An involutory map of this kind has a fixed
index. For its linear part $b_0$ the image of
$1+b_0$ is contained in the kernel, and both
have dimension $f/2$ by the fixed-point bound
in EvenSylow §4. The affine translation term
is in that kernel. Now use the shears on the
indices. With this choice $y\in N_i$ acts on
$L_i$ by an involution with field part, since
a linear involution preserving $V$ centralizes
$V$ pointwise.

If $y$ is attached then
$$
                        d=2,\qquad |C_U(y)|=2 .                \tag{1}
$$
Indeed its attachment $k$ differs from $i$
since $y$ acts on $L_i$ with field part.
Suppose a four $D\le U$ centralizes $y$.
Then $D\le C_i\cap N_k$, so $D$ acts by
translations at $k$ by [EvenFour §1](EvenFour.md).
Write each member as the product of that
translation and a commuting element of $C_k$.
These second coordinates form an elementary
abelian group centralizing $y$, since $D$
centralizes $y$ and the translations do too.
Choose a Sylow two-group of $C_k$ containing
them and $y$. It is elementary by EvenSylow §1,
so centralizes $D$ and hence normalizes $L_i$.
Its fours therefore act by translations at $i$,
a contradiction. This gives $|C_U(y)|=2$ by
parity. An involution on a binary space has
fixed dimension at least half its dimension,
which proves (1).

In that event **all** involutions of $S-Q$ are
conjugate to $y$ under $Q$. They are in the same
coset by cyclicity. On each of $V,E/V,Q/E$
the operator $1+y$ has equal kernel and image by
(1) and the field fixed-space bound. Thus an
involution $b y$ in that coset can be corrected
to $y$ modulo $E$ by conjugating in $Q$, then
modulo $V$ by conjugating in $E$, then exactly
by conjugating in $V$. At each step the remaining
coefficient of $b$ is fixed on the relevant
quotient by the involution equation. Consequently
either every involution outside $Q$ in $S$ is
attached or none is.

If none is attached, a field involution $y$
cannot fuse to $V^\#$. Otherwise choose its
target central in $S$, possible since the
full scalar group acts on $V$ and $S$ has a
nonzero fixed vector there. Choose $u\in U^\#$
fixed by $y$ after the adjustment above. One
may adjust the fusion inside the target centralizer
to put $u$ also in $S$. Its image is attached,
hence in $E-V$. By EvenSylow §2 the image of
$y$ now lies in the component at the image of
$u$. This contradicts the field action on
the original component at $u$.

## 2. Zero square parameter

Suppose $\gamma=0$, and put $E'=\{u=0\}$
in $Q$ using the quotient coordinates. Then
$E'$ is elementary of order $q^2$, disjoint
from $U$. Its nonidentity members are precisely
the unattached involutions of $Q$. It is strongly
closed if all involutions outside $Q$ in $S$
are attached.

In the other case suppose a field involution
is conjugate into $E'$. We may choose the target
there to have full Sylow centralizer in its
$G$-centralizer. Indeed its centralizer in $S$
has order at least $q^2$. The centralizer in $S$
of an involution outside $Q$ has order at most
$$
                         e q^{3/2}\le q^2 .
$$
This follows from the three fixed-space bounds
on $V,E/V,Q/E$ and $e\le f\le2^{f/2}$ for
$f\ge4$. Thus a target with largest $S$-centralizer
in the whole fusion class can be chosen in $E'$.
A Sylow subgroup of its full centralizer can be
put in $S$ by transport, proving the assertion
by maximality.

Choose $u$ and adjust in the target centralizer
as in §1. The image of $u$ lies in $E-V$.
By the commutator in EvenSylow (8) the only members
of $E'$ commuting with this image lie in $V$.
This is the already excluded fusion. Hence $E'$
is strongly closed in either case. StrongGuide
excludes it.

## 3. Nonzero square parameter

Suppose $\gamma\ne0$. We prove that $V$ is
strongly closed. The field involutions pose
no obstruction by §1. If $\gamma\notin A$
all involutions of $Q$ are in $E$, so the claim
follows. Otherwise an involution $y\in Q-E$
has quotient coordinates $(\gamma,x)$ with
$x\ne0$. Put
$$
                            D=V\langle y\rangle.
$$
These are exactly the elementary groups in $S$
of order $2q$ with no attached involutions.
Indeed their own involutions are unattached,
and the nonzero members of $E$ outside $V$
are attached. Within $Q$ any elementary group
with an element outside $E$ is contained in
one of the displayed $D$ by EvenSylow §3.
An elementary group of order $2q$ outside $Q$
would have intersection of rank $f$ with $Q$
by cyclicity of $S/Q$. For it to have no
attached involution, that intersection would
be in $V$ or in some $D$. The field involution
fixes at most $f/2$ dimensions on $V$, allowing
at most $f/2+1<f$ dimensions on the intersection,
a contradiction.

The $q-1$ groups $D$ are conjugate under the
scalar operation in EvenSylow §3, fixing $V$
setwise. Choose one normalized by $S$, possible
by parity on these $q-1$ choices. The image
of $Q$ on $D$ is the entire group of $q$ shears
fixing $V$ pointwise. This follows at once from
the commutator in EvenSylow (8) since $\gamma\ne0$.
As $S$ is Sylow in $G$ and normalizes this $D$,
the two-part of the full normalizer action on
$D$ is at most $qe$.

If $y$ were conjugate into $V$, take its target
central in $S$ and adjust the transporter there
to take $D$ into $S$. Using conjugacy of the
displayed groups by elements preserving $V$,
we would obtain a member of $N_G(D)$ moving
the hyperplane $V$. Its induced group would
contain all shears on two distinct hyperplanes,
hence a two-group of order $2^{2f-1}$ by the
last-two-columns calculation of EvenFour §7.
This exceeds $qe$ since $2^{f-1}>f\ge e$.
The same argument applies to every $y$ since
the initial choice of $D$ can always be adjusted
by the scalar operation, and the shears are
transitive on $D-V$. This proves strong closure
of $V$, again contradicting StrongGuide.

Thus the only possibility in EvenSylow is the
exchange, with $h=q,\ \gamma=0$. The remaining
analysis will use just the local groups from
EvenSylow and transfer in a simple group.
