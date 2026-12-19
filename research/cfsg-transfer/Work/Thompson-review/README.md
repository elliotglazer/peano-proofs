# Independent review of the Thompson presentation

**19 December 2026.** [Scope](PROJECT.md) · [Proof checks and working notes](Review.md) · [Standalone manuscript](../T11/Thompson.tex) · [Author's ledger](../T11/Checks.md)

**Disposition.** I found no unresolved mathematical objection to
T1–T9 at the reviewed digest. I recommend the eight-page manuscript
for the verification queue with the separate large replay attached.
The theorem concerns the marked group on the specified words. The
review makes no inference about a different presentation from an order
or a name. The separate extension on automorphisms and centralizers
in ThompsonLocal.tex is outside this review.

## Findings

|ID|Question and evidence|Resolution|
|---|---|---|
|R23.1|Do the printed signs, particularly the two commutators and the conjugations in block four, select the same marked problem as the verifier?|[§A](Review.md#a-the-marked-map) and the source checks below establish equality of all 39 words, preserving multiplicities.|
|R23.2|Is the product of orbit lengths in T1 valid for one group? Are the two odd Sylow claims proved directly?|[§B](Review.md#b-divisors-in-t1-and-the-odd-sylow-tests-in-t9) verifies the stabilizer containment, least common multiple and full matrix tests. The reviewer's discarded attempt to treat the second $Q$ as an involution is recorded there.|
|R23.3|Could an invalid normalization or reversal corrupt a forced slot?|[§C](Review.md#c-the-auxiliary-group-and-fixed-rules-in-t2t4) checks the relations and all normalized rules using a separate permutation construction. The nontrivial square of $u$ is essential.|
|R23.4|Does a completed table establish the claimed upper bound? Could a merge, a stored stabilizer or integer overflow make the sum too small?|[§D](Review.md#d-audit-of-the-live-coset-deductions) checks the invariant against the actual program. It includes two ordinary uncompressed upper bounds, integer bounds and a separate subspace consistency check. [§E](Review.md#e-the-exact-match) gives the arithmetic match.|
|R23.5|Do the six fixed generators, degree, suborbits and order factors suffice for simplicity?|[§F](Review.md#f-simplicity-and-a-short-alternative-to-the-ten-block-tests) checks each inference and supplies a short second proof of primitivity. No simplicity hypothesis on the subgroup $H$ is needed.|
|R23.6|Does the input direction silently require the test to presuppose simplicity? Is the output witness only a formal appeal to search?|[§G](Review.md#g-arithmetic-and-the-two-directions-of-t8) makes the generating-map argument valid even without presumed simplicity of the input. It distinguishes the single standard witness from the inductions on arbitrary supplied lists. This clarification can be appended to T8.|
|R23.7|Did the manuscript change during review?|The standalone TeX, proof source and underlying calculations remained byte-identical. The rendering program added an optional local extension during review. The standalone command was rerun against the new digest.|

## Computational record

Use Python 3.12.16 and Node v24.24.0 from the project directory
research/cfsg-transfer. All scripts use the standard libraries. The
following were run in this order.

~~~text
python -B -X utf8 Work/T11/thompson_article.py --verify
python -B -X utf8 Work/T11/simple.py
node Work/T11/th-cosets.mjs --small
node Work/Thompson-review/rules.mjs
node Work/Thompson-review/plain.mjs
python -B -X utf8 Work/Thompson-review/project.py
python -B -X utf8 Work/Thompson-review/matrices.py
~~~

The observed output follows.

~~~text
23 signed words 39 letters 300
23 binary orders 7 10 13 19 31, orbits 1024 59049
23 additional orbits 1000 7056 1512 61440 full divisor 90745943887872000
23 odd Sylows: 5 nonabelian exponent 5, 7 elementary rank 2
Thompson.tex matches the proof and signed data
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
W 504 columns 4 7 42 rules 1901 473 107
permutation products 254016 left coset factorizations 1512 subgroups 126 72 12
signed anchor choices 17052 deduplicated 1901 473 107
retained H 53 35 0 T 95 65 107
rejected missing square, invalid endpoint and wrong source
columns 10 words 14 labels 17065 merged 4969 closed index 12096
columns 14 words 27 labels 30756 merged 13284 closed index 17472
two low caps rejected, H order bound 634023936
H dimension 1 labels 158 [('equal', 3439), ('fix', 188), ('fresh', 157), ('input', 3777), ('map', 90), ('slot', 3777)]
H instances refuting an uncorrected reverse u step 0
T dimension 52 labels 209 [('equal', 17238), ('fix', 195), ('fresh', 208), ('input', 9383), ('map', 21), ('slot', 9383)]
T instances refuting an uncorrected reverse u step 2666
printed words 39 letters 300 orders 2 2 2 2 2 7 3 4
element orders 7 10 13 19 31 orbits 1024 59049 first divisor 16204632837120
orbits 1000 7056 1512 61440 divisor 90745943887872000
constraint rank 247 span rank 248 from H orbit and y powers 0 through 5
triple 36288 suborbits [(0, 1), (1, 216), (8, 1512), (13, 189), (20, 1512), (75, 6048), (123, 4536), (173, 378), (259, 56), (453, 1512), (857, 1512)]
transporter sedssess 0 -> 259 and 457 -> 1507 in suborbit 857
stabilizer paths 259 -> 457 c and 857 -> 1507 t
GL residues mod 49 21 22 46 18 30
Sylow checks passed at five and seven
~~~

* [matrices.py](matrices.py) imports no T11 code. It additionally
  changes the signs in two relations and perturbs the fixed vector
  in T1, requiring those tests to fail.
* [plain.mjs](plain.mjs) imports no T11 code. It starts with small
  failing caps before the two successful ordinary calculations.
* [rules.mjs](rules.mjs) reads the digest-checked T11 program and
  exposes its tables in memory for comparison with the independent
  permutation construction. Negative controls change a reverse
  coefficient, an endpoint and a source.
* [project.py](project.py) runs [events.mjs](events.mjs) using Node,
  checks every reported label consequence in the two specified
  ranges, and counts incorrect reverse steps for the proposed
  mutation $u^{-1}=u$. This test samples the large calculation and
  proves no global bound by itself.

The complete large calculation belongs to the author and lead
replays. I inspected its code, the actual [log](../T11/th-cosets.txt)
and the arithmetic, without repeating that whole execution. Its
command from the root of the same project directory is

~~~text
node Work/T11/th-cosets.mjs --small --large
~~~

The recorded last line is

~~~text
T rows 479664 lost 195210 nonfree 759 index bound 143127000 scans 18528206
~~~

The review uses ordinary faithful execution of Python, Node and the
host. No checkpoint or externally supplied coset table is used.

## Source comparison

I checked the following pinned Tau Ceti files at commit
8da081f38942c3b2b4930ac863f772106d6ef9d8. These supply data and word
conventions only.

|File and lines|Application|
|---|---|
|[Index.lean 746–753](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Index.lean#L746-L753)|Zero-based position 23 is Th.|
|[Presentation.lean 62–90](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Presentation.lean#L62-L90)|The selected declaration is the Thompson presentation.|
|[Thompson.lean 153–314](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Thompson.lean#L153-L314)|All eight generator numbers, six relator blocks, concatenation and actual record.|
|[Relator.lean 136–142](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/Presentation/Relator.lean#L136-L142) and [359–379](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/Presentation/Relator.lean#L359-L379)|Compiler, conjugation, equation and commutator on inverse arguments.|

I compared the recipe with G. Havas, L. H. Soicher and R. A. Wilson,
*A presentation for the Thompson sporadic simple group*, Groups and
Computation III, Ohio State University Mathematical Research Institute
Publications 8, de Gruyter, 2001, 193–200. The [Havas copy](https://staff.itee.uq.edu.au/havas/CDMC16.pdf#page=2)
and [Wilson copy](https://webspace.maths.qmul.ac.uk/r.a.wilson/pubs_files/Thpres2web.pdf#page=2),
Theorem 3.1 (1)–(6) and its conventions, agree with the signed recipe.
The index is also reported in the [calculation section](https://staff.itee.uq.edu.au/havas/CDMC16.pdf#page=6).
The publication record is in [Soicher's 2001 list](https://webspace.maths.qmul.ac.uk/l.h.soicher/pubs.html).
I did not inspect a publisher's final paginated copy. No published
presentation theorem or published coset calculation is a premise.

I checked the two trial pairs against R. A. Wilson, R. A. Parker and
J. N. Bray, [ATLAS of Finite Group Representations, Th, version 2](https://brauer.maths.qmul.ac.uk/Atlas/spor/Th/),
updated 3 June 2010. The order-1000 trial pair is under additional
information and the other is under maximal subgroups at the $7^2$
normalizer. The manuscript evaluates these words directly without
assuming their standard-generator interpretation or a subgroup
identification.

## SHA-256 record

Paths below start at research/cfsg-transfer. The pinned baseline
for the data is a353e318d13a88a08780c78c7e65853d8389bec6.
The initial standalone rendering program had digest
9712B009C28451EEF8308C325452696393739CD6AEF40CF8853D1F14BCF28EDE.
The final command above uses the later program shown below. The
review concerns the same TeX digest under both renderings.

~~~text
5FA688DBC613EC707A868E1EAC2103EDDF3404F27FA057C6E906AF57262EB594  ../../releases/cfsg-v2.0.0/cfsg.tex
741B2CB0F02A196CA4E26E5808790736F76DEDBD79FDDFCB6475AE77FC8F8050  HighRank/transfer/Fixed.md
49DEBA8CDF3EFDAAFBC7F5DA4C3053B41745C6AE8DBEAC0A8806197C4FB5D198  Shared/catalogue_data/words.json
72AD64167E7DF3AD8F18A97FF68EB1E2A273B9ED0FF9FED8BC01B1FD1C162A75  B7/data/sporadic.json
CBCB459EA21D52ABF86B66273669944DFC70D24445816F9D219DE9F137E977CD  B7/data/ThImages.txt
7A22368053739C8AA839E5807AB2EAECDBD8FAB8B784FCB5FA38DB011B4930A4  Work/T11/Thompson.tex
FA7B4D6A3EBDB7C7E54CF9563D6C8DDB7554A7FA3664984406D43A0982F6F5F9  Work/T11/Thompson.md
6298A21E1399A2ABFFAD70C5DF68666091A4D41EF2D18096EF5317D3FD1387E6  Work/T11/thompson_article.py
153EF7AACAAE5B51E8E7548E89B77230FF41999AF436737887F3ABF3325A4A31  Work/T11/article.py
0230A7FFA32F4B8D7CB83DB1BC02E4DF7F8DC5A133793AFB218DEF52E2BA4092  Work/T11/check.py
C3B548B3767ECBEAC9621A4EA0350F02C7106C09620668E90AEDBAD105879628  Work/T11/simple.py
EA0E93B2ADE4BFF6D7631408C54191C5F5793CE8B8FB2A7BC73C1424A24D2342  Work/T11/th-cosets.mjs
C278C8004AA605FFD49E894728858820B58F548BF4BB7CDC1B5B59E3F402E790  Work/T11/th-cosets.txt
B0C48D2A92F83C442A8A2FA4758C0C570B634919AA55F83412B2C858F22B785A  Work/T11/Checks.md
61F0CDF28E3E9B9479465FF6EFD2C40A6D89CDCCEDD5311F3561547E93234005  Work/Thompson-review/PROJECT.md
566B727950C9ED9217FD7340B3EFCA2697DF20447112A4CE06A255EB8956ACD8  Work/Thompson-review/Review.md
8A1326BBD8B08597F0BED2AC900D19F353631A88B5994080106B111149081E3D  Work/Thompson-review/matrices.py
DBEDC72B6D67B7D3D3E632BE84B2EEE884B2725581D09F7C4D36EE71835AFD14  Work/Thompson-review/plain.mjs
2410DA117B365416A416E67E679198335876CAB5540F0FB31F724518C06D1472  Work/Thompson-review/rules.mjs
DEACC901461EB2A8AE5E8D4FBEC86E0FDD456ED0A809F378AFE67002F9606748  Work/Thompson-review/events.mjs
EC063E4D34A9F1B247B63E9A8D9562BBBE3DA7504CAB4C25A124C9FE08530B1E  Work/Thompson-review/project.py
~~~
