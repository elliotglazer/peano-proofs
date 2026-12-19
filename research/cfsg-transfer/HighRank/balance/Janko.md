# Index seven by a binary matrix calculation

This extends the [small-image calculations](SmallImages.md) to **index 7**, labelled J3. The statements concern any nonabelian simple table with a full input certificate at that index. They are
$$
   |S|=50\,232\,960,\qquad
   |{\rm Out}(S)|\le2,\qquad O(C_S(x))=1
           \quad(x\in S,\ |x|=2).
$$
In particular the unrestricted four-group intersection and the commutator-involution test both hold here by [Sporadic §1](Sporadic.md#1-statements-and-inputs). There is no simple-section alternative with $A_s\le S$ at $s\ge7$, since seven does not divide the group order.

## 1. The calculation

The two binary matrices $a,b$ are the 80 by 80 entries in the J3 record of [the assignment file](../../B5/eights.json). [The check](janko.py) verifies noncommutation, two-sided inverses and every word in row 7 of [the word table](../../Shared/catalogue_data/words.json). Thus [Fixed F2](../transfer/Fixed.md#f2-one-image-suffices-on-the-input-side) identifies a supplied simple input with the generated group. We need no published order or centralizer structure. This argument gives no upper bound for the abstract presentation.

The orbit of the first generator $x=a$ under left conjugation by $a,b$ has length 26,163. The Schreier generators of its stabilizer give a group of order 1,920. Every involution in that stabilizer is in the same orbit. Thus the order is the product indicated above. The orbit has odd length so the stabilizer contains a Sylow 2-subgroup, proving that all involutions are accounted for. Within the stabilizer the nonidentity odd-order classes have lengths 80, 192, 192. No such class fits in its odd core, whose order divides 15.

For the automorphism calculation let $y,z$ have zero-based positions $143,83$ in the orbit above. As in [SmallImages §3](SmallImages.md), the list starts at $x$, takes its entries in insertion order and scans the generators in the displayed order. We check the following.

* The $x$-orbit under $x,y,z$ is the entire orbit and its stabilizer order gives the full group order, so these three involutions generate.
* Among possible images of $y$ for an automorphism fixing $x$, exactly 960 involutions give the required product order six with $x$. They form one stabilizer orbit. The joint inner stabilizer has order $1920/960=2$.
* With $x,y$ fixed, the successive necessary word-order tests of [the shared routine](small_images.py#L267-L288) leave
$$
         832,\ 196,\ 28,\ 28,\ 12,\ 4,\ 4,\ 4,\ 4,\ 4,\ 4,\ 4,\ 4,\ 4
$$
possible substitutes for $z$.

Thus any automorphism can be adjusted by an inner one to fix $x,y$, and at most four automorphisms fix them. Dividing by the inner stabilizer gives the asserted bound. These are upper bounds on a true generating triple. There is no assertion that all surviving assignments extend to automorphisms.

## 2. Exact arithmetic and replay

Use Python with NumPy as in the [earlier replay](SmallImages.md#6-replay-and-ledger). From the directory containing the output folders run

~~~text
python -B -X utf8 HighRank/balance/janko.py B5/eights.json Shared/catalogue_data/words.json
~~~

The [recorded output](janko.txt) includes all the counts in §1. For SHA-256 the input digests are checked by the script. The files added for this calculation are

| file | SHA-256 |
| --- | --- |
| janko.py | 7defde122144078d847bf22dacaf533ad74010af183ed0cc4bf6e7afc7a01721 |
| janko.txt | 25ccfb61d9880355bfcaba04888356889ded5eb2db35ded914ef99aa62f2cd7b |

Each row occupies ten consecutive bytes with bit zero first. To multiply $XY$, first make a table containing, for each block of eight rows of $Y$ and each byte mask, the exclusive-or of those rows of the block selected by the mask. Filling half a block from the preceding half by including its next row gives these sums by induction on the number of bits. Each byte of one row of $X$ now selects one partial sum. The exclusive-or of its ten partial sums is the corresponding row of $XY$. This computes the exact binary product. A separate dense comparison on the identity, both generators, their inverses and both products in the two orders checks all 49 ordered pairs. Every unreduced dot product in that comparison is at most 80. No floating-point operation is involved. The packing routine stores a bounded cache of products of individual row blocks only.

The six negative controls reject a commuting tuple, a false one-letter relator, the identity as involution seed, a repeated generating triple, a wrong prescribed pair order, and a claimed odd-core exclusion on a cyclic group of order six. The word and finite-orbit loop bounds are those of [the shared replay](SmallImages.md#6-replay-and-ledger), with matrix strings of 800 bytes. All order, generation and centralizer tests use the exact decoded image itself.
