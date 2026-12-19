# T10 working arguments and findings

This handoff covers the T10 development starting at the revision recorded in [PROJECT](PROJECT.md). It does not amend an earlier release or claim historical coverage of other projects. [README](README.md) indexes the actual proofs and [Checks](Checks.md) records the replays. C, S, M, E, Q, L and N below refer to the original mathematical notes in this directory, retained with their executable checks. The search arguments below are edited extracts of the local mathematical experiments. The extracts omit machine-specific file handling, temporary caches and duplicate copies of code already included in the project. All parameters and witnesses consumed by proofs are in the retained checks. There is no known missing original on which a T10 implication rests.

## R1. How the eleven involutions were located

The first target was an elementary subgroup large enough to contradict a local rank bound **upstairs**. Maximality of an order at the selected involution would make numerical tests possible, but it was useful to avoid that hypothesis. Working with a common small subdiagram reduces four lift problems to one. The correction $xz$ of T11 D5 is needed in a general input. Q3 eventually showed it cannot simply be dropped at 25.

For the search, start at the vertex labeled by the first transposition, take first paths by appending letters in order, and maintain a list of points fixed by all labels already chosen. If $w$ reaches a surviving point, try the involution attached to it by the word $w^{-1}\mathrm A w$. Test its commutation with every earlier involution. Maintain the orbit of a list of probes under every binary subset product, and add the candidate whenever appending its images doubles the number of different tuples. Intersect the remaining points with its fixed set. Small probe lists can miss an independent candidate. This search rule need only supply a **lower** bound. The final comparison checks every chosen generator and counts all tuples afresh.

The initial calculation was on the orbit inside the large action of [48](../../HighRank/projective/48-diagrams.md). For a smaller reproducible input I re-evaluated the chosen words on the action returned by T11. To determine the point for the first letter find the common fixed point of all letters commuting with it, including the letter itself. With the resulting point $11589$, the path to zero has the conjugate in C2. To compress a separating tuple, start with $2048$ empty tuples indexed by subset masks. For a proposed new point append to each tuple its image by the corresponding mask, retaining this coordinate only if the number of different tuples increases. Trying points in order yielded $(1,3,5,8)$. [rank.mjs](rank.mjs) checks this result independently of the search.

Two pitfalls appeared in the stabilizer experiment.

* A four-point tuple distinguishing the $2048$ products is insufficient for assigning a further label to a vector. The full-permutation comparison in S2 supplies the missing test.
* The orbit found using the labels centralizing an initial segment is only a lower bound. After the first four labels the next two sampled points were fixed by the restricted generators. Choosing $v_6$ next gives length $48$ within the same $55$ candidates. S2 uses $48\le d\le51$ and $d\mid144$ for the **full** stabilizer index. It does not require the first two tested points to be fixed by that full stabilizer.

## R2. A second proof of uniqueness at 19

Here is the original heptad argument, kept because it gives a smaller alternative to the common calculation of S4 when only 19 is needed. Use the $23$ vectors $\Delta$ of S2 in $V$ and the Sylow group $R$ there. Thus $R/V$ acts faithfully on $V$ preserving $\Delta$. Let $H$ be the full linear stabilizer of $\Delta$.

By [characteristic.mjs](characteristic.mjs), all unordered distinct pairs in $\Delta$ have different sums, and there are $253$ seven-subsets with sum zero. Call them heptads. Any involution of $H$ fixes at least one heptad as a set by parity. For each heptad check by binary span lists that its span has dimension six and the remaining sixteen labels span $V$. Modulo the heptad span these sixteen are the distinct points of an affine four-space. Choose the first one as origin, extend in order by successive independent differences and verify all sixteen coordinates and exclusion of the origin vector from the direction space modulo the heptad span. Thus the heptad stabilizer acts faithfully by affine permutations on these sixteen points.

Try each possible origin image on the affine four-space. Having mapped the first $2^j$ points, choose the next image outside their affine span. Extend to all $2^{j+1}$ points by translating the previous images by the difference of the new image and the origin image. This lists the $322560$ affine permutations once, with $1695$ nonidentity involutions. For each heptad and each of these involutions choose a basis among the sixteen outside vectors and determine the unique linear extension from its prescribed basis images. Check all sixteen images and preservation of the heptad. Since the image contains the sixteen spanning vectors it is invertible. There are $435$ surviving involutions for each heptad, and **each fixes seven of the 23 labels**.

Let $B\le H$ be a nontrivial elementary abelian 2-group. Every $1\ne b\in B$ swaps eight disjoint pairs of labels. The image of $b-1$ contains their eight distinct nonzero sums. Thus $C_V(b)$ has codimension at least four. Counting fixed labels over $B$ gives the orbit count

$$
                 \frac{23+7(|B|-1)}{|B|}=7+\frac{16}{|B|}.
$$

Therefore $|B|\le16$. We claim $|B||C_V(B)|<2048$. Equality or worse would require $|B|=16$ and $W=C_V(B)$ of codimension four. Then $C_V(b)=W$ for every nonidentity member. The same seven labels are fixed by all such members, and the remaining sixteen form one free orbit. For every $b$ the image of $b-1$ lies in $W$ since $(b-1)^2=0$. The images of $\Delta$ in $V/W$ thus span at most one dimension, contradicting the fact that $\Delta$ spans $V$. Applying S5 now proves uniqueness in $R$. This alternative uses finite tests with bounds just stated. It does not prove the result at 20 by itself, since a Sylow group in the larger action need not preserve the chosen one of the $24$ labels.

## R3. From the central spider to a direct derivation

The first question after the rank test was whether a central spider value in an involutory lifting could be a nontrivial 2-element. In the integral affine reflection model of M2 such a value is represented by a translation. A product of an odd number of conjugate translations with zero vector would kill this obstruction. The following is an edited extract of the search, with the notation of M2. For a word $v$ define $d(v)$ by reading coordinate seven of $e_i^v-e_i$ for all $i$.

~~~text
x = d(R)
representatives = {x: empty}
queue = [empty]
for w in queue, including appended words
    for a in A,B,C,D,E,F,G
        z = d(reverse(wa) R wa)
        if z is new, record wa at z and append wa
for y in recorded order
    if -x-y is recorded, return the representatives at y and -x-y
~~~

The two returned words were $ABAE,BFADG$. The actual verification in [spider.py](spider.py) tests all coordinates of each image and the concatenation. Equality in one representation would have been insufficient. The length argument of M2 supplies faithfulness. [reduce.py](reduce.py) subsequently gave the two finite move derivations in M6 and E5, checked without faithfulness.

The odd kernel needed a different argument. A single central value annihilated by three leaves an actual order-three possibility. The lower subdiagram calculation without the spider reached $9477=3\cdot3159$ at the eight-letter step and left the factor three at the nine-letter step. This explains why the order comparison alone did not finish the proof. An early trial deleted the wrong last letter for the nine-generator bound. The correct last step adjoins $G$ to $ABCDEFHI$ and has index bound $28160$. The full amended run is recorded in [Checks](Checks.md).

## R4. Finding the ternary translations

On the nine vectors $b,\ldots,j$ the tree form over $\mathbf F_3$ admits the dependence $i=b-c+h$. Work on the resulting eight coordinates as in E4. The decisive point was to put all the norm-two lines into the actual permutation labels. Merely identifying the subgroup by a name would leave the action of a possible central kernel unresolved. For a label on $[v]$ write $d_v$ for its unique involutory lift through an odd kernel. Exact conjugation gives access to $d_{v+\lambda}$ without a choice of sign in the kernel. Hence $d_vd_{v+\lambda}$ is a candidate translation. Formula (3) of E5 lets one generate all such translations by closing their lines under the reflections of the initial seeds.

The linear-span condition alone is weaker than this closure condition. For example, in the order of coordinates of E4 the first greedy basis in the search was

~~~text
01021000  02021000  02121000  02101000  02121010  00000002
~~~

Its line closure reached just $21$ lines. The following edited search describes how the six successful seeds were obtained. Use E4's queue but scan the root order $b,c,d,e,f,g,h,j,i$. Keep reached representatives rather than changing all signs to the lesser string. The keys for comparing lines still identify opposite signs.

~~~text
project perpendicular representatives along lambda
store a map from the line key to the last projected representative
keep the keys in first-discovery order
greedily adjoin vectors outside the current ternary span
for each projected representative x in that order
    use the first five greedy vectors followed by x
    close their line keys under reflection in the six vectors
    stop if the count is 117
~~~

Replacing the last vector by $00012001$ worked. To find a lift for the last root of the spider modulo translations, start with the integral vector $(1,0,0,0,0,0)$ on $b,c,d,e,f,h$. Search its orbit by applying the six reflections in order, taking first paths to each new vector, and stop at $(1,2,3,2,1,2)$. This yielded $\mathrm{CDEFHDCEDH}$. The proofs use only the successful witnesses, checked afresh by [even.mjs](even.mjs) and [reduce.py](reduce.py). This closes the gap between a generating image at 20 and the exact presentation needed for catalogue output.

## R5. What the three components measure

The initial plan for a central extension at 20 was to compare sections of the vertex stabilizers along edges and propagate through triangles. It would be erroneous to assume connectivity among the common neighbors of nonadjacent vertices. In the $306936$-point action the nine letters $\mathrm B,\ldots,\mathrm J$ fix the nonadjacent pair $L,K$. From a label on the nine-letter subdiagram the orbit among the $3240$ common neighbors has size $1080$, and the other orbit has size $2160$. There is no cross edge. Transitivity on pointed nonedges with a chosen common neighbor forces three equal components. The translation image in M7 can therefore have order three. It is eliminated for a 2-kernel by oddness, and for unrestricted kernels it must account for the entire obstruction since the covering group is perfect.

Dropping the seventeenth power in the parent makes this obstruction visible. A first coset cap of $560000$ was insufficient, which by itself proves nothing about the index. With a larger cap the action has $920808$ points and the missing word acts in orbits of three. The [complete replay](triple.mjs) checks both the table and inversion of this kernel by all twelve letters. Its use for uniqueness over the given base is Q4.

## R6. The exceptional sign at 24

The two odd relators give one possible relative sign after correcting the common sign. Swapping the two short arms changes which odd relator is exact. Multiplying all generators by the central involution repairs this swap, producing the displaced fixed letters in M8. This only constructs an automorphism. The original question also concerns conjugation by fixed quotient elements.

In the nine-letter subgroup of L2 the two odd relators project to the identity and the label at zero in $F_0$. I first looked for a word with square equal to this central label. A sample search gave no useful witness and does not exclude one. In fact a square root is unnecessary for displacement. The $23$ labels include a seven-set summing to zero. Once one is fixed as the center, a map between the two remaining triples can change their product by that center. The full stabilizer counts from S2 prove exactly the required transitivity. This gives the explicit argument L2, with the conjugating 2-element of unspecified order. The cocycle procedure L3–L4 computes individual square or commutator values without relying on such a search. It does not tabulate every class.

For existence in Q3 one can put the eleven-letter diagram inside the last diagram, where one of its two odd words is already trivial. The overlapping ten-letter diagram $dcbafghjki$ detects the other word via a commutator in $F$. This also proves a strengthening at 25 from rank eleven to twelve. This route requires **some** noncyclic image at 25 if invoked to obtain existence for an unrelated input at 24. No standalone noncyclic representation of the last diagram was constructed here. The separate source-dependent route is recorded in Q3. A useful continuation would supply a small independently checked representation or another derivation of that distinction. No consumer of the exclusion has to wait for it.

## R7. Review scope

The author checked the local arguments and arithmetic, the cited interfaces and the deterministic runs in [Checks](Checks.md). T09 reviewed C3–C5 before the explicit addition of the global application from P2–P3. T11 reviewed E1–E7, C2 and M2–M3 and independently reran the signed and ternary checks, including the negative tests. That review preceded the supplementary direct word derivations. It did not cover the later Q or L arguments. These later arguments have author review here. The earlier rank and order problem, the possible three-component error, the missing direction at 20, the unsuccessful searches and the corrections to their scope are tracked in R1–R6. No proof-assistant or release verification is asserted. No historical source text was reconstructed from conversations.

## R8. The marked triple before adjoining a tenth letter

T29's position 18 comparison needed the exact central residuals in the **standalone** nine-generator group of [N1](Nine.md). The upper bound E3 alone allows a central triple. The conclusion $S=1$ of E6 uses the tenth letter, so it cannot rule that out on nine generators. A trial enumeration over the diagram omitting $I$ reached a cap of five million allocated rows. The incomplete table gave no result. A multiplier theorem could in principle supply a lower bound, but would not identify the residuals of the particular words $W,AW,AW^2$.

Here are the search details for the new numerical construction, with the source of the candidate pair in N4. Use the assignment $a=A,b=W$ from [T29 F1](../T29/Fischer.md) on the $3510$ labels in the first nine letters. Get first paths from $11589$ using $a,b$ in order. The labels of $A,\ldots,I$ are at the following paths. The first is empty.

~~~text
1
bbabbbbbbba
bbabbb
babababbabbbabbabbb
babbbbabababbbb
bababababbbbbababbbbb
bbbbbbabbbbabbababab
bbabbbbb
babbbbabababbb
~~~

For the candidate dimension-27 pair take the conjugate of its first matrix by each of these words. To simplify the resulting matrices, compute the fixed row space of $C,D,E,F,H$. Stack the transposes of each of these matrices minus the identity and row-reduce over $\mathbf F_4$ with pivots in increasing column order. Take nullspace basis vectors in order of increasing free coordinate, setting that free coordinate to one and all others to zero. The dimension was three. The three basis vectors individually gave orbits under $B,C,D,E,F,H$ with respective span dimensions $6,26,7$. Thus taking any one basis vector alone would fail to give the required basis. Try all nonzero combinations, and keep only orbits of size and rank $27$.

For the seed with coefficients $(3,2,1)$ in the indicated digit notation, take that orbit in first-discovery order under $B,C,D,E,F,H$. Put its row vectors into a matrix $P$ and replace each candidate $X$ by $PXP^{-1}$. The resulting six permutation matrices are recovered just by the integer tuple rule of N2. Each of the other three letters commutes with five of these permutations. Retaining the first row on each of their three orbits gives the nine rows of N2. Thus the two original numerical matrices, the pair search, and even this change of basis are unnecessary for verification. The fresh calculation in [nine.mjs](nine.mjs) constructs the nine assignments and checks every defining word and all 13 signed residuals directly.

The author checked the matching orientations and residuals in T29 F1–F5. The two independent images give the full upper order together. No inference from the published label of the candidate pair enters this result.
