# Perfect central extensions of the four literal inputs at two

## M1. Result

Let $\pi:K\to J$ be onto, with $K$ finite perfect and $Z=\ker\pi$ a central 2-group. Let $J$ be a nonabelian simple table with an accepting tag-3 certificate at one of the indicated **zero-based** positions. Then

|Position|Conclusion|
|---:|---|
|19, 20, 25|$Z=1$|
|24|$\lvert Z\rvert\le 2$|

At 24 this gives a bound only. The separate [existence tests](Sharpness.md) are not needed here. The proof at 20 also applies to the concrete even permutation group $D$ of [T11 D2](../T11/Diagrams.md), and that at 19 applies to the concrete $F$ of D4. The main rank test [C1–C5](Covers.md) is independent of these stronger conclusions. The further results M7–M8 remove the restriction on the prime divisors of the kernel and describe a central displacement in every nontrivial perfect cover allowed at 24.

## M2. The spider identity

Consider seven involutions $A,\ldots,G$ with Coxeter tree

$$
               AB,\ BC,\ AD,\ DE,\ AF,\ FG,
$$

so neighbors have product of order dividing three and nonneighbors commute. Put $R=(ABCADEAFG)^{10}$. In every such group

$$
                  R\,R^{ABAE}\,R^{BFADG}=1.                    \tag{2}
$$

Here $y^w=w^{-1}yw$. In particular if $R$ belongs to a central 2-subgroup, it is trivial.

There is a direct finite derivation by $9068$ single insertions or deletions of defining words, described in M6. Here is an independent explanation, including the direction from matrices to words. Over the integers in the indicated vertex order let the generator $s$ replace coordinate $x_s$ by $-x_s+\sum_{j\sim s}x_j$. Use right actions. Each operator is an involution preserving

$$
     Q(x)=\sum_s x_s^2-\sum_{\{i,j\}\text{ edge}}x_i x_j.
$$

Nonneighbors commute. For neighbors $s,t$, the two affected coordinates transform by $x_s\mapsto-x_s+x_t+a,\ x_t\mapsto-x_t+x_s+b$ in the respective steps, with $a,b$ fixed by both. Applying $sts$ or $tst$ gives the same pair $(a+b-x_t,a+b-x_s)$. Thus these operators represent the group on the stated Coxeter relations.

For $\delta=(3,2,1,2,1,2,1)$ we have $\sum_{j\sim i}\delta_j=2\delta_i$, and

$$
  2Q(x)=\sum_{\{i,j\}\text{ edge}}\delta_i\delta_j
      \left(\frac{x_i}{\delta_i}-\frac{x_j}{\delta_j}\right)^2.
$$

Consequently a nonzero integral vector with proper support has $Q\ge1$. If a vector of norm $Q=1$ had mixed signs, its two nonzero positive and negative parts would each have proper support. Their separate norms sum to at least two, and the cross terms for their difference are nonnegative. This proves that every image of a coordinate vector $e_s$ under a word is either positive or negative, allowing zero coordinates.

We show that if $w$ is a shortest representative and $e_s^w$ is negative, then $sw$ has a shorter representative than $w$. Induct on length, with the empty case vacuous. Write $w=tu$ with first letter $t$. Then $e_t^u$ is positive by induction, since otherwise $tu$ could be shortened. The claim is immediate when $s=t$. For a nonneighbor $s$, apply induction to $e_s^u$ and use $st=ts$. For a neighbor $s$, negativity of $e_s^u+e_t^u$ forces $e_s^u$ negative. Hence $u=sv$ with $v$ of length exactly $|u|-1$, using the induction hypothesis and minimality. Now $e_s^{tsv}=e_t^v$ is negative, so $tv$ can be shortened. The braid relation $sw=stsv=tstv$ gives the required shortening. In particular for a nonempty shortest word $w=tu$, the vector $e_t^w=-e_t^u$ is negative. Thus the representation is faithful.

The three factors in (2) each send $x$ to $x+(x\cdot d)\delta$. In order their vectors $d$ are

$$
\begin{array}{rrrrrrr}
-3&-3&3&0&3&3&3\\
3&3&-3&-3&-3&-3&3\\
0&0&0&3&0&0&-6.
\end{array}
$$

To check each row apply the indicated word to each $e_i$ by the coordinate replacement above. The change in the last coordinate is $d_i$, and the full change is $d_i\delta$. The three rows sum to zero and each has dot product zero with $\delta$. Their product is therefore the identity, proving (2). The [integral replay](spider.py) also tests the full concatenated word.

## M3. Three direct diagrams

The letter order is alphabetical. Each row consists of the involution words, the cube or square words for the corresponding tree, the tenth power of a spider base, and the ninth powers of the listed seven-letter words. The spider base concatenates the three blocks consisting of the center and the first two letters of each arm, in order. Here is the full recipe compared to [the literal lists](../../Shared/catalogue_data/words.json) by [spider.py](spider.py).

|Row|Center|Arms|Seven-letter words|Spare letter|Total words|
|---:|---|---|---|---|---:|
|19|d|cba, efgj, hi|abcdefh|j|57|
|24|e|dcba, fgh, ijk|edcfghi, edcfijk|a|69|
|25|a|bcde, fghi, jkl|ajklbcf|e|80|

Lift the generators to $K$. For nonneighbors the central commutator is independent of the lifts and has square one. The value is the same for all nonneighbor pairs. Indeed one may slide a member of the pair along an edge while the other remains nonadjacent to both endpoints. An element of the two-generator subgroup carries one endpoint to the other and fixes the stationary member, giving equality of the commutators by conjugation. The slides connect all such unordered pairs. If on one arm, move the nearer member towards the center and out on a different arm. A member initially at the center can likewise move out on a free arm. With the members on different arms move both to endpoints. One endpoint can now be replaced by that of the third arm by passing through the center, since the stationary endpoint has distance at least two from it. These operations connect the three endpoint pairs.

The first seven-letter word uses a tree, and all its letters commute with the spare letter. Exactly as in [C3](Covers.md), the central ninth power kills the common commutator (odd length $63$). Choose conjugate lifts with common square $b$, possible by the connected tree downstairs. The reversal of that seven-letter product is conjugate to it by the leaf argument of C3. Hence the lifted ninth power $z$ has $z^2=b^{63}$. Correcting each lift by the inverse of $zb^{-31}$ makes all lifts involutory.

For each edge the cube of the product of the current lifts is central and inverted by either endpoint, hence has square one. Choose central multipliers of square one along the tree to make all the edge cubes trivial. Take multiplier one at the center, and at each outward step take the product of the parent multiplier and the existing edge cube. This correction preserves involutions and nonedge commutations. It realizes all the Coxeter relations. In particular (2) kills the central spider value, on taking the seven spider vertices in order.

Each lifted ninth power is central of square one by the same reversal argument, now with $b=1$. Multiplying **all** the generators by the first such ninth power kills it, with no change to the even relations. In rows 19 and 25 all relations now hold. In row 24 quotient $K$ by the subgroup $Z_0$ generated by the value of the second lifted ninth power, of order at most two. Put $Z_0=1$ for the other rows.

All literal relations hold in $K/Z_0$ and the images are still the specified generators downstairs. Evaluating the supplied representatives and right-transition derivations gives a homomorphism $J\to K/Z_0$ inverse on projection to $J$, by [F2](../../HighRank/transfer/Fixed.md). For the fixed group $F$ use the exact presentation in [T11 D4](../T11/Diagrams.md) instead. Thus $K/Z_0$ is a direct product of $J$ with $Z/Z_0$. Since it is perfect and the second factor abelian, $Z=Z_0$. This proves the three asserted bounds.

## M4. The graph for the even row

For position 20 use the group $D$ on $306936$ labels from [S3](Characteristic.md), transported through the input isomorphism of [T11 D2,D6](../T11/Diagrams.md). Vertices are the conjugates of the twelfth involution $L$ in the full group $W$. Join two distinct vertices if their labels commute. Use the disjoint suborbit test in [paired.mjs](../T11/paired.mjs). The group $D$ is transitive, and a vertex stabilizer $F_v$ is $F$, transitive on the $31671$ neighbors and on the $275264$ nonneighbors other than $v$. At $L$ the neighbor labels are $Lu$ for $u\in\mathcal D$, and their adjacency is exactly commutation of these $u$. Thus $D$ is transitive on ordered triangles and on ordered triples $(v,z,w)$ with $v,w$ nonadjacent distinct and $z$ a common neighbor, by [C2](Covers.md). If $v,w$ are adjacent, $F_v\cap F_w$ is perfect. It is a stabilizer of a single member of $\mathcal D$ in $F$, so it is conjugate to the subgroup generated by $\mathrm A,\ldots,\mathrm I$ in C2. The connected tree of these nine letters identifies all their images in the abelianization, and the odd word $(\mathrm{ABCDEFH})^9$ forces the common image trivial.

Two further properties are needed.

1. For distinct nonadjacent $v,w$ the common-neighbor graph has exactly three connected components.
2. If $v,w$ are as above and $y$ is a neighbor of $w$ nonadjacent to $v$, some common neighbor of $v,w$ is adjacent to $y$.

Here is the check in [neighborhood.mjs](neighborhood.mjs). By transitivity take $v=L$ at $0$ and $w=K$ at $3$, with $K$ here the eleventh letter. Let $N$ be the points other than $3$ fixed by $K$, and $C$ those of $N$ also fixed by $L$. Thus $N$ is the neighborhood of $w$ and $C$ the common neighborhood. The nine generators $B,\ldots,J$ fix both vertices and lie in $C$ as labels. They give these three orbits, found by starting at the given point and appending new images by the nine permutations.

|Starting point|Orbit size|Set|
|---:|---:|---|
|16|1080|inside $C$|
|181584|2160|inside $C$|
|2|28431|$N-C$|

The first two orbits partition $C$ and the three partition $N$. The nine points with labels $B,\ldots,J$ are

$$
                     16,34,75,167,347,646,169,360,1226 .
$$

They belong to the first orbit and induce a connected graph. Each of the nine generators therefore preserves the connected component of $16$ in $C$, since it fixes its own point in that component. Thus the component contains the first orbit. No point of the second orbit is fixed by any of the nine generators, so there are no edges between the two orbits. Indeed any such edge could be moved to have first endpoint $16$, where adjacency means fixedness by $B$. This proves that the first orbit is a component. By transitivity on the above triples the stabilizer of $v,w$ is transitive on $C$, so all components have size $1080$ and their number is three. Finally point $2$ is fixed by one of the nine generators. This proves property 2 by the third orbit. The nine permutations are used as graph automorphisms, without requiring that they themselves belong to $D$.

## M5. Compatible lifts along the edges

Write $\pi:K\to D$ for the central extension at 20. For each vertex $v$ the terminal derived subgroup of $\pi^{-1}(F_v)$ maps onto $F_v$ since $F_v$ is perfect. Its kernel is a central 2-group, so by M3 it gives a section over $F_v$. The section is unique since two sections differ by a homomorphism from $F_v$ to $Z$. Write $\widetilde F_v$ for its image. It follows in particular that these lifts are equivariant under $K$. On an edge $v,w$ their two sections agree over $F_v\cap F_w$ by its perfectness.

Fix a reference vertex $a$. The right cosets of $\widetilde F_a$ in $K$ map equivariantly to the vertices, by $\widetilde F_a g\mapsto a^{\pi(g)}$. Over each vertex $v$ the fiber $Y_v$ is a free transitive $Z$-set. Its stabilizer $\pi^{-1}(F_v)=\widetilde F_v\times Z$ acts by the $Z$ coordinate, since $\widetilde F_v$ fixes every point of that fiber. For adjacent $v,w$ the preimage of the pointwise stabilizer in $D$ acts on both fibers by the **same** translation, by the agreement of the sections.

Choose a $Z$-equivariant bijection $Y_v\to Y_w$ on one directed edge and extend it by $K$-conjugacy to all directed edges. This is well defined by the stabilizer agreement and transitivity. A two-step return along an edge translates each fiber by a common $\rho\in Z$. A circuit along any ordered triangle translates by a common $\theta\in Z$. Since reversing each arrow replaces its bijection by its inverse times $\rho$, triangle reversal gives $\theta^2=\rho^3$. Multiply every arrow by the translation $\rho\theta^{-1}$. Return along an edge and traversal of a triangle now both act as the identity, as follows by multiplying the old values by $(\rho\theta^{-1})^2$ and $(\rho\theta^{-1})^3$ respectively.

For nonadjacent distinct $v,w$, compare the resulting maps $Y_v\to Y_w$ along two-edge paths. They are constant on each connected component of the common-neighbor graph, by two triangle identities on passing between adjacent common neighbors. The pointwise stabilizer of $v,w$ in $D$ permutes the three components transitively. Its preimage in $K$ acts on the possible maps by translations in $Z$, since its actions on the two endpoints are translations, possibly different. The image orbit of maps therefore has size dividing three (the three components map onto it equivariantly), and also a power of two. Hence the transport is independent of the common neighbor.

Choose a single point of $Y_a$ and extend it to one point over each vertex by paths of length at most two. The choices agree across every edge. For adjacent endpoints both neighboring $a$ this is the triangle identity, and when just one neighbors $a$ use it as the intermediate vertex for the other. For an edge with both endpoints nonadjacent to $a$, property 2 supplies a vertex adjacent to $a$ and both endpoints. Use it in both paths and apply the triangle identity again. Edges through $a$ satisfy the condition by construction. Thus the collection of consistent sections of the fibers is a free transitive $Z$-set, one section for each choice at $a$.

The group $K$ acts on these sections, preserving the condition by equivariance and commuting with $Z$. The permutations of a free transitive abelian $Z$-set commuting with all translations are exactly its translations, by evaluation at one point. The action hence maps $K$ into an abelian group, and is faithful on $Z$. Since $K$ is perfect this forces $Z=1$. This proves M1 at 20. The number three in M4 is relevant. Connectivity of that common neighborhood would be false.

## M6. Uniform arithmetic

The only use of the potentially infinite Coxeter presentation in M2 is a proof of a **fixed word identity**. The [move replay](reduce.py) explicitly derives (2) from the defining relations. Read the $288$ letters of the left side from right to left. When the next letter $s$ has negative image of $e_s$ under the current suffix, bring $s$ to the front of that suffix by the shortening argument of M2 and cancel the two $s$. To bring $s$ to the front of $tu$, do nothing for $t=s$. Otherwise bring $s$ to the front of $u$. For a nonneighbor, commute the resulting $ts$. For a neighbor, write the current suffix as $tsv$, bring $t$ to the front of $v$ and braid $tst$ to $sts$. The calls have strictly shorter available suffix. This run reaches the empty word in $2888$ cancellations, commutations or braids.

For a commutation or braid $a\mapsto b$, using letters $a,b$ here for words, one of $a\,\operatorname{rev}(b)$ and $b\,\operatorname{rev}(a)$ is the stated pair relator with smaller letter first. In the former case insert $\operatorname{rev}(b)b$ after $a$ by nested squares, then delete the relator. In the latter case reverse this procedure. Cancellations just delete squares. Starting again with the given word, a separate test reads each resulting single move, checks the exact context and that the changed block is one square or pair word, and requires the empty word as endpoint. Thus correctness of the $9068$-move derivation does not require trusting any choice of descent or any reflection faithfulness test. The same replay gives the six-letter reduction used in [E5](EvenPresentation.md).

This is the fixed-instance use of [F1](../../HighRank/transfer/Fixed.md). The same fixed-test argument applies to the graph, its labels and its transitivity calculations. The unbounded supplied input certificates enter by evaluation as in D6 and C6, and the marked inverse images all use the actual input map.

For the variable lifts, form derived series by at most $|K|$ strict descents. Cosets have at most $|K|$ members, the action on them is induced by multiplication and all bijections can be represented by finite arrays with at most $|K|$ entries. Even a search through assignments to all fibers is bounded by $|K|^{|K|}$. Connectivity on a set of $b$ points needs paths of length at most $b-1$, after deletion of repetitions. All central corrections, comparisons and orbit checks in M3–M5 are bounded scans and finite-list inductions of [I.1](../../OddOrder/01-arithmetic.tex), giving the result in $I\Sigma_1$.

## M7. Arbitrary finite central kernels

Using [E5](EvenPresentation.md), which needs M2–M3 but not this section, the following sharpened bounds hold with $K$ perfect and **any** finite central kernel $Z$.

|Position|Conclusion|
|---:|---|
|19, 25|$Z=1$|
|20|$\lvert Z\rvert\mid 3$|
|24|$\lvert Z\rvert\mid 2$|

The result for 19 is E5. For 24 and 25 quotient first by the 2-part of the kernel. In this odd extension take the unique involutory lifts of the generators. Conjugation lifts exactly. The nonedges still commute, the edge cubes are one by inversion, and the central ninth powers vanish by the tree reversal argument and oddness. For the spider restrict to the ten-letter subdiagram of [T11 D5](../T11/Diagrams.md). Its ten letters downstairs are the marked generators of $F$ multiplied by the same centralizing element $z$ of order dividing two. Over $F$ the odd extension splits by E5. The unique lift of $z$ of order dividing two commutes with the lifted generators of the splitting, by uniqueness of their involutory lifts. Thus the ten involutory lifts on the diagram are their products with that lift of $z$. The latter factor cancels from the even spider. The spider relation in the required arm order follows from that in $F$ by the reversal and conjugation in D5. This proves splitting of the odd extension by the supplied transitions. Perfectness makes its kernel trivial. Now apply M3 to the sole remaining 2-kernel.

For 20 repeat M4–M5. Over each vertex the section exists by E5 and M3 for arbitrary finite central kernel. The set of transports across one ordered nonedge $v,w$ has size dividing three. It is a single orbit under a subgroup $Z_{vw}$ of translations in $Z$, so $\lvert Z_{vw}\rvert$ divides three. Explicitly the preimage of the pointwise stabilizer translates each endpoint fiber, and the ratio of the two translations acts on the maps. Its image is $Z_{vw}$, acting freely on the maps. Since the ordered nonedges are transitive and $K$ commutes with $Z$, this subgroup is the same $Z_*$ at all nonedges. On every fiber divided by $Z_*$ the transports are independent of the intermediate vertex. Apply the last two paragraphs of M5 there. The action of $K$ on the consistent sections has image the translations $Z/Z_*$, hence perfectness implies $Z=Z_*$. All these actions and quotients have the same finite bounds as in M6.

## M8. Realizing displacement if the double cover at 24 occurs

Suppose the kernel at position 24 is nontrivial. Write $Z=\langle c\rangle$. Choose the normalized lifts $x_a,\ldots,x_k$ of M3. They satisfy the first ninth-power relation exactly and the second with value $c$, since value one would force $Z=1$. The involution $\sigma$ on the diagram interchanging the arms $fgh$ and $ijk$ preserves the tree and the spider relation, and exchanges the two ninth powers after commuting letters from distinct arms. It induces an automorphism of $J$ of square one by evaluation of the supplied transition paths. It has a lift to $K$ given by

$$
                   x_s\longmapsto c x_{\sigma(s)},\qquad c\longmapsto c .
$$

Indeed the new tuple has the same residual values as the old one on **all** the listed words. The even spider is available in either arm order by D5, and the two odd words exchange their residual values and each acquires an extra $c$. For completeness, to define the map on a variable table, take the representative $u_j$ supplied for $j\in J$ and write each element of $K$ uniquely as $u_j(x)c^e$. Evaluate it instead at the new tuple, retaining $c^e$. For each signed right transition in the supplied certificate the ratio of the endpoint values is the product of the central residual values for the intervening moves, identical for both tuples. Thus this map respects right multiplication by each signed generator and by $c$. The representatives generate, proving it is a homomorphism. Its square is the identity on all the generators.

In particular every letter on the fixed arm or at the center is fixed downstairs while both its involutory lifts are interchanged. Each letter downstairs is nontrivial by the connected tree and nonabelian generation. Thus the fixed-group index loss in [C4](Covers.md) is exactly two for this action. At 19 and 25 the kernel is trivial, and at 20 it is odd, so every fixed involution has a unique involutory lift which is fixed. Even at 24 no assertion is made here that the particular automorphism prescribed by a local argument is the arm exchange. The single-support contradiction in C5 applies without identifying that automorphism.
