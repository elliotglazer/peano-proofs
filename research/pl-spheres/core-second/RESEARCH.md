# Analytic core · second mathematical reading

[Scope and trust boundary](PROJECT.md) · [Source inventory](sources.sha256) · [Local manifest](SHA256SUMS) · [Optional diagnostics](diagnostics.md)

**Disposition on C04 and A4.** The analytic estimates supply the applications I checked when read with the dimensions, complete common slice and product qualifications below. I found no further analytic obstruction in those applications. The standalone wording deserves three explicit restrictions. This is a scoped mathematical review by another member of the author project. No formal derivation, third-party refereeing, combined-release verdict or check on a later unlisted version is implied.

## Source bindings

* **C04** is [the analytic core draft](../core/drafts/04/SHA256SUMS), manifest SHA-256 `a28bf8850a5f7bb0fa932fc3f906ec9a2ca1fe1b6ef0beddfc5d0a4367083bf8`.
* **A4** is [the lower-dimensional draft](../low/drafts/a4/SHA256SUMS), manifest SHA-256 `bd5fed2a278bfa388ea49267f629bdb0a2bedfdc848ef52577c8d3b7071d006a`. Its [shared list](../low/drafts/a4/CORE.sha256) has SHA-256 `e1cf013bfbe678102329e266e83bfb825c8d206a1f4505db02e692606831c7ab`. I checked all seven listed core hashes against C04 and the two other shared hashes against [the high-dimensional archive](../high/history/01/moves.tex) in history 01. Those two files are outside my analytic scope. The local TeX files and the supplied PDF identities were checked through the manifests. My mathematical reading was on the TeX.
* The earlier [core review](../low/checks/core.md), [arithmetic review](../low/checks/arithmetic.md), [geometry](../low/checks/geometry.md), [surgery](../low/checks/surgery.md), [A4 verification](../low/VERIFICATION.md), [findings](../low/FINDINGS.md) and [previous limits reading](../low-second/limits.md) give context and earlier interpretations. The mathematical review below records the direct calculations and countertests on the pinned files. I use the local analytic derivations in C04, with the stated hypotheses, for every required analytic input in this reading. The literature attributions of A4 outside this scope remain in its own source register.

## Questions, objections and application checks

| IDs | Location | Judgment for the pinned texts |
| --- | --- | --- |
| [CS-01](pointed.md) | C04 limits 31–37, 265–273 | The earlier slice must have the same full domain as a complete reference slice. A stationary open flat ball disproves an unconditional reading. A4 uses either an exhaustion and domination, global equivalence, or a local conclusion. |
| [CS-02](pointed.md) | C04 limits 277–288, 325–345 | In co:pictures require source dimension equal to target dimension, and test success for the diffeomorphism conclusion. The equator test refutes omission. All actual manifold-to-manifold uses respect these constraints. |
| [CS-03](toolkit.md) | C04 coding 1–207 | A single table and a finite-list infinitude predicate suffice even when starting indices vary with chart and order. Varying short intervals are covered by bounds for physical derivatives. |
| [CS-04, CS-04i](toolkit.md) | C04 comparison 3–368 | Cut-time regularity, singular part of the weak Hessian, sign of hinge comparison, partial radial bounds, torsion and the small-loop multiplicity calculation. |
| [CS-05a–d](toolkit.md) | C04 evolution and estimates | State the Sobolev and parabolic parts expressly in dimensions two and three. The order-two loss fails on a four-torus. Retain the algebraic curvature identity in all fixed dimensions. Effective solution and continuation, scalar heat and Poisson, support direction in co:shi and the initial-data estimate survive the restriction. |
| [CS-06a–d, CS-07](pointed.md) | C04 limits 3–345 | Common product hypotheses, uniform chart sizes, noncircular frame induction, terminal distance, inner coverage and approximation of a prescribed finite jet order. |
| [CS-08a–d](harnack.md) | A4 harnack 23–161 | An exact finite-parameter identity gives the three defect blocks, including the necessary time connection correction. Only the dimension-independent local variation formula enters in the extra dimension. |
| [CS-09a–d](applications.md) | A4 ancient, distance, positive, entropy, neighborhood, third, standard, persistence and canonical | Checks the actual radii, products, derivative allowances, selection order, transfer of tests and limiting completeness. No unqualified local-to-global inference is needed. |
| [CS-10a–b](diagnostics.md) | Both versions | Exact finite sign checks, negative controls and replay. No essential computation. |

I reported CS-01 and CS-02 for explicit revision. CS-05a confirms the dimension restriction used in the proof. These are mathematical qualifications of the **initial** statements. The section numbers and hashes in this record are intentionally fixed to the pre-amendment drafts. A check of a later assembly must compare the amended statements, their proofs and their unchanged uses separately.

## Replay

From this directory, check the records and both complete archived lists with

```sh
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c sources.sha256
(cd ../core/drafts/04 && shasum -a 256 -c SHA256SUMS)
(cd ../low/drafts/a4 && shasum -a 256 -c SHA256SUMS)
sed -e 's#  ../core/#  ../core/drafts/04/#' -e 's#  ../high/#  ../high/history/01/#' ../low/drafts/a4/CORE.sha256 | shasum -a 256 -c -
```

The final command uses the archived copies for the shared-input names that were relative to the original build. The [diagnostic record](diagnostics.md) gives the exact Python calls, tested ranges and expected output files.
