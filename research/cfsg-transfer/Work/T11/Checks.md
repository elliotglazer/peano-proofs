# T11 replay and sources

The manuscript references [D1–D6](Diagrams.md), [O1–O6](Orders.md) and [T1–T9](Thompson.md) are local to this directory. Inputs already in the project are pinned to revision `a353e318d13a88a08780c78c7e65853d8389bec6`. The code here has no nonstandard runtime dependencies.

## Reproduction

Run from `research/cfsg-transfer` with Python 3.12.16 and Node v24.24.0. The order of the first three commands determines the order of the corresponding output below. In the one-line module command, use quotation appropriate to the shell.

~~~text
python -B -X utf8 HighRank/projective/diagram_words.py
node Work/T11/subdiagram.mjs
node --input-type=module -e "import {fi23Action} from './Work/T11/subdiagram.mjs';const a=fi23Action();console.log(a.length,a[0].length,a[9][0])"
python -B -X utf8 Work/T11/check.py
node Work/T11/paired.mjs
~~~

Observed versions and output through [check.py](check.py) were

~~~text
v24.24.0
Python 3.12.16
19 Fi23 10 57 371
20 Fi24Prime 11 136 1076
24 B 11 69 478
25 M 12 80 463
4089470473293004800
1255205709190661721292800
4154781481226426191177580544000000
808017424794512875886459904961710757005754368000000000
Y432 map 19 abcdefghij dcbdefdhi dcbdefdhi
Y432 map 24 hgfedcbija efgedceij edcefgeij
Y432 map 25 hgfabcdjke afgabcajk abcafgajk
abcdefghij j 236886 205215 31671
abcdefghi g 119750 91590 28160
abcdefhi a 12483 11755 728
bcdefhi i 1562 1319 243
bcdefh h 72 0 72
bcdef f 6 0 6
bcde e 5 0 5
bcd d 4 0 4
bc c 3 0 3
b b 2 0 2
Y432 upper 8178940946586009600
10 31671 1
23 signed blocks 14 6 7 7 1 4 letters 300
24 f213 edcfghi
24 f312 edcfijk
25 f312 ajklbcf
19 4089470473293004800 B 122070000 candidates 7 9 17 23 25
20 1255205709190661721292800 B 6920642400 candidates 7 9 17 23 25 49
23 90745943887872000 B 6920642400 candidates 7 9 25 31 49
24 4154781481226426191177580544000000 B 6920642400 candidates 7 9 17 23 25 31 47 49
25 808017424794512875886459904961710757005754368000000000 B 11649042546960 candidates 7 9 17 23 25 31 41 47 49 71 81 169
PSp6(5) 228501000000000 PSp10(5) 133004733151172695312500000000000000000 31 excluded
23 binary orders 7 10 13 19 31, orbits 1024 59049
23 additional orbits 1000 7056 1512 61440 full divisor 90745943887872000
23 odd Sylows: 5 nonabelian exponent 5, 7 elementary rank 2
23 sieve 16204632837120 54 closest r 433 ratio 172860480 81183170
PASS
~~~

The [paired replay](paired.mjs) checks the digest of [the original program](../../HighRank/projective/diagram_action.mjs), runs its entire source after resolving the single relative input path against that file and adds a check of the three suborbits. The original program was also run separately. Its output is the following block through the image orders. The extra orbit calculation adds the last line.

~~~text
allocated, merged, action 307881 945 306936
Fi23 57 literal relators
Fi24Prime 136 literal relators
all stabilizer edges pass 8 1 2
all stabilizer edges pass 7 4 3
all stabilizer edges pass 6 7 8
all stabilizer edges pass 5 7 3
all stabilizer edges pass 4 7 35
all stabilizer edges pass 3 7 288
all stabilizer edges pass 2 7 3159
all stabilizer edges pass 1 7 28160
all stabilizer edges pass 0 10 31671
images of 19,20 4089470473293004800 1255205709190661721292800
F suborbits at 0,8,3 1 31671 275264
~~~

For the additional position-23 tests the commands from the same directory are

~~~text
python -B -X utf8 Work/T11/simple.py
node Work/T11/th-cosets.mjs --small
~~~

Their observed output was

~~~text
constraint rank, cyclic span 247 248
degree, stabilizer orbit 17472 36288
representatives 0 1 8 13 20 75 123 173 259 453 857
sizes 1 216 1512 189 1512 6048 4536 378 56 1512 1512
forced classes 17472 17472 17472 17472 17472 17472 17472 17472 17472 17472
Sylow automorphism test 5
negative controls passed 5
W 504 columns 4 7 42 rules 1901 473 107
five-letter rows 17068 lost 4972 order bound 12096
H rows 158 lost 90 nonfree 50 index bound 17472 scans 1334
~~~

The complete T5 command is

~~~text
node Work/T11/th-cosets.mjs --small --large
~~~

The [full deterministic output](th-cosets.txt) ends with

~~~text
T rows 479664 lost 195210 nonfree 759 index bound 143127000 scans 18528206
~~~

This run started at the root. A prior exploration was interrupted before the large calculation finished and contributed no state to the proof. During the successful run the optional `--checkpoint=FILE` wrote scratch snapshots between rows. No snapshot was read. Omit that option for an ordinary replay and never use `--resume` for verification. The snapshots play no role in the proof or the released data. The largest table is bounded by $1200001\cdot53$ signed four-byte slots.

## Article

[article.py](article.py) renders the proof notes to [T11.tex](T11.tex). To check the archived TeX run the first command below. The optional `--write` flag instead regenerates the article after editing the proofs. For the second command substitute an existing scratch directory for OUT.

~~~text
python -B -X utf8 Work/T11/article.py
tectonic --untrusted --only-cached --outdir OUT --keep-logs --keep-intermediates Work/T11/T11.tex
~~~

The first command prints `T11.tex matches the three proof files`. Tectonic 0.17.0+20260731 produced 15 pages. The host reported a missing default Fontconfig configuration, but the cached fonts loaded and the final TeX log had no missing characters or overfull boxes. The proof files and TeX are the versioned inputs. Auxiliary typesetting files are excluded.

## Independent position-23 papers and local checks

Use [thompson_article.py](thompson_article.py) without other positions' tests. It shares the text renderer from [article.py](article.py). Only [Thompson.md](Thompson.md) and the signed data are used in the first article. The extended version adds [Local23.md](Local23.md). Use the same Tectonic command on either TeX file. The archived versions give eight and fourteen pages respectively. Substitute `--write` for `--verify` to regenerate either source.

~~~text
python -B -X utf8 Work/T11/thompson_article.py --verify
python -B -X utf8 Work/T11/thompson_article.py --local --verify
python -B -X utf8 Work/T11/simple.py
node Work/T11/th-cosets.mjs --small --large
python -B -X utf8 Work/T11/local23.py
~~~

The first two commands gave the same first four lines and the respective matching line below. The next two outputs are the small-action and full index records above. Only the last command is specific to L1–L8.

~~~text
23 signed words 39 letters 300
23 binary orders 7 10 13 19 31, orbits 1024 59049
23 additional orbits 1000 7056 1512 61440 full divisor 90745943887872000
23 odd Sylows: 5 nonabelian exponent 5, 7 elementary rank 2
Thompson.tex matches the proof and signed data
ThompsonLocal.tex matches the proof and signed data
~~~

The [local replay](local23.py) gave

~~~text
commutator masks 0 1 1 2 12 9 44 54
j action 2 1 8 4 64 128 16 32
k action 4 1 16 32 107 409 42 376
quotient, orbits, stabilizer fixed, order-nine fixed 181440 135 120 2 1 4
cyclic basis, constraint rank 248 245
H colors, fixed vertices, tuple orbit, survivors 2841 4251 14154 36288 6
involutory lifts, four and two transpositions 32 0
fusion order, colors, singletons, rank, centralizer 19 248 240 8 1
fusion order, colors, singletons, rank, centralizer 19 256 256 8 1
PASS
~~~

## What is checked

* **S1.** [diagram_words.py](../../HighRank/projective/diagram_words.py) reconstructs the literal lists on four diagrams with signs and multiplicities, checking both SHA-256 and the Git blob of the shared data. A changed sign and truncated lists must fail. [check.py](check.py) independently compares the exact 39 words for 23, checks the commuting moves from Ivanov's ninth powers, and tests all five numerical factorizations. The data connection to the pinned [Tau Ceti selector](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Presentation.lean) is recorded by [T29](../T29/sources.py) with [the 29 source objects](../T29/tau-objects.txt). The signed list accepted as data is exactly [words.json](../../Shared/catalogue_data/words.json).
* **S2.** D2–D4 justify the coset, action and stabilizer checks in [paired.mjs](paired.mjs) and [subdiagram.mjs](subdiagram.mjs). Negative controls require rejection of a changed data file, a small row cap, a nonpermutation, a false one-letter relation, a repeated subdiagram vertex and a changed edge. The direct product decomposition is inferred from the proved upper and lower bounds and the generator map. No coset software library or abstract group-order oracle enters these checks.
* **S3.** [check.py](check.py) reads the 1984 lines of [ThImages](../../B7/data/ThImages.txt) as eight successive groups of 248 rows. Column $4j+k$ of a row is bit $k$ of its hexadecimal digit $j$, starting at zero, $0\le k<4$. A product of a row by a matrix is the exclusive-or of the selected rows of the latter. The program groups consecutive sets of eight rows, enumerates their 256 sums in bit order and uses the 31 bytes of the input row to select entries. Elimination on the augmented binary matrix gives inverses checked on both sides. Read each signed letter $2j$ as matrix $A_j$ and $2j+1$ as its inverse. A singular matrix and a false relation are rejected.
* **S4.** Use the three lists at the key **Th** of [sporadic.json](../../B7/data/sporadic.json). The first two words under **std** use signed one-based indices $\pm1,\ldots,\pm8$ and give $g,h$. The next pair under **w** uses $a,b$ for $g,h$ and gives $c,d$. The ten words under **p** use these last two values, and the first basis row has orbit 59049 under them. With $X=gh$ and $Y=gh^2$, the five order tests of O5 use $A_5,XY,X^4YX^3Y,X$ and the word 532171364764043 in zero-based subscripts. Powers through each tested order are compared to the identity. A wrong order is rejected.
* **S5.** Set $z=A_0$. For the zero-based words 460152557137300413, 101274460615527236 and 030610515231612164 use respectively $e=3,3,2$. For each word $w$ take $(zw^{-1}zw)^e$, checking order $2e$ before powering. Under the resulting three matrices and $z$ the first basis row has orbit 1024. The program rejects growth past the target or early closure, and an artificially small target is rejected. The five order tests and two orbits reproduce [45 §7](../../HighRank/projective/45-orders.md). The additional four orbits in T1 give the full lower divisor. The factor and congruence loops use Python integers and explicit trial division.
* **S6.** The two large published-presentation orders at O2 use the actual subdiagram index ratios and specified quotients from the source. Multiplication alone does not identify a presentation. The 23 line of the arithmetic output first tests a candidate number, independently of the direct lower and upper computations. The separate smaller-divisor test for 23 uses every permitted $r\le497$.
* **S7.** [th-cosets.mjs](th-cosets.mjs) uses the same signed digest, the eight-letter row in T1 and only relations justified in T2–T4. The five-letter calculation uses all fourteen supported relators and their cyclic shifts in both directions. In the compressed calculation the displayed rule counts are for all three anchors before filtering. For the bound on $[H:H_0]$, omit all rules with $u$ or $u^{-1}$ in the source. For $[T:H]$, retain every rule with anchor $u$ and only sources of length less than 20 for anchors $d,e$. Replacing the one long relator using T4 precedes this test. Deduplicate the normalized rules and stably order them by increasing number of external steps. The optional flag `--rules` prints the pre-filter counts by source, with capitals denoting inverses. Identifications are processed before newly installed edges, using the most recent entry of the respective stack first. A final scan checks completeness and reverse steps including the recorded stabilizer correction. The small replay rejects deliberately insufficient caps at both stages. T4 is an upper-bound argument by valid deductions. The independent lower bound comes from binary matrices, with no coset program involved.
* **S8.** [simple.py](simple.py) uses exactly the matrix reader and row action in S3. For the fixed-space check, reduce the columns of all six differences from the identity over $\mathbf F_2$ in one basis. For the orbit span use images of independent rows, again eliminating by highest occupied bit. Queue order, representatives, triple and the equivalence-closure test are in T6. T7 uses only the five small integer products specified there. Negative controls reject the zero fixed row, a span using only seven generators, truncation after five points, the shorter tuple $(1,857)$ and an identification of zero with itself as a putative proof of primitivity.
* **S9.** For T9 the first pair word is $PQ$ and the second is $PQPQ^2PQ^2PQ^3$. The powers, conjugations, commutator and all seven inequalities use the whole binary matrices. In each case changing the second generator of the proposed Sylow subgroup to its first generator is rejected. The words were found by short trials inside the two candidate subgroups from T1.
* **S10.** The independent paper comparison expands the six Havas–Soicher–Wilson blocks, compares both signed input files, and decodes the typeset list back to the same 39 words before checking binary evaluations. The standard trial words for [L2](Local23.md) come from the [ATLAS Th pair ThG1-max3W1](https://brauer.maths.qmul.ac.uk/Atlas/spor/Th/words/ThG1-max3W1), metadata as in R6. The program evaluates the displayed formulae directly. No downloaded program or assertion about the subgroup is used.
* **S11.** L2–L7 specify the local computations. In L3 the paired queue rejects an attempted zero map in place of the second linear generator. In L4 the dual action is by the transpose inverse on bit rows. The transported labeling uses the actual first-discovery word, applied in reverse order when precomposing an array of labels. In L5 only the two constraints on the last basis row are required. In L7 classification by equal lists at each step can use any common integer numbering. The identity in place of the distinguishing involution is rejected. The second L7 count includes the zero vector among singleton labels, as does the first.

The programs use exact integer arithmetic. All JavaScript row and slot numbers fit in signed 32 bits, all other ordinary counters used in checks are below $2^{53}$, and large diagram orders use BigInt. The Python checks use no floating-point operations. These are finite computations in an ordinary proof. The software and hardware are trusted for the reported executions, without a formal verification of the runtimes.

## Source and findings ledger

|ID|Input, issue and resolution|Consumer|
|---|---|---|
|R1|The [v2 certificate](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L573) uses three lists and arbitrary finite derivations. Checked against [F1–F3](../../HighRank/transfer/Fixed.md) and [Part I, Chapter 1](../../OddOrder/01-arithmetic.tex). The variable part of D6 is induction on supplied lists. Fixed positive transition witnesses are justified by actual presentation equality where claimed.|D6, O2, O4, O5|
|R2|[48](../../HighRank/projective/48-diagrams.md) at the baseline ends after §3 although it mentions later sections. D3–D5 are new proofs. No missing text is taken as an input. In particular a change of spider arm order needs the reversal and conjugation, and an odd letter in the subdiagram needs the central correction.|D3–D5, [T10 C2](../T10/Covers.md)|
|R3|Ivanov (1999), [final journal text and stated locations](Orders.md#o2-the-large-diagrams). Checked the article, p. 414 index table and pp. 429–431 quotients. An early text extraction suggested 433 rather than 443 on the last line of p. 430. Rechecking the journal PDF text shows 443 there. The displayed global quotient on p. 431 is unambiguous. No applicable correction was located in the journal record or a title and erratum search.|O2, O3, O6|
|R4|G. Havas, L. H. Soicher and R. A. Wilson, *A presentation for the Thompson sporadic simple group*, in W. M. Kantor and Á. Seress, eds., *Groups and Computation III*, Ohio State University Mathematical Research Institute Publications 8, de Gruyter (2001), pp. 193–200. [Havas copy](https://staff.itee.uq.edu.au/havas/CDMC16.pdf) and [Wilson copy](https://webspace.maths.qmul.ac.uk/r.a.wilson/pubs_files/Thpres2web.pdf), Theorem 3.1, clauses (1)–(6), proof and §5, author pagination 1–8. Publication details checked against [Wilson no. 64](https://webspace.maths.qmul.ac.uk/r.a.wilson/publications.html). Printed pagination not inspected. Used for the recipe and index targets only. No assumption of the correctness of a published computation or of the structure of maximal subgroups enters the direct proofs.|S1, T1–T5|
|R5|The two similar conjugations in Havas–Soicher–Wilson (4) were initially confused in the local test. The literal comparison rejected $(deu^d)^2$. The correct relator is $(ded^u)^2$ and the wrong substitution is now a negative control. Throughout, $[x,y]=x^{-1}y^{-1}xy$ and $x^y=y^{-1}xy$ in this recipe. The row has 39 relators of total length 300.|S1, T3–T4|
|R6|[ATLAS of Finite Group Representations, Th v2](https://brauer.maths.qmul.ac.uk/Atlas/spor/Th/), R. A. Wilson, R. A. Parker, J. N. Bray, page last updated 3 June 2010, words for the displayed order-1000 subgroup and $7^2$ normalizer. Used as trial words evaluated directly as in T1. The site's order, subgroup and generation claims play no role.|T1|
|R7|[SingleDisplacement §4](../../HighRank/outer/SingleDisplacement.md), [OddBinary §1](../../HighRank/outer/OddBinary.md) and [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md) give the dimension hypotheses and orders in O6. The chief-series argument uses the project's odd-order theorem under the same hypotheses. The elementary GL divisibility calculation avoids a further representation theorem.|O6|
|R8|The first small-diagram exploration with a 100000-row cap stopped before completion. Raising the bound to 236886 gives the displayed terminating calculation. The extra spider used to construct the row-20 image is not justified by this test alone.|D2, D4|
|R9|The one-extra-spider issue at 20 was solved separately by [T10 E1–E7](../T10/EvenPresentation.md). Checked the alternating signed rewrite, the upper bound by the ninth power alone, the integral and ternary reflection calculations and the even subgroup comparison against D2–D4. Replayed [even.mjs](../T10/even.mjs), including its six negative controls. The independent proof of the input comparison above has no reliance on this additional proof.|D6, row-20 output|
|R10|Rank or subdegree counts alone did not prove primitivity at 23. The $17472$-orbit spans only 52 binary dimensions and the stabilizer subdegrees permit proper candidate block sizes 273 and 624. Direct ordered-triple and equivalence-closure checks prove faithful primitive action. The full eight-generator orbit span, a separate calculation, proves trivial center.|T6–T7|
|R11|For the large enumeration the inference tested is an upper bound. A completed arbitrary action would prove a lower bound on the index. T4 maintains actual coset labels throughout, allowing an upper bound by counting offsets. A separate T14 review of T2–T4 checked the affine product convention, the shortened relator, $q^2$ for reverse steps, twists, stabilizer transport and storage bounds against the signed words and program. The T5 execution and the T7 argument are checked here by the author.|T2–T7|
|R12|The commutator symbol in the Havas–Soicher–Wilson recipe expands to $x^{-1}y^{-1}xy$. This differs from the catalogue compiler's expansion of a formal commutator token on $x,y$. The checks use the actual signed list throughout. In T4 the letters following $(us)^3$ are four copies of $s^{-1}u^{-1}su$, the inverse of the indicated $[u,s]$.|T3–T4, T9|
|R13|The standard finite-group inputs are Lagrange, orbit-stabilizer, conjugacy of Sylow subgroups, the isomorphism theorems and the identification of blocks with invariant equivalences. D2–D5 and T2–T7 give the additional stabilizer, coset, block and normal-subgroup arguments. O3–O6 use finite-field arithmetic, splitting of polynomials over finite extensions, cyclicity of finite-field multiplicative groups, Gaussian elimination and simultaneous diagonalization of commuting semisimple operators. O4 supplies the section-kernel and reciprocal-eigenvalue arguments. All fixed uses are on finite data by F1. The variable transfers use F2–F3 as specified in R1.|D1–D6, O3–O6, T1–T9|
|R14|For the centralizer at 23, row counts alone on the paired degree-17472 action gave no singleton labels in the first trials. Refining by neighbors of each count at the chosen conjugate leaves two singleton labels and a bound of six on its stabilizer. This establishes only the small residual index of L4. The core, normalizer and commuting endomorphism calculations in L5 are essential for equality. For the generation test a color stabilizer bound on the quotient alone would still leave the full extraspecial kernel. Testing all 512 lifts removes it.|L1–L8, T16|

## Input and program SHA-256

~~~text
5FA688DBC613EC707A868E1EAC2103EDDF3404F27FA057C6E906AF57262EB594  releases/cfsg-v2.0.0/cfsg.tex
49DEBA8CDF3EFDAAFBC7F5DA4C3053B41745C6AE8DBEAC0A8806197C4FB5D198  Shared/catalogue_data/words.json
72AD64167E7DF3AD8F18A97FF68EB1E2A273B9ED0FF9FED8BC01B1FD1C162A75  B7/data/sporadic.json
CBCB459EA21D52ABF86B66273669944DFC70D24445816F9D219DE9F137E977CD  B7/data/ThImages.txt
B8A4240BA3715BC4D92C4C4ED129871C785B96BE749676ABC270D6395F5FEB88  HighRank/projective/diagram_action.mjs
121F989B27429B3561A31DA5DEA2BB2EF590ED546DF09D5FC67F22497E7B7684  HighRank/projective/diagram_words.py
FB261A16CE7E62E6A588CCBD7C940DDDA2863BB8332EB409C58867A78218A736  Work/T11/subdiagram.mjs
C1D4E0C915B17C54556E3FEFEC4777B1090E370CAF484F803006908CBC40E6E3  Work/T11/paired.mjs
0230A7FFA32F4B8D7CB83DB1BC02E4DF7F8DC5A133793AFB218DEF52E2BA4092  Work/T11/check.py
EA0E93B2ADE4BFF6D7631408C54191C5F5793CE8B8FB2A7BC73C1424A24D2342  Work/T11/th-cosets.mjs
C3B548B3767ECBEAC9621A4EA0350F02C7106C09620668E90AEDBAD105879628  Work/T11/simple.py
C278C8004AA605FFD49E894728858820B58F548BF4BB7CDC1B5B59E3F402E790  Work/T11/th-cosets.txt
153EF7AACAAE5B51E8E7548E89B77230FF41999AF436737887F3ABF3325A4A31  Work/T11/article.py
FB5E20685C4F71A6B16512174E58C4BFFDA1EDCEDD0569FE0658D14D9583C165  Work/T11/T11.tex
6298A21E1399A2ABFFAD70C5DF68666091A4D41EF2D18096EF5317D3FD1387E6  Work/T11/thompson_article.py
7A22368053739C8AA839E5807AB2EAECDBD8FAB8B784FCB5FA38DB011B4930A4  Work/T11/Thompson.tex
A7F9C13EB812E8C36991853FB657E1C67F2208F6F0BA14CCF7AEC438DBDA80B3  Work/T11/ThompsonLocal.tex
BEDF4BEC7CF231C86664DF7E9E1DC98E192C90B3341E0FD8867142F4D3524FDB  Work/T11/local23.py
~~~
