# Four diagram presentations on the input side

## 1. What the order comparison proves

Let $J$ be a nonabelian simple group table with an accepting tag-3 certificate for one of the four zero-based indices below. Write $N_i$ for the integer in [45 §2](45-orders.md). We prove

|$i$|Result|Method|
|---:|---|---|
|19|$|J|=N_{19}=4089470473293004800$|A stabilizer on 306936 points|
|20|$|J|=N_{20}=1255205709190661721292800$|The transitive group in the same action|
|24|$N_{19}\mid |J|\mid N_{24}$|A subdiagram and a central quotient of $Y_{433}$|
|25|$N_{19}\mid |J|\mid N_{25}$|The same subdiagram and a central quotient of $Y_{443}$|

The first two results use finite calculations and the elementary proofs in §§2–4. The last two also use the published universal diagram results specified in §5. We need neither a maximality assumption here nor identification of an abstract simple group by its order. We do not assert the existence of an accepting certificate. The implication is for an input already carrying one.

The specification is [v2, lines 496–573](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L496-L573). We use its [signed lists](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/catalogue/words.json). The [local copy](../../Shared/catalogue_data/words.json) has the identical Git blob, checked below. Positions start at zero. Generator $j$ has positive letter $2j$ and negative letter $2j+1$. Evaluate left to right on points, with $x^{ab}=(x^a)^b$.

There are two useful directions of transfer.

* Given a nontrivial assignment satisfying **all** the words, [F2](../transfer/Fixed.md#f2-one-image-suffices-on-the-input-side) gives an isomorphism of $J$ onto the resulting generated permutation group. Use the supplied representatives of elements of $J$ to define the map. Their transition derivations prove multiplicativity and simplicity kills the kernel.
* Suppose only a **subset** of the words has been identified, and let $P$ be the ordinary finite group presented by that subset on the same alphabet. Then the images in $J$ give a surjection $P\to J$. For a subalphabet the image is the corresponding subgroup of $J$. To pass to $I\Sigma_1$, choose the fixed table of $P$ with representatives and derivations of all right transitions for its own presentation. Such derivations exist by the ordinary presentation theorem, since equality of words means a finite path of relator and cancellation moves. By [F1 and F3](../transfer/Fixed.md) this is one fixed instance. Evaluation of those transitions in the variable input gives the map. Generation uses the representatives in the **input**. Additional relators are harmless in this direction.

In both arguments the verifications of fixed orders, simplicity, central subgroups, and marked generators can accompany the same finite witness. The variable part is induction over the particular lists supplied. There is no uniform coset-enumeration termination assertion.

## 2. Two assignments from a single table

Use twelve involutions $A,\ldots,L$. For every unordered pair $X,Y$ impose $(XY)^3=1$ on the edges

$$
 AB,\ BC,\ CD,\ DE,\ EF,\ FG,\ GJ,\ DH,\ HI,\ AK,\ KL,
$$

and $(XY)^2=1$ on all other pairs. Impose the three further relations

$$
 L(HFEDCBA)^9=1,\qquad (DCBAKLDEFGJDHI)^{17}=1,\qquad
 (DCBDEFDHI)^{10}=1.                                           \tag{1}
$$

Call this auxiliary presentation $P$. The last word is an added relation used to **construct** a permutation image. We make no assertion that it follows from row 20.

Use right cosets of $H=\langle A,\ldots,J,L\rangle$ in $P$, root $H$. The exact enumeration and its controls are given in [diagram_action.mjs](diagram_action.mjs). Here is the rule independently of the program.

1. Use an involution table, so inserting $x^X=y$ inserts the reverse edge. Start with the loops for $H$. For each new oriented edge $x^X=y$ take the distinct cyclic shifts of the relators and their inverses beginning with $X$. Scan the remainder from $y$ forward and from $x$ backward. If one edge is missing fill it, and if the whole path is present identify its endpoint with $x$. A conflicting edge produces an identification of the two targets.
2. On identification retain the smaller representative, copy the old row into it and propagate conflicts. Entries can be read through the current representative. Use stacks, with identifications first, and otherwise the latest edge. After the stacks empty, fill the first vacant slot in row and letter order with a fresh row. Stop when complete. The pair relators are ordered by increasing later letter then earlier letter, starting each word with the earlier letter. Append (1) in order. For each word use first its rotations starting at successive letters, then those of its reversal, keeping only the first copy. Inside an identification process letters in alphabetical order.
3. Number the remaining rows from zero in order of creation. The totals are $307881$ allocated, $945$ identified, $306936$ left. Check the full relations on all points, including the involution equations, and transitivity under the eleven letters $AX$, $B\le X\le L$.

For the upper coset bound every new row can be labelled by an actual coset. A missing slot filled freely extends the labelling by right multiplication. All identifications and forced edges have equal coset labels on both sides by the relators and reversibility. Thus even if some redundant scans are skipped, the complete table bounds the number of cosets from above. Conversely the checks on the finished action give a transitive image with $H$ fixing point zero. The two bounds coincide. In particular a word fixing zero represents an element of $H$ in $P$, a fact used twice below.

Hereafter use the same capitals for the permutations. Set

$$
 D=\langle AX:B\le X\le L\rangle,\qquad
 F=\langle XL:A\le X\le J\rangle .
$$

Order letters alphabetically within the two displayed lists. The checks evaluate each of the 136 signed words of row 20 on the first list, and each of the 57 words of row 19 on the second. They give identity permutations. For clarity, the parent of row 20 has the pair relations and the first two words of (1). Write a pair $XY$ as $(AX)^{-1}(AY)$, suppressing $AA$. Record the two rewritings, first alternating inverse and positive signs on the **original** positions starting with inverse, then alternating with both signs interchanged. The two choices amount to conjugation by $A$. Dropping $A$ before assigning signs would change the words. There are 132 pair words and four further words. For row 19 the arms from $D$ read $CBA, EFGJ, HI$ and the two further words are $(ABCDEFH)^9,(DCBDEFDHI)^{10}$. Replacing $X$ by $XL$ works since $L$ commutes with $A,\ldots,J$ and $(ABCDEFH)^9=L$. The reconstruction check in §7 compares the entire lists, with multiplicities.

Every relation of $P$ has even length, so the parity of a representing word in $P$ is well defined. The even words in $P$ are generated by $AX$, by splitting into pairs. A permutation in $D$ fixing zero is represented by an even word lying in $H$ by the coset bound. Its expression there in $A,\ldots,J,L$ must have even length too. Splitting it into pairs using $L$ proves $D_0=F$. This uses parity in $P$, without assuming that parity descends to the permutation group. Consequently $|D|=306936\,|F|$.

## 3. A base and a stabilizer calculation

Attach to the root the involution $L$. At point $0^g$ attach $g^{-1}Lg$. This is well defined by the coset bound and $L\in Z(H)$. The labels are equivariant under the full permutation group generated by the capitals. For adjacent vertices $X,Y$, conjugation by $YX$ carries $X$ to $Y$. Thus starting at the root and following the tree from $L$ gives points carrying the twelve generators, in alphabetical order

$$
 8,\ 16,\ 34,\ 75,\ 167,\ 347,\ 646,\ 169,\ 360,\ 1226,\ 3,\ 0 .
$$

The list is a base. Fixing its points individually implies centralizing all twelve generators and fixing the root, hence fixing every point by transitivity. It is unnecessary to assume distinct points always have distinct labels.

The following are successive point stabilizers in $F$. The last column is the largest distance in the directed breadth-first tree for the given list of generators.

|Point|List length|Orbit length|Depth|
|---:|---:|---:|---:|
|8|10|31671|48|
|11|7|28160|15|
|15|7|3159|7|
|22|7|288|4|
|30|7|35|3|
|32|7|3|1|
|41|7|8|2|
|56|4|3|1|
|85|1|2|1|

To reconstruct the short lists, start with the ten generators of $F$ above. At each level let $R_y$ be the path from the given point to $y$ in its first-discovery tree. For the successor list take $j=1,\ldots,89$. Use orbit position $(108j+19j^2)\bmod n$ in discovery order for $y$, with $n$ the orbit length, and generator position $(j+1)\bmod l$ for $s$, with $l$ the list length. Take $R_y s R_{y^s}^{-1}$, dropping identities and repetitions, stopping at seven kept entries. These choices generate a subgroup of the required stabilizer.

To prove equality, append the twelve points of the base to the nine points in the table. For **every** directed generator edge at the current level compute the images of this list under $R_y s$, then follow the inverse path from the image of the current point to its root. Repeat the inverse-path step on the successive levels, using the current image of each next point. Each target lies in the required orbit and all final images are the original entries. Already fixed initial entries may be skipped as all later generators fix them. Thus each Schreier generator is a product of words from lower lists, since the final remainder fixes a base. Inserting tree words between successive letters of a stabilizing word proves that the Schreier generators generate the stabilizer. Inverse edges give inverses of the same generators. The bottom remainder is trivial. This verifies every index in the table rather than inferring generation from a sample.

Multiplication gives $|F|=4089470473293004800$ and $|D|=1255205709190661721292800$. Applying the first transfer direction in §1 proves the assertions at 19 and 20.
