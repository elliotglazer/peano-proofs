# Necessary conditions at order 85

[The supplementary paper](narrow.tex) uses [the lower manuscript](../lower.tex) to prove two necessary conditions for a planar set of 85 points requiring at least six colours.

* It has between **459 and 464** unordered unit pairs, counting all unit pairs of the set.
* For a uniformly rotated and translated copy relative to the four-colour hexagons of width $143/145$, the probability of exactly five monochromatic unit pairs, each in a single cell, is greater than **40.88%**. Each of the five pairs lies within a cell, and different pairs may occupy different cells.

The proposed improvement to 86 vertices is open. Excluding this five-edge pattern for all finite sets requiring six colours would yield at least 498 unit pairs as well. No change to the [upper manuscript](../moment/final.tex) or the [full lower manuscript](../lower.tex) depends on this supplement.

## Protocol A inventory and review

**N01.** Input [lower.tex](../lower.tex), SHA-256 662f53e8560d3d68e546aca80dd2da2015c575464a71e5e8b9b4a3214f21a718 over LF-normalized bytes. Its Theorem 1 and §§3–7 supply vertex minimality at order 85, the four-colour estimate, the form of the two quadratic inequalities, the certificate at order 84, the diameter argument and the journal crossing inequality. See [the inherited findings](../INVENTORY.md), [release pins](../BASE-SHA256SUMS) and [replays](../inherited.txt). For the exact package see [the cumulative research guide](../moment/RESEARCH.md). No claim about journal or conference bounds has been inferred from an abstract. The coefficient $(37m-155(n-2))/9$ is the journal inequality used in §7. The older conference version would yield only 465 here.

**N02.** In the paper the diameter bound uses minimum degree five. This follows because every 84-point proper subset is five-colourable and the full graph is induced. At 85 points, the distance lower bound for diameter greater than six is 5453 at 459 unit pairs, already above either crossing upper bound. The argument does not apply the old distance proposition outside its stated range.

**N03.** The new certificate rescales the functions and weights inversely, preserving the triangular kernel while changing all common-neighbour terms. The old pair certificate cannot be carried over unchanged. The odd denominator is $85/2$ exactly. The [exact program](cert.py) uses doubled denominators $(168,85,168,85)$ and multiplies the whole expression by $2tT$, with $t=9893,T=10000$. The two radial shifts in the squared terms are represented exactly on the integer grid of the predecessor. All positive terms use lower enclosures and negative terms upper enclosures. The routine for $c=2$ need only traverse the shorter diagonal because the sum is symmetric. The special unit case is treated separately and both one-sided limits remain covered. The original triangular computation remains unchanged.

**N04.** [Arithmetic and interval output](cert.txt) covers the unchanged triangle test, all four new pair tests, exact crossing comparisons, the area and probability calculation and negative controls. The program imports only the pinned [dual85.py](https://github.com/elliotglazer/peano-proofs/blob/public-v1.46.0/research/hn-85/proof/dual85.py) from the release archive. Its LF-normalized SHA-256 is 9bbfaddec6b385076284695e5b8fc9a09593ebd26bbd034ba3626740ebb7ab16. The input is checked before import, and the module location is checked afterwards. This author verification does not include a new external referee report, a build or a proof assistant.

**N05.** The integral bound adds one half of the angular integral for the intercell term to the integral for $A+3B/2$ in §4. It uses no estimate of the discount term $Q$ beyond its nonnegativity. The strict bound $241/20000$ yields the probability $>511/1250$. The identity of the case $A+2B=5$ uses the integrality of both counts. For bipartite active components the Boolean conditions suffice to provide a recolouring if they are satisfiable. An odd cycle of length five forms a separate case. The stronger five-pair exclusion is unproved.

**N06.** [Working notes](NOTES.md) detail the discarded numerical extrapolation, the change of parameters and unresolved geometric questions. [Crossing diagnostics](crossings.py) and [outputs](crossings.txt) are exact but exploratory. [Parameter search](search.py), [angular quadrature](width.py) and their [search](search.txt) and [quadrature results](width.txt) use floating arithmetic. These two searches play no role in the proof.

Run in this directory with Python 3.12.16 and a local copy of the pinned Peano Proofs release tree for ARCHIVE. Only the last two programs require NumPy, version 2.3.5 here. The [manifest](SHA256SUMS) uses LF-normalized SHA-256. The first command is the sole new mathematical computation for the paper. No compilation or release is made by any command below.

~~~sh
python3 -B cert.py ARCHIVE
python3 -B crossings.py
python3 -B search.py ARCHIVE
python3 -B width.py
~~~
