# An MM0 equivalence for the rank input

[reverse.mm0](reverse.mm0) and [reverse.mmb](reverse.mmb) prove `maskRankEquivalence` with no theorem premises. This is the reverse-input component of A1 from [v2 §30](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The exact input is the one used in the [abelian branch](README.md). The 145 theorems extend its proof, preserving the same [67 primitive rules](Foundation.md). No group-theoretic principle is assumed.

## The statement

Let $G_0(n,b,c)$ be the group part of the input. It includes $n>1$, $c>0$, total products below $n$, identity 0, a two-sided inverse for every label and the associative law. Each product read includes the remainder inequality and the bounded quotient equation. Thus an illegal multiplication entry cannot be ignored. The theorem `cellUnique` supplies uniqueness.

For $D>0$ use a numerical membership mask
$$
 L(x)\quad\Longleftrightarrow\quad
       B\bmod(1+(x+1)D)=1.
$$
Let $\operatorname{Bad}(B,D)$ mean that the mask contains 0 and at least one positive label, is closed under multiplication and conjugation and omits at least one label. In the specification, failure of a test $F$ can be written as $F\to 0<0$. Product closure suffices in a finite group. For $x$ in a product-closed subset containing 0, its powers remain in the subset and some positive power is the identity. This follows by cancelling a repeated power. The preceding power supplies an inverse.

Let $\operatorname{Same}(b,c,b',c')$ compare the two multiplication predicates in **both directions for every triple of labels**. Write $N$ for absence of a bad mask and $I$ for existence of a passing input on this very same labelled table. The final implication is
$$
\begin{aligned}
N&=\neg\exists B,D\ \operatorname{Bad}(B,D),\\
I&=\exists b',c'\,(\mathrm{In}(n,b',c')\land\operatorname{Same}(b,c,b',c')),\\
G_0(n,b,c)&\ \longrightarrow\ ((N\to I)\land(I\to N)).
\end{aligned}
$$
`inputHasNoBadMask` also derives $\mathrm{In}(n,b,c)\to N$. A mask may have arbitrary values away from its members. Only equality to 1 defines membership. Any ordinary finite subset has such a mask by coding its binary indicator.

## Constructing either a rank certificate or a counterexample

The engine is `rankOrNormalMask`. Its conclusion supplies two numbers with a bounded test for one of the two outcomes. **The induction does not assume simplicity.** Nonexistence of a bad mask is only used after constructing the alternative.

1. [grid.py](grid.py) proves injectivity of $nx+y$ on the square, the address bounds, and disjointness of the two blocks at offsets 0 and $n^2$. [rectangles.py](rectangles.py) turns any of the total bounded relations used here into one or two arrays in a common remainder code. During flattening, test if an address has coordinates. If it does, choose an admissible value there. Uniqueness of coordinates makes it consistent. Unused addresses may be zero.
2. [sequence.py](sequence.py) starts one list at 0 for each $0<a<n$. A legal edge $x\to h$ has $xd=h$ where $gd=ag$ for some $g$. Hence $d$ is a conjugate of $a$. While some label is missing, append any unreached label admitting an edge from the reached set. Once the row is full it may append 0. The arrays for all rows are chosen together.
3. [retain.py](retain.py) proves the extension preserves all earlier entries. Every positive label in any position has a predecessor at a smaller position. A repeated label must be zero and the row must cover all labels. Thus a row with any missing label is injective.
4. Suppose some row is missing a label and no legal edge leaves its reached set $S$. Use the subset
   $$
   M=\{v:\text{for every }g,\; S(g^{-1}vg)\subseteq S\}.
   $$
   It contains 0 and $a$. It is contained in $S$ by taking the identity conjugator and starting point. It is closed under products by multiplying two conjugates with the same conjugator. Composing conjugators proves invariance under conjugation. [cells.py](cells.py) proves these multiplication identities on actual table reads. [barrier.py](barrier.py) proves the set properties. [normal_mask.py](normal_mask.py) constructs the numerical indicator, proves its membership equivalence and exhibits the omitted label.
5. [search.py](search.py) proves by existential induction on $t-1$ that for $1\le t\le n$ there is a bad mask or a valid search of length $t$ in each required row. Once found, a bad mask is carried forward unchanged. At length $n$, [saturation.py](saturation.py) uses `betaPigeonhole` to rule out any missing label. It chooses an inverse index for every label, using index zero at the identity. Each positive label has only one such index.
6. [recode.py](recode.py) encodes the table and ranks together. At a positive label the chosen index is greater than the rank of its predecessor. If the predecessor is zero use rank zero. Otherwise use uniqueness of the predecessor's index. Finally it transports all group cells, including the inverse and associativity witnesses. Rank row zero remains entirely unconstrained.
7. [adequacy.py](adequacy.py) eliminates the mask outcome under $N$. In the other direction any bad mask on the original product transports unchanged to a matching copy. The original `simpleMask` then gives a contradiction.

The proof treats already encoded numerical multiplication tables with identity 0. The passage from other finite representations and initial labellings to this convention remains a separate implementation question. The argument makes no claim about catalogue recognition.

## Verification

~~~sh
python -B replay_reverse.py
python -B replay_reverse.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
~~~

[The replay](replay_reverse.txt) reports matching hashes, both verifiers and 157 rejected changes. [reverse_inventory.json](reverse_inventory.json) gives the byte slices, typed parameters, generator origins and immediate dependencies. The binary verifier counted 758,491 proof instructions. The equivalence uses 116 earlier theorems and 66 primitive rules.

[reverse_boundary.py](reverse_boundary.py) parses the exact statement and reconstructs the mask, group and copy predicates independently. The examples cover all 259 identity-fixed tables of orders two and three allowing the first out-of-range label, plus 204 possible membership masks on seven groups. A greedy implementation produced three passing copies and four proper normal masks. It also rejected an isomorphic group with a different labelled multiplication law as a purported exact copy. These test results supplement the formal proof.
