# T11 · Five catalogue presentations in projective-line tests

For the target and baseline see [PROJECT.md](PROJECT.md). The [standalone article](T11.tex) combines [Diagrams](Diagrams.md), [Orders](Orders.md) and [Thompson](Thompson.md). The labels D1–D6, O1–O6 and T1–T9 are the same in the article and the source notes. [Checks](Checks.md) contains the replay instructions, outputs, exact input and program digests, source locations and findings. This directory is for the assembly.

The position-23 result is also available on its own. [Thompson.tex](Thompson.tex) gives the exact-presentation proof on eight pages. [ThompsonLocal.tex](ThompsonLocal.tex) includes the same proof and the independent additional applications in [Local23.md](Local23.md) L1–L8, on fourteen pages. The two articles print the entire signed word list and give replay commands for that position alone. Neither depends on the diagram orders.

## Result on a supplied witness

Let $J$ be a nonabelian simple group table with an accepting tag-3 witness at any of the five zero-based positions below. For every odd prime power $r\ge5$ congruent to $\pm1$ modulo eight, the existence of a section of $J$ isomorphic to $\operatorname{PSL}_2(r)$ implies

$$
                  |J|>r^2(r^4-1)/2 .
$$

This is [O1–O5](Orders.md). It applies in particular if the section is in a subgroup fixed by an involution. It requires no assertion about the structure of the fixed subgroup. The maximum hypothesis giving the reverse inequality in a particular application must come from that application.

|Position|Exact order|Where the signed comparison is proved|
|---:|---:|---|
|19|4089470473293004800|D2–D4, D6, direct|
|20|1255205709190661721292800|D2 and D6, direct on a supplied witness. [T10 E1–E7](../T10/EvenPresentation.md) proves the full presentation.|
|23|90745943887872000|T1–T8, direct, including simplicity and the reverse certificate direction|
|24|4154781481226426191177580544000000|O2, Ivanov, Table I and §3.8|
|25|808017424794512875886459904961710757005754368000000000|O2, Ivanov, Table I and §3.9|

The source-dependent entries use the indicated fixed quotient identifications, with the signed letter assignments and commuting moves verified here. The separate [diagram subgroup theorem](Diagrams.md) at 19, 20, 24 and 25 is direct. It identifies a common marked simple subgroup $F$ of the order at 19. Its generators in the two largest rows include the central correction of D5. The two 31671-point actions used in the calculations are related through the same marked group. [subdiagram.mjs](subdiagram.mjs) exports the ten permutations of the D4 action.

## Use in other rows

* **T09, T10 and T12.** D1–D6 supply the subgroup for the independent [split rank-eleven argument](../T10/Covers.md). In the field-involution situation with $m=(q-1)_2/2\ge8$ the [parity argument](../T09/Parity.md) gives rank at most nine under the stated local hypotheses. The exclusion of the four diagram inputs by that route does not depend on Ivanov. Keep the field-action hypotheses and the passage to the actual lift in T10 C5.
* **T06, T07, T14 and T15.** The exact orders above give $v_3=13,16,10,13,20$ and $v_5=2,2,3,6,9$, in row order. All exponents at primes at least seven are at most six. O6 also treats the $5^9$ case, with the stated dimension, odd-core and maximum assumptions. A component in a quotient centralizer supplies a section of the original proper centralizer. No lift to a quasisimple subgroup of the original group is assumed.
* **T16.** [L1–L8](Local23.md) prove directly that the position-23 group has one class of involutions, with perfect centralizer of order $92897280$ and shape $2_+^{1+8}\cdot A_9$. Every automorphism is inner. For each four of automorphisms, the odd-order elements fixed by any two nonidentity members generate the group. L8 gives the centralizer of the normal closure of the four, the commutator assertion and a containing elementary eight for a generating four.
* **T24.** T9 exhibits a nonabelian Sylow five-subgroup of exponent five and an elementary Sylow seven-subgroup of rank two at 23. The displayed words are tested on the full matrices.
* **T29.** D6, O2 and T8 give the witness transport and its limits. The output comparison at 20 requires E1–E7, since D2 alone adds an extra relation to construct an image. The input lists are the actual [catalogue data](../../Shared/catalogue_data/words.json), checked against the upstream objects in [T29](../T29/sources.py).

## Development and limits

[LargeLocal](LargeLocal.md) and [BabyD](BabyD.md) record supplementary fixed local implications and the displacement argument for the largest two groups. Their [separate ledger](LargeChecks.md) lists the ordinary structural inputs, source limitations and binary checks. These working notes are independent of the articles and of their numerical conclusions.

The baseline [48](../../HighRank/projective/48-diagrams.md) ends after §3. D3–D5 give new arguments for the subgroup and its embeddings. They are independent of any missing later text. The rank application first isolates the small common group, which avoids requiring an order formula for the larger diagrams. For the numerical test O2 separately checks the published orders. The two methods therefore have different dependencies.

For 23, O4–O5 give a smaller replay using a dimension bound and a lower divisor, even without knowing the exact order. The stronger proof uses four further binary orbits in T1 and an upper bound from the relations in T2–T5. Counting all $143127000$ individual cosets would require a much larger table. Instead the proof records orbits of an auxiliary group of order 504 and counts cosets by stabilizer sizes. The [large replay](th-cosets.txt) terminates with 284454 surviving rows. T6–T7 use primitive action on a much smaller orbit and a centralizer argument to prove simplicity. The published Thompson presentation and ATLAS pairs suggested the trials. The proof needs only the independently checked relations, matrices and counts. No assertion about maximal subgroups enters it.

All arithmetic transfers separate induction on variable supplied lists from the evaluation of fixed numeral instances. The positive witness proofs use existence of finitely many derivations for fixed presentations. They do not expand the enormous transition lists. No general word-problem algorithm, classification of arbitrary simple groups or ambient catalogue recognition is asserted. The source-dependent order comparisons at 24 and 25 have no independent direct replacement here. The proof and computational checks are ordinary mathematics, without a machine verification of the runtimes.
