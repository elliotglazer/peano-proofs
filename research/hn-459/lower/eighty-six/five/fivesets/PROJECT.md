# Five monochromatic unit pairs in a hexagonal colouring

[Article](matching.tex) · [Proof and source inventory](INVENTORY.md) · [Research record](RESEARCH.md) · [File hashes](SHA256SUMS)

Suppose a finite set of planar points requires six or more colours at distance one. In a four-colouring by regular hexagons of width $143/145$, suppose exactly five unit pairs are monochromatic, each within a cell, and all points are interior to their cells. The five pairs must have disjoint endpoints. Their ten endpoints must determine at least eleven unit pairs altogether. This is a restriction on every such placement, independent of the size of the original point set.

The companion [85-point supplement](../../../continuation/narrow.tex) shows that the event under study would have probability greater than $0.4088$ for a putative obstruction on 85 points. It is enough to apply the new result off the cell boundaries since the translation law gives those boundaries measure zero.

The remaining matchings have yet to be excluded. In particular the vertex lower bound stays at **85**. A graph with some unit edges omitted is handled by passing to its full unit-distance graph. The count of eleven concerns this completion.

## Replay

Use standard-library Python 3.12, with the three predecessor files from the [public proof archive](https://github.com/elliotglazer/peano-proofs/tree/public-v1.46.0/research/hn-85/proof) in one directory. With the variable PROOF pointing to that directory, run the following from this folder.

~~~sh
python3 -B geometry.py "$PROOF"
python3 -B solver.py "$PROOF"
python3 -B cross.py
~~~

The expected outputs are [three components](verification.txt), [four components](short.txt), and [five components](cross.txt). The first two commands check the predecessor files against the hashes in [graphs.py](graphs.py). A missing source, inconsistent count, failed required exclusion or exhausted verification budget fails the respective replay. The three full checks passed. The optional exploratory modes do not verify the theorem.

For the complete comparison with the recorded outputs, run [audit.py](audit.py) as follows.

~~~sh
python3 -B audit.py "$PROOF"
~~~

This is a separate mathematical continuation. No release tag has been assigned here. Source-level checks and arithmetic replays are complete. Typesetting, inspection of the typeset article and independent review are pending.
