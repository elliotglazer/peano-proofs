# Research guide for the arbitrary pair alphabet

See [the scope](PROJECT.md) and [claim records](LEDGER.md). These are the R36 changes to the R35 proofs. Useful earlier work is in the [finite Ramsey record](../ramsey/RESEARCH.md), the [frame record](../frames/RESEARCH.md), and the [disjoint-rank and sampling record](../lower-pair/RESEARCH.md). The original preprint is identified in LG-01. The source applications, including unpublished ideas proved in the project, have a separate inventory.

## Routes and revisions

1. The ordered proof already treats arbitrary hierarchies. The [first transfer](drafts/01-transfer.py) reconstructs the first transferred TeX versions from the fixed R35 sources. It changes the degree-two examples in [ordered](drafts/01-ordered.tex), expands the directed pair changes and measurements in [geometry](drafts/01-geometry.tex), changes the within-column letter in [frames](drafts/01-frames.tex), and specializes the early [rank argument](drafts/01-profile.tex) to the reservoir. These are edited adaptations. The first transfers predate the effective, potentially nonmaximal polar projection and should not be used as complete R36 statements. The second geometry and frame snapshots adjust the presentation.
2. For a one-reading alignment it is important to remove foreign classes before normalizing the test. Treating the frame period directly as an imposed event on the displayed entries would lose the size factor from conditioning on the visible map kernels. The [frame check](checks/density.py) includes the erroneous denominator as a negative test. LG-03 and LG-04 identify where ordering, conditioning and the size of the selected spans enter.
3. The [original one-reading lemma](drafts/01-relations.tex) was strengthened in [the next version](drafts/02-relations.tex) to state explicitly that the assigned coordinate at a mark is common to the readings at which it is active. This does not by itself give the mixed relation assertion needed to delete arbitrary marks in the auxiliary product. See [the comparison note](notes/prediction.md), including the failed shortcut, the common translation after truncation and the finite quotient and hidden-bit calculations. The [second draft across readings](../letters-root/drafts/02/relations.tex) writes out the subgroup preimage calculation also for nonsplit groups.
4. The initial extension of the polar argument concerned a single prime field. [Profile 02](drafts/02-profile.tex) and [03](drafts/03-profile.tex) work out the reservoir conditions. [Profile 04](drafts/04-profile.tex) and [05](drafts/05-profile.tex) introduce effective verticals and explicit finite-list comparisons. The [current shear](shear.tex) uses a one-sided comparison of support counts. The [freezing proof](freeze.tex) passes from effective relations to the normalized finite diagrams. [Projection note](notes/projection.md) gives examples where a simpler deletion test fails, along with the precise remedy. It also distinguishes an arbitrary short restriction from an eventually exact initial restriction.
5. The partial [TeX reader](read.tex) includes the proof modules and selected neighboring inputs. [Reader 01](drafts/01-read.tex) and [reader 02](drafts/02-read.tex) record development before neighboring sources were pinned to their respective snapshots. The final reader uses the paths to the versions consulted for the comparisons. It is intentionally partial and leaves references to omitted chapters. The full assembly is the reference for numbering and final dependencies.

## Reproduction

The checks are supplementary finite comparisons. The proofs do not rely on their output. Run with Python 3.9.6 or a compatible interpreter, with assertions enabled, from this directory. All inputs are explicit in each script. The [density](checks/density.txt), [two-site compression](checks/freeze.txt), [mixed-group](checks/mixed.txt), [restricted-polar](checks/nonextendible.txt), [joint prediction](checks/prediction.txt) and [one-reading](checks/relations.txt) outputs are preserved.

```sh
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c INPUTS.sha256
for c in density freeze mixed nonextendible prediction relations
do
    python3 "checks/$c.py" | diff - "checks/$c.txt" || exit 1
done
```

For the partial typeset comparison one can use Tectonic 0.17.0 with a TeX bundle providing the packages in [the preamble](../arity/preamble.tex). The earlier inputs in [the source list](INPUTS.sha256) identify particular readings. If a dynamic neighboring chapter has since changed, use the recorded digest to identify its matching snapshot in the cumulative handoff. For further work, first check each assembled invocation against LG-05 through LG-11, in particular the preservation of the marks' full law, the precise effective vertical, and the order of the cutoffs before the array sampling. No claim on higher degrees is made here.
