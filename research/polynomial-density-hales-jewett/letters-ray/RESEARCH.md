# Reading and reproducing the projection argument

The [scope](PROJECT.md) gives the parameters and exact assumptions. Read [pure scores](setup.tex), [packing](../letters-orbit/packing.tex), [coherent labels](coherent.tex), then [selection](../letters-orbit/selection.tex). The first application is `cp:extract` at the end of selection. For the second, read [relations across readings](../letters-root/relations.tex) and [the averaged product](../letters-activation/ghost.tex). The [verification ledger](LEDGER.md) records the applications and source numbers. The [development notes](notes/development.md) preserve the alternative constructions, negative examples, obstacles and repairs. [Findings](FINDINGS.md) records versions, objections and disposition.

The key distinction is between projecting a function on a whole tested clique and finding one projection that survives when different words have different available pairs. The scores on a large common clique remain positive. Retain a finite list of almost maximizing rays there. For each bounded extension, the full list restricts bijectively to the list on the smaller clique with probability tending to one. Intersections of tests are handled by composing these restrictions. The choice of a single ray is deferred until the numbered diagram can be fixed. No assertion of uniqueness of the optimum is needed.

| Material | Role |
| --- | --- |
| [First draft](drafts/d1/coherent.tex) and [initial normalization](drafts/d1/setup.tex) | Original label argument with full joint deletion assumed |
| [Second draft](drafts/d2/coherent.tex) and [score input](drafts/d2/setup.tex) | Allows the zero section of an additional auxiliary factor for the joint comparison |
| [Current normalization](setup.tex) and [current coherence proof](coherent.tex) | Prepared for integration, with numerical source locations and the same label argument as draft 2 |
| [Input bindings](INPUTS.md) | Exact comparison versions, including earlier linked articles |
| [Diagnostics and replay](checks/TESTS.md) | Two Python 3.9 checks without third-party dependencies |
| [Manifest](SHA256SUMS) | Byte bindings of this directory, excluding the manifest itself and local build aids |

These are original proof, working and verification files for this contribution. Earlier frozen materials reside in their parent projects. No third-party text or extraction is included. The preprint in [the input bindings](INPUTS.md) is credited for ideas. The local proof is independent of the truth of its assertions. No open issue is identified in this transport argument at the reviewed versions. Changes to the compatibility assumptions, conditional control or auxiliary sections should trigger the checks in `RY-07` through `RY-13` before using the result. Review of a subsequent full assembly belongs to the joint verification record.
