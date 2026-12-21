# Research guide

The [complete paper](upper.tex) supersedes the planar upper estimate with top exponent 46 in [the first paired-valuation article](../moment/final.tex). Keep the [lower paper](../lower.tex) and [supplement](../continuation/narrow.tex). The [inventory](INVENTORY.md) lists all changes to the proof and the checks they require. [The research record](NOTES.md) gives the derivations including rejected bounds. The source for the two new analytic arguments is kept as insertable TeX in [tail.tex](tail.tex) and [weighted.tex](weighted.tex).

The new reduction was obtained by combining a direct concentration estimate for the full moment on the progression, a binary rotation list with signed exponents, and unequal weights in the first of two applications of Cauchy–Schwarz. This permits degree 6144 in the scalar tests. Changing the local operator allowance from $0.1972$ to $0.1992$ uses a new choice of parameters in the comparison of the labellings. These changes must be used together.

The original [paired-valuation working notes](../moment/NOTES.md), [its generation and proof records](../moment/RESEARCH.md), and [the preceding historical guide](../RESEARCH.md) are part of the cumulative record. The corresponding arithmetic is preserved in its original form. Previous estimates in those records, including the intermediate top exponents 54, 50, 47 and 46, have their own scopes. The [source generation program](draft.py) starts from the pinned exponent 46 source. Its insertions reconstruct the entire new article. The [test program](check.py) also checks those frozen inputs before loading the earlier controls.

With the frozen parent layout preserved, run the two commands from this directory using Python 3.12.16 and the standard library.

~~~sh
python3 -B draft.py
python3 -B check.py
~~~

The first writes the same article as [upper.tex](upper.tex). The second reads it and checks it against a second reconstruction and the arithmetic tests, producing [this output](checks.txt). Running only the second command is sufficient for a read-only replay. The earlier [replay guide](../moment/INVENTORY.md) describes the checks involving the public release archive. [The local manifest](SHA256SUMS) covers the files of this proposal, with [the manifest of inputs](FROZEN-SHA256SUMS) as its link to the earlier working files. Use the files named by the local manifest, together with the manifest itself. Later exploratory searches are separate from this proof.
