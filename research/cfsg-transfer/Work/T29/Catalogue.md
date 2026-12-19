# Literal tag-3 comparisons

Use the [three lists](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L582)
with zero-based indices. Here $P_i$ denotes the abstract group on *exactly*
the specified signed words. $X$ is an arbitrary nonabelian simple table with
a supplied, accepted certificate at $i$. A row in this table concerns $X$.
An *output* comparison instead starts without that certificate. A blank
upper bound there leaves open the passage to $P_i$. In particular the
numerical equalities in the input column may use simplicity of $X$.

## Table L

The first column is the literal index and mnemonic. Counts are positive
generators, relators, letters. Each linked order argument includes, or
refers to, the indicated generated image or diagram. In the output column
an equality means a full comparison with the designated generated model,
or matching presentation upper and generated lower bounds. It does
**not** identify an independently named group or give an isomorphism on
a new ambient table. A consumer must produce the map or the specified tuple.

| $i$ | Counts | Input order or test | Output comparison | Additional local tests |
|---|---|---|---|---|
| 0 M11 | 2/2/19 | [7920][sm] | [IV.22][iv], [upper][u1], [exact, simple][simp] | [Involutions, outer][sm] |
| 1 M12 | 2/3/29 | [95040][sm] | [upper][u1], [exact, simple][simp] | [Involutions, outer][sm], [exception at five][five] |
| 2 M22 | 2/3/30 | [443520][sm] | [upper][u1], [exact, simple][simp] | [Involutions, outer][sm] |
| 3 M23 | 2/9/238 | [10200960][sm] | [upper][u2], [exact, simple][simp] | [Involutions, outer][sm] |
| 4 M24 | 2/7/231 | [244823040][sm] | [upper][u2], [exact, simple][simp] | [Involutions, outer][sm] |
| 5 J1 | 2/5/157 | [175560][sm] | [upper][u2], [VI.16][vi], [all signed transitions](../T04/J1.md), [exact, simple][simp] | [Involutions, outer][sm] |
| 6 J2 | 2/3/52 | [604800][sm] | [upper][u1], [exact, simple][simp] | [Involutions, outer][sm] |
| 7 J3 | 2/8/273 | [50232960][j3] | [exact, simple][j3] | [Involutions, outer][strong], [central lift][rank] |
| 8 J4 | 3/12/445 | [86775571046077562880](Ranks.md) | [exact, simple](JankoFour.md) | [Affine subgroup][j4], [four conjugates][fc], [outer 2-group](../T21/J4Outer.md) |
| 9 HS | 2/13/359 | [44352000][sm] | [upper][u2], [exact, simple][simp] | [Involutions, outer][sm] |
| 10 McL | 2/15/499 | [898128000][sm] | [upper][u2], [exact, simple][simp] | [Double cover recognition][v] |
| 11 He | 2/7/158 | [4030387200](Held.md) | [exact, simple](Held.md) | [Sylow normalizers][he], [four conjugates][fc], [outer 2-group](../T21/TwoOuter.md) |
| 12 Ru | 3/12/290 | [145926144000](Rudvalis.md) | [exact, simple](Rudvalis.md) | [Sylow normalizers][ru], [four conjugates][fc], [outer 2-group](../T21/TwoOuter.md) |
| 13 Suz | 7/34/275 | [448345497600](Suzuki.md) | [exact, simple](Suzuki.md) | [3-rank][rank], [Sylow automorphisms][sa] |
| 14 O'N | 7/29/172 | [460815505920](ONan.md) | [exact, simple](ONan.md) | [Involutions, outer][strong], [3-rank][rank] |
| 15 Co1 | 8/45/611 | [4157776806543360000][co1] | [exact, simple][co1], [signed transitions](../T27/Conway.md) | [Centralizer, model][co1], [width four][width] |
| 16 Co2 | 2/10/258 | [42305421312000](Conway.md) | [exact, simple](Conway.md) | [Local and global 3-rank][b7], [central covers](Central.md) |
| 17 Co3 | 7/24/150 | [495766656000](Conway.md) | [exact, simple](Conway.md) | [3-rank][rank], [four conjugates][bc], [Sylow automorphisms][sa] |
| 18 Fi22 | 2/13/328 | [64561751654400](Fischer.md) | [exact, simple](Fischer.md), [triple cover](../T10/Nine.md) | [3-rank][rank], [Sylow automorphisms][sa] |
| 19 Fi23 | 10/57/371 | [T11 diagrams][d11] | [T11 equality][d11], [simplicity][e10] | [Central covers][e10], [fixed ranks][c10] |
| 20 Fi24′ | 11/136/1076 | [T11 diagrams][d11] | [exact, simple][e10] | [Central covers][p10], [fixed ranks][c10] |
| 21 HN | 5/19/153 | [273030912000000](HaradaNorton.md) | [exact, simple](HaradaNorton.md) | [3-rank][rank] |
| 22 Ly | 6/53/1007 | [51765179004000000][ly] | [V.21][ly] | [Double cover recognition][v], [involutions][strong] |
| 23 Th | 8/39/300 | [90745943887872000](../T11/Thompson.md) | [exact, simple](../T11/Thompson.md) | [Local and global 3-rank][b7], [section tests][o11], [involutions, outer](../T11/Local23.md) |
| 24 B | 11/69/478 | [T11 comparison][o11] | [Ivanov via T11][o11] | [Diagrams][diag], [central covers][p10] |
| 25 M | 12/80/463 | [T11 comparison][o11] | [Ivanov via T11][o11] | [Diagrams][diag], [central covers][p10] |

All rows also have the [dihedral Sylow exclusion](../../B5/Sporadic.md),
the [central lifting cases](../../B5/Noncentral.md#4-sporadic-witnesses)
and the [rotation test](../../HighRank/balance/Rotation.md), at the
specific hypotheses there. In particular a rotation exclusion does not
give a statement about an arbitrary outer involution.

## Direction of use

**L1. Input.** In the finite assignment cases check a single tuple on
the whole signed list, including inverse letters, and nontriviality.
Its subgroup may be much smaller than the target container. The supplied
paths imply, by induction on their entries, that evaluating $u_x$ at
this tuple gives a homomorphism, respecting multiplication first by each
letter and then by $u_y$. Its image contains the tuple by the transitions
at 1. Thus the image is exactly the generated subgroup, and the kernel
is trivial by simplicity. Every property of this very subgroup transports
to $X$. For example the full automorphism group transports by conjugation
with the bijection, and both centralizers and odd cores transport by
applying the bijection and its inverse. This is [F2](../../HighRank/transfer/Fixed.md#f2-one-image-suffices-on-the-input-side).
Rank inequalities for a subgroup need only be in the indicated direction.

**L2. Output.** Let one fixed comparison supply $|P_i|\le n$ and
give a generated image of order at least $n$, both for the same letters
and relations. Its evaluation is an isomorphism. In particular any
new table of order $n$ with a generating tuple satisfying the same
relators is isomorphic by its own evaluation, without choosing an
isomorphism by order alone. A second version uses an independently proved
simple $P_i$ with the model identified. A nontrivial generating image
then suffices even without an order test. A mere central quotient is
insufficient in either direction for output.

**L3. Formation.** Once the isomorphism is proved, choose shortest words,
breaking ties in signed lexicographic order, with the empty word at 1.
Lengths are at most $n-1$ by deletion of repeated prefix products.
For each element and signed letter, the two transition endpoints represent
the same element of $P_i$. The move congruence has the group universal
property by evaluation, since inverses cancel and the listed relations
can be inserted and deleted in contexts. Hence there is a finite move
path for each transition. For an explicit generator, enumerate paths
by length from its starting word in the order of position, insertion or
deletion and the finite move list, retaining the first reaching the
target. Test equality first, so the zero-step path is allowed. Exhaustion
at a given depth is finite since length increases by at most the maximum
of two and the longest relator length at each step. Termination **for the
fixed model** follows from the order comparison or exact isomorphism.
No word-problem algorithm for arbitrary presentations is used.

**L4. Arithmetic.** The tests of the three supplied lists and the
finite-group calculations are primitive recursive. The varying loops
in L1 are over actual supplied words and paths, with no length bound
in terms of $|X|$. For L2–L3 use [F1 and F3](../../HighRank/transfer/Fixed.md)
on the one fixed model and joint record. An ordinary proof of existence
of these particular finite witnesses gives a true closed evaluation.
Unroll its primitive recursion equations on numerals to obtain the
corresponding proof in $I\Sigma_1$ by
[Part I, Chapter 1](../../OddOrder/01-arithmetic.tex). An input
isomorphism transports images by applying it, and representatives and
transition entries by inverse reindexing. An isomorphism not supplied
but proved to exist by the consumer can be found by the bounded bijection
test on the two finite groups. These operations are uniform on arbitrarily
coded tables. In particular L3 uses no internal unbounded search. An
actual expanded transition list for every table is not a deliverable.

**L5. Proper sections.** If a consumer starts from $K_C(G)$ then L1 is
licensed for nonabelian simple sections $U/V$ only with $U<G$. A further
section of that table pulls back inside $U$ by taking full preimages.
An abstract subgroup of $\operatorname{Aut}(U/V)$ is not on that
account a section of $G$. L1 can transport automorphisms of $U/V$
themselves. It cannot supply a fresh classification hypothesis on an
unrelated group. L2 must be applied to the ultimate ambient table or
followed by an actual isomorphism to that table.

[sm]: ../../HighRank/balance/SmallImages.md
[u1]: ../../HighRank/transfer/SmallOrders.md
[u2]: ../../HighRank/transfer/Presentations.md
[iv]: ../../FinalRank/22-catalogue.tex
[vi]: ../../Abelian/16-janko.tex
[v]: ../../Double/22-witnesses.tex
[ly]: ../../Double/21-ly-words.tex
[five]: ../../HighRank/balance/FiveLetters.md
[j3]: ../../HighRank/transfer/JankoThree.md
[j4]: ../../HighRank/quasithin/J4.md
[fc]: ../../HighRank/balance/FourConjugates.md
[bc]: ../../HighRank/balance/BinaryCentral.md
[rank]: ../../B6/SporadicRank.md
[he]: ../../B6/Held.md
[ru]: ../../B6/BinaryActors.md
[strong]: ../../HighRank/large/StrongSporadic.md
[co1]: ../../B8/Co1Model.md
[b7]: ../../B7/Sporadic.md
[width]: ../../B8/Recognition.md
[d11]: ../T11/Diagrams.md
[o11]: ../T11/Orders.md
[diag]: ../../HighRank/large/DiagramActors.md
[e10]: ../T10/EvenPresentation.md
[c10]: ../T10/Characteristic.md
[p10]: ../T10/Perfect.md
[sa]: Automorphisms.md
[simp]: SimpleSmall.md
