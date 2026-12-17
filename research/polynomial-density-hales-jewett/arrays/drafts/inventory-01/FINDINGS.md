# HJ-A working findings

See [LEDGER.md](LEDGER.md) and [PROJECT.md](PROJECT.md) for claim and source identifiers.

* HJ-AF01, method limitation. HJ-H 25.2 bounds the group order in a dictionary, but the number of assignments of labels to vertices can still grow exponentially in the chart size. An inverse for one phase coefficient cannot be read off from this conclusion alone. See [route](notes/route.md).
* HJ-AF02, change of problem. The period in HJ-O §4.3 uses $k-1$ edges per incident vertex. Adding the loops while choosing a progression $k\equiv0$ and translating at loops as well restores the cancellation. The condition that the refinement $q$ vanish on the support of all labels, used in its Gaussian elimination, is no longer automatic. See [route](notes/route.md). This does not allege a defect in the graph-without-loops result.
* HJ-AF03, attempted homogeneous selection. Even if every loop and edge class is homogeneous, the loop color can differ from the edge color. Start instead inside a clique with all bits, including loops, equal to zero before making further homogeneous selections. See [flat patch](flat.tex).
* HJ-AF04, unresolved selection. Positive conditional frequency of eligible patches at each sample does not justify dividing by that frequency. A density depending on internal edits destroys the balanced-patch implication. See [flat patch](flat.tex).
