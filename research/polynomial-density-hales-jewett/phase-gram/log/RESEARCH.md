# Guide to the two proofs

Start with the [problem statement](PROJECT.md) and [claim inventory](LEDGER.md). The earlier [R38 guide](../RESEARCH.md) describes the five-effect measurement, conditional recovery and the direct quadratic proof used here. The new arguments answer two distinct questions.

## What gives the gap without a high-degree representation?

Consider a random derivative with a large fresh set as increment. The [derivative note](notes/derivatives.md) explains the choice of signs and one joint law for all stages. If the phase is not a sign, a largest nonsign entry can often be detected in the next derivative by changing one bit. This leaves a case where only singleton squares are nontrivial. Its cost comes from the imaginary part of the scalar multiplying the derivative. For signs the problem reduces to a calculation on ordinary finite binary polynomials. The [proof](direct.tex) returns to the original sites when constructing the labels.

This yields the boundary description and a definite positive separation. It leaves room to improve the constant or describe the first interior circle for general arrays. The separate [finite abelian argument](../../phase-bias/log/drafts/03-gap.tex) gives the sharp gap in that category. See [the review](notes/neighbors.md) for the order-four orbit correction. No argument for moving arbitrary exchangeable arrays to the sharp constant by this short route is needed for the recorded result.

## How can the zero part be discarded for fifth roots?

The marked test in the earlier Walsh argument applies before averaging any Fourier coefficients. On well separated scales this removes off-diagonal entries in the first loop bit, independently of what happens on all later loops and edges. The [ordered test note](notes/ordering.md) explains why doing this once is insufficient, and why a separate estimate for the row of pairs incident to that loop is decisive. The [proof](tail.tex) groups the waves by their suffixes before using the dephasing estimate. The [application note](notes/fifths.md) checks the passage to entire coherent sign tables, their random restrictions and the two exceptional components.

## Versions

The manuscript sections and tests were written in this project. The mathematical notes are edited records of the work and critiques, with arguments reconstructed from these drafts where indicated. They exclude private correspondence. The labels PGD below and in the [findings](FINDINGS.md) refer to these versions.

| Snapshot | Content |
|---|---|
| [01](drafts/01/direct.tex) | First direct construction, including the joint derivative list. |
| [02](drafts/02/tail.tex) | First projection proof by successive scales. The original font choice for the scale vector was changed for the available typesetter. |
| [02a](drafts/02a/tail.tex) | Exact reconstruction of the intermediate typeset version by replacing `\mathbf N` with `\vec N` in 02, checked against its recorded digest. |
| [03 direct](drafts/03/direct.tex) and [03 tail](drafts/03/tail.tex) | Clarified the nonsign witness and added the explicit finite ordered formulation, including permutation averaging. |
| [04 direct](drafts/04/direct.tex) and [04 tail](drafts/04/tail.tex) | Current sections. Clarified invariant tests on extensions and named the sign-inversion and label-frequency arguments for rigidity. Smoothed the prose of the scale estimate. |

The [controls](checks/README.md) distinguish examples from mathematical proofs and give local reproduction instructions. The [pin check](checks/pins.py) verifies exact inclusion after conversion of R38 reference names to printed numbers. Further edits require rechecking the conjugation, marker placement, ordering and projection steps listed in the ledger. The older R38 inventory intentionally excluded this separate work.
