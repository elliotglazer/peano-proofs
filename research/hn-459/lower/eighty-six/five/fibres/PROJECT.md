# A geometric obstruction to lifting a finite norm-one graph

[Article](obstruction.tex) · [Proof and source inventory](INVENTORY.md) · [Working record](RESEARCH.md) · [File hashes](SHA256SUMS)

The finite graph over the field of order 25 admits an abstract criterion for lifting its five-colour rigidity to graphs of coupled finite fibres. The criterion uses a one-sided mixing inequality on all pairs of subsets with parameter less than $1/4$. A planar unit-distance realization of these couplings requires a parameter strictly larger than $1/3$. For parameters at most $1/4$ even a realization with exceptional distances must put a positive proportion of the edge measure outside the unit circle.

The proof works for arbitrary weighted finite fibres, allowing coincident images. It leaves open other lifts, the existence of a rigid planar graph, and a single-exponential bound on the size of the six-chromatic planar witness.

The standard-library Python program [check.py](check.py) verifies the exact finite field calculation, comparison constants, a support example and internal TeX references. Its command is

~~~sh
python3 -B check.py
~~~

[Recorded output](checks.txt). All checks passed. The mathematical proof does not require the separate rigidity verification. This is a local continuation with no release identifier. Compilation, inspection of the typeset article and independent review are pending.
