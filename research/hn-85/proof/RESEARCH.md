# Research guide for the lower bound

The problem is to bound the order of a planar unit-distance graph requiring at least six colours. Complete its edge set on the same points. This completion preserves failure of a five-colouring and supplies the translated unit edge in Proposition 3. The point count descends to the initial graph. The count of all unit pairs belongs to the completion.

## Revisions and evidence

* The [H84 original notes](history/H84-NOTES.md) include the area, repair, crossing and Fourier developments R01–R13 and the earlier corrections F01–F16. The [published H84 article](https://github.com/elliotglazer/peano-proofs/blob/public-v1.44.0/releases/v1.44.0/lower.tex) proves 84 vertices and 451 pairs. Its [evidence](https://github.com/elliotglazer/peano-proofs/tree/public-v1.44.0/research/hn-bounds/lower) retains its own scope. H79, H82 and H83 were working revisions. The notes describe the earlier 74-vertex estimate. No separate H74 paper or standalone H79 research ledger was recovered.
* The [H85 working notes](history/H85-NOTES.md) and [corrected supplement](history/H85-supplement.tex.txt) explain the new use of equilateral completions and odd harmonics. The supplement used H84 to settle all orders below 84. Its [distance program](history/H85-dual.py.txt) checked the last order. These files are historical.
* The [standalone article](manuscript.tex) establishes 85 vertices and 458 pairs directly. The [inventory](INVENTORY.md) identifies every mathematical dependency. The [current findings](NOTES.md) explain the sign correction, its counterexample and the revised applications, and the [checks](CHECKS.md) reproduce the computations. No historical article or exploratory optimization is needed to run them.

## Working calculations

The [source pins](history/PINS.md) identify the originals, edited extracts and numerical arrays. The [historical manifest](history/H85-inputs.txt) belongs to the supplement only. The [current manifest](SHA256SUMS) covers the distributed files. Sources with suffix `.py.txt` are records of work, including discarded trials.

* [Sampled distance inequalities](history/global_lp.py.txt), [additional constraints](history/flags85.py.txt), [positive semidefinite tests](history/psd.py.txt) and [cone formulation](history/psdcone.py.txt) explored gains from fixed pair counts. Sampled feasibility and sampled optima do not prove inequalities at all real distances.
* [Baseline amplitudes](history/fit84.py.txt) and [odd angular terms](history/fit85.py.txt) use prescribed weights. [Variable weights](history/fitopt.py.txt) use the supporting affine functions described in the H85 working notes. The `co85` files preserve arrays from the fixed-weight search. The `opt` files preserve variable weights, offsets and amplitudes. The [pins](history/PINS.md) link each array. Rounded coefficients are checked from scratch on closed intervals, with no reliance on solver accuracy.
* [Geometric trial](history/trial.py.txt), [diagnostic split](history/f1.py.txt), [discarded branching](history/branch.py.txt), [repaired branching](history/branch2.py.txt) and [initial bisection](history/initial-split.py.txt) record different treatments of the outside common points. The trial cache can be regenerated mathematically from `candidate_list(1)` in [verify.py](verify.py). The [current checker](geometry85.py) directly generates all candidates and avoids the branch-state error. Its [case table](cases.tsv) is output for comparison.
* The [rejected area program](history/area-rejected.py.txt) and [first repair](history/area_fix.py.txt) give the two sides of the correction in [the findings](NOTES.md). Use [the final lower sum](area85.py) or [the direct corner calculation](area_controls.py) for verification.

The source records omit local environment setup, generated caches, duplicate copies and run logs. Earlier search environments have not been frozen. Those exploratory programs used NumPy, SciPy and, for the cone trial, Clarabel. The original file names and superseded versions are identified in the pins. The arithmetic verification uses only the standard library and requires none of the historical files. No missing trial output is used as evidence.

## What remains open

The method excludes every size up to 84. At 85, one could try to increase the measured set of edges with two inactive completions. Any expansion needs new area bounds and a new exhaustive check of the four-edge cases. An alternative is to search for a stronger distance inequality at $N=85$, changing the odd denominator to $85/2$ and checking the full continuum again. Neither change is asserted here.
