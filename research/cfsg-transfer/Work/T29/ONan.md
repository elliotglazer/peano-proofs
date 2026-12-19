# Exact comparison at index 14

**Theorem.** The group on the 29 literal words at index 14 is simple of
order $460815505920$. The following argument uses only the words.

## N1. Upper and lower

Let $P=P_{14}$, with ordered generators $a,b,c,d,e,f,g$. The first
six have their positive squares listed. The last has order dividing
four, so the slots for $g$ and $G=g^{-1}$ remain distinct. In
[onan.mjs](onan.mjs) use [A1](Cosets.md) at these levels.

| Alphabet | Subgroup alphabet | Allocated | Live |
|---|---|---:|---:|
| abc | empty | 24 | 24 |
| abcdf | abc | 28 | 28 |
| abcdef | abcdf | 5594 | 5586 |
| abcdefg | abcdef | 228122 | 122760 |

Thus $|P|\le 24\cdot28\cdot5586\cdot122760=460815505920$. Let $H$
be its subgroup on the first six letters. The upper bound there is
$3753792$. Use [A2](Cosets.md) on the last table to get an image on
122760 letters. It is transitive. The six generators of $H$ fix 0
and their orbits have least representatives and sizes

$$
       (0,1),\ (1,58653),\ (10,52136),\ (15,5586),\ (32,6384).
$$

The following five words in $H$ fix **both** 0 and 1.

~~~text
bacbaedcbdcedfbdefecdbcdebcab
bdcedcbfedcbadcdcdbcdefbcdecdab
bacbadcbdedcbadcbedcdededcdeabcdcdbcdedcdbcab
cdedcbadcbefefeabcdabcded
bdedcbadcdedcbdcbdecfedbcdefcdbcdedbcab
~~~

Take closure of the ordered tuple $(0,1,\ldots,9)$ by appending
images under those words until no new tuple occurs. Its orbit has
64 members. This proves the lower bound
$122760\cdot58653\cdot64=460815505920$. Hence all four bounds are
sharp. In particular the group on just the supported six-letter
words is isomorphic to $H$ by evaluation. The group on seven letters
acts faithfully on the last table, with point stabilizer exactly $H$.

## N2. Two primitive actions

In the action of $P$ a block containing 0 is a union of the above
$H$-orbits including 0. Of the 16 possible sums only 1 and 122760
divide 122760. Thus the action is primitive.

For $H$ use the six-letter permutation action obtained from the
5586-label table by A2. The action is transitive and the five letters
$abcdf$ fix 0, with an orbit of length 672 elsewhere. Thus the image
has order at least $5586\cdot672=3753792$, proving faithfulness and
that the subgroup on $abcdf$ is the full stabilizer. There are 23
nontrivial stabilizer orbits. For the least point $i$ in each, form
the least invariant equivalence identifying $0,i$. Each of the 23
tests gives the universal relation. The check starts with singleton
classes and a queue containing the pair $(0,i)$. When distinct current
representatives $u,v$ are joined, append the six generator images
of $(u,v)$. At most 5585 joins occur. Every forced identification
holds in any invariant equivalence containing the chosen pair by
transitivity and invariance. Any nontrivial block system would have
to contain the pair for one of these orbits in its equivalence, proving
primitivity.

## N3. Simplicity

The group $P$ is perfect. Its abelianization is an abelian 2-group,
and of the 128 maps of the seven generators into $C_2$ only the trivial
one kills the words, by parity of occurrences. In the faithful action
of $H$ in N2, $abcdef$ has order 19 by the least common multiple of
the cycle lengths. Adding the single word $abcdef$ to the six-letter
relations gives order at most two by A1 over the empty alphabet with
32 allocated labels and two survivors.

Let $1\ne N\triangleleft P$. It is transitive by N2. If $N\cap H$
is trivial then $N$ is regular of order
$122760=2^3\cdot3^2\cdot5\cdot11\cdot31$. The action of $H$ on the
points identifies with conjugation on $N$ since $H$ fixes 0. There
are at least five orbits outside 0 by the five prime orders, whereas
N1 has only four. Thus $N\cap H$ is a nontrivial normal subgroup
of $H$. By the second primitive faithful action it is transitive on
5586 points. Consequently $[H:N\cap H]$ divides 672. This quotient
kills $abcdef$ by its order, so has order at most two. Since
$P=NH$, perfectness forces $P=N$.

The exact comparison supports [L2–L4](Catalogue.md), in particular
even without prior knowledge of the order of a nontrivial generating
image. It also means that any nontrivial tuple satisfying all the words
generates a copy of this group, even without a simple-table premise.
This applies to the ternary matrices of [ONan §1](../../HighRank/large/ONan.md)
after their stated assignment checks. None of the order or simplicity
argument assumes a comparison by name.
