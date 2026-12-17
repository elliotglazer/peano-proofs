# Development of the polynomial density theorem

[Paper](../../../releases/v1.39.0/density.pdf) · [TeX](../../../releases/v1.39.0/density.tex) · [Problem](PROJECT.md) · [Findings](FINDINGS.md) · [Applications](../../../verification/density.md) · [Files](SHA256SUMS) · [Reproduction](../../../verification/r43/README.md)

The initial question was whether a dense family of binary matrices contains the two constant fillings of a principal square with one exterior. The present paper treats an independent alphabet in each degree, an arbitrary finite number of successive blocks and every finite degree in one assertion. An address is an ordered tuple with repetitions. Every tuple with an entry outside the blocks has a prescribed value, common to the whole configuration. Section 84.4 explains how to impose symmetries.

## Working arguments and their successors

| Input | What to read | Use in this edition |
| --- | --- | --- |
| Binary question, R34 | [Initial attempts and obstruction](../RESEARCH.md), [spectral obstruction](../pair-spectral-obstruction-2026-12-17.md), [binary source](../join/drafts/02/ordered-squares.tex), [review](../../../verification/ordered-squares.md) | The independent proof in Appendix H, including the sampler and edit arguments, supplies the proof used by §89. Lemma 42.1 is shared. |
| Four fillings, R35 | [Work on strings and arrays](../four/RESEARCH.md), [last source](../four/drafts/06/four-fillings.tex), [review](../../../verification/four-fillings.md) | The whole response needed for the increase of arity, the coupling in §13 and the structural lemmas in the appendices. |
| Quadratic alphabets, R36 | [Research guide](../letters-root/RESEARCH.md), [last source](../letters-root/drafts/03/quadratic.tex), [review](../../../verification/quadratic.md) | The order and legality conditions for the quadratic case. Section 85.1 specializes the arbitrary-height proof to give all the fillings. |
| Higher degree, R37 | [Research guide](../higher-root/RESEARCH.md), [findings](../higher-root/FINDINGS.md), [last source](../higher-root/drafts/08/polynomial.tex), [review](../../../verification/polynomial.md) | The main induction through §84, now with the needed earlier lemmas supplied in the manuscript. |
| Multidimensional polynomial Szemerédi | [Archived text](../../../verification/r43/previous/releases/v1.0.0/sz.tex.txt), [research](../../../RESEARCH.md#multidimensional-polynomial-szemerédi), [review](../../../verification/sz.md) | Section 85 replaces the old deduction of finite recurrence. Appendix I retains the independent projection results. |
| Fixed arity and binary squares | [Original research](../finite-uniform/RESEARCH.md), [earlier paper](../finite-uniform/regressive.tex), [calculations](../finite-uniform/checks/README.md), [applications](../finite-uniform/LEDGER.md) | The separately issued 26-page argument is revised in §§86–90. Its new restriction on descriptions is essential. |

For the cyclic problem use [the paired paper](../../../releases/v1.30.0/paired.pdf). For sharp frequencies, stability and phase obstructions use the [quantitative guide](../phase-root/RESEARCH.md) and [later refinements](../phase-root/log/RESEARCH.md). A positive frequency by itself does not give the sharp constants there. Conversely the sharp binary estimate for a particular density does not give the present theorem at all positive densities.

## New working notes

* [The interfaces](notes/joins.md) give the two-bit test illustrating the loss of a joint distribution, the off-diagonal schedule, the convolution convention and the calculation on the sign quotient.
* [Polynomial returns](notes/recurrence.md) compares ordered and unordered multiplicities, supplies the lower-mean calculation, and separates conditional expectation, joins, relative kernels and the lower example.
* [Cutoffs](notes/cutoffs.md) explains where the space for the physical construction comes from, how a cutoff is changed, which computations can restart, and how to impose a common exterior in the repeated construction.

## Mathematical reports

The three retained reports record the internal reviews, including objections. They refer to the sources identified in the [version table](../../../verification/r43/drafts.tsv). The [findings](FINDINGS.md) follow the changes to the released text.

* [Strings, Gaussian and field comparisons and Appendix H](reviews/joins.md) reads version 06 and checks the relevant changes through 08.
* [Binary proof and description sizes](reviews/binary.md) gives the counterexample to the unrestricted rank reading at 06 and checks the amendment at 07.
* [Consequences and computations of projections](reviews/applications.md) checks the return from the limiting laws to finite words, both sampling conventions, the recurrence deductions, §90 and Appendix I. It uses the structural and rank arguments as inputs.

## Developing the text

The working editions are preserved as their assembly instructions, local source fragments, ordered interval tables and input digests. This retains the mathematical revisions without eight copies of the common chapters. The [program](assemble.py) produces an ordinary stand-alone article. The [source list](sources.sha256) locates the shared material, the [range table](ranges.tsv) identifies the contributions, and the [label table](../../../verification/r43/crosswalk.tsv) locates the arguments in the output. The earlier article files survive as research inputs. They are superseded for reading the present theorem.

1. [01](drafts/01/assemble.py) combined the qualitative proof and the finite group application. [02](drafts/02/assemble.py) distinguished outcomes on a supplied law from those obtained by choosing a law, and added the lower mean and analytic appendix.
2. [03](drafts/03/assemble.py) integrated the cutoffs and the underlying binary proof. The provisional R40 path in the earlier program has been replaced by the R43 archive path.
3. [04](drafts/04/assemble.py) is the reconstruction of an intermediate text from the retained assembly material. [05](drafts/05/assemble.py) corrects the navigation. [06](drafts/06/assemble.py) includes the corner and counting clarifications. The digest of the generated text identifies each version.
4. [07](drafts/07/assemble.py) includes the corrected [description rule](drafts/07/descriptions.tex), [prefix verification](drafts/07/prefix.tex) and [inventory of instructions](drafts/07/inventory.tex). [08](drafts/08/assemble.py) clarifies the Boolean case. The [release](assemble.py) also clarifies the marker notation.

The public assembly programs use the current local paths and digests. The [original draft digests](../../../verification/r43/original-drafts.tsv) identify the texts reviewed. The generated readings differ in links only. See [the correction log](FINDINGS.md) and the reconstruction at 04. The [binary handoff](../finite-uniform/README.md) preserves the earlier mathematical material with four changes to links or invocation, documented [here](../../../verification/r43/README.md). HJ37-F13 in the [older record](../higher-root/FINDINGS.md) concerns a preliminary version of `readings.tex` whose exact text is missing. Its digest is metadata. The [complete later input](../higher-atoms/drafts/05/readings.tex) was available for the application. No result relies on identifying the missing version with this one.

## Further work

The general proof gives a terminating search for a successful dimension. A natural next question is whether the arithmetic accounting in §§87–89 can be repeated for general alphabets. A solution would need a bound for the varying height and the common tables used in the induction. Even in the binary case, a mechanical transcription of the rank argument would allow a much closer estimate of the necessary arity. The paper gives neither a claim of optimal arity nor a formal PA certificate.
