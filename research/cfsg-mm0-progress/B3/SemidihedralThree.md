# B3.18 · Semidihedral recognition at $q=3$

**Theorem.** Let $G$ be nonabelian simple with semidihedral Sylow 2-subgroup $S$ and central involution $z\in S$. Suppose the parameter of [the semidihedral centralizer theorem](../B2/lowrank/centralizer.md) is $q=3$. Then $G$ is $\operatorname{PSL}_3(3)$ or the native $M_{11}$ and has a catalogue witness by [B3](B3.md).

The inputs are the [fusion](../B2/lowrank/fusion.md), [local isometry](../B2/lowrank/sd-local.md), [signed global columns](../B2/lowrank/sd-columns.md) and [even-element evaluations](../B2/lowrank/sd-twist.md) of the semidihedral calculation. The dihedral premise of the centralizer theorem is supplied by [B3.17](DihedralRecognition.md) under B1. We first remove the entire odd core, without any hypothesis about its structure. Then the subgroups of order three give either an incidence plane on 13 points or a graph on 55 vertices, from which we recover eleven points.

## 1. The regular Sylow summand

Write $H=C_G(z)$, $O=O(H)$ and $y$ for a noncentral involution of $S$. Here $S$ has order 16,
\[
         H/O=\operatorname{GL}_2(3),\qquad
         E=\langle z,y\rangle,\qquad e=[O:C_O(y)] .
\]
Indeed the field factor is trivial, and a nonsquare-determinant trace-zero matrix over this field has square 1, so the given lift of the outer involution gives the displayed general linear group. All involutions are conjugate in $G$, the noncentral ones of $H$ are a single $H$-class, and $N_G(E)$ interchanges $y,z$. The centralizer of $E$ in the quotient is the diagonal group of order four since $y$ has two rational eigenlines there. Thus
\[
                     C_G(E)=E\times C_O(y).
\]
The odd factor is normalized by $N_G(E)$.

From the signed columns with $h=3,m=4$ there are only the two parameter sets
\[
 \begin{array}{c|r|r|r|r}
 X & Y_1 & [G:H] & |\widehat P(1)| & |\widehat B_0(1)|\\ \hline
 27 &-39 &117e^2&12&27\\
 11 &-55 &165e^2&44&11 .
 \end{array}
\]
For example test all signed divisors $9-X$ of 72, set $Y_1=X(X-1)/(9-X)$ and require integrality, $X-3\equiv Y_1-1\equiv8\bmod16$, and the five absolute degrees of the nonprincipal families greater than one. The calculation is also in [sd-check.mjs](../B2/lowrank/sd-check.mjs).

For every selected irreducible $\chi$, the value on elements of $H$ with involution power $z$ factors through $H/O$, by the evaluation calculation in [sd-twist §1](../B2/lowrank/sd-twist.md) with trivial twist. We claim
\[
             \chi(vu)=\chi(v)\qquad(1\ne v\in S,\ u\in O).
                                                                  \tag{1}
\]
If $v$ has involution power $z$, so does $vu$, since its involution power projects to $zO$ and the only involution there is $z$. This proves (1) except for noncentral involutions. Take $v=y$ by conjugacy. In $O\langle y\rangle$ conjugate the involution power of $yu$ to $y$, by Sylow conjugacy there. The element becomes $yw$ with $w\in C_O(y)$. Swapping $y,z$ in $N_G(E)$ carries this element to $zw'$ with $w'\in C_O(y)$, of value $\chi(z)=\chi(y)$. This proves (1).

If $O\ne1$ then for every nonprincipal selected row the complement of its $O$-fixed space is nonzero by simplicity. By (1) this complement has character zero on $S\setminus\{1\}$, since the $O$-fixed trace at $v$ is the average over $vO$. It restricts to a positive multiple of the regular representation of $S$. This is impossible at degree 12 or 11 in the respective branches. We have proved
\[
          O=1,\quad |H|=48,\qquad |G|=5616\ \text{or}\ 7920 .  \tag{2}
\]

## 2. Classes and element counts

The eight selected ordinary rows of $H$ are its entire table at $q=3$ by [sd-local §2–3](../B2/lowrank/sd-local.md). On each element with involution power $z$ the corresponding signed global rows take the same values. Since its centralizer in $G$ lies in $H$, these eight rows already give the whole squared column norm. Thus every additional irreducible vanishes on all even elements by conjugacy. Its degree is a multiple of 16 by restricting to $S$, and divides $|G|$ by the ordinary class-sum argument. For the latter, sum the algebraic integers $|g^G|\chi(g)/\chi(1)$ multiplied by $\overline{\chi(g)}$ over the classes. By orthogonality the result is the rational number $|G|/\chi(1)$.

The eight absolute degrees and the remaining sum of squares are
\[
 \begin{array}{c|c|c}
  |G|&\text{eight degrees}&\text{remainder}\\ \hline
  5616&1,39,27,13,12,26,26,26&1024\\
  7920&1,55,11,45,44,10,10,10&512 .
 \end{array}
\]
Thus there are four and two further degrees 16 respectively, since 32 divides neither order. This gives 12 or 10 conjugacy classes. The even classes are exactly the five classes in $H$ with involution power $z$, since a conjugator for such elements must centralize $z$. Their orders and centralizer sizes, read from the two tori and the unipotent centralizer in $H$, are
\[
       \begin{array}{c|ccccc}
            \text{element order}&2&4&8&8&6\\ \hline
            \text{centralizer order}&48&8&8&8&6 .
       \end{array}
\]
In particular the number of even elements is $9|G|/16$.

Let $p$ be 13 in the first case or 11 or 5 in the second. Its Sylow subgroup $P$ has order $p$ and centralizer of odd order since $p$ does not divide $|H|$. Put $|C_G(P)|=p d$, $[N_G(P):C_G(P)]=b$. The number of Sylow subgroups $n=|G|/(p d b)$ is integral and $1\bmod p$, and the number of classes of order $p$ is $(p-1)/b$ by the free automorphism action on the nonidentity elements. The complete divisor list with $d$ odd and $b\mid p-1$ is
\[
 \begin{array}{c|c|l}
 |G|&p& (d,b,n)\\\hline
 5616&13&(1,3,144),\ (3,1,144)\\
 7920&11&(1,5,144),\ (5,1,144)\\
 7920&5 &(1,4,396),\ (9,1,176),\ (11,4,36),\ (99,1,16).
 \end{array}
\]
Only the first entry of each line is possible. The class count excludes the large numbers of classes with $b=1$. A factor 11 in $d$ at $p=5$ contradicts the centralizer order at 11. In the group of order 7920 the four nonidentity odd classes are now exhausted by two classes at 11, one at 5 and one at 3. In the group of order 5616 there are exactly two classes of 3-power elements other than 1, since the centralizer at 13 also excludes elements of order divisible by 13 other than 13 itself.

Let $u\in H$ have order three. In $H$ its centralizer has order six, so $C_G(u)$ has 2-part two. Indeed a larger Sylow subgroup of that centralizer containing $z$ would give at least four elements centralizing $z$ by the 2-group normalizer condition for $\langle z\rangle$. Counting the remaining elements gives

| $\lvert G\rvert$ | nonidentity 3-elements | $\lvert u^G\rvert$ | $\lvert C_G(u)\rvert$ | other 3-element class |
|---|---|---|---|---|
| $5616$ | $728$ | $104$ | $54$ | $624$ |
| $7920$ | $440$ | $440$ | $18$ | none |

For the first line the centralizer is twice a power of three, by the centralizer at 13. The possible class sizes are $936,312,104$. The first is too large and $728-312$ does not divide the group order. The other class has centralizer order nine.

## 3. The group of order 5616

Call the 52 conjugates of $\langle u\rangle$ special. There are 52 because $u$ is conjugate to its inverse in $H$. Every special subgroup $Z$ is central in a unique Sylow 3-subgroup $P_Z$, the unique Sylow subgroup of its centralizer of order 54. Conversely the centre of any Sylow 3-subgroup $P$ of order 27 contains a special subgroup by the centralizer sizes. Such $P$ cannot be abelian. Otherwise all its nonidentity elements must lie in the class of size 104, each in just one Sylow subgroup because any Sylow containing it centralizes it. There would be just four Sylow subgroups, impossible by simplicity and order. Thus $|Z(P)|=3$, since a cyclic quotient by the centre would imply commutativity. The Sylow subgroups and special subgroups are in bijection.

Take $P=P_{\langle u\rangle}$ with centre $Z=\langle u\rangle$. Then $z$ normalizes $P$, fixing just $Z$ inside it since $|C_H(u)|=6$. Thus $z$ acts by inversion on the elementary abelian group $P/Z$ of order nine. Indeed a fixed coset lifts to a fixed element by odd cardinality, and $P/Z$ is noncyclic. The subgroup $P'$ equals $Z$, so cubing gives a homomorphism $P/Z\to Z$ by the class-two power formula. Since $z$ inverts the source and fixes the target this map is zero. Consequently $P$ has exponent three.

There are four subgroups $W$ of order nine in $P$, the preimages of the lines in $P/Z$. Indeed every such subgroup is abelian and contains the centre, as otherwise $P=WZ$ would be abelian. For each $W$, the three order-three subgroups in $W$ other than $Z$ are conjugate in $P$, since the centralizer in $P$ of a noncentral element there is exactly $W$, and its order-three subgroup has the same normalizer as centralizer. Say $W$ is pure if all its lines are special.

There are exactly two pure $W$ through $Z$ inside $P$. To see this, let their number be $j$, independent of the Sylow choice. The $624/2=312$ nonspecial order-three subgroups occur in the same positive number of Sylow subgroups, namely $52(12-3j)/312=(4-j)/2$. Hence $j=0$ or 2. If $j=0$, each nonspecial subgroup occurs in two Sylow groups and its centralizer of order nine is the common $W$ determined inside each of them. Then $W$ contains their two distinct special centres, impossible for $j=0$. Thus $j=2$.

There are $52\cdot2/4=26$ pure subgroups, since each pure subgroup is contained in $P_Z$ for each of its four lines $Z$. For any pure $W$ we have $C_G(W)=W$. A larger 3-part would give a Sylow subgroup centralizing $W$, and an involution centralizing $W$ is impossible since $9\nmid |H|$. The centralizer at 13 excludes that prime. Thus $N_G(W)/W$ embeds in $\operatorname{GL}_2(3)$.

For each line $Z\le W$, the Sylow group $P_Z$ normalizes $W$ by index three and induces on it a group of transvections of order three fixing that line. The full group $\operatorname{SL}_2(3)$ is generated by the transvections for two distinct lines, by taking them as coordinate lines and applying elementary row operations. An involution in $C_G(Z)$ acts on $P_Z/Z$ by inversion as above, so it preserves $W$ and acts there with determinant $-1$. Hence $|N_G(W)|=9\cdot48=432$. The 26 subgroups are two conjugacy classes of 13 each. In particular among the two pure subgroups in each Sylow group there is one of each class by transitivity on Sylow groups and the count $13\cdot4=52$.

Take one class as points and the other as lines of an incidence geometry. Incidence means nontrivial intersection. The 52 flags are precisely the pairs determined by the 52 special subgroups, each point and line lying in four flags. Two distinct points have trivial intersection by the uniqueness in the preceding paragraph. Fix a point $W$ and one incident line $W'$ meeting it in $Z$. The action of $W$ on $W'$ by conjugation fixes $Z$ and cycles its other three order-three subgroups. Thus $W$ acts transitively on the other three points of this line, with stabilizer $Z$ for each. The four lines through $W$ give different stabilizers, so their four triples of other points are disjoint. They account for all twelve other points. This proves the unique joining line axiom. It also implies any two lines meet once, by counting the $4\cdot3$ other lines through the points of one line.

This plane is the ordinary projective plane of order three. Delete one line at infinity. Two of the four parallel directions give a three-by-three array by their intersections. Label the rows and columns by $\mathbb F_3$. Each of the six lines in the other two directions is the graph of a permutation of three symbols. These are exactly the six maps $w\mapsto\pm w+b$, and disjointness gives the two parallel classes by sign. Restoring the four points at infinity gives $\operatorname{PG}(2,3)$.

The action on the points is faithful by simplicity. Its full group of incidence-preserving point permutations has order at most $13\cdot12\cdot9\cdot4=5616$. Indeed choose the image of the line at infinity, two ordered directions, an origin and bijections on the remaining two row and column labels separately. These choices determine the nine affine points and hence the remaining points by intersections. The projective linear action from the three-space over $\mathbb F_3$ has this order, since $(27-1)(27-3)(27-9)/2=5616$ and only scalars act trivially. Rescaling by $-1$ corrects determinant when necessary, so this group is $\operatorname{PSL}_3(3)$. Thus $G$ is this group.

## 4. The group of order 7920

All nonidentity elements of 3-power order have order three. A Sylow 3-subgroup $P$ is elementary abelian of order nine. Each subgroup of order three is in just one such $P$, since its centralizer of order 18 has a unique Sylow 3-subgroup and every Sylow containing it is abelian. Thus the set $\Omega$ of Sylow 3-subgroups has size $440/8=55$.

Write $N=N_G(P)$ of order 144. We have $C_G(P)=P$ by the centralizer order 18 and $9\nmid |H|$. Thus $N=P\rtimes S_0$ with $S_0$ a semidihedral Sylow 2-subgroup of order 16 acting as a Sylow subgroup of $\operatorname{GL}_2(3)$. In this action its central involution is $-1$, since the scalar involution is in every Sylow subgroup of $\operatorname{GL}_2(3)$. The other four involutions each fix a line. The six elements of order four and four of order eight have square or fourth power $-1$ and hence are fixed-point-free away from zero. These counts follow at once from $S_0=\langle x,y\rangle$ with $|x|=8$, $|y|=2$, $x^y=x^3$.

In a coset $P v$ for a nonidentity $v\in S_0$, the elements of 2-power order are exactly the $P$-conjugates of $v$ by Sylow conjugacy in $P\langle v\rangle$. Thus $N$ has $9+4\cdot3=21$ involutions, 54 elements of order four and 36 of order eight. The order-eight elements are equally distributed between the two global classes since they are $P$-conjugate to powers of $x$ and those powers split equally by the two torus classes in $H$. Counting fixed vertices of the conjugation action on $\Omega$ therefore gives
\[
 \begin{array}{c|ccc}
 \text{order}&2&4&8\\\hline
 \text{fixed vertices}&55\cdot21/165=7&55\cdot54/990=3&
                                   55\cdot18/990=1 .
 \end{array}
\]

For $Q\in\Omega\setminus\{P\}$ the common stabilizer $N\cap N_G(Q)$ is a 2-group since the Sylow 3-subgroups are disjoint away from 1. Its order is at most eight since an element of order eight fixes just one vertex. Hence the $N$-orbits on the other 54 vertices have lengths 18 or 36. Summing the number of nonidentity elements of the common stabilizer over those vertices gives
\[
                      21\cdot6+54\cdot2=234 .
\]
Thus the lengths are 18 and 36, since three orbits of length 18 would give $54\cdot7=378$.

Join two vertices when their common stabilizer has order eight. This graph has degree 18 and the stabilizer of a vertex is transitive separately on its neighbors and its nonneighbors. Let $\lambda,\mu$ be the counts of common neighbors for adjacent and distinct nonadjacent pairs. Counting paths of length two to nonneighbors gives $\lambda+2\mu=17$. We have $\mu>0$ since otherwise the graph would be disjoint cliques of size 19. Hence $1\le\mu\le8$.

For the adjacency matrix $D$,
\[
              D^2=(18-\mu)I+(\lambda-\mu)D+\mu J .
\]
On the 54-dimensional complement of the constants the two possible roots of the resulting quadratic are distinct. They must be rational. Otherwise the two conjugate roots have equal multiplicities, giving $18+27(\lambda-\mu)=0$ from the trace, impossible. For $\mu=1,\ldots,8$ the discriminants $(\lambda-\mu)^2+4(18-\mu)$ are
\[
                    264,185,124,81,56,49,60,89 .
\]
At $\mu=6$ the roots $3,-4$ would give $7f=198$ for the multiplicity of 3, impossible. Therefore $\lambda=9,\mu=4$.

## 5. Eleven points and the native generators

The graph on the 18 neighbors of one vertex is regular of degree nine. It contains no independent triple. Indeed the three local neighborhoods of such a triple would each have size nine inside the other fifteen vertices, and each pair of neighborhoods would meet in at most three vertices since $\mu=4$ and the base vertex is already a common neighbor. Their union would have size at least $27-9=18$, impossible.

Thus the complementary graph within this neighborhood is triangle-free of degree eight on 18 vertices. It is bipartite. For otherwise take a shortest odd cycle, of length $b\ge5$. It has no chord. Every vertex outside has at most two neighbors on it, since among the arcs between at least three consecutive neighbors there is an odd length and every arc has length at least two. That odd arc together with the two edges to the outside vertex would give a shorter odd cycle. Counting incidences with the cycle now gives $8b\le2\cdot18$, impossible. Bipartiteness also follows constructively from absence of odd cycles by labeling vertices by distance parity within each component.

Regularity gives two parts of size nine, so the original neighborhood consists of two nine-cliques joined by a matching. Hence every vertex is in exactly two cliques of size ten, and every edge in exactly one. There are $55\cdot2/10=11$ such cliques. Each vertex is determined by its pair of cliques, and all pairs occur since $\binom{11}2=55$. Adjacency is intersection of pairs.

This gives a faithful action on the eleven cliques by simplicity. It is triply transitive since an ordered triple of distinct cliques corresponds bijectively to two ordered adjacent vertices by $(a,b,c)\mapsto(\{a,b\},\{a,c\})$. All permutations are even by perfectness. The subgroup $N$ is the stabilizer of one unordered pair. Its normal Sylow subgroup $P$ fixes that pair pointwise and is regular on the other nine points. Indeed a nonidentity element of $P$ cannot fix any other vertex of $\Omega$ by the common stabilizers, and fixing any third point would do so.

There is only one possibility up to relabeling for $N$ in this action. Label the remaining nine points by $P$ using any origin. An element normalizing $P$ acts there by a translation followed by a linear map, by conjugating the translations. The action on these nine points is faithful since a lone pair swap is odd. The image of the origin stabilizer is a Sylow subgroup of $\operatorname{GL}_2(3)$ by its order 16, unique up to conjugating the coordinates. Finally the behavior on the first pair is forced by evenness.

Here is the remaining finite check, implemented in [m11-recognize.mjs](m11-recognize.mjs). It uses the native generators of [B3 §4](B3.md). The check first constructs that group by permutation closure and its subgroup stabilizing the pair $\{9,10\}$. The latter has order 144 with an elementary abelian normal subgroup of order nine acting regularly off the pair. Thus by relabeling we can arrange $N$ to equal this concrete subgroup. Three generators in hexadecimal image notation are
\[
                 3472586019a,\qquad 167528403a9,\qquad
                 123856074a9 .
\]
In that subgroup compute the pointwise stabilizer $Q$ of $9,10,0$, of order eight. It is also the full triple stabilizer in $G$, since fixing the triple stabilizes the pair.

By triple transitivity choose $g$ fixing 9 and interchanging 10 and 0. It normalizes $Q$. The subgroup $\langle N,g\rangle$ is $G$. Its orbit of the base pair contains all adjacent vertices by transitivity of $N$ on these. At every vertex of the orbit the same holds by conjugation. The graph of pairs joined by intersection is connected, so the subgroup has order at least $55\cdot144=7920$.

The following counts suffice to test all choices of $g$.

| test | choices remaining |
|---|---:|
| arbitrary permutations of the other eight labels | 40,320 |
| full permutation even | 20,160 |
| normalizes $Q$ | 96 |
| closure with the three displayed generators has size at most 7,920 | 16 |
| among the sixteen, closure equals the native group | 8 |
| among the sixteen, closure equals its conjugate by $(9\,10)$ | 8 |

For reproducibility, store a permutation by its eleven images and form products by composition. From the identity, multiply each new row on the right by each generator and append a row only if unseen. Stop and reject when a 7,921st row appears. Otherwise the closed list is the generated subgroup by finiteness, and testing containment in either 7,920-row reference list gives equality when the sizes agree. The lists for the two references differ. The script tests all $8!$ permutations and the two equalities separately, using no small-group database. This establishes the required native action up to the indicated relabeling. The separate presentation certificate in B3 §4 supplies the catalogue conversion.

## 6. Arithmetic scope

The only variable-size argument in this note is §1, using the preceding character input and an average over the elements of $O$. Once (2) is known, all table sizes, graphs, matrix traces and permutation searches have absolute bounds. The nonrational quadratic test in §4 can be carried out in the rational algebra defined by its monic quadratic. The two multiplicities must agree by the automorphism swapping the two roots. All searches use finite lists with primitive recursive traces, as in [v2 §§2 and 4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The finite recognition check is an ordinary paper-level calculation with a replay script.
