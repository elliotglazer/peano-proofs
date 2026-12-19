# The alternating normalizer test on eight to eleven letters

**Theorem SO.** Let $G$ be finite nonabelian simple,
let $J\lhd M\le G$ with $|J|$ odd and let $M/J$ be
$A_b$ or $S_b$ on $8\le b\le11$ letters. Suppose that
some involution of $M$ above a double transposition has
centralizer in $G$ contained in $M$. Then $M=G$, $J=1$
and $G=A_b$.

In particular suppose $H\cong A_b$, $|C_G(H)|$ is
odd and the centralizer of one double in $H$ is
contained in $N_G(H)$. Then $G=H$ by taking $M=N_G(H)$,
$J=C_G(H)$ and using the letter action of the
automorphism group as in [Overgroup §1](Overgroup.md).

The proof uses [Overgroup](Overgroup.md) with two changes.
We spell out both, including the points where the lower
bounds there were used. Employ its notation $H$ for the
preimage of the alternating group and call an involution
over a double transposition a double. Sylow lifting and
conjugacy over the odd kernel work as in its §1.

## 1. Fusion into the normalizer

As in that note, an element carrying a double of $H$ to
a double of $H$ belongs to $M$. In fact
$$
       x \text{ a double of }H,\quad x^g\in M
                    \quad\Longrightarrow\quad g\in M.         \tag{T}
$$
For this it suffices to take a single elementary abelian
subgroup $E$ meeting every involution class in $M$ and
prove $E^g\le M\Rightarrow g\in M$. Indeed transport
$x^g$ by $h\in M$ into $E$. Then $E^{h^{-1}g^{-1}}$
centralizes $x$ and hence lies in $M$.

For $S_b$ take the full space of $\lfloor b/2\rfloor$
pair flips as in Overgroup §2. That proof uses only at
least three pairs to find a transposition of coordinates
fixing any specified vector. It applies here with at least
four. In particular an elementary group of this rank
cannot have an eight-orbit, since an eight-orbit costs one
rank relative to half its size and there is at most half a
rank to spare. A four-orbit gives a rank-two rotation with
image a plane of doubles. Without a four-orbit the group
already has the full pair action.

For $A_b$ take $E$ lifting the product of the regular
fours on two disjoint four-sets. Its two planes have six
nonzero vectors of weight one and nine of weight two.
These are the two orbits of $N_M(E)$ on nonzero vectors,
by independent rotations and block interchange. The six
are doubles and the nine are quadruple transpositions.
Since a stabilizer of a double in $N_G(E)$ belongs to
$N_M(E)$, a strictly larger normalizer would have to
fuse these two orbits and have index $15/6$ over
$N_M(E)$. This is impossible. Thus $N_G(E)\le M$.

Suppose $F=E^g\le M$. Classify its letter orbits.
An orbit of size $2^l$ contributes at most $l$ dimensions.
With an eight-orbit, a further pair would be the only
possible additional orbit of larger than singleton size,
and parity would force trivial action on that pair.
Thus an eight-orbit gives rank at most three. Otherwise
let $r,s$ count the pairs and four-orbits. If $r=0$
the rank forces two independent regular fours, so $F$
is $M$-conjugate to $E$. If $r>0$, even parity costs
one dimension, so $r+2s=5$ and all the allowed
combinations occur. In the presence of a four-orbit
use a three-cycle on it. It lifts to a normalizer of
$F$ and its difference from identity on $F$ has rank
two, with image a plane of doubles. Conjugating back
puts this action in $N_G(E)\le M$. On two planes a
rank-two difference of an element of order three must
be supported on one plane, so $g$ carries a double to
a double.

The final possibility consists of five pairs. Their
$S_5$ acts faithfully on the full even-flip space by
permuting the pairs. It lifts to the induced action of
$N_M(F)$ by the odd-kernel adjustment. Conjugating back
would embed $S_5$ into the group of order
$6^2\cdot 2=72$ preserving the two planes of $E$.
This is impossible, and proves (T).

## 2. An obstruction on the eight moved letters

On the right cosets of $M$, (T) says that a member of
the class $\mathcal X$ of doubles fixes exactly one
point. At that point it is a double. Suppose $x,y$
from this class fix different points $i,j$ and have
product of even order $2e$. The involution $z=(xy)^e$
centralizes both, hence fixes both points. Also $xz,yz$
are in $\mathcal X$ by the conjugacies in the dihedral
group. Thus at $i$ the involution $z$ is a product
of distinct commuting doubles. Such a product can
only be a double or a quadruple. The latter requires
disjoint supports, as follows by inspecting the common
orbits of lengths two or four. It cannot be a double
as it fixes at least two points. This proves that $z$
is a quadruple both at $i$ and at $j$.

At $i$ take a double $p$ using **a different pairing**
on the four letters of two of the pairs of $z$.
Then $p$ commutes with $z$ and $pz$ is still a
quadruple, now using the third pairing on those letters.
At $j$ take instead a double $q$ consisting of two
pairs of $z$, so $qz$ is a double too. Lift the
commuting groups over the odd kernels through the
specified $z$ as in Overgroup §1. If $pq$ had odd
order, $p,q$ would be conjugate in $C_G(z)$,
contradicting $qz\in\mathcal X$ and $pz\notin\mathcal X$.
The last nonmembership follows from (T) and the
shape at $i$.

The involution power $w$ of $pq$ is therefore another
quadruple fixing $i,j$ by the same calculation. It
commutes with $z$ and is distinct from $z$ because
$pw$ is a double. At $j$ the commuting doubles
$qz,qw$ both have supports disjoint from $q$, since
their products with $q$ are quadruples. Their product
$zw$ is a nonidentity involution fixing $i,j$, so
cannot be a double. Hence their supports are disjoint
from each other as well. The three disjoint doubles
require twelve letters. This proves the odd product
property
$$
         x,y\in\mathcal X\text{ fixing different points}
                         \quad\Longrightarrow\quad |xy|\text{ odd}. \tag{P}
$$

## 3. Exhaustion

The proof in Overgroup §§5–6 now applies. To verify
its range, each involution commutes with a double
using two of its own pairs or four spare letters
in the single-pair case. Thus (P) adjusts an arbitrary
fusion between involutions of $M$ into $M$ by conjugacy
of the chosen doubles in the target centralizer.
Each Sylow two-group of $M$ contains a double, so (T)
and normalizer growth give odd index. Transfer of
the sign on a lifted transposition excludes $S_b$.

For the alternating image, a shared involution $z$ at
two points must be quadruple at both. At the first
point choose two commuting doubles centralizing it,
one using two pairs of $z$ and one using a different
pairing there. By (P) each is conjugate inside $C_G(z)$
to a double centralizing $z$ at the other point.
Multiplication by $z$ would then give conjugate
involutions at the first point of different shapes,
contrary to (T). Hence all involutions fixing a
point fix only that point. A quadruple at one point
and a double at a different point would now have
odd product, since the involution power of an even
product would fix both points. Their conjugacy would
contradict (T). Thus $M=G$, and simplicity gives
the conclusion. The elementary subgroup computations
are bounded by the same finite tables as in Overgroup §7.
