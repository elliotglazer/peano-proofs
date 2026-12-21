# Triangular edges in the planar six-colour problem

The [paper](triangles.tex) gives a necessary inequality for every finite point set requiring at least six colours at unit distance. In the eighty-five-point case it implies at least 364 unit edges in triangles and at least 122 equilateral triangles of side one. Both counts refer to the full graph of unit distances.

The status is a mathematical research note with a reproducible integer and rational calculation. It gives no exclusion of the eighty-five-point case. The [source inventory and review](INVENTORY.md) records the dependencies, and the [working notes](RESEARCH.md) explain the changes.

For an independent replay, preserve the relative positions in [INPUTS](INPUTS) and supply the predecessor proof directory from [public-v1.46.0](https://github.com/elliotglazer/peano-proofs/tree/public-v1.46.0/research/hn-85/proof). Run the following command from this directory using Python 3.12 and the standard library.

```text
python -B audit.py PATH_TO_PROOF_DIRECTORY
```

Compare the result with [the retained output](audit.txt). This invocation checks the new work. Earlier distance and area computations have their own replay instructions, linked in the inventory. [SHA256SUMS](SHA256SUMS) gives LF-normalized file digests except for the manifest itself.
