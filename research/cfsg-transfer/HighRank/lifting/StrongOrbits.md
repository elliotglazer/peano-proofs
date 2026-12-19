# Moving spaces without an odd automizer

Continue [StrongLocal](StrongLocal.md). The field throughout this
note is binary. We show that any moving component at one of the
$X_a$ forces a system of summands of $A$, permuted transitively
by $L$. We assume neither that $L$ is soluble nor that a Sylow
subgroup fixes $A$ pointwise.

## 1. Maximal dimension

Take the largest moving dimension $d$ over all $X_a$, $a\in A^\#$,
and put $b=r-d$. We have $d\ge2$ and $b\ge1$. Take one orbit
$\mathcal B$ under $L$ of the kernels $B$ of codimension $d$.
Each occurs at all its nonzero members, with the same central
cover and action data, by StrongLocal §4. There is more than one
member of the orbit, by irreducibility. Choose for each $B$
a summand $V_B$ in its component as in StrongLocal §3, so
$$
       A=B\oplus V_B,\qquad
       T_B\le L,\qquad T_B\text{ fixes }B\text{ pointwise and
       acts regularly on }V_B^\# .
$$
Here $T_B$ is cyclic. At any intersection of two distinct
kernels of codimension $d$ containing a nonzero point the
components are distinct at that point. Thus each kernel contains
the entire intersection of the other component with $A$, in
particular its indicated summand.

Suppose $b>d$. All such kernels meet nontrivially. The coordinate
projections onto $V_B$ along $B$ have zero pairwise products,
and the intersection of the $B$ in the orbit is zero by
irreducibility. Hence
$$
               A=\bigoplus_{B\in\mathcal B}V_B,\qquad
               B=\bigoplus_{C\ne B}V_C .                       \tag{1}
$$
In particular $A$ meets each component just in $V_B$, as the
intersection is contained in every other kernel. This precludes
the nonzero shear of StrongLocal §3 and every component here
is simple. No further kernel of codimension $d$ is possible
since it would contain all $V_B$. There are at least three
summands.

## 2. Disjoint kernels

Suppose now $b\le d$. Two distinct kernels of codimension $d$
meet trivially. Indeed a nonzero intersection would put a
$d$-dimensional complement of one in the other, impossible
even for $b=d$ since those two spaces would be equal.

Fix $B$ in the orbit, abbreviate $V_B=V$, $T_B=T$ and put
$U=\bigcup_{C\in\mathcal B}C$. Since $T$ preserves $U$,
$$
                      A\setminus U=Y\times V^\#
$$
in $B\oplus V$, for $Y\subset B$. A second kernel in the
orbit gives $|Y|\le2^b-1$. If $0<|Y|<2^d-1$, consider the
translations with symmetric difference from $A\setminus U$
of size at most $2|Y|$. Writing $s\in B$, $v\in V$ and
$c=|Y|-|Y\cap(Y+s)|$, the size for translation by $(s,v)$ is
$$
 \begin{cases}
 2c(2^d-1)& v=0,\\
 2|Y|+2c(2^d-2)&v\ne0 .
 \end{cases}
$$
Thus these translations form the invariant nonzero proper
space $\{s:Y+s=Y\}\oplus V$, a contradiction.

If $Y$ is nonempty we therefore have $b=d$, $|Y|=2^d-1$.
Off $B$ only one $B$-coordinate occurs in $U$. The projection
of a second kernel onto $V$ is bijective, and its map back to
$B$ must be zero since a linear map constant on the nonzero
vectors of a space of dimension at least two is zero. Hence
the orbit is exactly $\{B,V\}$. The shear exception in
StrongLocal §3 cannot occur as the stabilizer of $B$ preserves
$V$. There is no other codimension-$d$ kernel $C$. Its rotation
would preserve $B,V$ individually by odd order and have no
nonzero fixed point on either of them, yet fix $C$ pointwise.
This proves (1) with two summands in this case.

## 3. Excluding a full partition

It remains to exclude $Y$ empty. The members of $\mathcal B$
partition the nonzero vectors and $2^b-1$ divides $2^{b+d}-1$,
so $b\mid d$ by division with remainder in the exponents.
For $C\in\mathcal B\setminus\{B\}$ its projection onto $B$
is either zero or bijective. Indeed if two distinct nonzero
vectors of $C$ have the same $B$-coordinate, a nontrivial
member $t$ of $T$ takes one to the other. It stabilizes $C$
by disjointness, and $t-1$ is then invertible on $C$ since
$C\cap B=0$. Hence $C\le V$.

Consequently $T$ has exactly two orbits on the other members.
Those inside $V$ have orbit length $(2^d-1)/(2^b-1)$ by the
partition of $V^\#$. Those mapping bijectively to $B$ have
orbit length $2^d-1$ by the partition of the vectors above a
fixed nonzero $B$-coordinate outside $B$. Both lengths are odd.

If the component is simple, $V$ is intrinsic to $B$ and the
two orbits are exactly the orbits there of $L_B$. The number
of members of $\mathcal B$ is odd. On ordered distinct pairs
the two corresponding $L$-orbits have odd length, so reversal
cannot preserve either, being fixed-point-free. They have equal
length, giving $b=1$. In that case $\mathcal B$ consists of
all nonzero vectors as lines, so $L$ acts faithfully. An
involution of $L$ would interchange two members, again
impossible since reversal exchanges the two orbits. This
contradicts the evenness of $L$.

In the exceptional central cover case $d=3$ and $b=1$ or $3$.
If $b=3$, $V$ itself is a member and a nonzero shear of rank
at most two fixes a nonzero vector of $V$. This would preserve
$V$ by disjointness, impossible. If $b=1$, a nonzero shear
and its conjugates by $T$ give all the shears from $V$ to $B$,
by the transitive action on the nonzero dual vectors. Conjugating
around the partition gives all transvections of $A$. Elementary
row operations then give $L=\mathrm{GL}_4(2)$.

This last equality is impossible. At the unique $a\in B^\#$,
$L_B$ comes from $N\cap H_a$ and preserves the component in
$X_a$. On $A/B$ it therefore acts through automorphisms of
$\mathrm{Sz}(8)$ preserving the order-eight center of a root
group. These act through the semilinear group of order 21.
Indeed the center determines its unique fixed point in the
model, and the points are the Sylow subgroups. After adjustment
by the root group, trivial on its center, a second point can
be fixed, so the scalar torus on this center is normalized.
Its normalizer consists of the semilinear maps by conjugating
the field generated by its scalars. This contradicts the full
linear action of order 168 on $A/B$. Thus no full partition
occurs.

## 4. Smaller components

Write the resulting decomposition (1) as $A=\bigoplus_i V_i$,
with kernels $B_i$ and simple groups $J_i$ identified across
$B_i^\#$ by StrongLocal §4. These are the only moving components
of largest dimension, and the summands are intrinsic and form
a single orbit. For $x\in A^\#$ write $x_i$ for its coordinates.
The whole list of moving components at $x$ consists of

* $J_i$ for $x_i=0$,
* the internal projective factors at $x_i\ne0$ of those $J_i$
  in the nonsoluble rank-three row of AbelianSlots (1).

Indeed a smaller moving component with kernel $C$ has
$\dim(C\cap B_i)\ge r-d-\operatorname{codim} C>0$ for every
$i$. If its full occurrence is retained at some point of
every such intersection then $V_i\le C$ for every $i$,
impossible. Otherwise, by StrongLocal §4 it occurs as an
internal factor of a larger rank-three component. First
apply this argument to any smaller dimension at least three
to exclude it. Thus the larger component in this last
description must be one of the $J_i$.

Conversely compare $x$ with $b\in B_i^\#$ when $x_i\ne0$
in a nonsoluble rank-three coordinate. Its internal factor
at the common group has moving plane in $V_i$ and kernel
$B_i\oplus\langle x_i\rangle$. On the $x$ side this cannot
come from an internal restriction of a full component, since
only $J_i$ could give that plane and $J_i$ does not occur at
$x$. Thus the plane factor occurs at $x$. These comparisons
identify the subgroups on their surviving coordinates through
each odd kernel. In particular every moving factor has a
coordinate in a single summand, even when the factor is an
internal one.
