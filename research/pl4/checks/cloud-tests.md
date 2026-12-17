# P4-C01–C06 · Diagnostics for the obstruction modules

These diagnostics are hand-coded from the displayed operations. The paper argument is independent of these finite examples. Each program contains all its inputs, uses exact integers and fractions in Python 3.9.6 with the standard library, and raises an exception on a failed assertion or failure of a negative control. Run from the manuscript project directory.

```sh
python3 -I -B checks/cloud-bar.py > checks/cloud-bar.txt
python3 -I -B checks/cloud-disk.py > checks/cloud-disk.txt
python3 -I -B checks/cloud-arcs.py > checks/cloud-arcs.txt
LC_ALL=C shasum -a 256 checks/cloud-*.py checks/cloud-*.txt
```

| ID | File | SHA-256 |
|---|---|---|
| P4-C01 | [Bar signs](cloud-bar.py) | `f3f58743ab7d8d5b492a4e0a8475825d7597c29d55d96132e65ee0a9d768a39c` |
| P4-C01 | [Output](cloud-bar.txt) | `a8b5ddd67551833bdb22da710cc94642a345c7eb98fcd4a1b5e0be1370173d15` |
| P4-C02 | [Disk signs](cloud-disk.py) | `2bef1efbbbf3129b5a157fb498103b4e86b98c0135a7ef8c89a6a9d821fc0206` |
| P4-C02 | [Output](cloud-disk.txt) | `957a1838975986fd33fd770d371580fed5be5c693b775efd5a0ec627154b17d7` |
| P4-C03 | [Exterior modes](cloud-arcs.py) | `00ee5241ae91002ba5521cbcb921795ba1114f8e55f5c0bbf9d69690ad579e21` |
| P4-C03 | [Output](cloud-arcs.txt) | `d40d4ec0df3515ce3bc5e70c38138f73999b8ab783b442ee23eff47f6939a444` |

## P4-C01. Shifted products and splittings

Use the free differential graded algebra of ordered atoms $x_j,dx_j$ with either parity chosen for each $x_j$. A monomial in these atoms can be a suspended letter of a word. A word is then desuspended once to make a block. The basis input specifies the atoms and each intervening gap, which either joins the same monomial, begins another suspended letter in the same block or begins a new block. Use all gaps and all choices of $x_j,dx_j$ through length four and all gaps and $x_j$ through length five. In [cloud-calc.tex](../cloud-calc.tex), `cl:coherence`, the letter differential has the minus from suspension. The merged product of successive letters has the sign of the first shifted degree. On desuspension the internal terms acquire a minus, while the separator insertion has the sign of the full preceding shifted degree in that block. Apply the outer derivation rule in the degree of blocks.

The square vanished and projection to the original free algebra commuted with differential on 10,132 inputs. The 9,760 inputs having more than one suspended letter also gave the associated graded identity $Dh+hD=1$, where $h$ deletes a first outer separator with the inverse tensor sign and gives zero otherwise. This tests the internal letter terms in that contraction too. Omitting the tensor sign in splitting gave 5,848 failures of the square. The scope is the differential graded case, without identity normalization or any higher products.

## P4-C02. Dot, bend, projection and crossing formulas

Use [cloud-disk.tex](../cloud-disk.tex), `cl:flux`, `cl:positive` and [cloud-weight.tex](../cloud-weight.tex), `cl:weightedcross`, `cl:regularpass`.

* For every list of at most eight symbols in $\{\pm1,\pm2\}$ and every split into two words $P,Q$ of equal flux, erase the red symbols for matching. The cyclic list has $Q$ first, then the reversed $P$ with incidence signs reversed. Enumerate every noncrossing matching recursively by the partner of its first point. Test signed cancellation on each arc and equality of integer levels for the oriented all-blue cases. Test the exponent of $\xi$ in the bend factor after translation of levels by $-3$ through $3$. There were 67,751 word pairs, 171,817 matchings and 2,343 oriented all-blue cases. Omitting the dot sign failed on 189,064 arcs. Omitting the juxtaposition factor failed in 276,024 bend comparisons.
* At $T=1$ expand the displayed coproduct on a connected component of genus $0$ through $3$, with $0$ through $4$ dots and $0$ through $5$ boundary circles. Apply the positive projector of level $\ell$ in each disk. When closed, include that projector before applying the counit, as required on a component carrying the selected state. For levels $-6$ through $6$, the resulting coefficient is $2^{g+b-1}(-1)^{\ell(g+b-1+j)}$ before the normalization of the new disks. Use also $0$ through $3$ foot pairs if there is boundary and $0$ otherwise, translating levels by $-4$ through $4$. The normalized exponents including the flux factor matched in 49,140 tests. This is a test of the algebraic formula even at the formal parameter combinations used, with no assertion of geometric realizability of each combination.
* Evaluate both saddle compositions on the two tests $\operatorname{Hom}(W,-)$, $W=A,I$, with the actual exponent bases of $D^{\otimes 2}$ at $W$ and $D$ on the other smoothing. The resulting maps give the sum of the two bare dots at $T=0,1$. At $T=0$ use the two crossing matrices, the regular map $\operatorname{diag}(-z,1)$ and the cleared reverse $\operatorname{diag}(-1,z)$. Use all integer differences $-3\le z\le3$ and preceding fluxes $-2$ through $2$. Factor out the common $i^{\text{flux}}$ on a single saddle when comparing the two sides of the chain equation. Both curvatures, both chain identities, both cleared products and the two specializations at $z=0$ passed. Using $+z$ on the first diagonal instead failed in 300 of the 420 smoothing cases.

These tests do not check all planar operations or their coherence under spatial motion. The normalizations and compatibility are proved in the manuscript.

## P4-C03. Current-algebra Laplacian

In [cloud-arcs.tex](../cloud-arcs.tex), `cl:arccontract`, use twice the three displayed matrices over the Gaussian integers. Verify all matrix commutators and the invariant pairing. For each total mode $N=0,\ldots,12$ enumerate increasing lists of distinct modes with basis labels in $\{1,2,3\}$. Build the bracket boundary by the ordered pairs in each list, and separately build twice its proposed transpose by splitting each mode into two positive ones and using the alternation of the exterior product. Both squares vanish and the two matrices are transposes with the factor two. The constant adjoint actions commute with the boundary. All 2,989 basis wedges satisfy
\[
              2(bd+db)=2N+\sum_i A_i^2 .
\]
The number of nonzero columns in the report is a count, not a rank. In mode one the two differentials are zero, so omitting the constant Casimir would give a false identity. For the determinant wedge of three mode-one vectors, the constant action vanishes and the right side is six times the input. Keeping only first jets kills every term of its bracket boundary and breaks this equality. Thus the check distinguishes the truncation through the **total** mode used by the proof from an insufficient fixed truncation. It gives no assertion of acyclicity over a fixed finite jet group.


## P4-C04. Flags and suspended kernel comparisons

Additional diagnostic for [CLN34](../notes/cloud-coherence.md), integrated in the third [calculation draft](../drafts/cloud/03-cloud-calc.tex), SHA-256 `211ec8b6922b220657383ea295bf7af253af76f84bb893b97ac57f8d8b1ddd5f`.

```sh
python3 -I -B checks/cloud-flags.py > checks/cloud-flags.txt
LC_ALL=C shasum -a 256 checks/cloud-flags.*
```

| File | SHA-256 |
|---|---|
| [Program](cloud-flags.py) | `0ce353fa743882b0659b1e7c68c523ca7f9093809df4194417edba592f14dd4d` |
| [Output](cloud-flags.txt) | `2ef25b59e0abf601725501ebdcefd02953291cc12289463cf1c67313ce033f57` |

Same Python version as above. Exact integer calculations test the interval-chain diagonal and maximum on every basis pair, including the Koszul interchange of two interval letters. The associativities use the basis triples. For all permutations of two through seven gaps, the signed sum of fused faces has every coefficient zero. For every merger of nonempty sets $A$ then $B$ of distinct gaps in a word of at most ten changes the face sign times the full merger multiplier is the negative of the product of the two shorter multipliers. In 11,892 of these 27,488 comparisons ignoring renumbering after $A$ gives a wrong sign. The final test applies the Koszul rule for desuspension and its inverse directly on every parity list through length eight for every interval of two or more changes. Global application and local degree-one insertion agree after the stated multipliers. This is a sign test only. It assumes neither a particular geometric family nor an implementation of all coherent category-valued diagrams.


## P4-C05. Rooted trees and stationary bars

This checks the signs and finite acyclic model in [calculation draft 05](../drafts/cloud/05-cloud-calc.tex), SHA-256 `dd46115027080e3f802960c8de59b1e138fb22619219e766dc8fdd5264a85ba0`, `cl:forest`, `cl:treeboundary` and `cl:multibars`.

```sh
python3 -I -B -X utf8 checks/cloud-forest.py > checks/cloud-forest.txt
LC_ALL=C shasum -a 256 checks/cloud-forest.*
```

| File | SHA-256 |
|---|---|
| [Program](cloud-forest.py) | `a76e14c4adb4ac373028507354666c7ccc0e52591df35e737fcf86c31931b54c` |
| [Output](cloud-forest.txt) | `d37da0d9d2bb6b29f08f5d9aae73f831a6c7f3b888f77fb93d2617d096e468de` |

Use the same Python 3.9.6 as above. The first test checks that the interval diagonal minus its interchange equals $-d(I\otimes I)$ and is nonzero. Thus the ordered comparison checks in P4-C04 would be insufficient for changing output order.

Build every rooted tree on one to six edges up to unordered isomorphism by removing the last branch at its root, with canonical sorting for duplicates. Label edges by depth-first traversal. Enumerate compatible proper connected subsets directly as cliques under inclusion or disjointness with no common vertices. Compare all facets with those of the stellar subdivisions of the simplex boundary in decreasing size of support. Construct the signed differential independently by expanding a generator at each remaining node. Two remaining edges meet after contraction if they met before, or both touch the same maximal collapsed child. Each proposed expansion lifts by including the collapsed children it touches. The sign includes the inversion count of the split, the complement correction, the derivation sign on preceding nodes and the Koszul sign for moving the newly inserted factor to its canonical position.

All facets and incidences agreed on 84 rooted trees with 98,718 cells and 342,030 differential entries. The square and augmentation relations held over the integers. The ranks modulo two by bit elimination gave just the desired single class in degree zero. In these examples this also bounds rational cohomology, since ranks cannot decrease on passing from the test modulo two to the rational matrices and augmentation is surjective. Omitting the final interchange in reordering the factors gave 2,474 nonzero entries in the squares.

The cut test enumerates all interleavings on three slots through six letters, allowing every parity assignment on the suspended letters. Compare the sign of each word to the product of the signs of its initial and final interleavings and the suffix crossings over later prefixes. All 380,713 signed cuts agreed. Omitting the suffix crossing gave 52,467 failures. The test concerns the sign after the elementary interleaving bijection. It does not implement the entire comparison on arbitrary kernel-valued diagrams.


## P4-C06. Normalized blocks and the shifted module equation

This supplement after A3 checks the formulas of the paragraph "The module comparison in detail" in [calculation 08](../drafts/cloud/08-cloud-calc.tex), SHA-256 `208249dcda6a7696eb5689a626e25d6ecf8182889ebc018acd929ea0e1f2489f`. See [CLN46](../notes/cloud-findings.md). As for the earlier examples these are diagnostics independent of the proof.

```sh
python3 -I -B -X utf8 checks/cloud-modules.py > checks/cloud-modules.txt
LC_ALL=C shasum -a 256 checks/cloud-modules.*
```

| File | SHA-256 |
|---|---|
| [Program](cloud-modules.py) | `4271665b55d48ffa9e5d4442e3356c137fd9c44ff694ec7f6eeed8b41f8af44b` |
| [Output](cloud-modules.txt) | `66f4659e3d5d350581e4b43a04d51fe50e8ac6d7dd46c119658f306ba104cb06` |

Python 3.9.6 and exact integers. Use the ordinary free differential graded algebra on one even and one odd letter and their differentials. Test all 1,555 suspended words of length zero through four on these four atoms, the unit and the product of the even and odd generators. A nonempty word gives a generator of $U(D)$ after shifting back. Identify a singleton identity with the empty path, and kill longer generators containing an identity. The 773 generators killed this way all had zero differential after projection. The differential $b$ itself is evaluated on full words. On all 1,555 words the sum over partitions commutes with both cuts and differentials. Keeping only partitions into singletons gives 1,400 defects, precisely the words with at least two surviving partitions.

In the regular right $U(D)$-module test the given six paths, including the unit, both parities, a higher block and two mixed products. For all 9,330 combinations with the preceding words the shifted module map squared to zero. Projection to the regular module of $D$ intertwines that map and the ordinary $b$ with the module element as its first letter. Omitting the shifted sign on the module action gave 8,904 nonzero squares.

For a distinct negative control, try the induced binary product on the nonidentity basis of $\mathbb{Q}[C_3]$ by discarding any product giving the identity, without end actions or unit correction. With exponents $(1,2,2)$ in cyclic order its shifted bar operator has nonzero square $-s(g^2)$ since the first pair multiplies to the discarded identity, whereas the last pair multiplies to $g$. This explains why the tensor calculation cannot simply drop all identity outputs before supplying the correct end actions. No test here computes all mapping spaces or the entire induction over changes.

