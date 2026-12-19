# Verification and computations

**First working revision, 19 December 2026.** [Applications](INVENTORY.md) · [Findings](FINDINGS.md) · [Research](RESEARCH.md) · [SHA-256](SHA256SUMS)

CPython 3.12.16, assertions enabled, Git 2.50.1.windows.1. The scripts read local files. Supply Git repositories containing the pinned objects from the [inventory](INVENTORY.md) as `GI`, `Maroti` and `CFSG`. From this directory run the following commands, with a fresh output directory for the survey.

```sh
python -B -X utf8 Checks/survey.py GI Maroti survey
python -B -X utf8 Checks/models.py CFSG
python -B -X utf8 Checks/arithmetic.py
python -B -X utf8 Checks/recognize.py
python -B -X utf8 Checks/normalized.py
```

Compare standard output with the corresponding `.txt` file after normalizing CRLF to LF. The programs use no installed mathematical package. The survey and model check read source blobs without evaluating external programs from those repositories.

| ID | Computation and result | Scope |
| --- | --- | --- |
| S | [Survey](Checks/survey.py), [output](Checks/survey.txt). Two runs generated identical tables of 2,516 source files, 5,100 import records and 4,755 lexical events. The file lists, definitions of events and table hashes are determined by the script and its output. | The import traversal from `Workspace.Assembly.Main` locates passages to inspect. A lexical scan cannot establish completeness, formal soundness or an induction bound. |
| C | [Model comparison](Checks/models.py), [output](Checks/models.txt). Ten source prefixes and 38 data objects agree under the conventions in [G1.5](Notes/G1.md). In a separate in-memory run changing the first four characters of the 217-line expected digest from `1caa` to `2caa` caused assertion failure on `Blueprint/Catalog`. | Checks the version comparison for C1. Read the mathematical transport of representatives in [G1](Sections/G1.tex). |
| A | [Arithmetic](Checks/arithmetic.py), [output](Checks/arithmetic.txt). Includes strict-drop failures with binary rounding and 3,370,359 binary split cases. | Reproduces objections R1 and R2 and samples the replacement estimates. The quantified inequalities are proved in G4. |
| B | [Recognition](Checks/recognize.py), [output](Checks/recognize.txt). Includes a four-letter stabilizer chain, boundary valencies and reconstruction of several product actions. | Tests G5 conventions, including a tied orbital. |
| D | [Normalized intersections](Checks/normalized.py), [output](Checks/normalized.txt). All subgroup cases described in the script through degree four. | Tests E1 against direct enumeration, including empty outputs. |

The last three outputs were reproduced from the archived programs. No numerical extrapolation from a finite test is used in the theorem. The general arguments in the manuscript are required even if all these examples pass. The assembled paper and its author review are pending.

## Reading copy of 19 December 2026

The [computation register](COMPUTATIONS.md) gives the programs, results, checks on bad inputs, source objects and exact mathematical scope. The lead replayed A, B and D and the three additional Rev2 and Rev3 scripts from these files using CPython 3.12.16 with assertions enabled. The outputs agreed after line-ending normalization. The model comparisons gave the recorded 10 and 38 results and rejected an altered digest. The survey comparisons are as recorded above. The small rectangle checks test the counts and bounds, with coherence supplied separately by the orbital proof.

The assembled [reading copy](graph.pdf) includes P1 and E2 and the corrected class numbering. The 276 file references were checked against the pinned sources. The PDF was built by expanding the section inputs and running `tectonic --untrusted --only-cached --keep-logs graph.tex`. All cross-references resolve. The [source](graph.tex) also builds with its adjacent sections. Review of the whole paper is under way.

## At `graph-isomorphism-v1.0.0`

The [mathematical author reading](EDITION.md) supersedes the pending status of the first copy. It includes the two affine subproblems, the common colour palette and the bounds for the number and length of encoded moves. The [later classification checks](SOURCES.md#release-comparison) verify the inputs to G1 and G2 after the changes to the classification proof. The latest proof sections are unchanged since the reading in the edition record. The [release register](../../verification/releases.md) gives the edition and production controls. Program outputs after LF normalization are the ones recorded above and in the [computation guide](COMPUTATIONS.md). No execution of the full graph algorithm, proof-assistant build of the external sources or formalization of the arithmetic theorem is claimed.

## Final replay from the archived inputs

With the same tools and pins I ran all eight programs again, with a fresh survey directory. Each output matched the corresponding `.txt` byte for byte after CRLF to LF conversion. In the model test, substituting `2caa7959` for `1caa7959` at the head of the expected catalogue digest failed at `Blueprint/Catalog`. The range check in the [source register](SOURCES.md) returned the original totals and SHA-256 digests.

~~~text
GI 250 176 2d745ed4417b9317f3475bdc7b4921379a5ff267d8e640bde204a2f31bfa61ac
MA 26 22 58da67fd88fd282a9e9e395f1f51c36080c275056b21e59981eeaff827dc0313
~~~

The first number is the count of passages, the second the count of distinct files. The [release comparison](SOURCES.md#release-comparison) checked all thirteen stated ranges against both assembly texts after the last change in §15. The calculations cannot replace the proof of the machine bound.
