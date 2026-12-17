# Research handoff for ordinary moments and Gaussian roles

17 December 2026 UTC. This directory supplies article sections 46–54 of the higher-degree project. It is an author-checked component with the [precise inputs](PROJECT.md) and [claim map](LEDGER.md). The assignment covers one branch of the proof. It carries no separate tag, release claim, computation required as an axiom or claim of formal verification. No preprint text, archived PDF or third-party code is included. The original working notes, proofs, review and diagnostics below retain their own scopes. The enclosing archive supplies the integrated paper, common input checks and release decision.

## Development and corrections

**HG-F01.** [Finite reductions](notes/finite.md). The choices in HG-D01–06 were developed before or alongside the proof. The variable-length induction using a new function space for every recurrence was avoided by a finite fluctuation bound. Unbounded Hilbert dimensions were treated through regularization and finite profiles. Uniform power-score control changed the puncture argument. The numerical two-stage library in §54 was needed because repeatedly selecting a limit probe based on the last selected limit could increase logical depth with the number of roles. The initial list uses no such substitutions. A true contraction at a structured step is used to check a positive margin, after which the geometry and comparisons refer to one fixed finite approximation. [HG-J02–04](review/downstream.md) check the resulting scope. A hypothetical consumer requiring exact identification with the true contraction would need another proof.

**HG-F02.** The initial [ordinary argument](drafts/01-ordinary.tex) wrote its pin-field symbol without distinguishing the enlarged base of the relative square. On reading 45.1 and the free mask rule, I changed to the [explicit two-field form](drafts/02-ordinary.tex). Every reference to the projection in the common raw endpoint formula now uses the enlarged base, every positive multiplier the free comparisons. See [HG-J01 and HG-J05](review/downstream.md) for the one-way inclusion and the use at §84. No assertion identifying a general marked common-zero field with the free field is needed.

**HG-F03.** Point moments matter in 61.1. A limiting bound for every fixed approximation cannot by itself justify an arbitrary moving diagonal in 49.4. For example, make the jth sequence zero except at window j. There let it be the invariant constant array of value j² on an event of probability j⁻⁶, zero elsewhere. Every fixed approximation tends to zero in all moments. Its j=n diagonal has mean square tending to zero and fourth moment tending to infinity. The [first transport draft](drafts/01-transport.tex) used integrated closure without the explicit order qualification. The [second draft](drafts/02-transport.tex) requires the iterated limit, an appropriate slow realization, or target arrays with their own integrated higher bounds. For a true contraction Cauchy–Schwarz and Jensen give those bounds. The first drafts of [tests](drafts/01-tests.tex) and [sampling](drafts/01-sampling.tex) invoked closure for the convex probes. The revisions [tests](drafts/02-tests.tex) and [sampling](drafts/02-sampling.tex) now include the fixed even moments of all rational combinations in the common diagonal, whose bounds are uniform after the fixed-index limits. The final radial projection decreases point magnitudes. No fast diagonal is used. These changes cover 53.6, 54.2, the product conditional identity and the restrictions of §61.

**HG-F04.** The first finite subgroup checker skipped proper intermediate subgroups of an already considered cyclic extension. Its own annihilator test failed. [HG-C02](checks/README.md) records the failed script and sanitized failure and the correction. The checker supplied no lemma to the proof. The corrected checker was rerun, including the failure controls. [HG-C01 and HG-C03](checks/README.md) cover binary signs, odd charges and exact transport in independent finite tests.

## Editions, controls and reproduction

All nine modules have complete [first drafts](drafts/) with first-draft prefix `01-`. The active copies of ordinary, transport, tests and sampling use `02-` there, with all other first drafts unchanged. The [joined reading](review/downstream.md) records its own editions and the subsequent recheck of the polar group's second drafts. The article sources form the local, original proof. The guides, ledgers, diagnostic scripts and results are original work for this project. The research guide uses [Protocol A](https://github.com/elliotglazer/peano-proofs), edition 2 with the 16 December 2026 handoff amendment, local digest `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`. Source provenance and the exact HJ-H edition are specified in [PROJECT](PROJECT.md).

For typesetting use the enclosing book's build. A partial reader with Tectonic 0.17.0 on the existing arity preamble, a document opening, inputs in the stated order and a document ending compiled both article editions. An underfull vertical box in the standalone reader and cross-references to other sections are outside the mathematical checks. The temporary harness and local typesetting cache do not form part of this handoff. To replay the [arithmetic controls](checks/README.md) from this directory, use the Python 3.9+ standard library. Each result is a short plain-text record. The last command checks the file hashes.

```sh
python3 -I -B checks/codes.py | diff - results/codes.txt
python3 -I -B checks/balance.py | diff - results/balance.txt
python3 -I -B checks/transport.py | diff - results/transport.txt
shasum -a 256 -c SHA256SUMS
```

To continue, compare the integrated sections with these active files and recheck any changes in the comparison-square hypotheses, calibration of the product probe, activation choices or mixed moment tests. The first drafts preserve earlier wording, and the findings above describe which arguments pass to the active versions. The local author review did not identify a remaining obstruction under the stated inputs. Adjoining article sections require their own verification.

## Subsequent checks, 17 December

**HG-F05.** A detail in the early HG-D02 should be read with the repeated generator-set condition in [ordinary](ordinary.tex) lines 376–385. If batches need not contain the same generators, take more than twice the exponent times the number of possible sets of generators before extracting the repeated batches. The earlier shorthand about twice the exponent alone was not used in the manuscript. The finite bound can use $2^{|D|}$ possible sets on a fixed group $D$.

**HG-F06.** The [affine review](review/affine.md) checks the linkage through 79.2 of two distinct arguments, including selected readings in Chapters 69–75, the proper-axis implication of Chapters 76–78 and the scope of its initial hypotheses. The additional [arithmetic controls](checks/README.md) retain both faulty first diagnostics and corrected tests. They do not change the proof. Replay from this directory with the same Python convention.

```sh
python3 -I -B checks/addresses.py | diff - results/addresses.txt
python3 -I -B checks/geometry.py | diff - results/geometry.txt
(cd review && shasum -a 256 -c AFFINE.sha256)
```
