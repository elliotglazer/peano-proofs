# Fixed sporadic data in the catalogue comparison

Use the zero-based positions of the [signed lists](../../../Shared/catalogue_data/words.json)
and write $P_i,N_i$ as in [the sporadic proposition](../T29/section.tex).
The [older results](../../T11/README.md) have several logically different
uses here. The marked equality $P_i\simeq N_i$ is what supplies both
directions on arbitrary table codes. A lower order bound on a permutation
image or a test on a supplied *simple* group alone would not supply the
reverse certificate. Once equality holds, choose the fixed representatives
and transition derivations together, as in [the comparison §2](../T29.md).
On a variable certificate the two evaluation maps are inverse on the
generating letters, by induction on the supplied moves and representatives.

## The ten-letter group, including the stabilizer used at 18

The [calculation](short.mjs) and its [output](../Checks/expected/T11-short.mjs.txt) implement the following argument.
Here is a smaller verification of [D2–D4](../../T11/Diagrams.md) for the
uses at 18, 19, 20 and 24. It does not use an order oracle or the
$306936$-point stabilizer chain. Use right actions, in written order.
To pass to permutations composed rightmost first send each right action
to its inverse. In particular an even letter $AX$ is then represented
by the inverse of the corresponding right permutation. The native
generator recovery in [§4](../T29.md) is a separate comparison.

For $Y=Y_{432}$ impose the squares, pair relations and spider $S$,
without $z=(ABCDEFH)^9$. The coset counts in
[subdiagram.mjs](../../T11/subdiagram.mjs) 47–141, 158–170 give
$$
 |Y|\le31671\cdot28160\cdot728\cdot243\cdot72\cdot6!
     =2m,\qquad m=4089470473293004800.
$$
The last factor is the product $6\cdot5\cdot4\cdot3\cdot2$.
Each one-gap deduction follows a rotated relator, each identification
equates cosets and the surviving complete rows cover all words.
No intermediate subgroup embedding is needed.

Use exactly the ten permutations returned by `fi23Action()` at lines
144–148. They satisfy all 57 signed relators of row 19, including $z$.
Replacing the base of $z$ by $ABCDEFG$ fails. Write $F$ for their
image and $C=\langle A,\ldots,I\rangle$. The full orbit of 0 has size
31671. $C$ fixes 0 and its orbits starting at 1 and 53 have lengths
28160 and 3510, disjoint. The following reproducible lower bound takes
only *some* stabilizing words.

Start with the ordered nine letters of $C$. At each level let $p$ be
the least point moved by the current list $g$ of length $d$. Queue its
orbit in first-discovery order by applying $g_0,\ldots,g_{d-1}$ to
each dequeued point. Let $o$ be that list and $T_x$ its tree word from
$p$ to $x$. For $t=1,\ldots,100$ in order take
$$
 x=o[(108t+19t^2)\bmod |o|],\qquad j=(t+1)\bmod d,\qquad
 T_x g_j T_{x^{g_j}}^{-1}.
$$
Retain the first nine distinct nonidentity permutations, or all if
fewer, as the next list. All indices start at zero. The resulting
$(p,d,|o|)$ are
$$
 (1,9,28160),(2,9,3159),(3,9,288),(4,9,35),
 (5,9,12),(6,9,3),(7,3,2),(8,1,2).
$$
Each next group lies in the preceding point stabilizer. Thus the
product times 31671 gives $m\le |F|$. Mapping each letter of $Y$
to its image paired with the nonidentity of $C_2$ is onto
$F\times C_2$ since $z$ maps to the second generator. Equality
follows throughout. In particular $F=P_{19}$, $C=F_0$ has order
$129123503308800$ and $|Y_{332}|=2m/31671$ by equality in the
upper chain. This $Y_{332}$ retains the spider. The nine-letter $U$
of [the Fischer argument](../T29/section.tex) instead retains only
$z=1$ beyond the tree relations and has a different bound.

The word $R=(DHICEFG)^9$ is an involution, commutes with each letter
of $C$, fixes the 3510 points, moves 1 and has $RJ$ of order three.
Consequently $R$ normally generates $F$, since killing it kills $J$
and then every adjacent letter. Neither $28161$ nor $3511$ divides
31671, so the action is primitive. A nontrivial normal subgroup is
transitive. Thus the point stabilizer surjects onto the quotient and
the image of $R$ is central there, generating the quotient.
The odd word kills the abelianization, proving simplicity. This
identifies the actual action used for the [3510-point calculation](../../T29/Fischer.md),
without deriving the order of that induced image from its degree.

## What the larger action adds at 20

[The word comparison](../../../HighRank/projective/diagram_words.py)
47–58, 72–81 agrees on all 136 signed words including both alternating
rewrites. The argument of [E2–E6](../../T10/EvenPresentation.md)
justifies adding the spider to the parent. The kernel estimate for $U$
uses its image $C$ of order $2\cdot64561751654400$. Its residual
spider commutes also with $J$ since $G$, the only neighbor of $J$,
does not occur in the spider. The ternary translation calculation is
needed to remove the residual kernel.

With the spider, [diagram_action.mjs](../../../HighRank/projective/diagram_action.mjs)
16–107 gives $307881-945=306936$ surviving rows. Testing on every
point the twelve squares, 66 pair words and three other words of the
parent gives identity in all 81 tests. For $X=A,\ldots,J$ take the
right permutations $XL$ by applying $X$ then $L$. Breadth-first closure
from $0,8,3$ gives disjoint orbits of sizes $1,31671,275264$. Adjoining
$AK$ gives the full orbit of 0. This suffices for the lower bound.
The $XL$ satisfy the relations of $F$ since $L$ centralizes these
letters and $(ABCDEFH)^9=L$. Their image is nontrivial, hence faithful
by simplicity, and fixes 0. Thus the even image has order at least
$306936m$. The parent stabilizer bound $2m$ and the even index two
give the reverse inequality. These are also the subdegrees for
primitivity in E6. This shorter replay used the coset computation,
relation tests and orbit closures, omitting the full sift in
[the earlier paired replay](../../T11/paired.mjs).

## The native containment and the Monster application at 23

In [the two-seed comparison](../T29.md) §5 the direction from the
signed words is $N_{23}\le D$, with $D$ the eight-generator image.
At the [source pin](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90)
`CFSG/Sporadic/Bridge/ThImages.txt` agrees bytewise with
[the old data](../../../B7/data/ThImages.txt). Read successive hex
digits as successively higher nibbles (ThData 13–43). The signed
one-based words of `ThStd.txt` agree with `Th.std` in
[the recipes](../../../B7/data/sporadic.json). Their values equal
the two `CFSG/Blueprint/Data/ThG1-f2r248B0.m1` and `.m2` matrices,
dropping the header and reading rows of 248 binary digits, first
digit at bit zero.

Call these seeds $g,h$ and use $0,1$ for $x=gh,y=gh^2$ respectively.
The words $000010001,0,00010010011$ have orders $13,19,31$
by direct multiplication. The old order-31
word in [check.py](../../T11/check.py) 215–218 uses the eight-letter
alphabet and cannot replace the last test. The ten substitutions
using `w` then `p` at 210–213, 229 and the two pairs at 234–240
give orbit lengths
$59049,1000,7056$. The $512$ products and $181440$ ordered basis
images in [L2–L3](../../T11/Local23.md) give a divisor of $|N_{23}|$
because $E$ of order $512$ acts trivially on $E/\langle g\rangle$.
The least common multiple of $512\cdot181440$ and the six
preceding divisors is
$$
 90745943887872000=12096\cdot3\cdot17472\cdot143127000.
$$
All 39 signed words hold on the eight matrices, hence
$N_{23}\le D$ and $|D|\le |P_{23}|$. This gives equality using
[T2–T5](../../T11/Thompson.md) before any appeal to simplicity.

In [the compressed enumeration](../../T11/th-cosets.mjs) 106–188,
242–375 the essential invariant is that $(r,w)$ denotes an actual
right coset with offset $w$. Reading an external step $q$ from $vk$
uses the slot of $v$ followed by $\phi_q(k)$. A reverse step uses
$q^2$, in particular $u^2=ac$. Equating $(r,w)$ to $(s,x)$ translates
the former row by left multiplication by $xw^{-1}$ and conjugates
its stabilizer accordingly. Thus the stabilizer indices give an
upper sum even if distinct rows represent one orbit. The small replay
gave 12096 and $158-90=68$ rows of total index 17472. The last index
uses the [archived large calculation](../../T11/th-cosets.txt),
not rerun here. Its $479664-195210=284454$ surviving rows comprise
283695 free rows and 759 others contributing 144720 in total.
The counts alone would not certify the index without the deduction
rules and final coverage test.

[Sources §3.3](../T29/Sources.md) also uses simplicity and involution
structure in the $3C$ path argument. [T6–T7](../../T11/Thompson.md)
uses the degree-17472 action, the orbit of 36288 ordered triples,
the block tests and the center test of ranks 247 and 248.
[L4–L6](../../T11/Local23.md) uses the resulting subgroup order, six
surviving tuples in the pairing test, endomorphism constraints of rank
245, and lift counts 32 and zero. These give the full centralizer and
one class. L7 gives generation for **commuting** distinct involutions.
In both cases the singleton labels span rank eight and only the identity
of the extraspecial group centralizes the distinguishing involution.
The generated subgroup therefore contains a centralizer and a conjugate
intersecting trivially. Its index is at most $90745943887872000/92897280^2<31$.
If proper this gives a faithful action of the simple group of degree
below 31 despite divisibility of its order by 31.
For arbitrary distinct involutions §3.3 additionally uses the fixed
$Z^*$ argument. A nonzero odd module inverted by the central involution
would have at least sixteen simultaneous sign spaces, whereas the odd
prime valuations are at most ten. The passage from commuting to
arbitrary pairs thus has an independent fixed-group justification.

## The last two diagrams and limits of the numerical tests

At 24 the map $ABCDEFGHIJ\mapsto hgfedcbija$ preserves the spider
by the arm interchange in [D5](../../T11/Diagrams.md). Its restriction
to $Y_{432}'=F$ is nontrivial in every nontrivial quotient. Killing
the restriction identifies the ten letters. The remaining $k$ then
commutes with $e$ and has cube relation with $j=e$, so all coincide
and the odd relation kills them. This supplies the lower bound on
quotient size in [the simplicity argument](../T30/Review.md) §4.
It does not presume simplicity of $P_{24}$.

The [O2](../../T11/Orders.md) numerical products start with
$|Y_{332}|=258247006617600$. The factors
$2370830336,27143910000,97239461142009186000$ and final divisions
by four and two use Ivanov's fixed comparisons. The signed word checks
at 24 give **both** $f_{213},f_{312}$ and at 25 give $f_{312}$.
Read O2 at 25 with [the correction](../T29/Sources.md) §§2–4 to
the graph argument. The parity splitting of $Y_{443}$ uses centrality
and square one of the odd word. Finiteness uses the quotient comparison
separately. The 4370-dimensional recovery at 24 is a different input,
[§§6–7](../T29.md). The order formulas alone give neither recovery.

At [Rows 11–13](../T28/Rows.md), `LocalAnalysis/StandardType/GGSporKBMFree`
32–40, 52–105 uses only the square divisibility tests at this numerical
step. The odd primes are $3,5,7$ for B and $3,5,7,11,13$ for M,
with $v_7(|B|)=2$. The component and automorphism tests are separate.
Likewise the marked plane at five in [Inputs §1.3](../T21/Inputs.md)
needs its own generation calculation. The old Sylow generators of T9,
the projective-line sieves, [BabyD](../../T11/BabyD.md) and
[LargeLocal](../../T11/LargeLocal.md) are unnecessary for this
comparison. The same applies to the automorphism extension in L8.

The input and program digests in [Checks](../../T11/Checks.md)
205–215, 221 matched the assembled version `e784089`. The direct
replays from `research/cfsg-transfer` were
`python -B -X utf8 HighRank/projective/diagram_words.py`,
`node Work/T11/subdiagram.mjs`, `node Work/T11/th-cosets.mjs --small`
and `python -B -X utf8` on `Work/T11/check.py`, `simple.py` and
`local23.py` in that directory. The additional orbit and seed checks
are specified above. The full large-index command and its qualification
are in [Checks](../../T11/Checks.md) 104–115. These fixed verifications
use no classification of a variable group by its order.
