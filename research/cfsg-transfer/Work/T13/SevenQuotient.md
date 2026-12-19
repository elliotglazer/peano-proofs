# Seven letters before lifting through the odd kernel

## 1. Result

Let $G$ be finite nonabelian simple. Write
$H_i=C_G(i)$, $B_i=O(H_i)$, $X_i=H_i/B_i$ for
involutions $i$, and write $t$ also for its image.
We use red for the conjugates of $t$.

**Theorem SQ7.** There is no normal quasisimple
$M_t$ in $X_t$ with $M_t/Z(M_t)=A_7$ and
$r_2(Q_t)=1$ for $Q_t=C_{X_t}(M_t)$.

This permits an arbitrary odd kernel in $H_t$.
For simple $M_t$ normality follows already for a
component, since a distinct commuting component of
the same type would put a four in $Q_t$. For a
cover we retain normality in the statement. No
proper-section catalogue hypothesis will be used.

Normality implies that $Z(M_t)$ has no odd part
and that $O(Q_t)=1$. Since $t$ is central in $X_t$,
it is the unique involution of $Q_t$. Transport these
data to all red $i$. The automorphism action of
$X_i$ on the alternating quotient gives
$\pi_i:X_i\longrightarrow S_7$, with kernel $Q_i$
by perfectness and the letter automorphisms.
We use the odd-kernel rules in
[Roots §1](../../HighRank/standard/Roots.md),
also for simultaneous normalizers and centralizers
of 2-subgroups. A lift can be adjusted to preserve
the prescribed subgroup by Sylow conjugacy over
its image, whereupon the induced map lifts exactly.

## 2. Inner pairs in the simple case

Suppose $M_t=A_7$. If $|Q_t|_2=2$ use
[SevenOne §§1–7](../../HighRank/standard/SevenOne.md)
with [SevenReview](../../HighRank/standard/SevenReview.md).
This is its quotient theorem. Suppose then
$|Q_t|_2\ge4$.

There is a red $d\ne t$ commuting with $t$ and
acting by an even permutation at $t$, by
[ShortRoots §2](../../HighRank/standard/ShortRoots.md).
Its argument through (2) there uses only the normal
simple groups in $X_i$ and the centralizer hypotheses
of §1 here. In detail, if all distinct commuting
red pairs were outer, take such a pair by isolation
and take an invariant Sylow group of $Q_t$ at the
second involution. More than two fixed elements give
a commuting square root of $t$ by the unique involution
and odd lifting, making $t$ inner at the second involution.
With only two fixed elements a second fixed coset
of $\langle t\rangle$ in that Sylow group supplies
conjugacy of the second involution to its product
with $t$. Thus all commuting red pairs have red product.
An odd involution on seven letters has a different
commuting conjugate by $A_7$. For three pairs change
the matching on four letters. For a singleton choose
a disjoint pair. A conjugator can be corrected in
parity by one flip. Conjugating the second involution
by $M_t$ in $X_t$ gives these commuting images,
since their commutator lies in $M_t$ and acts
trivially there. Lift the commuting pair through
$B_t$. Their red product acts nontrivially and
evenly at $t$, a contradiction.

For **any** such inner pair put
$$
  F=H_t\cap H_d,\qquad J=F/O(F),\qquad
  Y_t=C_{X_t}(\bar d),\qquad Y_d=C_{X_d}(\bar t).
$$
Use bars at the specified endpoint only. As in
ShortRoots §2,
$$
    \bar d=t^\epsilon a,\quad a\in M_t\text{ a double},
    \qquad
    \bar t=d^\eta b,\quad b\in M_d\text{ a double}.
$$
Indeed $t$ has a root of order four in $Q_t$,
hence a root in $F$, so is even at $d$.
The two endpoints project $F$ onto $Y_t,Y_d$
with odd kernels. Thus $J$ is the quotient by the
full odd core on either side. The groups $Q_t,Q_d$
embed there as normal subgroups. They commute
since their intersection is odd by their distinct
unique involutions, hence trivial.

At $t$ the action of $Y_t$ on the four letters moved
by $a$ is in the dihedral eight, hence factors through
$J$. On $Q_d$ the action is faithful since the kernel
omits $d$ and so is odd, and $O(Q_d)=1$. The unique
involution and order bound now give
$$
             Q_d\simeq Q_t\simeq C_4,
$$
with $Q_d$ acting by the rotations. In $Y_t$ take
a different double on these four letters in $M_t$.
Its image in $J$ inverts $Q_d$ by the faithful
dihedral action. Therefore at $d$ there is an
odd action, since every member in the inverse image
of $A_7$ belongs to $M_d\times Q_d$ and centralizes
$Q_d$. By transport, at every red $i$ all elements
of $X_i$ with odd action invert $Q_i$. The image
of $\pi_i$ is the full symmetric group.

## 3. The two rotation groups in $J$

Here we do not assume that any double centralizes
an odd kernel. In $Y_t$ the spare rotations of
order three in $M_t$ are normal and exhaust $O(Y_t)$.
Indeed the projection to the four moved letters
and the sign on the remaining three kill every odd
normal subgroup, and $Q_t$ has order four. The
inverse image of the rotations in $M_t Q_t$ is
the direct product of those rotations with $Q_t$.
Consequently $J$ has order $64$, and the subgroup
of elements even at $t$ is
$$
                  Q_t\times D_t^*,\qquad
             D_t^*=C_{M_t}(a)/O(Y_t)\cong D_8 .
$$
The dihedral group acts faithfully on the four
moved letters by correcting parity on the spare
three, modulo their rotations.

Since $Q_d$ commutes with $Q_t$, a generator of
$Q_d$ in $J$ is $q r$ with $q\in Q_t$ and $r$
a generator of the rotations of $D_t^*$. A reflection
of $D_t^*$ fixes $q$ and inverts $r$. But it inverts
$Q_d$ by the faithful four-letter action. Thus
$q^2=1$, and $(qr)^2=a=d$ in $J$. The rotation itself may retain the shift $q=t$.

In particular **all** red involutions commuting
with $t$ and acting nontrivially and evenly at $t$
project to pure doubles. All pure doubles do occur
by existence, conjugacy and odd-kernel lifting.
None of their products with $t$ is red.

## 4. A third red axis

The following construction uses a common Sylow
2-subgroup $P$ of $F$, by which we mean one fixed
choice in $F$ for all the comparisons. It maps
bijectively to $J$. It contains $t,d$ and projects
onto Sylow groups in $Y_t,Y_d$.

At $t$ the reflections of $D_t^*$ lift in the image
of $P$ inside $Y_t$ to pure doubles of either of
the following kinds.

* A regular reflection is a different double on the
  same four letters as $a$.
* A pair reflection is one flip from $a$ corrected
  by a transposition of two spare letters.

Indeed $C_{M_t}(a)$ projects onto $D_t^*$ with
odd kernel. The intersection of the Sylow group
with this normal subgroup maps bijectively to
$D_t^*$, and parity gives the two indicated
permutation types. We write $u$ for any such lift
in $P$. It is red, and $du$ is red of the same
type. At $d$ the element $u$ inverts $Q_d$ by §3,
hence acts as an odd permutation. It centralizes
$Q_t$ in $J$ since it is pure at $t$. On the
four letters moved by $b$ at $d$ it therefore
centralizes the rotations, so acts as the identity
or $b$. Thus it acts as a transposition on the three
spare letters at $d$. The same descriptions hold
interchanging $t,d$.

Choose first a pair reflection $v$ at $d$. We
choose $u$ at $t$ as follows. The permutation of
$v$ at $t$ is a spare transposition $p$ or $pa$.
In the former case take a pair reflection $u$ and
in the latter a regular one. In the former case
the parity correction for $u$ is necessarily $p$,
since the projection of $P$ on the three spare
letters is a 2-group containing $p$. Hence $u,v$
commute on the letters at $t$. They commute already
in $X_t$ since the commutator lies in $M_t$ and
acts trivially there. Thus they commute in $P$.
Set
$$
                       y=uv .
$$
At $t$ its permutation has the same transposition
count as that of $v$. For $v$ a singleton the result
is a single flip on the four moved letters. For
$v$ a triple it is the spare flip times a different
regular double. The same is true of $dy$ since
$du$ has the type of $u$ at $t$.

Both $y,dy$ are red. Indeed their images at $t$ are
in the same coset of $M_t$ as that of $v$, and odd
permutations with the indicated identical cycle
type are conjugate by $A_7$, correcting parity
in their centralizer. Conjugation by $M_t$ therefore
identifies the images, since a coset of $M_t$
projects injectively onto permutations. Conjugacy
lifts through $B_t$. Their products with $t$ are
also red because a generator of $Q_t$ displaces
an inverting element by $t$.

At $d$ the permutation of $y$ is a singleton on
the four letters of $b$, since $v$ is a pair
reflection there and $u$ flips the same spare pair
with possible factor $b$. We show that at $t$ too
it must be a singleton.

Use additive notation on $E=\langle t,d,u,v\rangle$,
a four-dimensional elementary group. At $t$ the
permutations of $d,u$ form a four and $v$ is odd,
which verifies the dimension. In $E$ exactly the
following five nonzero vectors are not red.
$$
     t+d,\quad t+u,\quad t+d+u,\quad d+v,\quad t+d+v .          \tag{1}
$$
In fact the first three are excluded at $t$ by §3
and the last two at $d$. The red vectors are
$t,d,u,d+u,v,t+v$ and the four just proved red.
The five in (1) span $E$ and sum to zero. Their
unordered pair sums give the ten red vectors.

The action of $N_{H_t}(E)$ on (1) has order at
least twelve. On seven letters the projection
of $E$ is a regular four and a disjoint pair,
or three independent pairs, with one fixed letter
in either case. The alternating normalizer gives
at least $S_3$ on that projection by rotating and
permuting the four or by permuting the three pairs.
In the former case use the spare flip for parity.
These actions lift. Indeed for every projected
even permutation the group $E$ has a pure lift
in $M_t$ and its product with $t$, and all odd
ones have lifts in $vM_t$ and $tvM_t$.
Conjugation by the indicated normalizer in $M_t$
preserves these cosets and so preserves the image
of $E$ in $X_t$. A generator of $Q_t$ gives the
extra nonidentity action over the identity on
letters, adding $t$ to the odd vectors. Adjust
the lifts through $B_t$ as in §1. The same proof
at $d$ uses $t,v$ as pure generators and $u$
as odd generator.

Therefore both stabilizers induce the full pair
stabilizers in $S_5$ on (1), since each such
stabilizer has order twelve. The pair giving
$t$ is the last two entries and that giving
$d$ is the second and third. Their stabilizers
generate $S_5$, since they include the transpositions
of the first entry with each of the others.
The pair for $y$ is the third and fifth entries.
Thus a permutation interchanging the two disjoint
pairs for $t,d$ can preserve the pair for $y$.
There is an element of $G$ swapping $t,d$ and
fixing $y$. The letter descriptions transport by
the uniqueness of $M_t$ under its stabilizer and
the letter automorphism theorem. Thus $y$ is a
singleton also at $t$, and it acts on the four
letters of $a$, as claimed.

## 5. The two odd cores

At a red $i$, if a commuting red $j$ acts by an
odd permutation, then $i$ acts by an odd permutation
at $j$ by §2. Furthermore
$$
              C_{B_i}(j)=O(H_i\cap H_j)=C_{B_j}(i).             \tag{2}
$$
In fact $C_{X_i}(\bar j)$ projects onto the full
letter centralizer, since $M_i$ supplies its even
part by faithfulness on a coset and $\bar j$ the
odd part. The kernel has order two by inversion on
$Q_i$. The permutation centralizers are $2\times S_5$
and $2^3:S_3$, with trivial odd cores in both cases.
For the latter centralize the normal flips, and for
the former use the simple alternating group. This
proves (2).

Return to $F$ and set
$$
       W=O(F),\qquad W_t=C_{B_t}(d),\qquad W_d=C_{B_d}(t).
$$
Then $W/W_t$ and $W/W_d$ are the respective spare
rotation groups of order three by §3. These quotients
carry different actions of $F$. A regular reflection
at $t$ centralizes the spare rotations there but
inverts them at $d$, by the first paragraph of §4.
In particular $W_t\ne W_d$.

Yet $y$ centralizes both quotients by §4, and
$$
      C_{W_t}(y)=C_{B_y}(t,d)=C_{W_d}(y)
$$
by applying (2) to the two red pairs. Every coset
in $W_t/(W_t\cap W_d)$ is fixed by $y$ since that
group embeds equivariantly in $W/W_d$. Its order
as a coset is odd so it has a fixed representative.
The displayed equality implies $W_t\le W_d$, and
equality follows by the indices. This contradiction
excludes the simple case without assuming that a
lifted double centralizes the whole odd kernel.

## 6. The even-center case and scope

If $M_t$ has nontrivial center, the center is
$\langle t\rangle$ and the Sylow subgroup is quaternion
of order sixteen by
[QuaternionFour §2](../../HighRank/standard/QuaternionFour.md).
Take a different red $d$ commuting with $t$ by
[III.1](../../RankTwo/01-isolation.tex). Its image acts
nontrivially on $M_t$ by the unique involution of $Q_t$.
Use the local calculation of
[Crossings §2](../../HighRank/quaternion/01-crossings.md)
on the cover **in $X_t$**. There is an element $s$
of this cover of square $t$ inverted by $\bar d$,
so it conjugates $\bar d$ to $\overline{dt}$.
It lifts to an element of $H_t$ conjugating $d$
to $dt$ by odd adjustment. The converse construction
at $d$ supplies the other transposition of
$\{t,d,dt\}$. In particular the actions of $d$
at $t$ and $t$ at $d$ have the same type.

An odd permutation fixes a quaternion eight containing
$t$ in $M_t$. Since $F=H_t\cap H_d$ maps onto the fixed
centralizer in $X_t$ with odd kernel, this gives
a quaternion eight in $F$ containing $t$ by Sylow
lifting. Its commutator subgroup is $\langle t\rangle$,
forcing $t$ to act by an even permutation at $d$.
This contradicts the preceding symmetry. For even
action the same calculation gives a cyclic eight
in $F$ containing $t$. Its action on the alternating
quotient at $d$ is faithful since $t$ acts nontrivially.
But $S_7$ contains no element of order eight. This
proves SQ7.

The use of normality here concerns transport. For
a possibly permuted cover at the selected maximum
use [T12, Q](../T12/04-Quaternion.md) with its
stated hypotheses. No such maximum appears in SQ7.

All additional actions are on the original subgroup
tables, except for the bounded permutations on at most
seven letters, a 2-group of order $64$ and the
five labels of a group of order sixteen. The equality
in (2) is in the original table, before either
quotient. Fixed lifts, Sylow choices and all normal
subgroups are bounded by the subgroup masks of
[I.1–2](../../OddOrder/02-solvable.tex). The cited
short-degree calculations have their own explicit
finite bounds. Thus the proof is uniform in $I\Sigma_1$.
