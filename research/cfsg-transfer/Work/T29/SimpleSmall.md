# Simplicity from one odd-length involution class

**Result.** At indices $0,1,2,3,4,5,6,9,10$ the exact presentations
are nonabelian simple of the orders below. In particular at positions
1 and 6 it suffices to verify a nontrivial generating pair against
the signed words, with no further order test. A fresh generating
pair on a new table is still required unless an isomorphism to the
fixed model has already been proved.

## P1. Criterion

Let $F$ be a finite group with no quotient of order two. Suppose
there is just one conjugacy class $R$ of involutions of odd length,
and $O(C_F(t))=1$ for $t\in R$. Suppose a generating triple consists
of involutions $x,y,z$ with $x,y$ conjugate, and the subgroup generated
by $R$ contains $x$.

The class $R$ generates $F$. Indeed its normal closure contains
$x,y$, leaving at most a quotient of order two. If $N$ is normal
of even order, take a Sylow 2-subgroup $S$ of $F$. Its nontrivial
normal subgroup $N\cap S$ meets $Z(S)$ in an involution, by counting
orbits on $N\cap S$ and taking powers. Such an involution has odd
class length, so $N$ contains $R$ and equals $F$.

If $N$ is normal of odd order, then $C_N(t)$ is an odd normal
subgroup of $C_F(t)$, hence trivial. The map $u\mapsto u^{-1}u^t$
on $N$ is injective since equal values imply $v u^{-1}$ is fixed
by $t$. It is therefore onto. As $t$ inverts every value, its
action on $N$ is inversion. This holds for every member of $R$,
so the image of $F$ acting on $N$ has order at most two. It is
trivial, forcing $N=C_N(t)=1$. This proves the criterion.

## P2. The checks

Use the assignments and conventions of
[SmallImages §§1–3](../../HighRank/balance/SmallImages.md).
The script [small.py](small.py) takes the same pinned numerical
inputs and replays the indicated checks with the reviewed operations
in [small_images.py](../../HighRank/balance/small_images.py). The
three nonzero assignments of the two letters to $\mathbf F_2$
each violate a relator by direct summation. The literal relators
and both inverse identities hold in each displayed model.

Generate each conjugacy class by the original ordered pair by
left conjugation. With a representative $u$ and a transporter
$r_v$ taking it to $v$, the elements
$r_{gvg^{-1}}^{-1}g r_v$ generate $C_F(u)$, by cancellation along
words returning to $u$. The checks close these generators, giving
the order of the centralizer and hence the image. At a class of odd
length the centralizer contains a Sylow 2-subgroup. Comparing every
one of its involutions with the known lists therefore proves
coverage. In each row there is just one odd-length class.
Within its centralizer the nontrivial odd-order class lengths
have no nonempty subsum giving, after addition of 1, a divisor
of the odd part of the centralizer order. This gives the required
odd-core assertion.

The last column gives the length of the class of the first two
entries of the generating triple, at the positions in the choice
table of [SmallImages §3](../../HighRank/balance/SmallImages.md#3-an-automorphism-estimate-from-a-triple).
Generation is rechecked by the same centralizer and orbit computation
inside the three-generator subgroup. Its order is the full order.

| Index | Order | Length of $R$ | Centralizer | Class of $x,y$ |
|---|---:|---:|---:|---:|
| 0 | 7920 | 165 | 48 | 165 |
| 1 | 95040 | 495 | 192 | 495 |
| 2 | 443520 | 1155 | 384 | 1155 |
| 3 | 10200960 | 3795 | 2688 | 3795 |
| 4 | 244823040 | 11385 | 21504 | 31878 |
| 5 | 175560 | 1463 | 120 | 1463 |
| 6 | 604800 | 315 | 1920 | 2520 |
| 9 | 44352000 | 5775 | 7680 | 15400 |
| 10 | 898128000 | 22275 | 40320 | 22275 |

Only three rows need further products to pass from $R$ to the
class of $x$. Number the entries of $R$ in the queue of the same
calculation, starting from 0. Multiply the indicated entries in
order. In each case the half-order power belongs to the class of
$x$. This proves $x\in\langle R\rangle$ by normality.

| Index | Entries of $R$ | Product order |
|---|---|---:|
| 4 | 0, 290 | 2 |
| 6 | 0, 11, 13, 277 | 10 |
| 9 | 0, 3, 32 | 10 |

By P1 all nine images are simple. Their orders exceed two and
are composite. The signed upper bounds of
[SmallOrders](../../HighRank/transfer/SmallOrders.md) and
[Presentations](../../HighRank/transfer/Presentations.md) match the
orders above. This proves equality with the respective presentations
and [L2–L4](Catalogue.md) give the transition witnesses in $I\Sigma_1$.
The small tests above use the bounds of
[SI-bounds](../../HighRank/balance/SmallImages.md#6-replay-and-ledger).
The new controls reject a false crossing into $R$ at each of the
three product tests, a pair of square relators as a purported
exclusion modulo two, and a repeated triple. The previously recorded
coset upper traces are used by reference.
