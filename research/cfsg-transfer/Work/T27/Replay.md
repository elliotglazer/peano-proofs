# Fixed checks for T27

## C1 · Conway orbit and coset calculations

Run from the project analysis directory containing [the plan](../../PLAN-30.md), on Node.js v24.24.0 with no external packages.

~~~sh
node Work/T27/conway.mjs
~~~

The [script](conway.mjs) imports [the frame check](../../B8/frame_checks.mjs), which imports [the matrix and coset check](../../B8/co1_checks.mjs). Both use [the seed data](../../B8/co1.json). The independent input for the relators is [words.json](../../Shared/catalogue_data/words.json), a compilation of the mathematical data at the revision fixed in v2. The script prints the SHA-256 of all four inputs. See [observed complete output](conway.out). Two executions agreed. With LF line endings the SHA-256 for the new script is `891b49db1b0e2a4d59d24242cd1639abd39dc58a4e5035dc3870d0d0fda2b1ba` and for the output `55f340e2595a2055048629b6843018f7bc139c2ee9fccbd7e7b769533e9fe8a6`.

Here is the correspondence between the checks and [the proof](Conway.md).

| Calculation | Mathematical use |
|---|---|
| Seed words and inverse registers, the 45 identities and the two recovery words | The generator images give precisely the seed group. Its invertible matrices act on columns, with the left factor operating last. |
| Five vector orbits | At each step the subsequent generators fix the base vectors already used. Multiplying the lower bounds is valid even if the selected subgroups are proper. |
| Auxiliary closures, complete two-way tables, 40320 matrices, 13 blocks, two last-level tables | The path invariant of §5 gives the upper bound in the full presentation and twice this bound with the long word omitted. The matrix order uses only the former. |
| Spanning, suborbits, the 270 involutions and 512-element group, six anchor orbits, polar and singleton-fiber tests | These supply the simplicity and centralizer argument of §4. The 136 singleton vectors span the middle quotient, giving a 2-group kernel on the image. |
| Frame orbit, point orbit on a frame, commuting test, rank distribution, common label, four centralizer counts | This gives the precise local data used for the comparison on the model side. Frame labels are all nonzero vectors outside the first orbit in each point's image space, as proved by the 135-vector orbit there. |
| Fillings and lifted point stabilizer | The 44 short relations divide as 34 stationary, six backtracking, two triangular, one pentagonal and one heptagonal. The three stabilizer orbits give the full lower bound $34560\cdot15360\cdot168$. |

The tests use exact integers. Matrix columns use bits 0 to 23, and multiplication uses XOR of selected columns. The matrix key stores each column's low 16 and high eight bits in separate code units. No truncation of the high bits is allowed. The largest allocated ordinary coset table has 495234 nonzero row labels and eight slots per row. A zero edge denotes an absent transition. The 40320-vertex subgroup table fits in unsigned 16-bit entries, with the block operations using 32-bit indices. The large orbit has $8292375<2^{24}$ labels. The order computations exceeding the exact integer range of binary64 use BigInt. The exactness assertions use the actual code including its independent final checks on surviving edges, stabilizers, orbit sizes and orders. This is a finite computation with the ordinary runtime trusted for that execution.

## C2 · Signed moves

The row comparison checks 8 generators, 45 words and 611 letters, a literal square for every generator, agreement of the entire normalized lists, and evaluation of every **signed** word on the actual matrices. It also checks the unique word of length 351 against the omitted relator of the alternate bound. Every positive relator is individually contracted by an elementary path using the exact signed row.

For a separate check on derivations, enumerate the matrix subgroup on $a,b,c,f$ by breadth first search. The representative lengths are at most eight. On the subalphabet, for each cyclic relator cut $uv$ try the replacement $u\mapsto v^{-1}$, exchanging negative letters with positive using their square relations. This search uses positive words of length at most the larger endpoint length plus three. Each found path expands into elementary insertions and deletions. The acceptance test is separate. It checks the endpoints, the range of each letter and every single transition by trying all possible contexts of exactly one allowed insertion or deletion from the literal list. For every one of the 120 elements and every signed letter in that subalphabet the path passed. The 960 paths have 20812 moves altogether, at most 203 moves per path and at most 25 letters in any intermediate word. The digest of the streamed transition lists is in [the output](conway.out). It uses numeric signed codes, compact JSON for each list of words followed by one LF, in matrix discovery order then $a,A,b,B,c,C,f,F$ order. This diagnostic enumeration is independent of the proof of the full certificate in [Conway §5](Conway.md). The script does not enumerate $16|G|$ transitions of the full group.

The incorrect catalogue row, truncation from exponent 39 to 38, and replacement of the square by a cancellation were all rejected. So were a purported single sign change, a nonrelator deletion, a wrong start and a wrong endpoint on a valid path. The imported tests additionally reject matrix identities with the final exponent 38 and $(ac)^3$, and exclude the putative central frame on all seven original heptagon points.

## C3 · Local arithmetic

The final checks compute $\prod_{i=5}^{11}(2^i-1)$, all nine remainders at $449+140j$ and the three candidate orbit sizes at $311+448j$. Exactly 759 survives the latter divisibility condition. The order of the frame quotient, the sextet count and the sextet normalizer quotient also pass. The last two checks corroborate stronger conclusions of [Frames](../../B8/Frames.md) than used in the proof.

## C4 · Unitary identities and small cases

Run the following in the same analysis directory using Python 3.12.16 with the standard library.

~~~sh
python -B -X utf8 B8/unitary_checks.py
python -B -X utf8 B8/weak_unitary_checks.py
~~~

The input hashes are SHA-256 E39909DB522A36393BEF6AD79443EAC7850ED06618F33072FA9E33CD8532B79D for [unitary_checks.py](../../B8/unitary_checks.py) and 1128E9EFF3EA7E44F9FCD8AA3866D3856A745C17A7C49CB5FA9FD9988DA4250E for [weak_unitary_checks.py](../../B8/weak_unitary_checks.py). Both runs succeeded.

~~~text
Fourier word and the two conjugation identities verified
Character and subdegree checks through s=14 and w=100
w=5 additive phase space has binary dimension 10
w=5: 2709 polar points, fibers, products, phases, negative phase
Alternating determinant and binary degree through n=10
Three isometries and field-linear evaluation on the residual six-space
Singular planes at width five {'line': 165, 0: 8910, 1: 10560} pairing ranks {2: 8192, 1: 10560, 0: 883}
~~~

The Fourier and field identities are over fixed small fields. The width and degree cutoffs are diagnostics. The universal statements in [Weak](Weak.md) use the mathematical arguments, including the case of arbitrary even width.

## C5 · Exceptional matrices

Run with Python 3.12.16 and the standard library, in the same directory.

~~~sh
python -B -X utf8 Work/T27/letters.py
~~~

The script [letters.py](letters.py), SHA-256 C9F2C82A6276417ECF88860F2A458E2D3388F5DA75D88E1A1989EE9616BF703B, has no file input. It reconstructs the root and weight closures from the diagram edges, starting indices and signed moves of the [v2 table](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4198-L4273). The Cartan convention has edges $02,13,23,34,\ldots$ with the final chain truncated at the chosen rank. The minuscule calculations start at unit coordinates zero and six for ranks six and seven respectively. The doubled row also has the negatives. The rank-eight calculation starts at the simple root list and keeps all eight zero-space coordinates.

Every computed letter is compared with its transport along every simple reflection. In rank eight the binary operator on a negative opposite position adds both the corresponding linear combination of zero positions and the positive root, using the integral second divided power. At a simple root this is exactly the given array. Propagation from the simples checks all other formulas. For each pair of distinct nonopposite roots in each row the test checks the entire product relation over the binary field at parameter one. The doubled graph is checked on both weight summands, including the parity change controlling the integral signs. For the 27-row, the 45 triples are generated directly by weight addition. Substitution checks every coefficient of the formal cubic by symmetric difference of monomial lists, retaining repeated variables. The calculation does not assume that pointwise equality of binary functions implies formal polynomial identity.

Observed output follows.

~~~text
E 6 matrix 27 roots 72 positive grades 20 1 transports 432 pairs 2520 active 720
split E6 heights (6, 5, 5, 5, 4, 3, 3, 2, 1, 1, 1) index 5081895
formal cubic triples 45 root substitutions 72
E 6 matrix 54 roots 72 positive grades 20 1 transports 432 pairs 2520 active 720
twisted E6 fixed roots 24 fixed degree one 8
E 7 matrix 56 roots 126 positive grades 32 1 transports 882 pairs 7812 active 2016
E 8 matrix 248 roots 240 positive grades 56 1 transports 1920 pairs 28560 active 6720
negative controls rejected the missing E6 arrow and E8 quadratic step
~~~

Omitting a single arrow in the rank-six simple substitution changes the formal cubic. Omitting the quadratic jump in rank eight still passes the letter-square test, but fails simple reflection transport. The calculations at one corroborate the letter comparison and the fixed numbers. Over the four-element field the parameter law uses the two-path argument in [E6Matrices §1.1](../../HighRank/large/E6Matrices.md) for arbitrary scalars. Neither this test nor any field-point generation test replaces integral saturation.

## C6 · Point counts and divisors

~~~sh
python -B -X utf8 Work/T27/orbits.py
~~~

The script [orbits.py](orbits.py), SHA-256 6C68154B5907F820D6AFBF6E7CF6D6FEDFBA93C19251378A263BD8B6C625A4E1, also has no file input. It computes the grid candidates, the remaining widths, the divisibility and weight obstructions and the six-dimensional linear stabilizer index by integer arithmetic. It counts all 512 binary and all 512 Hermitian matrices, evaluating determinant and third polarization against independent row reduction. In the Hermitian calculation the field uses the ordered binary coordinates on $1,z$ with $z^2+z+1=0$. It counts all 32768 alternating six-by-six binary matrices, compares the 15-matching Pfaffian against rank and checks the contraction rank on each nonzero rank representative. At width twenty-eight it counts all spinors of one parity on five positions by the ranks of the ten insertion and deletion images. It also counts the lift forms with one singular and one nonsingular parameter directly. Transport to all parameters uses the block isometry proof of [CubicOrbit §1](../../HighRank/large/CubicOrbit.md).

For the final integer check the printed tuples are respectively the three rank counts, the three first-coordinate evaluation counts and the complete solution list in the order $(a,b,c,n,B)$ of the fiber calculations. The search uses the character bound to restrict $a$ by integer division once $b,c$ are fixed, with $a=1$ in the Hermitian branch by [TenOrbit §2](../../HighRank/large/TenOrbit.md). A further exact divisor test comes from counting marked incidences. Decreasing the first evaluation count by one in each row changes its answer in every case.

~~~text
proper rows [(6, 4, '+'), (6, 4, '-'), (8, 4, '+'), (8, 8, '+'), (8, 8, '-'), (10, 8, '+'), (12, 16, '+')]
grid, degree, orbit, weight and stabilizer checks passed
spin annihilator dimensions [(1, 63240), (5, 2295), (10, 1)]
det (49, 294, 168) (16, 144, 96) [(1, 0, 0, 1395, 512)]
Herm (21, 210, 280) (16, 80, 160) [(1, 0, 0, 891, 512)]
Pf (651, 18228, 13888) (256, 8960, 7168) [(1, 0, 0, 75735, 32768)]
Cay (139503, 69193488, 64884736) (65536, 34537472, 32505856) [(1, 0, 0, 277347807, 134217728)]
all four altered evaluation counts rejected
~~~

These checks use finite ranges, integer bit operations, list closure and row reduction. They are independent arithmetic corroboration for the ordinary derivations. No runtime claim or Python soundness assumption is part of the transfer.

## C7 · Half-spin fixed spaces

~~~sh
python -B -X utf8 Work/T27/spin.py
~~~

The script [spin.py](spin.py), SHA-256 20821C5F3D71A771AD1A7F0E48EF6B7A2BD59A829F82853ABEF35C1FF8CD814D, has no external input. It uses insertion and deletion on six positions, indexed by low-to-high bits, and a binary set of monomials for each spin vector. For each even natural rank, each linear norm restriction and each parity it computes fixed dimensions in the permutation basis and the product basis of [Fusion §3](Fusion.md). The two parity labels can switch when the difference space is a maximal singular space. The printed pairs give difference rank and the presence of a nonsingular difference. For every selected triple the program checks each basis position is in the image by binary reduction, and that all seven nonzero sums have Clifford annihilator dimension six. It verifies the two canonical matrix properties of preserving the norm and squaring to the identity. It also tests the fixed tensor cube for each of the 256 linear functionals on its eight coordinates and rejects two nonpure sums in the opposite parities.

~~~text
singular 2 0 permutation 8 False product 8 False
singular 2 1 permutation 8 False product 8 False
linear norm 2 0 permutation 16 False product 16 False
linear norm 2 1 permutation 16 False product 16 False
singular 4 0 permutation 12 False product 12 False
singular 4 1 permutation 12 False product 12 False
linear norm 4 0 permutation 16 False product 16 False
linear norm 4 1 permutation 16 False product 16 False
singular 6 0 permutation 12 False product 16 True
singular 6 1 permutation 16 True product 12 False
linear norm 6 0 permutation 16 True product 16 True
linear norm 6 1 permutation 16 True product 16 True
tensor cube functionals 256 opposite pairs 9 108
two nonpure pairs rejected
~~~

The positive tests use all vectors of each indicated three-space, all basis columns and all column pairs of the product actions. The transitivity and basis-extension arguments of Fusion §3 give the passage to arbitrary involutions. The tensor cube test also applies to width twenty-eight.
