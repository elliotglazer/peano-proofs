# Rank four in seven central preimages

Let \(D\) be a nonabelian simple group with an accepting v2 certificate at one of the zero-based tag-3 indices
\[
                         13,\ 15,\ 16,\ 17,\ 18,\ 21,\ 23.
\]
Every **finite central extension** \(L\to D\) contains an elementary abelian group of order \(81\). No condition on the order, cyclicity or position in the derived series of the central kernel is required. This gives the rank test of [SporadicActors §1](SporadicActors.md) in both versions of the argument.

## 1. The two obstructions

Write \(K=\ker(L\to D)\). For \(E\le D\) elementary of order \(81\), commutators on the preimage lie in \(K\), are independent of the lifts and have exponent dividing three. The commutator identities give maps of \(\mathbf F_3\)-spaces
\[
 \begin{split}
 b:\ \bigwedge^2 E&\longrightarrow K[3],\qquad x\wedge y\longmapsto [\tilde x,\tilde y],\\
 c:\ E&\longrightarrow K/K^3,\qquad x\longmapsto \tilde x^3 K^3 .
 \end{split}
\]
For the second, the class-two product formula contributes only a cube of a commutator. For \(g\in D\) and \(x,y\in E\) with \(x^g,y^g\in E\), conjugation by any lift of \(g\) gives
\[
     b(x\wedge y-x^g\wedge y^g)=0,\qquad c(x-x^g)=0.             \tag{1}
\]
The first test requires the **same** \(g\) on the two arguments. A generator carrying just a plane of \(E\) back into \(E\) already supplies such a test.

If \(b=0\), the full inverse image of \(E\) is abelian. Cubing on it has kernel and cokernel of equal size, and the cokernel maps onto \(E\), proving the result. For index \(16\) we instead obtain a hyperplane \(T\) of \(E\) with \(b(\bigwedge^2 T)=0\) and \(c(T)=0\). If \(3\nmid |K|\) then \(b=0\) anyway. Otherwise multiply three lifts of a basis of \(T\) by suitable elements of \(K\) to make their cubes one. They commute and their group meets \(K\) trivially. Adjoin any element of order three of \(K\) to conclude.

This distinction is needed. A nondegenerate alternating form on four ternary coordinates is consistent with an extraspecial inverse image of order \(3^5\), having elementary rank three. We use a different test [at index 14](ONan.md).

## 2. Finite inputs and notation

The [replay](sporadic-lifts.mjs) uses [actor-data.mjs](actor-data.mjs) with the following read-only files. The SHA-256 checks precede the computations.

| File | SHA-256 |
|---|---|
| [literal relators](../../Shared/catalogue_data/words.json) | 49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198 |
| [six matrix tuples including row 14, recovery and registers](../../B6/rank-data.json) | dbcfd6ae9155a36900767df33b5a40d34851183703c76390785a647efbe5727d |
| [two binary calculations](../../B7/data/sporadic.json) | 72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75 |
| [binary images in dimension 248](../../B7/data/ThImages.txt) | cbcb459ea21d52abf86b66273669944dfc70d24445816f9d219de9f137e977cd |

See [B6 §§2,4](../../B6/SporadicRank.md) and [B7 §§1,3](../../B7/Sporadic.md) for the source matrices, ATLAS attribution and register conversions from the [pinned source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90). The source of the signed words is specified in [SporadicActors](SporadicActors.md). The new data here are the partial transports below. The proof verifies their values directly in the generated matrix groups.

| Index | Tuple | Prime | Dimension | Relators | Ordered outputs |
|---:|---|---:|---:|---:|---|
| 13 | Suz | 3 | 64 | 34 | \(24,29,35,40\) |
| 15 | Co1 | 2 | 24 | 45 | \(37,42,47,55\) |
| 16 | Co2 | 2 | 22 | 10 | the four words in d |
| 17 | Co3 | 2 | 22 | 24 | \(15,18,23,28\) |
| 18 | Fi22 | 3 | 77 | 13 | \(28,32,37,40\) |
| 21 | HN | 5 | 133 | 19 | \(24,36,48,60\) |
| 23 | Th | 2 | 248 | 39 | \(p_5p_6,p_7,p_8,p_9\) |

In the B6 inputs decode each base64 string as row-major entries, \(\lceil\log_2 p\rceil\) bits each, least significant bit first throughout. Check length, unused zero bits and entries below \(p\). Recover the first two registers by the two signed words, with capitals for inverses. Append the value of each instruction \((i,j)\) in order, using \(R_iR_j\) if \(i\ge0\), and \(R_j^{-i}\) otherwise. Numbering starts at zero.

In row 16 use the two binary seed matrices, one bit character per entry. The three words in q evaluated in the seeds are \(R_0,R_1,R_2\). Use these to evaluate d, with all indices zero-based. In row 23 use the eight consecutive blocks of 248 lines each, reading each hex digit in increasing bit order. Evaluate the two signed one-based words in std on this tuple to give \(a,b\). Evaluate the two w words in \(a,b\) to obtain \(R_0,R_1\), and the ten p words on these, called \(c,d\) in the data, to obtain \(p_0,\ldots,p_9\).

On every row check all inverses by multiplication on both sides, evaluate every literal relator to identity, using \(2i,2i+1\) for a letter and its inverse, and verify that the four outputs commute pairwise and cube to identity. Evaluate the 81 exponent products and compare full arrays to check distinctness. Thus the assignment is nontrivial. By [F2](../transfer/Fixed.md) the given proof paths induce a surjection from \(D\) onto the generated group, an isomorphism by simplicity. In particular every matrix transport below is realized in \(D\).

## 3. Partial transports

For a four-digit string \(u\), put \(E(u)\) equal to the product of the four ordered outputs raised to its successive digits. Each row below indicates a single register \(R_i\). For every pair \(u,v\) displayed as \(u>v\), test
\[
                          E(u)R_i=R_i E(v).
\]
These are all the added matrix comparisons.

| Index | \(i\) | Pairs |
|---:|---:|---|
| 13 | 13 | 0222>0100 0010>0010 1002>2001 |
| | 17 | 0010>1000 1000>0010 0101>0101 |
| | 19 | 1000>1000 2120>0110 2002>0101 |
| 15 | 28 | 2000>1000 1021>0021 |
| | 35 | 2000>1000 0110>0110 |
| | 41 | 2000>1000 0100>0100 2221>0010 0111>0001 |
| | 46 | 2000>1000 2011>0100 0010>0010 0200>0001 |
| 16 | 0 | 1000>1220 0100>0100 0010>0210 0001>0101 |
| | 1 | 1000>1002 0100>0100 0010>0110 0001>0101 |
| 17 | 6 | 0200>1000 1200>0100 1002>0010 1212>0001 |
| | 12 | 0200>1000 2202>0010 0101>0101 |
| | 21 | 1221>0100 1010>1010 2102>1001 |
| 18 | 11 | 2000>1000 0020>0100 0200>0010 0002>0001 |
| | 31 | 2100>1000 0100>0100 2212>0010 0002>0001 |
| 21 | 26 | 1100>1000 0200>0100 0001>0010 0010>0001 |
| | 35 | 2200>1000 0100>0100 2201>0010 2010>0001 |
| 23 | 0 | 1000>1200 0100>0200 0010>0010 0001>0002 |
| | 1 | 1000>1102 0100>0021 0010>0221 0001>0002 |

Over \(\mathbf F_3\), take rows \(u-v\), and separately for each unordered pair of entries \(u>v,\ x>y\) **on the same line** take \(u\wedge x-v\wedge y\). Order wedge positions \(12,13,14,23,24,34\). Ordinary elimination gives the following counts and ranks, including any zero rows in the counts.

| Index | Linear rows | Linear rank | Exterior rows | Exterior rank |
|---:|---:|---:|---:|---:|
| 13 | 9 | 4 | 9 | 6 |
| 15 | 12 | 3 | 14 | 6 |
| 16 | 8 | 3 | 12 | 4 |
| 17 | 10 | 4 | 12 | 6 |
| 18 | 8 | 4 | 12 | 6 |
| 21 | 8 | 3 | 12 | 6 |
| 23 | 8 | 3 | 12 | 6 |

For 16 the last three unit rows of each matrix width lie in the respective row span, verified by adjoining them individually. Thus (1) gives the hyperplane \(T=\langle e_2,e_3,e_4\rangle\) of §1. In the six full exterior ranks (1) immediately gives \(b=0\). This proves the theorem.

Run **node outputs/HighRank/large/sporadic-lifts.mjs** at the workspace root. The fixed loops are bounded by the dimensions and supplied finite arrays, using ordinary modular multiplication, row reduction and comparisons. Nothing in this check searches for a presentation proof or infers an elementary group in the central extension by assuming the quotient rank lifts.
