# The seven-word presentation at index 11

**Theorem.** The group $P=P_{11}$ is simple of order $4030387200$.
It has no proper perfect central cover.

## H1. The model and the centralizer

Use exactly the model $M$ of [B6 Held §§1–2](../../B6/Held.md).
The two matrices over $\mathbf F_7$ and the initial column are specified
in [held-data](../../B6/held-data.json). Append new images of listed
columns under the two matrices in order. Number the 8330 columns
from zero. In this note $a,b$ act by the two resulting permutations
with products acting rightmost first. [held.py](held.py) rechecks
two-sided inverses, noncommutation and all seven signed relations.
All unreduced entries of a matrix times a column are at most
$50\cdot 6^2=1800$.

The order and separating base used here are the full stabilizer check
in [held.mjs](../../B6/held.mjs). In that check two explicit products
of the generators, obtained by the odd-product transports of B6,
have a full chain on $(0,1,3,4,2)$ with orbit lengths
$8330,4480,27,2,2$. The original two generators themselves strip to
identity through the chain. Thus both pairs give exactly the same
subgroup and its order is the product of the lengths by the
[Schreier argument](Conway.md#k2-two-22-dimensional-models).
This proof for the image uses no simple-table premise. Henceforth
a label of an element of $M$ is the ordered tuple of images of
these five points. Equality of labels is equality of elements.

In $P$, $a^2=b^7=(ab)^{17}=1$ imply perfectness and normal generation
by $a$. Count the conjugates of $a$ in $M$ by queueing the identity
word $w$ first and representing $waw^{-1}$ by that word. Prepend
$a,b$ in order when the resulting label is new. The list closes at
24990 labels with maximum word length 27. In particular the centralizer
has order 161280.

The following six words centralize $a$ already in $P$. For
$B=b^{-1}$ they are $a$, $babaBabab$, and the four words of
[K3](Conway.md#k3-the-centralizer-bound-at-16) for
$(w,n)=(b,6),(b^3,5),(B,6),(B^3,5)$. The commutator
$[a,babaBabab]$ is listed. Here $[a,w]=a^{-1}w^{-1}aw$. The powers
for the two positive words are also literal. Those for the inverses
follow from $[a,w^{-1}]=w[a,w]^{-1}w^{-1}$. With $b$-blocks of
length seven, [loops.mjs](loops.mjs) uses the K3 deductions with
the actual seven relators. At cap 2700000, the 40 shifts give
2639252 labels, 377018 adjunctions after initialization, 787073
writes and **24990** live labels. The two bounds match, so by
[C1](Central.md) the kernel of $P\to M$ is central.

## H2. Explicit Sylow data

The next computations of [held.py](held.py) use very short lists of
stabilizer generators. They serve for constructing elements and
proving lower bounds. Here is the exact prescription at a stage with
current ordered list $G$, current base point $u$ and orbit list $L$
of length $l$. Use breadth-first order from $u$ applying the elements
of $G$ from first to last and retaining first-discovery transporters
$r_v u=v$ with $r_u=1$. For $j=1,\ldots,99$ take
$$
 v=L[(108j+19j^2)\bmod l],\qquad g=G[(j+1)\bmod |G|],
 \qquad r_{gv}^{-1} g r_v
$$
at zero-based positions. Append a new nonidentity result to the next
list. Stop on finding seven or exhausting these candidates. Each
belongs to the required stabilizer. From $a,b$ the lengths are exactly
the five in H1. To reconstruct any supplied five-point label start
with $h=1$, at each stage taking the transporter to $h^{-1}$ of the
desired point image and multiplying $h$ by it on the right. This
preserves preceding entries. Check the final label exactly. Thus the
additional elements in the computation are genuine products in $M$.

The factorization is $2^{10}3^35^27^3\cdot17$. At two use the four
registers from B6 Held, beginning at $a,b$ and appending each
prescribed product in [the data](../../B6/held-data.json) before
reading the indices in q. At the odd primes $3,5,7$ respectively start
with $(ababb)^5,(ababb)^3,b$, then append the following elements by
their five-point labels.

~~~text
3   (0,4795,5275,7491,5234)  (4297,7633,1178,1741,1498)
5   (96,7736,2543,3600,462)
7   (2,4,8,5472,6248)        (26,43,69,3497,2861)
~~~

Take full closure by ordered right products from the identity in each
case. Compare all permutation entries at any repeated label. The lists
have exactly the four Sylow orders. For conjugations in
[C2](Central.md) use the following elements in order at each prime.

~~~text
2   (1158,5426,1562,6291,4332)
    (6778,6121,154,2425,2334)
    (7252,7630,1460,3826,6801)
3   (0,7277,810,1741,965)
5   (61,1316,7010,3156,4013)
    (9,8098,2095,6778,3237)
7   (281,439,673,2246,3002)
~~~

For discovery at two one can multiply a conjugate of the central
involution by another involution in the Sylow subgroup and use the
odd-product transport, or the middle power at even order. At odd
primes the labels arose from elements centralizing or powering
the first generator. Only the displayed labels and direct comparisons
enter the proof.

Use exactly the suffix construction of [K4](Conway.md#k4-splitting-the-central-kernel-at-16)
at **all** four primes, choosing the first valid next entry of the
Sylow list or of the sublist whose conjugates lie in the Sylow list.
Conjugation by $h$ means $x^h=h^{-1}xh$. All pair words in C2 are
therefore checked by the separating labels. Here are the ranks from
[tails.py](tails.py). Each pair in the last column gives the order of
the subgroup used for that comparison and the cumulative equation
rank.

| $p$ | Sylow order | $m$ | $\operatorname{rank}D$ | Overlaps | Subsequent order / rank |
|---|---:|---:|---:|---:|---|
| 2 | 1024 | 55 | 6 | 37 | 256/45, 64/48, 32/49 |
| 3 | 27 | 6 | 1 | 1 | 27/5 |
| 5 | 25 | 3 | 0 | 0 | 25/2, 5/3 |
| 7 | 343 | 6 | 1 | 1 | 343/5 |

Every final equation rank is $m-\operatorname{rank}D$. The prime
17 is cyclic. This proves the splitting hypotheses of C1 and hence
$P\simeq M$. The perfect central cover conclusion follows by the
same finite-index and transfer argument as [K5](Conway.md).

## H3. Simplicity without a primitivity assumption

The generator list from the second stage of H2 fixes 0, with orbit
sizes $1,4480,1344,840,840,720,105$. Among the 64 sums of 1 with
a subset of the other six sizes, the divisors of 8330, with
multiplicity, are
$$
                         1,1666,1666,8330.
$$
If $1\ne N\triangleleft M$, its orbit at 0 has size exceeding one by
transitivity and faithfulness. The normal orbits have equal size
and this one is a union of the indicated orbits. Hence it has even
size. This conclusion does not require excluding blocks of size 1666.

Consequently $N$ meets the Sylow 2-subgroup $S$ of H2 nontrivially,
in a normal subgroup of $S$. By the class equation it contains a
nonidentity element of $Z(S)$. Direct comparison with the four
generators shows $Z(S)$ consists precisely of entries 0 and 5 in
its closure list. Put $z=S[5]$. Take the conjugates $z^h$ for the
twelve register numbers
$$
                0,1,3,5,7,10,20,25,30,33,37,39.
$$
Starting with these twelve elements, the H2 prescription gives
successive lengths $8330,4480,27,2,2$. Their product is a lower
bound on the order of the generated group since each successive
list fixes all earlier points. It equals $|M|$, so $N=M$.

The image and lifting computations are bounded by the indicated
finite lists, caps, and [C3](Central.md). The assertion on a new
table now follows by [L2–L4](Catalogue.md), even if its order is
initially unknown, provided the seven words hold on a nontrivial
generating pair.
