# The nine-letter group before adjoining the tenth letter

## N1. Statement

Take nine generators $\mathrm A,\ldots,\mathrm I$ on the Coxeter tree

$$
             AB,\ BC,\ CD,\ DE,\ EF,\ FG,\ DH,\ HI.
$$

They square to one, the product on each edge has cube one, and the other pairs commute. Name three words

$$
             z=(ABCDEFH)^9,\qquad S=(DCBDEFDHI)^{10},\qquad R=(DHICEFG)^9 .
$$

Let $\widehat U$ impose **only** $z=1$ in addition to the tree. This is $U$ of [T29 F1](../T29/Fischer.md). It maps onto the subgroup called $U$ inside the ten-letter group of [E3](EvenPresentation.md). That latter subgroup also satisfies $S=1$ by E5–E6. The distinction is essential.

The order of $\widehat U$ is $387370509926400$. The pair of representations below is faithful. In particular $S$ is central of order three and $R$ is central of order two. Let $W$ be the word

~~~text
BCDEFGHDCBEFIHDCBAEDFAHGIEICIAGBAGBDBHFIHIFIBIFIHBAFDEABCDHIFEBCDHGFEDCB
~~~

in that order, with products acting on the right. On the assignment $a=A,\ b=W$, all 13 signed words of catalogue index 18 have value one **except** the two words

$$
              (ab)^{11}=S,\qquad (ab^2)^{21}=R .
$$

This is a calculation in the covering group. The proof that the literal words at 18 give the exact simple quotient is [T29 F1–F5](../T29/Fischer.md), using N1 in F5. The proof of N1 below does not assume that result.

## N2. An explicit assignment in dimension 27

We give all the data for [nine.mjs](nine.mjs). Represent $\mathbf F_4$ by the digits $0,1,2,3$ meaning $0,1,\omega,1+\omega$, where $\omega^2=1+\omega$. Addition is binary exclusive or. Six of the generators are permutation matrices on a list computed entirely over the integers.

In the coordinate order $B,C,D,E,F,H$, start with the tuple $(1,0,0,0,0,0)$. For each reached tuple $v$ in discovery order and each coordinate $i$ in the indicated order, apply

$$
     v_j\longmapsto v_j-v_i m_{ij},\qquad
     m_{ii}=2,\quad m_{ij}=-1\text{ on edges},\quad m_{ij}=0\text{ otherwise}.
$$

Append every new tuple. The list closes with $27$ tuples. Number from zero and write $p_X$ for the resulting permutation for a letter $X$ in this list. The row numbered $j$ of the matrix of $X$ is the unit vector numbered $p_X(j)$.

For each remaining letter take the following seeds, one row for each orbit. Digits are in increasing column order.

~~~text
letter  row  orbit  entries
A        0     1    133333333333330030303000000
A        1    16    211111111110013303030030000
A       14    10    022222020202001101010111110
G        0    10    111111313131330030303000000
G        6    16    222220101010110111110100003
G       26     1    000000202020220222222222221
I        0     6    000000000000000000003000000
I        5    15    000001000000000000000000000
I       20     6    200000000000000000000000000
~~~

For a matrix $M$ on this second list use each of the six permutations $p_X$ whose letter is nonadjacent to its letter. The propagation rule is

$$
                        M_{p_X(i),j}=M_{i,p_X(j)} .
$$

It expresses the intended commutation since the six permutations are involutions. Starting with the given rows, this rule fills every row, agreeing at repeated visits. The numbers reached from the three seeds for each letter are as displayed.

Multiply the resulting nine matrices directly. All nine squares, all $36$ pair words and $z$ give identity matrices. Moreover $R$ gives the identity and $S$ gives $(1+\omega)I_{27}$. These checks alone prove the existence of a homomorphism detecting $S$. The orbit recipe is a way of specifying the matrices. No faithfulness property of the six-dimensional construction or prior group identification is used.

## N3. Complementary action and order

The nine-letter bound of E3 is $7!\cdot288\cdot9477\cdot28160=387370509926400$. It bounds the standalone $\widehat U$ since the computation uses only its own pair words and $z$. By [T11 D4](../T11/Diagrams.md) the permutations on $31671$ points restricted to $A,\ldots,I$ have image $F_0$ of order $129123503308800$, the full stabilizer of zero. On these permutations $S=1$ and $R$ is the central involution labeling zero by [L2](Displacement.md). Only the fixed word check of L2 is needed, with no assumption of any larger cover.

The joint representation projects onto $F_0$. Its kernel over $F_0$ contains the image of $S$ of order three in the matrix factor. Consequently the joint order is at least the preceding upper bound, and equality proves faithfulness. Both $S$ and $R$ are central by their two coordinates, and each has the asserted exact order.

For the two generated letters $A,W$ the tests of [nine.mjs](nine.mjs) on the actual lists give

|Word|Degree $31671$|Dimension $27$|
|---|---|---|
|$A^2$|$1$|$1$|
|$W^{13}$|$1$|$1$|
|$(AW)^{11}$|$1$|$(1+\omega)I_{27}$|
|$(AW^2)^{21}$|$R$|$1$|
|Other nine signed words|$1$|$1$|

Use $A$ for its inverse and $W^{12}$ for the inverse of $W$ after checking $W^{13}=1$. Since the joint map is faithful this proves N1. The matrix scalar in the third line is exactly that of $S$, including the choice of orientation. The two results for $W$ on the larger permutation set are also part of the separate [T29 computation](../T29/fischer.mjs).

## N4. Provenance and arithmetic

The search used the numerical candidate in the ATLAS of Finite Group Representations, version 3.004, [3.Fi22, dimension 27a over GF(4)](https://brauer.maths.qmul.ac.uk/Atlas/v3/matrep/3F22G1-f4r27aB0), text matrices [A](https://brauer.maths.qmul.ac.uk/Atlas/spor/F22/mtx/3F22G1-f4r27aB0.m1) and [B](https://brauer.maths.qmul.ac.uk/Atlas/spor/F22/mtx/3F22G1-f4r27aB0.m2), consulted 19 December 2026. No external program or group-theoretic assertion was used to certify the assignment. The nine rows in N2 are in a newly chosen basis and for a different generating system. The [search record](RESEARCH.md) describes the change of basis. The direct construction and multiplication above suffice without access to the original numerical guesses.

The field tables, list of 27 tuples, matrix rows, signed words, permutation arrays and two coset bounds are fixed finite data. All tests in the proof are on these data and are therefore available in $I\Sigma_1$ by [F1](../../HighRank/transfer/Fixed.md). For instance closure of the tuple list can be verified by a table of $27\cdot6$ transitions, and each matrix product requires $27^3$ field products. The joint group can be formed by closure inside a space with at most $31671!\,4^{27^2}$ arrays. Word evaluation in a variable finite table and uniform use of supplied transition lists are as in E7 and T29 F5. This argument gives a fixed marked cover for testing the direction of the relators. It does not pass a catalogue certificate from a central quotient to the cover.
