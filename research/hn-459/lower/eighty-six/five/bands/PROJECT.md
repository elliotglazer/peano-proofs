# Five colours suffice for eighty-five planar points

The [complete article](lower86.tex) proves that every finite planar set requiring at least six colours at unit distance has at least **86 vertices** and determines at least **459 unordered unit pairs**. The vertex bound applies to any subgraph too. For the pair count, complete the graph by including all unit pairs on the same vertex set.

The [short derivation](order86.tex) records the last four sections with explicit references to the prior papers. The [inventory](INVENTORY.md) identifies every stage, including the separate argument for the interval of possible edge counts at order 85. The [working notes](RESEARCH.md) describe the unsuccessful approaches and the choice of the geometric estimate. The [review](REVIEW.md) records the checks and limits of this version.

## Reproduction

Use Python 3.12 with NumPy 2.3.5 for this directory. The following commands require no downloads or writes. Keep the neighbouring proof directories at the paths in [INPUTS](INPUTS). Run each command in its own Python process. The first command regenerates the combined article in memory, checks equality with the supplied source, and tests all of the new calculations.

~~~text
python -B audit.py
python -B assemble.py
~~~

The second command checks only the assembly of the article. Retain the original sources when preparing a revised version. The explicit option `--write` of [assemble.py](assemble.py) is reserved for regenerating the article in a working copy. [audit.txt](audit.txt) is the output of the first command, with the interpreter and NumPy versions used here. All file signatures in [SHA256SUMS](SHA256SUMS) and [INPUTS](INPUTS) are SHA-256 after replacing CRLF by LF. The manifest excludes itself.

For the earlier stages follow the [base inventory](../../../INVENTORY.md), the [distance certificate instructions](../../../continuation/PROJECT.md) and the [four-edge calculation](../active/PROJECT.md). The distance certificate takes the root of the pinned [public-v1.46.0 archive](https://github.com/elliotglazer/peano-proofs/tree/public-v1.46.0), whereas the four-edge calculation takes the subdirectory [research/hn-85/proof](https://github.com/elliotglazer/peano-proofs/tree/public-v1.46.0/research/hn-85/proof) of that archive.

The mathematical argument and finite computations have undergone tracked author verification. No formal proof or external referee decision is claimed. This source package does not include a built PDF.
