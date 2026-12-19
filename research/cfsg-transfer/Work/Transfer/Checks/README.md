# Notes on tracing applications

[Mathematical scope of the 33 programs](COMPUTATIONS.md) · [Catalogue replays](FIXED.md) · [Source references in the paper](../APPLICATIONS.md)

## Corpus

The argument in [the paper](../transfer.tex) concerns the proof at [the pinned classification theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Statement.lean#L3709-L3724). Here are some checks made while studying its exceptional inputs. A textual search is useful for finding a candidate. It cannot tell whether the theorem is used, in which specialization it is used, or whether a method hidden in an imported library transfers.

[The source indexer](source_survey.py) takes a local Git repository containing the stated revision and an output directory as arguments. For example, run the following from this directory.

~~~text
python source_survey.py /path/to/CFSG survey
~~~

The script reads the two source trees and three top-level Lean files as data, with lazy fetching disabled. It compares the length-delimited Git blob of each file with its tree entry. The output records paths, object identifiers, byte counts, line counts and literal matches in UTF-8 text, and separately probable imports. Import lines are skipped for the token search. Comments and quoted strings can still contribute. The results concern these source files only. In particular this search does not cover dependencies downloaded by Lake.

The run on revision `a41915e0ff87cecea74bdae2913db9b498a39c90` read 228,489 files totalling 2,155,990,314 bytes. Of these, 203,945 lie under `CFSG/`. The digest of the resulting source table in Git tree order, using UTF-8 and LF, was

~~~text
83097d70916056bae3ed5ca69d02e5665ca4d15958433ac2969085c645479993
~~~

The two generated tables are local search aids. A reader can regenerate both. The mathematical evidence consists of the identified arguments and the proofs at their actual uses.

A second [textual search](exceptions.py) looks for operations such as well-founded recursion, closures and coefficient extensions. The [current source indexer](application_index.py) compares the assembled paper with the sections and their two bibliography fragments, then reads each cited source blob. The [earlier program](applications.py) applies to the older assembly before the bibliography additions. With the temporary output kept outside the research archive, run

~~~text
python exceptions.py /path/to/CFSG /path/to/events.tsv
python -B -X utf8 application_index.py /path/to/CFSG --self-test
~~~

The first command gave 59,393 candidate matches and SHA-256 `52e831a91e395edf207aa5cfaa9c4c5ea05c7b4e9d1adc082518e1dddd485782` for the output. This string search handles common comment forms and skips imports. It cannot determine which terms occur in a compiled dependency or which cases of a general theorem are required. Examples of the mathematical follow-up include [Noetherian arguments](../T28/Geometry.md), [characteristic-zero calculations](../T03/Analysis.md), [Clifford algebras](../T11/Clifford.md), [cohomology](../T09/Cohomology.md), [word groups](../T16/Words.md) and [trees](../T20/Trees.md).

## Generated proofs and fixed data

The textual survey finds an explicit `sorryAx` expression in two pieces of proof-generating code. In [AddThm, 9–17](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Certificates/Kernel/Common/AddThm.lean#L9-L17) and [RawGen, 56–68](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Kernel/Sporadic/RawGen.lean#L56-L68) it belongs to the `debug.proofAsSorry` branch. This observation establishes nothing about which options any build used. We do not infer correctness from searches for particular strings, successful execution of a generator or the status of any proof object.

The argument for a fixed table uses a specified finite test or a proved recognition implication. See the [bounded implication](../T30/Instances.md), [finite words](../T29/Finite.md), [orders and marked actions](../T11/FixedData.md) and [three further replays](FIXED.md). These specify where the paper uses a mathematical argument or a concrete calculation. The [recursion note](../RECURSION.md) gives bounded versions of less immediate recursive definitions.

## Two uses of compactness

At [BrauerBlockLift, lines 169–190](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ZStar/BrauerBlockLift.lean#L169-L190) the source gives the discrete topology to a finite monoid $M$ and applies a compact semigroup theorem to the positive powers of $a$. Here is a uniform bound for precisely the required conclusion.

Put $m=|M|$. Among $a,a^2,\ldots,a^{m+1}$ take $a^i=a^j$ with $1\le i<j\le m+1$. Right multiplication gives periodicity from $i$ with period $d=j-i$, whether or not $a$ is invertible. Take $r=m!$. Since $r\ge i$ and $d\mid r$, iterating the equality $r/d$ times gives $a^{2r}=a^r$. Thus $n=r>0$ works by induction on a bounded equality test, also for $m=1$. The group algebra application can equally take the larger factorial in [the character argument](../T04.md).

At [RootWeightOptimalFiltration, lines 157–168 and 310–318](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/RootWeightOptimalFiltration.lean#L157-L318) the compact set in the second use is a real unit sphere. The same periodicity argument is inapplicable. [The rational argument](../T15.md) minimizes squared length subject to the finitely many inequalities of unit shift, then compares the resulting filtrations. The positive shift, the parabolic obtained and the invariance under the indicated automorphism are part of the conclusion used.

## A Noetherian assertion

At [InnerTwistAffineCoordinates, lines 125–151](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/InnerTwistAffineCoordinates.lean#L125-L151) finite generation is invoked for an arbitrary Hopf ideal. The line construction in the same file uses this at line 294. In [BorelInnerTorus, lines 83, 113, 157](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/BorelInnerTorus.lean#L83-L157) the operation used is instead the bijectivity proved at lines 104–121, by composition of two bijections. The generalized line theorem is unnecessary there. [Section 4 of the centralizer argument](../T03/Centralizers.md) also constructs the finite system for a given list of equations directly. Its degree bound concerns the supplied generators, without a bound on generators of an arbitrary ideal.

## Replay of the model comparisons

A second run of the [sporadic calculation](../T29.md) used fresh files read at the specified Git revision for all [74 listed inputs](../T29/objects.tsv). Each raw blob was checked against the path in the revision tree as well as the recorded object identifier, before running the command below from the transfer directory.

~~~text
node T29/native.mjs /path/to/CFSG
~~~

The full command exited successfully. All 25 numerical rows and the intermediate counts agreed with [the recorded output](../T29/results.txt), including the 501 products for index 24. The negative tests in the two scripts ran in this invocation. The run verifies the implementation against those inputs. The order and presentation arguments and the separate treatment of index 25 still require their mathematical proofs, as specified in [the literal comparison table](../../T29/Catalogue.md).

## Numerical checks of the assembled argument

Use a Git repository containing the immutable source revision and the data it names. The working tree need not be checked out. From this directory, with Python assertions enabled, run

~~~text
python -B -X utf8 replay.py /path/to/CFSG --compare expected
~~~

To retain another copy of the outputs use `--record` followed by a new directory. To run one specified calculation append, for example, `--only T22/check_twins.py`. The process returns failure on a nonzero exit, an assertion failure, an absent object or any difference from the recorded output after CRLF normalization. The implementation uses CPython 3.12.16 with NumPy 2.3.5, Node.js 24.24.0 and Git 2.50.1.windows.1. The first edition of the working paper had 25 programs. Seven further calculations were added at the first review. With the independent 31,671-point action this gives 33 programs. We repeated all 33 in a single run against [the recorded outputs](expected/). The complete run exited successfully. All source comparisons used unmodified blobs from AxiomMath revision `a41915e0ff87cecea74bdae2913db9b498a39c90`.

The program reads the fixed source revision directly and materializes selected data as needed in a temporary directory. Some checks read the Git object store directly. The additional raw file for the second quaternion check is [the centralizer file](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/SmallOddCore/J3Cent.txt), object `ecb0f1114a12dc99b008242e31d7061d90927658`. Three earlier internal inputs have the following SHA-256 hashes.

| Input | SHA-256 |
| --- | --- |
| [Signed word list](../../../Shared/catalogue_data/words.json) | `49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198` |
| [Thompson images](../../../B7/data/ThImages.txt) | `cbcb459ea21d52abf86b66273669944dfc70d24445816f9d219de9f137e977cd` |
| [Model data](../../../B7/data/sporadic.json) | `72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75` |

The programs, expected outputs and calculations are covered by the [working manifest](../../SHA256SUMS). They include negative tests on altered relations, wrong ranks and changed matrix entries where indicated in the supplements. The mathematical purpose and limits of a particular calculation are given in its numbered supplement. Some are independent checks of a second argument. None is a test of the classification on randomly chosen groups, and these runs do not include all of the closed calculations used by the cited proof.

## Version `cfsg-transfer-v1.0.0`

[The complete reproduction guide](EDITION.md) links the preceding records and the additional proofs, scripts, data and controls for the revised paper. Run the current indexer above from this directory. The archiving convention is UTF-8 with LF. Compare software outputs after CRLF to LF conversion.
