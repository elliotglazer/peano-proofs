# Replaying the finite checks

## Current edition

The [public replay](public/replay.md) specifies which inputs, mathematical checks, outputs and negative controls can be reproduced from this checkout. Its [manifest](public/evidence.json) binds the current edition. The native prime-gap computation and optional typesetting require their own tools.

The [uniform abc checks](../research/abc-isigma1/CHECKS.md) cover the weighted count, variable degrees, improved contact estimate, tower height, price gap and finite maximum. The [checker](../research/abc-isigma1/check.py) verifies the [rational output](../research/abc-isigma1/constants.txt), nine arithmetic controls, restoration of two TeX drafts and rejection of an altered replacement. Its separate `--pdf` mode checks all 34 pages and 175 link annotations.

The [Part VI calculations](../research/cfsg-abelian/COMPUTATIONS.md) cover signed divisors, the Janko matrices and cosets, the small Ree exponent and the model calculations. The [driver](../research/cfsg-abelian/check.py) accepts `--full` for numerical reproduction and `--pdf` for the printed edition. See [the signed derivation generator](../research/cfsg-transfer/Work/T04/J1.md) for the distinction between compressed verification and expanded lists.

The [checks for the Σ₁ induction papers](public/transfer/checks.md) include eleven output comparisons, a reconstruction of three versions of the classification paper and comparisons with the source inventories. The same page describes the separate typesetting and source checks.

~~~sh
python -E -B -X utf8 scripts/protocol_a.py --hashes
python -E -B -X utf8 scripts/protocol_a.py
~~~

## HN-44 · Exponential unit-distance bounds

Run the [article check](../research/hn-exponential/check.py) and the [supplementary checks](../research/hn-exponential/review/replay.py) from the root with the commands below. The [inventory](../research/hn-exponential/VERIFICATION.md#computations) explains why the two enclosures cover the continuum for the twenty rational inputs. The [reviews](../research/hn-exponential/review/README.md) identify seven further programs and the limits of each calculation. The high-dimensional lower bound is analytic. These tests also exercise the finite specifications and reject disabling assertions.

~~~sh
python -E -B -X utf8 research/hn-exponential/check.py
python -E -B -X utf8 research/hn-exponential/review/replay.py
~~~

## Previous author checks

The following records give the original invocations and outputs. Their hashes refer to the earlier bytes. Some refer to a versioned checkout or archive that is outside this edition.

**R43-K1 · v1.39.0.** Use the [tagged files](public/revisions.md#edition-v1-39-0) with Python 3.11 or later, assertions on and LF source bytes.

~~~sh
python3 -E -B -X utf8 scripts/protocol_a.py --hashes
python3 -E -B -X utf8 scripts/protocol_a.py
~~~

The [current evidence](evidence/v1.39.0.json) binds the files and the outputs of four commands. They check coverage, reconstruct the LaTeX, test the finite examples, and replay the 16 affected earlier computations on recovered inputs. The [print and replay record](r43/README.md) gives the optional full historical run and the separate PDF comparison. These checks exercise the constructions. The proof of the bound in [§§86–90](../releases/v1.39.0/density.pdf#page=411) uses no computed maximum, search outcome or numerical oracle.

### The v1.35.0 comparison

**R39-K1 · v1.35.0.** With a clean [tagged tree](public/revisions.md#edition-v1-35-0), Python 3.11 or later and assertions enabled, run

~~~sh
python3 -B -E -X utf8 scripts/protocol_a.py --hashes
python3 -B -E -X utf8 scripts/protocol_a.py
~~~

The [evidence](evidence/v1.35.0.json) records 192 commands. The [R39 guide](r39/README.md) explains the historical checks, three article assemblies, print comparisons and finite diagnostics. The proofs of the general statements are in the articles.

## Earlier editions

**R38-K1 · v1.34.0.** With a clean [tagged tree](public/revisions.md#edition-v1-34-0), Python 3.11 or later and assertions enabled, run

~~~sh
python3 -B -E -X utf8 scripts/protocol_a.py --hashes
python3 -B -E -X utf8 scripts/protocol_a.py
~~~

The [evidence](evidence/v1.34.0.json) records 190 commands. The [R38 reproduction guide](r38/README.md) explains the earlier records, article assemblies, print comparison and diagnostics. The universal results use the proofs in the paper.

**R37-K1 · v1.33.0.** With a clean [tagged tree](public/revisions.md#edition-v1-33-0), Python 3.11 or later and assertions enabled, run

~~~sh
python3 -B -E -X utf8 scripts/protocol_a.py --hashes
python3 -B -E -X utf8 scripts/protocol_a.py
~~~

The [evidence](evidence/v1.33.0.json) records 188 commands. The [R37 reproduction guide](r37/README.md) specifies the earlier records, two complete assemblies, print comparison and finite tests. The tests check special instances, with universal conclusions argued in the paper.

**R36-K1 · v1.32.0.** With a clean [tagged tree](public/revisions.md#edition-v1-32-0), Python 3.11 or later and assertions enabled, run

~~~sh
python3 -B -E -X utf8 scripts/protocol_a.py --hashes
python3 -B -E -X utf8 scripts/protocol_a.py
~~~

The [evidence](evidence/v1.32.0.json) records 186 commands. The [R36 reproduction guide](r36/README.md) specifies the earlier records, paper assembly, print comparison and finite tests. The tests check special instances, with the universal conclusions argued in the paper.

**R35-K1 · v1.31.0.** With a clean [tagged tree](public/revisions.md#edition-v1-31-0), Python 3.11 or later and assertions enabled, run

~~~sh
python3 -B -E -X utf8 scripts/protocol_a.py --hashes
python3 -B -E -X utf8 scripts/protocol_a.py
~~~

The [evidence](evidence/v1.31.0.json) records 184 commands. The [R35 reproduction guide](r35/README.md) specifies the bindings of older drafts, reassembly of the four-fillings article and the finite diagnostics. No experimental computation supplies a universal step of this argument.

**R34-K1 · v1.30.0.** With a clean [tagged tree](public/revisions.md#edition-v1-30-0), Python 3.11 or later and assertions enabled, run

~~~sh
python3 -B -E -X utf8 scripts/protocol_a.py --hashes
python3 -B -E -X utf8 scripts/protocol_a.py
~~~

The [evidence](evidence/v1.30.0.json) includes 182 commands, the R33 inventory on its own inputs, exact reassembly of both square articles and 28 finite runs. For the optional print and Node comparisons and the boundary of the diagnostic claims see [R34 reproduction](r34/README.md).

**R33-K1 · v1.29.0.** From a clean [tagged tree](public/revisions.md#edition-v1-29-0) use Python 3.11 or later with assertions enabled and the standard library. The recorded interpreter is CPython 3.12.14.

~~~sh
python3 -B -E -X utf8 scripts/protocol_a.py --hashes
python3 -B -E -X utf8 scripts/protocol_a.py
~~~

The [evidence](evidence/v1.29.0.json) binds 180 commands, including the earlier computations, the prior inventory on its own inputs, exact PL assembly and additional diagnostic replays. See [R33 reproduction and limits](r33/README.md) for the separate print comparison, controls and the distinction between diagnostic checks and mathematical proof.

**R32-K1 · v1.28.0.** Use a clean [tagged tree](public/revisions.md#edition-v1-28-0) and Python 3.11 or later with assertions enabled. Use the current tree for the current version. Use each earlier tagged tree for its own instructions.

~~~sh
python3 -B -E -X utf8 scripts/protocol_a.py --hashes
python3 -B -E -X utf8 scripts/protocol_a.py
~~~

The [record](evidence/v1.28.0.json) binds the working notes, inputs, scripts, all eleven new article pairs and 178 checks. The [reproduction guide](r32/README.md#r32-k-reproduction-and-inspection) separates the arithmetic verification from the historical, printing and source comparisons. It includes the [ordered-square pilot](r32/README.md#hj-32-ordered-binary-squares). The [per-tag supplement](r32/history/README.md) gives the results of rerunning each of the 33 earlier tags in isolation. The old records remain in force only at their own revisions.

**R31-K1 · v1.27.0.** Use a clean [tagged tree](public/revisions.md#edition-v1-27-0), Python 3.11 or later and assertions enabled.

~~~sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
~~~

The [driver](../scripts/protocol_a.py) checks the [files and results](evidence/v1.27.0.json) and runs 171 commands. [Coverage](../scripts/check_coverage.py) checks the papers and research documents. The [prior replay](../scripts/check_previous_height.py) restores R30 and checks the coverage and three articles at that revision. The [new assembly](../research/pl4/combine.py) and [article checker](../scripts/check_pl4.py) cover the manuscript, versioned notes, source references and [recorded diagnostics](pl4/reproduction.md). The [mathematical argument](pl4.md) uses no sampled computation as a premise.

**R30-K1 · v1.26.0.** In a clean [tagged tree](public/revisions.md#edition-v1-26-0) run with Python 3.11 or later and assertions enabled.

~~~sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
~~~

The [driver](../scripts/protocol_a.py) checks the [files and results](evidence/v1.26.0.json) and runs 169 commands. [Coverage](../scripts/check_coverage.py) checks all registered papers and research documents. The [prior replay](../scripts/check_previous_abc.py) restores earlier inputs and reruns the previous edition checks. Three assemblies, seven sets of diagnostic examples and [the article check](../scripts/check_height_articles.py) complete the new checks. See [reproduction](height-articles/reproduction.md) for controls, source comparisons and limitations. The arguments in [the mathematical inventory](height-articles.md) do not depend on examples or rendered output.

**R29-K1 · v1.25.0.** In a clean [tagged tree](public/revisions.md#edition-v1-25-0) run with Python 3.11 or later and assertions enabled.

~~~sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
~~~

The [driver](../scripts/protocol_a.py) binds the [files and results](evidence/v1.25.0.json) and runs 158 fixed commands. [Coverage](../scripts/check_coverage.py) verifies all 66 article pairs and the register of 253 research documents with two working notes separate. The [R28 replay](../scripts/check_previous_erh.py) checks its two end computations in the original 1,018-file tree. The rational abc additions exercise the algebra on finite samples, check the assembly and verify the [article record](abc/reproduction.md). The proof uses no software computation as a mathematical premise.

## v1.24.0

**R28-K1 · v1.24.0.** From a fresh [tagged tree](public/revisions.md#edition-v1-24-0) with Python 3.11 or later and assertions enabled, run

~~~sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
~~~

The [driver](../scripts/protocol_a.py) binds the [files and results](evidence/v1.24.0.json) and runs 155 fixed commands. [Coverage](../scripts/check_coverage.py) verifies all 65 article pairs and the register of 227 research documents with two additional notes outside the claims. A [separate replay](../scripts/check_previous_schanuel.py) checks the two R27 end computations in their original 747-file tree. The ERH additions check the working paper's own files, eight diagnostic programs and the assembled record. See the [ERH guide](erh/reproduction.md) for the commands, altered inputs, full external file comparison, clean build and limits. No software computation is a premise of the ERH theorem.

## v1.23.0

**R27-K1 · v1.23.0.** In a fresh [checkout](public/revisions.md#edition-v1-23-0), using Python 3.11 or later with assertions enabled, run

~~~sh
python3 -B -X utf8 scripts/protocol_a.py --hashes
python3 -B -X utf8 scripts/protocol_a.py
~~~

The [driver](../scripts/protocol_a.py) checks the complete [record](evidence/v1.23.0.json) and reruns 145 fixed commands. The R26 list is retained with an updated coverage test and one new command, PS-ARTICLE. [Coverage](../scripts/check_coverage.py) checks the two earlier comparisons, the new paper pair and 136 research documents linked to articles, with four inherited working documents identified separately. PS-ARTICLE checks the Schanuel manuscript, its component boundaries and digests, local records, and small exact examples. The [PS guide](schanuel/reproduction.md) gives the inputs, versions, negative tests, source checks and mathematical limits. No calculation here is a proof of the universal Schanuel assertion.

## v1.22.0

**R26-K1 · v1.22.0.** From a clean [tagged checkout](public/revisions.md#edition-v1-22-0) run these commands with Python 3.11 or later and assertions enabled.

~~~sh
python -B -X utf8 scripts/protocol_a.py --hashes
python -B -X utf8 scripts/protocol_a.py
~~~

The first invocation checks the file inventory. The second checks it again, executes the 144 fixed commands in [the driver](../scripts/protocol_a.py) and compares their arguments and normalized outputs with [the evidence](evidence/v1.22.0.json). The three suites QA-TEST, HN-TEST and SC-TEST comprise 7, 327 and 17 tests respectively, for a total of 351. The driver executes the built-in list using the current interpreter with environment settings ignored, bytecode writes disabled and UTF-8 output. Its normalization replaces line endings and path separators, removes unittest elapsed time and handles the alternate rendering of a repeated test name. The SHA-256 inventory covers raw bytes, including earlier evidence, the [research guide](../RESEARCH.md), archive, source texts, PDFs and auxiliary files. The current JSON record is the sole exception. Its identity is fixed by the tag.

### Additional calculations

The 119 earlier commands retain their mathematical roles below. The following table accounts for the 25 added commands. The labels in the last column lead to the specifications, including limitations. Several checks use small test cases to test conventions in a general argument. In those cases the proof is in the article.

| Command | Check and use | Record |
| --- | --- | --- |
| AR-HISTORY | Verify recovered text ranges and digests, duplicate references, version locations and negative controls. | [Archive](../research/history/README.md) |
| DF-CARRIER, CA-CARRIERS, CL-K1 | Finite examples of orbit spaces, lifting tests and extension across prescribed faces. | [DF](carrierfour.md) · [CA](carriers.md) · [CL](collars.md) |
| EU-K1, FL-K1, LV-K1 | Test Euler and lens conventions, reductions and integral flag computations. | [EU](euler.md) · [FL](flags.md) · [LV](lens.md) |
| MK-EXAMPLES, MY-MAY, SW-EXAMPLES | Marking examples, May terms and block interchanges with prescribed subspaces. | [MK](marking.md) · [MY](may.md) · [SW](swaps.md) |
| RT-CHECK | Checks on signed sphere words and positive comparisons. | [RT](rectification.md) |
| SC-PARITY, SC-TEST | Additional counts, polynomial identities and adverse inputs for recurrence. The original SZ-PARITY remains separate. | [Counts](counts.md) |
| HF-ESTIMATES, PSX-M1 | Squarefree estimates in three dimensions and finite diagnostics for the full-sphere sampler. | [HF](hopflight.md) · [PSX](planesample.md) |
| PU-M1, SX-M1, GT-M1 | Checks on the spherical purity, projection and great-circle arguments. | [PU, SX and GT](spatialplus.md) |
| PX-FRONTIER, PX-CHECK | Exact scalar order and colouring calculations for the stated planar prefixes. | [PX](prefix.md) |
| AD-PAIRS, AD-CHAR, AD-PLACE | Full character tests in two bases, exact set comparisons and the point profiles on the two explicit small examples. | [AD](directions.md) · [AD calculations](direction-checks.md) |
| ZI-EXAMPLES | Finite inequalities and comparisons in the major arc argument. Does not verify the zero hypothesis. | [ZI](zeros.md) |
| QA-COVERAGE | Compare the papers, application records, working documents, 32 follow-up entries and preceding digest table. Check the ten review notes and the SHA-256 digests of all fourteen working texts and four final sources listed in the [assembly table](integration.md#versions-checked). Reject duplicates, unrecorded files, a mismatched source, a missing record and an altered digest. | [Inventory program](../scripts/check_coverage.py) · [Source register](origins.md) |

**R26-K2.** The three additional comparisons of external coordinate files use the invocations and exact digests under [AD-S2 and AD-DATA](directions.md). The graph-dependent assertions need the three cited files. These are separate from the 144 offline commands. The mathematical steps connecting the point enumeration to arbitrary planar placements are in §§7–8 of [the paper](../releases/v1.22.0/directions.pdf). The tests for the core chromatic arguments do not enumerate any graph at the universal upper bounds. Likewise examples with small cell counts cannot verify the quantifiers in the Smith–Toda argument.

**R26-K3.** For changes, use a separate development copy and run the driver with the trial option. Do not record over an earlier version. The control cases for this edition are a second attempt to record the same version, an invalid relative version name, a changed parity certificate, a changed prior evidence file, a changed first Smith–Toda assembly, a changed research guide and an altered recorded exit status. In the first two cases the driver must reject the request before recording. In the four file cases the changed path must appear in the comparison. In the last case replay must disagree at SZ-PARITY. The unchanged copy must pass afterward. These are checks on file and run integrity.

The remaining entries describe the earlier tags. Use their own source and evidence together when replaying a previous version.

## Six colours in the plane

**R25-K · v1.21.2.** Run the following in the [tagged checkout](public/revisions.md#edition-v1-21-2) with Python 3.11 or later and assertions enabled.

~~~sh
python -B -X utf8 scripts/protocol_a.py
~~~

The [manifest](evidence/v1.21.2.json) records 119 commands, including 334 unit tests. The [individual invocations](#the-planar-order-bound) still apply. [DE-ESTIMATES](../scripts/check_hn_double.py) now prints the exact exponent $s=J+1400m+4$ from the order and height estimates and verifies $2^{91}<s<4\cdot10^{27}<2^{92}$ and $2s+2<2^{93}$. The previous diagnostic printed $s+1$ as an upper bound. [HN-TEST](../scripts/test_hn_double.py) reads the two powers and the exponent directly from the generator. The 961 vertices of DE-PREFIX and their edge lists are unchanged.

The driver includes JavaScript files in the hash inventory along with the other project files. It runs the same fixed list of Python commands. Adding a file to the inventory makes no claim about the contents of a research draft or the output of an unexecuted program.

## Explicit powers of two

**R24-K · v1.21.1.** From the [tagged checkout](public/revisions.md#edition-v1-21-1), run the following with Python 3.11 or later and assertions enabled.

~~~sh
python -B -X utf8 scripts/protocol_a.py
~~~

The [manifest](evidence/v1.21.1.json) gives the files and results for this edition. The 119 commands, including 334 unit tests, are the same as in [v1.21.0](evidence/v1.21.0.json). Only the default evidence version changes in the driver. The graph generators, certificate checks and recorded numerical results are unchanged. The [earlier instructions](#the-planar-order-bound) also apply to the individual checks. The [edition record](papers.md#explicit-powers-of-two) gives the mathematical comparisons.

## The planar order bound

**R23-K · v1.21.0.** From the root of the [tagged checkout](public/revisions.md#edition-v1-21-0) use Python 3.11 or later with the standard library and assertions enabled. The [manifest](evidence/v1.21.0.json) records the CPython version, file hashes and output of all 119 commands. To replay everything, or just the new checks, run the following.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_double.py
python -B -X utf8 scripts/test_hn_double.py -v
python -B -X utf8 scripts/hn_double.py --gap-bits 259025 --count 961
~~~

**DE-ESTIMATES.** The [integer and rational checks](../scripts/check_hn_double.py) exercise six values of $e$ starting at zero. They verify the two Gram sums, moment and sampling margins, frequency changes, weight and norm costs, extraction and order inequalities using logarithmic upper bounds. The four rejected changes reduce the sample exponent or interpolation distance, lower the Gram threshold or take a cutoff leaving no reserve for the weights. Each is rejected at the specified test. These failures refer to the checked inequalities. They do not prove that all parameter improvements are impossible.

The small examples cover 256 Chebyshev pairs, the 165 triples of eleven chord points, all 512 interval families on seven indices, commutator columns on a periodic grid and the lost boundary pair of [DE-F2](double.md#findings). At doubled cosine $1319/660$ the code rejects three vertical choices before finding a valid one. It recovers 540 exact integral combinations including 300 with nonintegral horizontal formulas. The three even row sites alone cannot reach the first odd site modulo 1319. These examples test the formulas, independently of the inequalities for large parameters.

**HN-TEST.** Seven additional [unit tests](../scripts/test_hn_double.py) check the generator. For the height limit four they compare the complete output at each rank bound zero, one and two against a box of coefficients on $1,\sqrt2,\sqrt3$, with common denominator reduced directly. The edge test recomputes all $\binom{127}2$ pairs by exact squaring, with no distance index. There are also tests for dependent radicals, non-squarefree input, exact parameter values, prefix lengths, degree limits and the counts below.

**DE-PREFIX.** The [program](../scripts/hn_double.py) implements [Corollary 15](../releases/v1.21.0/double.pdf#page=19). Each line is a JSON object. The first records the parameters, using the representation of iterated exponentials from [UN](../research/hn-unit/README.md). Each scalar has a denominator, a list of radicand and coefficient pairs, an integer polynomial in ascending order and two isolating numerators followed by their common dyadic denominator. Scalar and vertex indices start at zero. A vertex names two earlier scalar records and lists all its earlier neighbours. For a bounded request one may stop before the last complete Cartesian square. Integer fields must be read exactly.

The default value of the gap parameter is $259025$. The call above emits a header, 31 scalars and 961 vertices. There are 902 edges. Counting common earlier neighbours for each edge counts the 48 triangles once each. The generator uses the exact arithmetic of [hn_coordinates.py](../scripts/hn_coordinates.py) and [hn_read.py](../scripts/hn_read.py). Every returned scalar is checked for exact substitution, inclusion and isolation. The optional degree limit defaults to 64 and a higher-degree request can stop with an error. Machine, memory and output limits also apply. No skipped scalar is treated as absent from the mathematical domain.

The checks took place with CPython 3.14.7. The article was built by three passes of pdfLaTeX on the supplied TeX source using the [release build procedure](releases.md). The code neither finds the rotation sample nor performs the chromatic search on the full box. The two roles of the evidence are the finite examples and diagnostic checks on the argument in the [paper](double.md).

## Exact unit graphs

**R22-K · v1.20.0.** In the [tagged checkout](public/revisions.md#edition-v1-20-0), use Python 3.11 or later with assertions enabled. The first command covers 117 computations including 327 unit tests. The [manifest](evidence/v1.20.0.json) records arguments, runtime, file hashes and exact outputs. The remaining commands reproduce a sample and test its proof.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/hn_extract.py research/hn-unit/angular.json --walk 4 1 --replay research/hn-unit/sphere-output.json
python -B -X utf8 scripts/hn_read.py research/hn-unit/sphere-output.json
~~~

**UN-GRAPHS.** [The fixed graph reader](../scripts/hn_unit.py) checks the twelve inputs for Table 2 of the [paper](../releases/v1.20.0/unit.pdf). Its 2,145 comparisons give 1,240 unit pairs across 215 vertices. It reads 37,659 vertex entries for the weighted bound, 26,000 for the additional subset proofs, 1,202 weighted words and 65 additional covering words. The two optima concern each specified graph. The search which suggested the weights has no role in the verification.

**UN-SPINDLE, UN-SPHERE, UN-SPACE4 through UN-SPACE8, UN-WEIGHTED and UN-FIVE.** The [extractor](../scripts/hn_extract.py) replays nine [saved reports](../research/hn-unit/README.md). Seven use the [walk or ball search](../scripts/hn_find.py), with the parity and sign restriction only in dimension eight. One starts from a weighted graph with $k=6$ in dimension six. One starts from a five-label pattern in dimension three and returns the full graph rule alone. The [matrix test](../scripts/hn_matrix.py) verifies the asymmetric spatial input and five diagonal inputs. The scalar and pattern cases use the older [reflection compiler](../scripts/hn_reflection.py). All nine replays also passed on CPython 3.12.16.

**UN-READ.** The [report reader](../scripts/hn_read.py) checks all eight expanded graphs, including the weighted example. It checks the 809 [coordinate descriptions](../scripts/hn_coordinates.py) by substitution, signs and root counting, regenerates all the unit pairs, checks proper words and reads the lower-bound trees. It does not infer a gap from the report. Recompute the Fourier premise with the separate extractor command.

**UN-PREFIX and UN-SPACE.** The [domain iterator](../scripts/hn_domain.py) supplies the first 108 vertices and 116 edges at the large BA parameter in the plane and the first 22 vertices and 17 edges at $d=3,u=20$. The parameters for the planar calculation use BA Theorem 1. The proofs in [UN-A4–A8](unit.md#applications) concern the whole domains.

**HN-TEST.** The [45 new tests](../scripts/test_hn_unit.py) include all 1,024 graphs on five labelled vertices for the three-colour decision, full enumeration of reduced domains, the planar energy estimate and both spherical sections. Negative cases vary a root or its interval, a local orientation, an assignment limit, a face bound, graph edges, a proper word, a preorder tree, a dual and covering words. We ran the new tests also in optimized mode on CPython 3.12.16 and 3.14.7. The released protocol runner requires assertions enabled.

## Rational squares

**R21-K · v1.19.0.** From the [tagged checkout](public/revisions.md#edition-v1-19-0) use Python 3.11 or later. The first command replays 104 computations including 282 unit tests. The second runs just the new check. The [manifest](evidence/v1.19.0.json) records the file hashes, runtime, commands and exact outputs.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_squares.py
~~~

**[SQ-AXES](../scripts/check_hn_squares.py).** The program generates its own inputs and uses integers and fractions. It checks exponent and volume margins, 209 even square-free targets $2m$ with $m<512$ odd (largest auxiliary prime 521), and 32 nonprincipal character products for $m=1,3,5,15$ with finite hyperbola identities. In a sample of 4,040 quaternions with coefficients in $\{-1,0,1\}$ it verifies orthogonality, a determinant of bit length 90, reconstruction with six and eighteen equations and 24,240 integral row projections. The last count includes the two projections and three rows of an orthogonal matrix of denominator 65,537. A further 58,668 schedules check the argument with a marked prime.

[The proof](squares.md#applications) gives the universal estimates. The program tests finite consequences and controls for the eight squared distances, a deficient rational span and a fixed rational rotation with a nonintegral preimage. The search through 4,096 for an auxiliary prime is only for these examples. The graph construction searches bounded integer triples directly.

## Three-dimensional transfer

**R20-K · v1.18.0.** In the [tagged checkout](public/revisions.md#edition-v1-18-0) the first command replays 103 computations including 282 unit tests. The two additions need just the Python 3.11 or later standard library. They generate their own inputs. The [manifest](evidence/v1.18.0.json) contains the files, runtime, arguments, checksums and exact outputs.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_moments.py
python -B -X utf8 scripts/check_hn_hopf.py
~~~

| ID | Computation | Interpretation |
| --- | --- | --- |
| [MO-MOMENTS](../scripts/check_hn_moments.py) | The exponent comparisons, 56 square-free forms through 4,096, the divisor identity and 21,174 point tests on 7,190 circles including tangencies. One nonsymmetric four-point set gives $E_{16}=101181938814289564$ and denominator $4^{32}$. | [MO-A1–A8](moments.md#applications). This tests the short perpendicular, reduced binary form, injectivity, exponent arithmetic, normalization and incidence direction. The controls distinguish the two cap exponents, the powers of the radius and the two signs in the convolution. |
| [HX-ROTATIONS](../scripts/check_hn_hopf.py) | 8,656 prime Hopf parameters, 10,480 integer-axis samples, 15,788 odd residue vectors, 96 alternating lattices, 3,584 dyadic states, 1,771 triples of projections, 448 lifted rotations and 1,129 simplex assignments. | [HX-A1–A13](hopf.md#applications). The worst dyadic ratio in the enumeration is $50/51$. The checks test signs, transpose order, norms in both embeddings, the triangle example and the planar exponent. Controls include a nonalternating map, a fixed axis, a repeated frame, scaling after rounding and missing one order of a pair. |

Both additions passed in optimized mode on CPython 3.12 and 3.14 with identical outputs. All inequalities tested by the programs use exact integers or rational numbers. The general incidence bound, comparison at every frequency, existence of the graphs and optimality statement use the mathematical proofs. The calculations do not construct the graphs at their theorem bounds.

## Integer spheres and four dimensions

**R19-K · v1.17.0.** In the [tagged checkout](public/revisions.md#edition-v1-17-0) use Python 3.11 or later. The first command replays 101 computations, including 282 unit tests. The last two select the new calculations. Both generate their data from the displayed ranges in the programs. The [manifest](evidence/v1.17.0.json) records the runtime, files, arguments, outputs and hashes.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_lattice.py
python -B -X utf8 scripts/check_hn_quaternion.py
~~~

| ID | Computation | Use and limitations |
| --- | --- | --- |
| [IS-SHELL](../scripts/check_hn_lattice.py) | 42 parameter pairs, 9,312 primitive local coefficients in dimensions five and six through $q=96$ and 4,945 divisibility windows on 777 denominators. | [IS-A1–A4](lattice.md#applications). Subtraction over divisors of the complete residue counts checks the local bounds and multiplicativity. Omitting level three leaves a denominator seven for nine steps. At radius 64 a parity character is constant on the exact shell in dimension five while the rounded multiplier is small. |
| [QU-SHELL](../scripts/check_hn_quaternion.py) | 30 parameter sets, 25 fourth moments, 2,365 local masses, 31,836 Farey neighbours, 16 matrix entries, 1,369 recurrences and 25,857 odd valuation tests. | [QU-A1–A7](quaternion.md#applications). Integer histograms at odd primes through 101 test the moment. Cyclotomic fibres and representation counts test the Gauss identities and local masses through prime powers 128. The controls exhibit a constant dyadic conductor along odd refinements and a recurring conductor under a different trace. |

The new programs also passed under optimization on CPython 3.12 and 3.14. The checks use integer and rational arithmetic with explicit failures. The trial included rejection of a changed input, a changed return code, an invalid version and a second attempt to write the same evidence. Proofs of the inequalities for arbitrary parameters and characters are in the two papers. The graphs at the theorem bounds are specified by algorithms.

## Angular bands

**R18-K · v1.16.0.** From the [tagged checkout](public/revisions.md#edition-v1-16-0) use Python 3.11 or later. The first command repeats 99 computations including 282 unit tests. The others select the new or changed checks. The [manifest](evidence/v1.16.0.json) records the runtime, inputs, arguments, outputs and hashes.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_bands.py
python -B -X utf8 scripts/hn_transport.py --sample --expand --power 259025 --replay research/hn-transport/bands.json
python -B -X utf8 scripts/hn_transport.py --column 1 2 0 1 0 --power 259025 --exact
python -B -X utf8 -m unittest discover -s scripts -p test_hn_transport.py -v
~~~

| ID | Computation | Use and limitations |
| --- | --- | --- |
| [BA-SCALARS](../scripts/check_hn_bands.py) | 171,505 checks in 77 groups, 45 negative controls. The program generates all 18,240 radius groups. It checks the scale, probability, entropy, geometric and certificate margins, the finite states and the intervals of §7. | [BA-A1–A18](bands.md#applications). The spindle check uses denominator $10^{18}$ with outward rounding by integer square roots. Of the 91 pairs, all but $(4,8),(7,9),(10,13)$ satisfy the stated separation with the zero-based order of §7.3.1. The conclusions on arbitrary angular sets and colourings require the mathematical argument. |
| [BA-RAYS](../scripts/hn_transport.py) | Ten ray entries and two columns at $u=2^{259025}$, with SHA-256, bit length and sign of each expanded integer in the [record](../research/hn-transport/bands.json). | The second column and the ray at $(3,4)/5$ yield the same integers. See the [input rule](../research/hn-transport/README.md#the-angular-bands-estimate). |
| BA-FULL | Skip interval estimation at $x=p/2$ and integrate on all rational pieces. | Both routes give $m_w=9816570\cdot2^{259021}$, with 259,045 bits. Each of the step coordinates has 518,075 bits. |
| [HN-TEST, coefficients](../scripts/test_hn_transport.py) | Fifteen methods. The two additions check both theorem parameter sets and all ten BA ray records against rounding of rational coordinates and the general integer algorithm. | This joins the smaller tests by rational antiderivatives. The code for the weight does not change. Only the header selection in the program changes for the new parameter. The older AT commands still use the original defaults. |

The scalar checks also passed in isolated and optimized modes on two local Python installations. They use explicit failures under optimization. The trial includes controls for changes to tracked bytes, replay output status, a forbidden overwrite and an invalid version. The integration check exercised the complete numbers in the first column. The calculations do not expand the entire configuration or either graph.

## Short arcs and denominators

**R17-K · v1.15.0.** In the [tagged checkout](public/revisions.md#edition-v1-15-0) use Python 3.11 or later with the standard library. The first command repeats 96 commands, including 280 unit tests. The next three select the additions. Each generates its own data. The [manifest](evidence/v1.15.0.json) records the interpreter, arguments, inputs, output and hashes.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_arcs.py
python -B -X utf8 scripts/check_hn_strips.py
python -B -X utf8 scripts/check_hn_residues.py
~~~

| ID | Computation | Use and limitations |
| --- | --- | --- |
| [AR-ESTIMATES](../scripts/check_hn_arcs.py) | 768 parameter quadruples, 365 grid trials using both tilts, six oriented units, three phase samples, projection and affine margins. Least tabulated product cut margin $1/245760$. | Checks inequalities used in [AR-C1–C4](arcs.md). The 13 invalid variants include the endpoint, a wrong tensor bound, phase, parity, tilt and additive errors. |
| [AR-STRIPS](../scripts/check_hn_strips.py) | 113 checks including the 21 prescribed edges over $\mathbb Q(\sqrt3,\sqrt{11})$, fold tests, a dependent pair of laws and seven negative controls. A further 104 rational comparisons cover one and two planes for both angular scales. | [AR-C5](arcs.md) uses exponent 38. The checks at exponent 76 retain an earlier set of estimates. Controls include deleting an arm, dropping the active restriction, exchanging a joint law for a product and losing the factor $1/8$ in the atom estimate. |
| [DR-RESIDUES](../scripts/check_hn_residues.py) | 192 parameter triples, 1,341 finite-field pairs, 3,036 lift checks, 15 reversible chains with 17,312 positive ordered transitions, 637 records, 4,587 valuation pairs, 88 Gaussian directions, 544 earlier incidences, 138 separation tests. The order floors are 163147, 433621 and 742734. | [DR-A1–A18](residues.md#applications) include the exact pruning and entropy inequalities. Eight invalid variants test padding, charge, reversibility, determinant, two entropy slopes, pruning and higher powers. |

The three new diagnostics also gave identical outputs in isolated mode with and without optimization on two Python installations. They use exact fractions and explicit exceptions. The analytic estimates, existence arguments, bounds over all parameter values and implications for graphs are proved in the articles. The samples do not produce a graph satisfying the local criterion.

## Angular transport

**R16-K · v1.14.0.** In the [tagged checkout](public/revisions.md#edition-v1-14-0) use Python 3.11 or later with assertions enabled. The first command repeats all 93 commands, including 280 unit tests. The others select the new checks. The [manifest](evidence/v1.14.0.json) records the exact runtime, arguments, inputs, output and hashes.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_transport.py
python -B -X utf8 scripts/hn_transport.py --sample --expand --replay research/hn-transport/sample.json
python -B -X utf8 scripts/hn_transport.py --column 1 2 0 1 0 --exact
python -B -X utf8 -m unittest discover -s scripts -p test_hn_transport.py -v
~~~

| ID | Computation | Use and limitations |
| --- | --- | --- |
| [AT-SCALARS](../scripts/check_hn_transport.py) | 1,399,921 exact predicates in 51 groups and 37 rejected controls. All 87,382 chains, 262,146 radii, six-slot words and masks, entropy levels, area and error budgets, shell and transfer exponents. | Checks finite counts and arithmetic margins in [AT-A1–A18](transport.md#applications). The angular, integral and topological implications are proved in the paper. |
| [AT-RAYS](../scripts/hn_transport.py) | [Ten ray and two column entries](../research/hn-transport/sample.json) including one common displacement, at $u=2^{386391}$. Each expanded step and numerator is hashed. | The input formulas, encodings, power parameter and cutoff are in the [instructions](../research/hn-transport/README.md). The ray at $(3,4)/5$ and the second column give the same expanded integers. |
| AT-FULL | For the first column evaluate both affine factors at all rational integration breakpoints, bypassing the interval test. | Compare with AT-RAYS at $x=p/2$. The integers and hashes agree. The 386,411-bit numerator is $9809406\cdot2^{386387}$. |
| [HN-TEST, transport](../scripts/test_hn_transport.py) | Thirteen methods. An independent rational antiderivative on four sign regions checks integration, shells, rays, columns, binary truncation and fallback. Sixty cases are also compared with DP's angular integrator. | Tests include exact powers of two, a non-dyadic failure of the predecessor extension, malformed directions and invalid replay data. Duplicate fields, type changes and altered entries fail. |

The replay also passed on a clean trial tree. Deliberately changing a tracked input or an expected exit status failed, as did attempts to overwrite the manifest and to use an invalid version name. The scalar and individual-weight tests supplement the argument. No sampled values are used to infer a universal estimate.

## Rotation obstructions

**R15-K · v1.13.0.** From the [tagged checkout](public/revisions.md#edition-v1-13-0) use Python 3.11 or later with the standard library. The first command repeats all 90 commands, including 267 unit tests. The other three select the new diagnostics. See the [manifest](evidence/v1.13.0.json) for interpreter, invocations, outputs and input hashes.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_rotation_arithmetic.py
python -B -X utf8 scripts/check_hn_rotation_bounds.py
python -B -X utf8 scripts/check_hn_rotation_forms.py
~~~

| ID | Checks on the [paper](obstructions.md) | Purpose and limits |
| --- | --- | --- |
| [OB-ARITHMETIC](../scripts/check_hn_rotation_arithmetic.py) | Greedy bases, degree separation, tensors, powers, rational phases, sampling, finite conics and displacements. Includes 19,666 nonzero tensor combinations, 5,928 recurrence steps and seven negative controls. | Exercises the hypotheses of §§2–9 on exact data. The large primary example is specified by bounds and a search in §8. Its list was not expanded. |
| [OB-BOUNDS](../scripts/check_hn_rotation_bounds.py) | Axis tests, the two sampling regimes, interpolation losses, finite circles, dyadic products, small-field colourings, projections of the entire grid and the dyadic sum. Includes 36, 392, 1,452 and 7,220 directed edges at the four small fields and ten negative controls. | Independently evaluates the displayed finite colourings in Proposition 30. The table for eleven was found by search. Verification uses every displacement and every residue pair. The checks on sample budgets and reduced boxes do not prove the uniform bounds. |
| [OB-FORMS](../scripts/check_hn_rotation_forms.py) | 9,680 local evaluations, 23,425 pairs of mode and input for $1\le h\le25$, 1,756,275 errors, four adaptive examples, 6,552 tests of indicator expansions, 528 residue classes and eight negative controls. | Checks bias, centring, the prefix-dependent assignment of symbols and the cost of uniform laws. The entropy and valuation arguments for arbitrary parameters are in Theorem 11 and Corollary 28. |

The three scripts use explicit failure checks. Optimized and ordinary Python runs agree. Examples of rejected data include an incorrect power valuation, a biased predictor, an impossible vanishing condition and a trivial frequency in the expansion for a nonzero residue. None of the probabilistic existence proofs uses a sampled run as evidence of a universal assertion.

## Local packing

**R14-K · v1.12.0.** From the [tagged checkout](public/revisions.md#edition-v1-12-0), use Python 3.11 or later with assertions enabled and the standard library. The first command reproduces all 87 recorded outputs including 267 unit tests. See the [manifest](evidence/v1.12.0.json) for hashes, interpreter, arguments and output.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_packing.py
python -B -X utf8 scripts/test_hn_packing.py
python -B -X utf8 scripts/hn_packing.py --planar --replay research/hn-packing/planar-output.json
python -B -X utf8 scripts/hn_packing.py --verify research/hn-packing/plane3.json --example --replay research/hn-packing/plane3-output.json
python -B -X utf8 scripts/hn_packing.py --verify research/hn-packing/spatial4.json --example --replay research/hn-packing/spatial4-output.json
~~~

* **HN-PACKING.** The [arithmetic checks](../scripts/check_hn_packing.py) have 219 tests in 27 groups and five deliberately false comparisons. They include the two scales in the diagonal test, compatible permutations, persistence of a repeated word among all proper words, the pentagon increments, the three local counts, entropy differences, the central disks, the seven-vertex motion with rational intervals, both Fourier normalizations and the final exponent. The five controls change the growth ratio in both directions, change the entropy budget, suppress a boundary loss and assert the next smaller power of two. The seven intervals certify a placement which was found by exploratory numerical search. Search output supplies no premise of the proof. [HN-FIVE](#which-conclusions-consume-computations) remains the finite four-colour obstruction used in §7.5.
* **HN-TEST.** Ten [new tests](../scripts/test_hn_packing.py) exercise exact endpoints, inverse sines, signed and axial steps, contact at one point, mass and moments on three small grids, increased precision, the compressed exponents, the two input files and invalid certificates. The new tests and the arithmetic script also passed under optimization. The main replay uses assertions.
* **DP-PLANAR.** The [calculation](../scripts/hn_packing.py) reproduces the exponents in the [symbolic generator](../research/hn-packing/planar-output.json). It takes the proved energy exponent as input and does not test the full colour inequality by enumeration. [DP-A12–A15](packing.md#applications) give the general proofs.
* **DP-PLANE3 and DP-SPATIAL4.** The [examples](../research/hn-packing/README.md) have integer coordinates suggested by rounding the earlier LR examples. The verifier tests all squared lengths by integer arithmetic. Fixing the first label is justified by invariance under colour permutations. The remaining 729 and 65,536 assignments give minima $1/11$ and $1/19$. The final graph calculation uses the separate radical subsets in the output, recomputing membership in one box, every squared distance and both colour searches. It makes no inference from a rounded length to exact equality.

## Reflection parity

**R13-K · v1.11.0.** Use the [tagged checkout](public/revisions.md#edition-v1-11-0), Python 3.11 or later with assertions enabled, standard library. The first command runs all 83 commands including 257 unit tests. The [evidence](evidence/v1.11.0.json) gives file hashes, interpreter, arguments and outputs. The other commands reproduce the [new examples](../research/hn-reflection/README.md).

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_hn_reflection.py
python -B -X utf8 scripts/test_hn_reflection.py
python -B -X utf8 scripts/hn_reflection.py research/hn-radial/plane2.json --example --replay research/hn-reflection/plane2.json
python -B -X utf8 scripts/hn_reflection.py research/hn-radial/spatial4-u12.json --example --replay research/hn-reflection/spatial4-u12.json
python -B -X utf8 scripts/hn_reflection.py research/hn-labelled/six.json --replay research/hn-reflection/six.json
python -B -X utf8 scripts/hn_reflection.py research/hn-radial/sphere3-u1123.json --replay research/hn-reflection/sphere3-u1123.json
~~~

* [HN-REFLECTION](../scripts/check_hn_reflection.py) checks the orbit and parameter inequalities, 70,232 interval families and both signs at the selected prime examples. The first group has 563,591 checks, with 188 failures of a proposed one-sign simplification. The rest include 1,680 direction columns, a second fibre test, the alternative translation costs and 324 cyclic Fourier calculations, 48 of which detect omission of the orientation average. Ordinary and optimized runs agree. The general bounds in [LR-A1–A17](reflection.md#applications) have proofs independent of these samples.
* [LR-PLANE2, LR-SPATIAL4-U12, LR-SIX, LR-SPHERE3-U1123](../scripts/hn_reflection.py) check the original radial or labelled data before computing parameters. The labelled format with unrestricted means also checks every score against its unit-pair charge as in §9.4. The example vertices are the two simplex constructions from the earlier radical checker in squarefree coordinates. Every squared distance is computed in a rational basis. In both examples exhaustive search forbids the lower palette and verifies the displayed upper colouring. Larger results are generators only. The program does not test arbitrary instances of (41) directly or materialize the map list.
* The eight additional [HN-TEST cases](../scripts/test_hn_reflection.py) include a second enumeration fixing the first label, exact basis products, the schedule including endpoints, false charge and domain checks, and rejected malformed, repeated and out-of-range data. Insufficient search budget must raise a failure. The new diagnostic and the two small colouring computations are supplementary to the transfer theorem. The recorded examples depend on the indicated input verifiers and exact computations.


## Five arithmetic revisions

**R12-K · v1.10.0.** Use the [tagged checkout](public/revisions.md#edition-v1-10-0) and Python 3.11 or later, standard library and assertions enabled. The first command replays all 78 commands including 249 unit tests. The remaining commands run the new examples separately. The [manifest](evidence/v1.10.0.json) records the interpreter, inputs, commands, digests and outputs. The [proofs](precision.md) need no inference from a finite sample to a general statement.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/check_precision_sz.py
python -B -X utf8 scripts/check_precision_164.py
python -B -X utf8 scripts/check_precision_topology.py
~~~

* [P-SZ-K](../scripts/check_precision_sz.py) tests the uniform kernel estimate at 64 truncations, compares the relative and independent products in a 143-box calculation, and checks 18 conditional estimates. Both dropping the shift on the first error and adding a shift on the second fail on specified atoms. Three finite sides test all 32 atoms and their unions by total variation. The binary examples include the marker control and 24 tail identities.
* [P-SP-K](../scripts/check_precision_164.py) checks 256 orbits, 2,304 evaluations and 75 period cases with a rejected shorter period in each case. It includes the excluded prime, the Heisenberg correction and the failure of independent rounding. Of 2,370 gluing tests, 500 fail without the offset correction. The cocycle inequalities are tested through $k=1000$.
* [P-T-K](../scripts/check_precision_topology.py) tests 1,296 path identities and 1,215 relative classes. The wrong cone sign fails 1,215 times and the wrong shift fails seven times. In 160 cyclic examples 77 cutoffs improve strictly, with 480 kernel witnesses and a control with nonzero constant. The tests include 330 codimensions, 20 boundary cases, 162 particle generators, 32 sharp degrees and low-degree normalized bar calculations through four particles.

All three were also run under optimization. They check their conditions by explicit failures. These comparisons cover finite models of the indicated steps, with no claim of an implementation of the full topological constructions, a PA proof checker or a numerical recurrence bound.

## Entropy and five colours

**R11-K · v1.9.0.** Run the first command from the [tagged checkout](public/revisions.md#edition-v1-9-0) with Python 3.11 or later, standard library and assertions enabled. The second runs [EN-SCALES](../scripts/hn_entropy.py) alone. The [evidence](evidence/v1.9.0.json) gives file hashes, interpreter, exact arguments and normalized outputs for all 75 commands including 249 unit tests.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/hn_entropy.py
~~~

The proof of [EN-C1–C3](entropy.md) supplies explicit inequalities. EN-SCALES uses their integers, rational bounds and exponents directly, without constructing any large power specified only by its exponent. There is no input file. Normal, `-O` and `-OO` runs gave identical output. The finite examples and the comparison with the older shell estimate are supplementary.

* Sections 2–5. Check Machin and logarithm enclosures, tentative label thresholds, the shifted tents, reflection and projection losses, depths, area and joint sampling bounds, and the 32 rational charges from the conditional entropy estimates. Their sum is between $905.449$ and $905.450$, below the allowance 930. The strict contradiction compares a lower bound above $0.15038$ with an upper bound below $0.14912$. The grid tests count 2772 offsets. Of 1000 quotient trials 846 distinguish the projected quotient from the trial function. The reflection diagnostic has 3220 trials, including 155 and 44 with just one side active.
* Sections 6–10. Check both determinant tails, localization and the row counts, sign transport, angular budgets, safe shifts, translations and four-edge reach. The examples count 1032 rotated readings, 3125 tail examples, 762 child domains including 127 full domains, 66 four-cycle words with six repeated, 100 five-cycle words and 274778 three-angle cases. The affine subdivision model tests end conventions at seven levels. The estimates for the actual diffeomorphisms and the crossing argument are analytic. The inherited four-colour obstruction uses [HN-FIVE](#which-conclusions-consume-computations) with its supplied configuration and verifier.
* Section 11. At energy exponent $907153078974$ the certificate depth is $1814306158037$. The uniform shell comparison from PL (B9)–(B11) gives an exponent of $907153079006$. The rational transition certificate of EN gives $907153079000$, the same as the direct periodic guarantee. The checker tests the boundary deficit, modulus, variance, rounding, ordered weights and normalization and enumerates 96 coordinate rounding outcomes. With the latter exponent, $2^{50}-\log_2 Z=15544538130712$ in MQ Theorem 1.

Each of 47 deliberately invalid changes must be rejected at its named inequality. These include a smaller shift allowance, a reduced local count, too few refinements, losses on the wrong scale, bad angular margins, insufficient entropy, changed transition weights and the smaller proposed tower parameter 49. Rejection means this comparison fails, which leaves open the possibility of a better proof. The numerical checks by themselves do not prove the universal inequalities or expand the certificate and graph. In a separate trial the driver rejected overwriting evidence, a path-like version, a changed input and an altered recorded exit status. It reproduced all 75 outputs after restoring the copies.

## Multiquadratic graphs

**R10-K · v1.8.0.** From the root of the [tagged checkout](public/revisions.md#edition-v1-8-0) run the first command for the complete replay and the second for [MQ-PHASES](../scripts/hn_phases.py) alone. Python 3.11 or later and the standard library suffice. Run the complete replay with assertions enabled. The [record](evidence/v1.8.0.json) gives file hashes, interpreter version, command arguments and normalized outputs of the 74 commands, including 249 unit tests.

~~~sh
python -B -X utf8 scripts/protocol_a.py
python -B -X utf8 scripts/hn_phases.py
~~~

All inputs to MQ-PHASES are in the script. It compares rational quantities exactly and uses the exponents of large powers. The output is unchanged with `-O` and `-OO`.

* Sections 2–5. The scalar loss bound for the progression is $90781/200000$. The modular and chord examples give 17280 local shifts, 480 lower sites and 3600 chords. The 4094 sets give 38653 targets with at most nine reflections. The multiplicity checks give 80656 pairs, 23655 groups and 11652 repeated triples. The script solves the test systems over the rationals at 420 rational and 336 quadratic arc choices.
* Sections 6–8. The sufficient error estimates are $9/(256u)$ and $7L_C/(256v)$ before the final probability rounding. The matching exponent uses $1847/2560>347/500$. The small examples cover 48 moments, 25 roundings, 144 counts without wraparound, 248 matchings on twelve vertices, an integer norm polynomial, 425 rescalings and 128 cost tests, of which 42 have negative terms. The exponent comparison for a specified large planar $u$ tests the output bound only. It supplies no premise on the agreement probability.
* Section 9.3. [PR-SPECTRUM](#colour-laws-and-rotation-bounds) replays the original radial estimate. MQ-PHASES also evaluates the degree-96 sinc polynomials at 769 angular nodes $h/256$ with common denominator $97!\,256^{96}$. The minimum is at $h=164$. Before division by 16 each sum is greater than $-2161/1000$. The remainder, interpolation and tail checks give the bound in the paper. Enumerating all 14400 label pairs checks the Gram identity, costs and auxiliary condition. Rational division gives $g/a=67/18750$, $u=280$, $v=4200$ and degree 3920. The rational grid bracket is checked separately.

The 32 negative controls require failure at the intended comparison. They include incorrect powers and thresholds, incomplete reflection ranges, a singular choice of chords, a reversed sign, a repeated edge placement, an omitted sign dependency, incorrect scaled arguments, excessive radius and wrap losses, and invalid label coefficients. The radial bounds are used in the example. The other finite trials illustrate or recheck estimates proved in [the article](../releases/v1.8.0/phases.pdf). They neither enumerate the large graphs nor prove the general phase results. A trial checkout rejected overwriting an earlier record, a path outside the allowed versions, a changed input and an altered result.

## Colour laws and rotation bounds

**R9-K · v1.7.0.** From the root of the [tagged checkout](public/revisions.md#edition-v1-7-0) run the following with Python 3.11 or later and assertions enabled. Only the standard library is used. The [record](evidence/v1.7.0.json) gives the interpreter, command arguments, input hashes and exact normalized outputs. The [driver](../scripts/protocol_a.py) checks all input hashes and replays 73 fixed commands including 249 unit tests. The source of each command below either specifies all inputs or reads the linked files.

~~~sh
python -B -X utf8 scripts/protocol_a.py
~~~

| Identifier and file | Finite comparison |
| --- | --- |
| [PR-SPECTRUM](../scripts/hn_profiles.py) | For the three lengths 6, 7 and 8 the signed sum has a rational lower certificate on 769 nodes, with minimum at index 164. The tail bound is $17/128$ and the curvature bound $1093/24$. The separation $134/48125$ exceeds the joint error, giving degree 776294 per length. Five weakened tests fail. This is used in PR Example 11 and in LB Section 5. |
| [LB-SCORES](../scripts/hn_scores.py) | The one-pair interpolation has 129 nodes with minimum at 115. Among the 14400 ordered pairs of labels, 10920 disjoint pairs give the required scalar product. The signed gap is $67/8750$. The four vector bounds, the diagonal interpolation, the selection constants for degree 2048 and the limiting fractional bound $1419/169$ are checked separately. The four integer-power comparisons for (25) include failure one degree lower. The 2187 matching laws on four vertices test insertion, absolute covariance, the gradient error and the tilted sum. These last examples illustrate the proof of Lemma 11. |
| [LB-TETRA](../scripts/hn_tetra.py) | Section 8. From the sites and integer coefficients compute each squared radius and the sum of the local constants. Horner evaluation on 4097, 8193, 16385 and 16385 nodes uses the cleared denominator $d(2L+1)!(128^2e)^L$ for coefficient and squared-distance denominators $d,e$. Only negative coefficients contribute at degree $L$. Compare the minima after the interpolation loss and the tails to the four stated gaps. A rational upper bound for (26) multiplied by $10^{10}$ has floor 9802233329, 9951749963, 9984164629 and 9980448489 respectively. This verifies the required strict comparisons. Floating-point searches for candidate sites and weights supply no premise. |
| [LB-SIX, LB-TWINS, LB-SKEW, LB-MAJORITY, LB-JOINT](../scripts/hn_labelled.py) | The [five input and output pairs](../research/hn-labelled/README.md) check respectively gaps $5/156$, $1/15$, $1$, $1/24$ and $1/4$. Enumerate allowed words or use the supplied joint laws. Compute the tangent majorant, check the matrices on the zero-sum subspace by rational elimination, and control the interpolation and all tail signs. Byte comparison includes the input hash and the separate pair parameters when applicable. |
| [LB-SPINDLE](../scripts/hn_spindle.py) | On [eight points](../research/hn-labelled/spindle.json) exact field arithmetic recovers all 18 unit edges. All 65536 four-colour assignments fail. The five-colouring and the 70 allowed ordered pairs for the ten labels are checked. |
| [CT-FINITE](../scripts/hn_compact.py) | A bounded test of 530 matrices and 4674 ordered endpoints. Two sets of 784 assignments have collision bounds $5/64$ and $9/256$. Repeated lengths give 2304 trials. Of 126208 tree tests, 1660 realize only a folded star. There are 64 scalar schedules, 16384 cyclic edge tests, 10368 paths, 108 height schedules and 32 partitions. All 108 shortenings and eleven other invalid variants fail. |
| [MG-SHELLS](../scripts/hn_merge.py) | Exact checks for six multiplier values and six alternating tails, with twelve associated scalar bounds. The formal coefficient calculations cover four cutoff orders, 64 shell orders, twelve radial equations and 114 pairs of odd derivatives. These finite examples accompany the general identities proved in MG. Six invalid controls fail. |
| [RK-SPAN](../scripts/hn_rank.py) | Checks 19937 support comparisons, 511 tensor supports, 85 lifts, 2720 shift permutations and 26 conics. Includes a failed mixture and two failed local comparisons. The old small-rank implication checks only the numerical conclusion under its hypothesis. That hypothesis fails by RK Theorem 11. |
| [RK-PRIMES](../scripts/hn_rank_obstruction.py) | Computes the exponents $32506$ and $3090$ in $K$, and the tower comparison. Checks 224 chord sequences, 3069 cyclic sets, the 54 odd primes up to 257 and 550 reduced cosines. Four invalid variants fail. The general obstruction is proved by the polynomial argument of RK. |

The [26 new tests](../scripts/test_hn_labelled.py) in the discovery command include a skew coefficient and repeated lengths, singular matrices, linked distributions, input errors and all four degree reductions from LB-TETRA. Enlarging the second gap to $17/1000$, halving its tail cutoff and using an invalid Taylor order all fail. The matching search has an integer-power budget. Its fallback is (28). The examples of degree 124, 90 and 4 use the quantitative sufficient criterion at the smallest degree allowed by (25).

The finite radial comparisons supply actual bounds. The matching, compactness and arithmetic examples cannot establish the general lemmas. The large graphs are specified by finite constructions and have not been enumerated. The scripts, interpreter and integer arithmetic have no formal verification. A separate trial in a temporary checkout rejected a changed input, altered recorded result, invalid version and attempt to overwrite an existing record.

## Arithmetic comparisons

**R8a-K · v1.6.1.** Use Python 3.11 or later with assertions enabled in the [tagged checkout](public/revisions.md#edition-v1-6-1). The standard library suffices. The [record](evidence/v1.6.1.json) binds 60 commands, including the same 223 tests as R8. Each new command below has its own finite inputs in the source. They test local consequences of the [six articles](uniformity.md). None is an assumption of an arithmetic proof. The Euclidean Ramsey comparison is algebraic and has no new executable.

~~~sh
python -B -X utf8 scripts/protocol_a.py
~~~

| Identifier and program | Inputs and checks |
| --- | --- |
| [PA-SZ](../scripts/check_uniformity_sz.py) | 48,600 conditional comparisons for (14). Moving both errors fails in 405 cases and moving neither fails in 6,109. The kernel test uses 34,461 ternary inputs in nine parameter sets, taking account of permutations. Omitting (8) breaks both the pairing and the approximation estimate on the negative example. |
| [PA-164](../scripts/check_uniformity_164.py) | Five prime powers, 199 periods and 2,388 noncommutative return identities. The checks include 1,023 isolation targets, 400 loss inequalities, 162 subgroup comparisons and 7,966 normal form face sums. At 67 the single error yields 17,292 disagreements in 300,763 cubes, while majority correction recovers the linear prediction. |
| [PA-308](../scripts/check_uniformity_308.py) | Horn prisms, subdivision flags, weights, 125,250 height cases and the two coefficient expansions through index 361. There are 1,395,354 coefficient checks on the right and 6,066 on the left in the finite models. The test supplies no attaching maps. |
| [PA-314](../scripts/check_uniformity_314.py) | Two eliminations in each degree give full ranks 756, 463, 123, 49 at primes 2, 3, 5, 7. Deleting a required operation gives ranks 716, 449, 119, 47, with first failures at 3, 16, 48, 96. Five groups with 176 subgroups give 158 nonmonotone inclusions and 528 simultaneous thresholds. |
| [PA-316](../scripts/check_uniformity_316.py) | The balanced tensor and hit tests through 26 leave four joint survivors with $m=2,4,8,16$. At powers of two through 64 the Thom relation vanishes in the prescribed order. Reversal fails on $\xi_1\xi_3$ at $m=4$. Existence of a stable class is a separate question. |

The extra command below diagnoses U-F2. Insertion-order pivot counts can depend on the order in which rows of individual columns arrived. With a fixed row order, sparse elimination and a separate dense calculation both give rank 56 in degree 35 at two and rank 18 in degree 70 at three. The discarded counts were 57 and 19. The diagnostic reproduces both discrepancies and checks the corrected counts.

~~~sh
python -B -X utf8 scripts/check_uniformity_314.py --diagnose-v8
~~~

## Rotations and scale averages

**R8-K · v1.6.0.** Run `python -B -X utf8 scripts/protocol_a.py` at the [tag](public/revisions.md#edition-v1-6-0). The [record](evidence/v1.6.0.json) binds all inputs, 55 commands and the results of 223 tests. Use CPython 3.11 or later, standard library, with assertions enabled for the full suite. The two new programs and their tests also run with optimization. To reproduce these alone run

~~~sh
python -B scripts/hn_branches.py
python -B scripts/hn_shift.py
python -B -m unittest discover -s scripts -p test_hn_uniform.py -v
python -B -m unittest discover -s scripts -p test_hn_shift.py -v
~~~

**BR-K1.** [BR-EXAMPLES](../scripts/hn_branches.py) checks propagation through every nonsingleton occupied set in blocks of size 2 through 12, including residues, signed steps, indices and path lengths. It tests all nonparallel differences of the rational rotations at five small list sizes, and the first Walsh coefficients of the imaginary product on rows of length at most four with entries in a five-element rational set. These give 86,449 positions, 103,744 determinant tests and 220 row identities. Four scalar margins and 2,048 degree ceilings are checked. The [five accompanying tests](../scripts/test_hn_uniform.py) include a wrong orbit size, an invalid block and an excessive row norm. These are examples for the symbolic proofs in BR §§3, 4 and 8. The first local assembly used the same test filename as five earlier branch checks. Comparing test names with R7 exposed the collision. The original file is preserved byte for byte and both sets of tests run in the final replay.

**SH-K0.** [SH-SCALES](../scripts/hn_shift.py) uses fractions, integers and sparse sums of powers of two for the constants in SH. Its [32 tests](../scripts/test_hn_shift.py) are part of HN-TEST. The adjacent [OP program](../scripts/hn_opposite_scales.py) supplies the two-family parameters, the angular checks and the finite Fourier gap. Its original depth estimate concerns OP alone. The finite calculations below are used with the analytic, geometric and topological arguments in the [proof ledger](scales.md#averages-over-scales). The full grid and graph are not expanded.

**SH-K1 · Geometry and depths.** SH (1)–(8), (32)–(33), checker lines 29–153. The OP routines reconstruct the two-family counts, dyadic rounding and growth tails. The checker compares the exact integers $P$ and $2^{412}(n_j+1)/\rho_j^2$ by binary positions, proves every positive tolerance used in the argument exceeds $Y^{-1}$, and runs all 63 interval endpoints against the closed form. The last depth is the least integer satisfying both mesh constraints. The powers $\nu h_*$ and $\nu\epsilon$ have bit lengths 182 and 185. The printed margins use $2^{182}$ and $2^{186}$ respectively. Terms $a2^{-e}$ with huge signed exponents are compared after clearing rational denominators and applying the sparse carries of OP. No powers with unmanageable digit counts are expanded.
**SH-K2 · Inverse proportion and exclusions.** SH (9)–(15), Lemma 3 and Remark 4, lines 156–278. The geometric tail is at most $2/\pi<1$. The alternating-strip calculation integrates the piecewise linear overlap, giving $5/12$ and the deficit $1/(12k)$. For the four-by-four compression the one-dimensional cell kernels are computed by the primitive of the triangular overlap function. The two-dimensional products and mean have denominator 1728. The correction is $576/1728=1/3$. All 65,535 nonempty supports are enumerated by changing one membership at a time. Without the correction, 20,524 supports fail and the maximum is $108/97$. With the correction, the maximum is $3/4$. A second run using ordinary subset order, direct summation and piecewise linear integration gave the same totals independently. The conditional comparison checks the boundary, first-drop and product costs, the source rounding loss, marginal and joint densities, and the strict projection and exclusion margins. The local exceptional fraction is between $4958/10^9$ and $4959/10^9$.
**SH-K3 · Two projected colour distributions.** SH (16)–(24), lines 281–352. At $\sigma=h_*$ the missing-edge and witness energy losses still leave strictly more than $\tau/8$. The checks include the averaged kernel estimate near zero and away from zero, both shell coefficients, the enlarged separated-disk overlap, the annulus even when $5L_0\ge1$, four translated cancellation grids, the adjoint norm, the output differences, and the tail for $\sigma=R$. Each term in $2^{30}(\sqrt{x}+x)$, with $x=\Delta/Y^2$, is less than half $Y^{-1/2}$. This excludes a ratio-dependent loss in the arithmetic of (24).
**SH-K4 · Projected holes.** SH (25)–(29), lines 355–421. The exact comparison is $2P\mathcal JY^{-2}<R_v/16$. The code checks the tree measure constants, angular mass in the $5R$ disk, both possible dyadic residues of the one-third shift, and $17\cdot2^{-20}<2^{-14}$. It sums both parts of the discarded area using the actual finest radius. The survivor denominator is $32b_0$ and $13<cN_0/A<14$, so the printed strict lower bound 12 is valid. Bernoulli's inequality with $m=1/c$ gives $(1-c)^m<1/2$. A final exact comparison bounds both remaining masses strictly below the witness mass.
**SH-K5 · Angular sampling.** SH (30)–(33) and §§6.3–6.5, lines 424–536. The two-sample expectation contains the product $h_*^{-8}$ and the self-pair term is separately present. The pole estimate includes the two single integrals and the double integral. All expectations together are strictly below $\xi_0^2$. In addition to OP transport and disk estimates the checker includes random orientation of the spindle, actual collision starts, angular pullback and image losses, the auxiliary-pair square-root term in both orders, and the 25 extra collision removals in each of six rotations. Both disks charge $2\xi_0/d_0^2$. A common shift and random turn give a joint density at most $16/d_f^3$, with $32\gamma$ charged to the two marginals. OP enumerates all cycle classes, admissible masks, prescribed labels, six-slot words and 396 comparisons of periodic words. During development a sign error in the program's first transcription of $\omega/(Jd_f)$ was caught and corrected. Its reciprocal logarithm is $\nu\omega+\log J-\nu d_f$. The paper already used the correct expression.
**SH-K6 · Local growth and graph.** SH (34)–(36), §§7–8, lines 539–608. Only relative area inside a test disk is used for the true exception. The code divides both allowances by $\rho_j^4/(n_j+1)^2$, and checks the intermediate costs $3,12,25,53$ and the three graph costs $427,273,242$ in the indicated units. The final test uses $100585<2^{17}$. The OP certificate routine evaluates all 25 simplex entries, the weighted agreement, mass, gap and radial margin. The new grid depth $L=2^{188}$ gives $s/r_*^2=2$. The sparse comparison gives $X\le 2^L$ and $4+2^{23}L<2^{212}$. Thus $Z<E_2(212)$, as required for the RG size and degree claims.

The new suite includes 1,331 direct rational comparisons, non-dyadic denominators and ties with exponent gaps of $10^{100}$. It checks every kernel against a separate piecewise integration on four periods and four radii, all 625 count patterns for a two-generation tree, and endpoint containment through 36 shifted dyadic levels. Deliberate failures include 62 or 64 intervals, a weaker projection, too small a cell offset, misses in both directions of the conditional threshold, changing the low-set power from four to two or five, missing a cancellation grid, reducing the residue spacing by one, rounding the survival ratio up to 14, losing a diagonal or an ordered branch, a reduced angular turn, replacing the local error by $2^{-16}$, weakening $L$, reducing the tower top to 211, and a corrupted Fourier margin.

**SH-K7 · Results.** The 63 intervals each contain $2^{118}$ radii. The terminal exponent of the lower bound has 185 bits. The conditional margin is $55/65536$. Of 65,535 nonempty supports in the small periodic example, 20,524 violate the uncorrected comparison. The maximum falls from $108/97$ to $3/4$ with the offset. The certificate gap is $3/4$ and its Fourier margin is at least $17/80$. The arithmetic following the two clarifications in [SH-F5](scales.md#findings-for-the-planar-argument) uses the existing slack. In particular $15\pi<128$.

## Finite tests and opposite directions

**FT-K1 · OP-K1 · v1.5.0.** Run `python -B -X utf8 scripts/protocol_a.py` at the [tag](public/revisions.md#edition-v1-5-0) with CPython 3.11 or later, standard library and assertions enabled. The [evidence](evidence/v1.5.0.json) binds every input and normalized result for 53 commands, including 186 tests. The [proof checks](tests.md) give the precise uses of the computations. To inspect the new calculations alone run

~~~sh
python -B scripts/hn_programs.py
python -B scripts/hn_opposite_scales.py
python -B -m unittest discover -s scripts -p test_hn_programs.py -v
python -B -m unittest discover -s scripts -p test_hn_opposite_scales.py -v
~~~

**FT-K2.** [FT-OPT](../scripts/hn_programs.py) uses integer and fraction arithmetic, with a separate parser for the [three fixed inputs](../research/hn-radial/README.md#optimizing-the-tetrahedron-tests). For FT §§2–4 it checks the window moments and differences through side 100, 5,350 overlaps and 972 pairs of shifts, including diagonal cancellation. It checks the triangle matrices, spindle coefficients and 2,187 assignments, 59,049 assignments for (25), and the 90 placements on the fifteen-site support. The strict improvement search below a cost of three visits 2,275 nodes. In FT §7.4 it checks all 36 bipyramid pairs on the indicated quadratic basis, 19 edges, a single-conflict four-colouring, failure of proper four-colouring and a proper five-colouring. The boundary estimates and the universal section claims use the proofs, independently of these finite examples.

**FT-K3.** For FT §§5–6 check the positive embedding, each labelled term and all 17,600 local assignments before averaging. Recover all squared radii and constants. Use the common-denominator integer recurrence of §6.4 at 16,579 nodes, with the upper polynomial also evaluated at each minimizing node. The lower minima have indices 74, 73 and 5,632 in the order of the [input table](../research/hn-radial/README.md#optimizing-the-tetrahedron-tests). The first comparison uses the shifted constant. The tail and between-node losses are included in the gap comparisons. Check the two bounds at six in the circle estimate and the signs and values for the four-colour sine calculation. For the three-frequency law enclose each of the six means with the two indicated signed Taylor truncations. The four-label distribution is checked at four corners on ten pairs. The six-label calculation counts all 24 common permutations at each row. It tests all 36 pairs at 64 box corners and both truncation endpoints, 2,376 comparisons. Positivity and the matching identities are affine in the enclosed probabilities as proved in Theorem 11.

**FT-K4.** For each of the three inputs, the three commands identified by FT and the input and graph names in the manifest rerun the older root, radical and sparse compilers with full field comparison against nine stored outputs. The [guide](../research/hn-radial/README.md#optimizing-the-tetrahedron-tests) gives sample commands. Use `--example` on the two four-colour radical inputs. In these cases the radical and sparse outputs include explicit subgraphs. The [six-colour sparse output](../research/hn-radial/sphere3-u1123-sparse.json) is symbolic. Its general checker gives minimum lower node 5,632 and a lower bound after interpolation whose product by $10^9$ has floor 332 for the symbol after subtracting $g$. This is compatible with the larger floor in FT (33) and §6.4 before subtracting the gap and interpolation cost. The optimality assertion uses FT-K3 and the proof in §6.

**OP-K2.** [OP-SCALES](../scripts/hn_opposite_scales.py) builds the counts for five, four and two families using a decreasing list of occupied binary positions, with carrying before comparing, multiplying or taking a ceiling logarithm. In particular a pure power of two and the same power plus one can lead to different dyadic roundings. The new auxiliary mesh uses the auxiliary radius only. The old schedules include the maximum in PL (TT7). The program checks the two tables, the old count exponents and all strict growth and separation inequalities. For the old comparison it adds 100 to each exponent before comparison of the interval ratio with 4119 and 4120. For the new construction $\nu W=27048925427826$, $n=973761315405336$ and $\lceil\log_2J_h\rceil=13526109789025$. The local recurrence has multiplier two and there is only one final full projection. This gives $\log_2\log_2(1/\epsilon)<987287425194366$.

**OP-K3.** Enumerate 10, 15 and 12 labelled cycles, the permitted masks and the six-slot words. The check includes 396 four-cycle comparisons. Verify the transport, lifted interval, mask and disk margins in §§3–4, both tangent comparisons and the area and projection losses in §6, the component, median, long-index and translation estimates of §§7–8 and the simplex coefficients at all 25 ordered label pairs. The certificate has gap $3/4$ and Fourier margin at least $17/80$. The tower comparison is on exponents. The analytic bounds, shared colouring and boundary-word argument enter through OP-A1–A13. No terminal field enumeration is used.

**FT-K5 · OP-K4.** The [16 tests for FT](../scripts/test_hn_programs.py) include corrupt local terms, changed embeddings and sites, wrong gaps, meshes, masks, truncations, frequencies and invalid Gram matrices. Some cases change the expected answer too, forcing a rejection by the substantive inequalities. The [29 tests for OP](../scripts/test_hn_opposite_scales.py) include dense integer comparisons, altered dyadic roundings, an incorrect auxiliary dependence, changes to the ratio, mask, projection and marking thresholds, and a tower top of 49. Both new programs and the separate tests were also run with Python optimization enabled. Neither new checker needs assertions. The full suite includes earlier assertion-based programs and still requires assertions. The dense checks exercise the sparse representation on feasible inputs. The exact general arithmetic uses the binary operations just described.

## Several distances

**LD-K1 · v1.4.0.** From the [tagged checkout](public/revisions.md#edition-v1-4-0) run `python -B -X utf8 scripts/protocol_a.py` with CPython 3.11 or later and assertions enabled. The [manifest](evidence/v1.4.0.json) gives exact versions, byte hashes, arguments and normalized output. This version runs 42 commands including 141 tests. The new numerical checks use integers, integer square roots and rational fractions. The [proof ledger](distances.md) records their consumers and the separate uniform estimates.

~~~sh
python -B scripts/hn_g29.py
python -B scripts/hn_distances.py
python -B -m unittest discover -s scripts -p 'test_hn_g29.py' -v
python -B -m unittest discover -s scripts -p 'test_hn_fields.py' -v
python -B -m unittest discover -s scripts -p 'test_hn_distances.py' -v
~~~

**LD-K2.** LD-G29 runs [hn_g29.py](../scripts/hn_g29.py) with [the congruence rows](../research/hn-distance/g29.csv). The [source and encoding](../research/hn-distance/README.md) include the transcription revision and adaptation. Compute all squared distances after scaling by 384 using a sixteen-entry basis of products of the radicals. Equality of the reduced expressions implies equality of the real values, so possible further relations cannot introduce a false unit edge or a false congruence. Both supports and every repeated position matter. The 16,859 comparisons of ordered subconfigurations imply cancellation under a uniform isometry by equality of the centred Gram matrices. The weight norm is 5,995,650,896,865. The checker reduces to 28,501 nonzero signed subset coefficients. On the downward-closed family of independent masks its subset sum transform adds the entries without bit $j$ to those with bit $j$, for each $j$ in succession. After all 29 bits this is exactly the submask sum in LD §6.1. The 498,168 slacks have minimum 0, maximum 6,697,216,541 and one zero. This proves the required defect inequality on the 51-edge graph.

**LD-K3.** LD-BOUNDS runs [hn_distances.py](../scripts/hn_distances.py). Its constants are the nine half-rows, radial coefficients, mesh sizes, bases and floors of LD §§2–6. The check derives the full symmetric strip and radial sums, verifies the 633 radial intervals, and tests all red masks. It constructs the polynomials in (17) with both signs of the radial factor and minimizes over the allowed masks before summing. The three floors at scale one million are 9282, −2250 and −3040. Their sum exceeds the threshold for (16). The 36 envelope floors have minimum 667 at scale ten million. The phase recursion on 4,096 cells for 90 rounds gives −45,850,879 and −37,766,521. Each prefix and the final tail are tested on the 257-node mesh. The spatial calculation checks all 4,096 icosahedron masks and all 16,385 nodes, with minimum −0.00195892571896 at node 2381. The floors of the two separation margins at scale one billion are 4086 and 127859.

**LD-K4.** [Tests of the dual](../scripts/test_hn_g29.py) include a wrong support, multiplicity, index, distance comparison and an infeasible dual, plus a direct multiplication and a small transform. The [34 tests for the other estimates](../scripts/test_hn_distances.py) include a separate column enumeration, localized comparisons, bad signs and reduced separations. The [field tests](../scripts/test_hn_fields.py) recheck the [fourteen-point drawing](../research/hn-compass/fourteen.json), the 57 selected edges after rounding, failure of a cost bound of two, both rounding thresholds, a factorial endpoint and the Laurent identity at signed exponents. These last small regressions supplement the proofs in FC and FR. Neither the program limits nor any sampling test establishes a bound for all inputs.

## Three-dimensional obstructions

**V-K1 · v1.3.0.** From the [tagged checkout](public/revisions.md#edition-v1-3-0) run `python -B -X utf8 scripts/protocol_a.py` with CPython 3.11 or later and assertions enabled. The [manifest](evidence/v1.3.0.json) fixes the interpreter, arguments, normalized results and hashes for 40 commands, including 96 tests in the two suites. See the [usage and format](../research/hn-radial/README.md#three-dimensional-obstructions). The [articles](space.md) prove the uniform estimates independently of these regressions.

**V-K2.** V-SPACE7 and V-SPACE8 recompute [space7](../research/hn-radial/space7.json) and [space8](../research/hn-radial/space8.json) with [hn_space.py](../scripts/hn_space.py). The generator uses Corollary 2. It checks the initial energy increments, outer count, selected integral estimates, certificate margins, rational tail inequalities and the three trimmed fractions. A fourth-degree exponential sum bounds $\log 2$. Formula (60) caps the parameter with the candidate's data. The full parameter, matrix and graphs are not materialized. The calculations use integer and rational arithmetic.

**V-K3.** [Twelve tests](../scripts/test_hn_space.py) in HN-TEST check capped iterations, formula (12), dyadic denominators, code intervals, degree and fraction losses, altered constants, replay and a small candidate. They compare colouring search with exhaustive assignments on every simple labelled graph on five vertices, for two and three colours. They exercise deletion with multiple critical subsets. A nine-vertex graph with 19 unit edges passes at four labels with a small model parameter. The same example fails at seven and eight. A reduced bound, a nonunit pair, a repeated pair, an invalid level, a bad denominator and a false claim after deleting edges are rejected. A node limit raises a separate exception and never counts as rejection or acceptance.

**V-K4.** HN-ANGULAR, HN-NINE, HN-PENCILS, HN-SCALES and HN-SPATIAL retain their original scopes at [HN-D18–D25](applications.md#further-research-in-three-dimensions-and-other-relations). The earlier scalar checks do not validate changed constants by themselves. For the fourth-root errors, doubled input, reservation loss, certificate and edge choices use V-K2 together with the [mathematical checks](space.md).

## Sparse graphs

**SG-K1 · v1.2.0.** In the [tagged checkout](public/revisions.md#edition-v1-2-0), run `python -B -X utf8 scripts/protocol_a.py` with CPython 3.11 or later and assertions enabled. [R4 evidence](evidence/v1.2.0.json) gives exact commands, version, normalized results and hashes of all fixed inputs, including previous records. There are 38 commands, including 4 new replays and the enlarged HN-TEST suite. As before, elapsed test times and differences in how unittest prints a method name are removed. All mathematical checks use the standard library.

**SG-K2.** The [input files and four replays](../research/hn-radial/README.md#sparse-graphs) are checked by [hn_sparse.py](../scripts/hn_sparse.py). SG-PLANE2 and SG-SPATIAL4 verify the complete graphs on 7 and 9 vertices. The input computations require the same local assignment, field and radial checks as in RG. The coordinates and selected unit pairs of each small graph are checked again after binary encoding and decoding. The minimum in the new test uses all colourings. The inner loop stops when the partial count reaches the current minimum, since it cannot then improve it. Each of the two minima equals one edge.

**SG-K3.** SG-SPHERE3-SHARP recomputes the two-tetrahedron input with the constant reduced by $1/1000$. Its norm and degree calculations use $u=1572$ and $2^{4063}<6^{1572}<2^{4064}$. The integer calculation HN-THREE on the earlier mesh supplies the bound from which the extra slack follows in §7.2. SG-SPHERE4 uses $u=36$. The two records specify graphs by finite search. Neither graph was expanded. The degree calculation encloses $k^u$ between two integers times a common power of two by outward rounding at each multiplication, doubling the working precision if necessary. Powers of two are handled separately. For other bases the bit length of the exact power equals the ceiling of its logarithm. Increasing the precision eventually permits exact multiplication.

**SG-K4.** [Ten tests](../scripts/test_hn_sparse.py) compare spherical moments including odd degrees, positivity, symmetries, total mass and the polynomial denominator. Other tests cover the error constants, dyadic endpoints for logarithms, all nonempty simple graphs on four labelled vertices at two palette sizes, codes, altered records, coincident vertices, a nonunit edge, missing unit pairs, a false radial inequality and degree and colouring failures. The spherical calculations are small instances. The general error estimate and the termination proof for the search are the content of the [paper](../releases/v1.2.0/sparse.pdf).

## Revised articles

**R3a-K1 · v1.1.2.** The [tagged files](public/revisions.md#edition-v1-1-2) use the same commands below, with [new hashes](evidence/v1.1.2.json) for the editorial revisions and the default version in the replay program. Use the tag corresponding to each earlier record.

**R3-K1 · v1.1.1.** From the root of a clean [tagged checkout](public/revisions.md#edition-v1-1-1) use CPython 3.11 or later with assertions enabled. The [record](evidence/v1.1.1.json) includes the hashes of both earlier evidence files. The mathematical programs, input data and arguments of the 34 commands are unchanged from R2. Only the default evidence version in the replay script changed. The explanations below apply to their earlier invocations too.

~~~sh
python -B -X utf8 scripts/protocol_a.py --hashes
python -B -X utf8 scripts/protocol_a.py
~~~

Use a separate directory to rebuild any of the [papers](papers.md), so a rebuild does not change the exact tagged PDFs. For example copy the TeX file for the radical construction to an empty directory. With pdfLaTeX, the AMS article class, Latin Modern and the packages listed at the top of the file, run the following command in that directory until the references stabilize.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error radicals.tex
~~~

The papers require no external figures or bibliography processor. The mathematical checks use the Python standard library. Rebuilding the PDF can change timestamps and font metadata. Compare checksums against the tagged files before rebuilding.

## Radical graphs

**RG-K1 · v1.1.0.** Use a clean [tagged checkout](public/revisions.md#edition-v1-1-0) and CPython 3.11 or later with assertions enabled. The [record](evidence/v1.1.0.json) was made with CPython 3.14.7 on Windows. Its 34 fixed commands include the R1 checks, 11 new tests in HN-TEST, HN-RADICALS and four new graph replays. Hashes cover the previous evidence too, omitting only the current record. Its own blob is bound by the tag.

~~~sh
python -B -X utf8 scripts/protocol_a.py --hashes
python -B -X utf8 scripts/protocol_a.py
~~~

The [Part IV–VII calculation](../scripts/check_hn_radicals.py) uses exact rational comparisons for both progression discard costs, both second-pair bounds, the extension point-count margin and the circle energy at six. In the last test the alternating series bounds enclose both the value and derivative, giving the angular tail estimate consumed by (RG8). The [proof](radicals.md) also gives the relevant inequalities directly. Supplementary checks include 86,449 paths in small blocks, 5,660 translation and chord identities, 1,530 Gram comparisons, 632 sums over the fields of orders three and five, 897 elimination steps and 16,912 nonparallel tag systems. The program checks the counterexample to group closure too. These small ranges are regression tests. They give no extrapolation to unbounded degrees, cardinalities or fields.

**RG-K2 · Certificate and output checks.** The [reader's guide](../research/hn-radial/README.md) lists the input, output and invocation for each example. Each replay recomputes the specification from the raw input, then compares the whole JSON value with the saved one. The [radial routine](../scripts/hn_transfer.py) clears denominators before testing each original assignment. It subtracts the permutation-averaged constant from the gap and the resulting pair coefficient from the corresponding Fourier term. A zero squared distance contributes to the constant at infinity. The chosen embedding uses a squarefree polynomial and Sturm isolation. A gcd and root count decide equality when interval evaluation is inconclusive. Squared distances are enclosed by bisection and outward-rounded by integer square roots. The recurrence of I §3 gives a common-denominator lower polynomial in the squared node index. Integer Horner evaluation on **all** mesh points, subtraction of the (RG9) budget, and the separate (RG8) tail check imply (3). The compiler uses the final gap. The compact lower bound is rounded **down** in billionths for display. The per-input JSON digest in an output covers the sorted compact representation. The manifest hashes the raw files separately.

| Command ID | Local assignments | Least lower node | Lower bound in billionths | What is expanded |
| --- | ---: | ---: | ---: | --- |
| RG-PLANE2 | 0 | 61 | 13,737,535 | 7 points, 11 edges, no 3-colouring |
| RG-SPATIAL4 | 1,024 | 74 | 56,138,259 | 9 points, 19 edges, no 4-colouring |
| RG-SPHERE3 | 15,552 | 73 | 1,346,400 | Generator only, no 6-colouring by RG-C4 |
| RG-SPHERE4 | 0 | 41 | 33,906,376 | Generator only, no 6-colouring by RG-C1 |

The two marked tetrahedra also use HN-THREE and the independent ordering in QA-TEST. The five-label planar example uses the R1 calculations below through PL-C1. Its huge local table is proved valid by (B8)–(B11), with no exhaustive enumeration in this run. RG-C1–C3 have paper proofs independent of the four example outputs.

**RG-K3 · Exact subsets and invalid data.** The [compiler](../scripts/hn_radicals.py) checks index and literal bounds by bit lengths and capped repeated squaring. For the [radical arithmetic](../scripts/hn_compass.py), evaluate $a+b\sqrt r$ with $r>0$ by signs if they agree or one vanishes. For opposite signs the sign is $\operatorname{sgn}(a)\operatorname{sgn}(a^2-b^2r)$ by multiplication by the conjugate. This descends a level and permits dependent roots. A zero radicand simplifies immediately. Squared distances decide coincidences and the complete induced edge list. In the [colour search](../scripts/hn_root_grid.py) all unused names are interchangeable. The [new tests](../scripts/test_hn_radicals.py) also verify the expected two copies and the last edge, enumerate all $3^7$ and $4^9$ assignments with no symmetry reduction and check explicit upper colourings.

Negative controls include an adverse raw label term, one mesh interval, a removed edge, changed $u$, an integer replacing a Boolean, coincident points by cancellation, a negative dependent radicand, nested planar roots, bad levels and indices, a repeated index, malformed JSON numbers and exhausted work budgets. The two examples in the guide were also run. The two-point subset has one edge and a valid colouring. RG-F5 records the repaired integer conversion problem. This implementation uses CPython integers and fractions, the interpreter and host arithmetic as in K1 below.

**RG-K4 · Evidence changes.** On an isolated pre-assembly snapshot with 192 inputs the driver rejected a second recording and an invalid version. Appending a newline to the parity input failed the hash comparison. After restoring the input, replacing the first recorded exit status by 4 failed the output comparison. Restoring the original record reproduced 34 outputs including 7 QA tests and 67 HN tests. The release record was made separately on the final files.

## First release at its own tag

**K1 · v1.0.0.** From a clean checkout of the [tag](public/revisions.md#edition-v1-0-0), use CPython with its standard library. The recorded run used CPython 3.14.7 on Windows. The driver accepts 3.11 and later. Run with assertions enabled. No network access, downloaded tables or search service is needed.

~~~sh
python -B -X utf8 scripts/protocol_a.py --hashes
python -B -X utf8 scripts/protocol_a.py
~~~

The second command includes the first check. It runs the [fixed list](../scripts/protocol_a.py) of 29 commands, compares each output and checks the tree again. The [record](evidence/v1.0.0.json) gives the exact arguments, Python version, platform, exit status, normalized output and output SHA-256 per command, with the input file hashes. It includes the TeX, PDFs, manuscript sources, reviews, programs and data. The Git tree at the tag also binds the record itself. The input hash list excludes the evidence directory to avoid a circular definition. Files are hashed as raw bytes, with LF for the tracked text as set by [.gitattributes](../.gitattributes).

The driver runs the current Python executable with environments ignored, bytecode output disabled and UTF-8 I/O. The executable name in the record is portable. Output normalization unifies line endings and path separators, removes variable unittest durations and redundant method names, and trims final whitespace. It does not round or replace a numerical answer. An empty or failing command, an incomplete suite, a changed input or a changed normalized output fails the replay. The JSON cannot supply commands to execute. CPython, its exact integer arithmetic, standard library and the host are trusted. Replay is an informal computational check. There is no proof-assistant kernel validating it.

## Which conclusions consume computations

| ID | Inputs and program | Mathematical role |
| --- | --- | --- |
| SZ-PARITY | [7,235 terms](../research/quadratic-parity-7235.json) and [verifier](../scripts/verify_quadratic_parity.py) | Essential for SZ-P and hence SZ-Q. Decode four signed exponents per row and shift each row by the three monomials at its listed time. Integer multiplicities on 10,300 distinct rows give the origin three times and all other rows evenly. This is the identity over the two-element field in [SZ-M1](sz.md). The common dilation law and density contradiction are paper arguments. SZ-C1 and C2 are independent of the identity. |
| HN-THREE | [Integer mesh](../scripts/check_hn_three.py), second routine for the two marked tetrahedra | Essential finite part of HN-C4. Integer Horner evaluation gives the minimum lower polynomial on the 513 mesh nodes. [HN-A4](transfer.md) and HS-R2 justify the remainder, interpolation, tail and passage from the weights to (1)–(3). The other input is an example. |
| HN-FIVE | [Finite linkage and wheel search](../scripts/check_hn_five.py) | Essential for PL-C1, M §6 and [PL-K1](plane.md). The linkage enumeration forces the alternating triple in some wheel. The second search excludes it with four labels on the attached graph. The exact norm and symmetry checks justify the geometry and the pruning. The combined graph has at most 100,585 sites. This checks the small graph needed after exclusion of one label. |
| HN-ANNULUS and HN-ANTIPODES | [Sector, square and pentagon tests](../scripts/check_hn_annulus.py) and [antipodal tests](../scripts/check_hn_antipodes.py) | PL-K2 and PL-A10, A17. Integer enclosures certify the spindle placement and the fixed return rotation. Exhaustive finite words and cases check the discrete alternatives. The crossing, safe paths, continuity and quantifier arguments remain in the geometry paper. |
| HN-PLANE-ANGULAR, HN-FIXED, HN-PROTECTED, HN-GROWTH, HN-SIMULTANEOUS and HN-SHELL | The corresponding [programs](../scripts) and their built-in rational parameters | PL-K3 and PL-A3–A19 identify the numerical margins and finite choices used in the simultaneous argument. Some modes also test earlier schedules. The 450 path trials, small weight partitions and conditional moment examples illustrate estimates proved for all inputs on paper. |
| QA-TEST | [Seven cross-checks](../scripts/test_tracked_examples.py) with the parity list, two winding fixtures, bar coefficients, marked sites and planar geometry | Re-expand parity by toggling exponents. Recompute the tetrahedron polynomial by first summing moments by degree and evaluating powers of the mesh index. The two independent orderings check the same finite calculations. The negative cases below guard against accepting modified data. |

## Regression and exploratory calculations

| ID | Coverage and limits |
| --- | --- |
| ST-ZERO | [Winding fixtures](../research/smith-toda-fixtures) and [cellular checker](../scripts/check_height_zero.py) give equal reduced Betti numbers with Bocksteins 2 and 0 at 3. ST-K1 covers these examples. No power operation at variable height is inferred. |
| CS-BAR | [Finite bar and subgroup code](../scripts/check_314.py) checks the finite ranges in CS-X1. Included are the integer differential, ranks, the two recurrences and the fixed-coset comparisons for seven named groups. The number of subgroup witnesses is not extrapolated from these groups. |
| CU-BAR | [Dual bar calculation](../scripts/check_curtis_detector.py) returns dimension and pairing one in stems 2, 6, 14, 30, 62 and 126. CU-P1 gives the relation count. The general detector argument and realization question are separate. |
| HN-LIFTS | [Lifting and wrap tests](../scripts/check_hn_lifts.py) implement HP-K2, including the singular example and 10,656 cyclic indicator comparisons. HP-A3–A4 and A14 prove the respective general estimates. |
| HN-TEST | Discover the eight test modules prefixed by `test_hn` in [scripts](../scripts). They check expansions, chord identities, local inequalities, malformed inputs, exact algebraic edges and saved descriptions. HP-K1 is the seven-test chord subset. |
| HN-COMPASS | [Compass program](../scripts/hn_compass.py) replays [sphere3](../research/hn-radial/sphere3.json) against the [chords description](../research/hn-compass/sphere3-chords.json). The 15,552 assignment tests are two lists of $6^5$. The result is a symbolic graph specification. |
| HN-NEAR | [Near-unit program](../scripts/hn_near.py) checks a [bipyramid](../research/hn-near/bipyramid.json) against the [saved output](../research/hn-near/bipyramid-output.json) including recovery at height 128. |
| HN-PLANE, HN-PLANE-SAMPLER and HN-OPPOSITE | Older parameters and variants. See HN-D4 and PL-D3, D11 in the [application ledger](applications.md). |
| HN-ANGULAR, HN-NINE, HN-PENCILS, HN-SCALES and HN-SPATIAL | Selected numerical and combinatorial checks in the research on higher lower bounds in three-space. See HN-D18–D25. |
| HN-STRIP and HN-LACUNARY | Selected strip and separated-distance instances. See HN-D26–D27. |

The [lattice inputs](../research/hn-certificates), [radial data](../research/hn-radial), [coordinate programs](../research/hn-compass) and [near-unit data](../research/hn-near) supply the example families. Their checked-in descriptions are comparison values. They do not select the program or the search logic. A point table certifies just the induced graph on the supplied points when the exact checks pass.

## Invalid inputs and evidence changes

**K2.** QA-TEST exercises truncated, repeated and changed parity rows and a changed time list, scalar and type changes to Bockstein fixtures, a changed bar bit, invalid scalar and local labelled data, a nonunit increment, a degenerate wheel and a false radical enclosure. The last three are isolated versions of PL-K4. The mesh test rejects an overoptimistic bound of $0.002$. In HP-K2 a repeated residue actually has too many lifts. It is a counterexample to dropping a hypothesis. CS-X1 includes three further invalid examples. These checks exercise finite failure modes. They cannot make a sampled statement uniform.

**K3.** For changes, run the driver with `--trial` while working. Preserve earlier findings and the old tagged evidence. After mathematical review and rechecking the consumers, a new version can be recorded with `--version VERSION --record` and verified by replay with the same version in that tree. The driver opens new records exclusively. Use the original tag to check an older record, since it includes the original inventory and release files. Changes to a main result also require a new complete paper and a new tag.

**K4. Evidence controls.** On an isolated copy before adding the labor table and this paragraph, a fresh recording with 180 inputs was replayed. An attempted second recording and a version outside the permitted filename format were rejected. In that copy appending an LF to the parity JSON made the hash check fail at that exact file. After restoring its bytes, changing the first saved exit code from 0 to 4 made the comparison fail at SZ-PARITY. Restoring the record reproduced all 29 outputs, including the 7 cross-checks and 56 HN tests. This was a test of the driver. The release uses the separate recording of the final files.
