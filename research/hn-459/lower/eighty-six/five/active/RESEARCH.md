# Working notes on the forced edges

## The distinction between possible and present equilateral completions

The earlier four-edge argument assigns a positive extra weight to every intercell bad edge outside a region of midpoint space where both equilateral completions are inactive. It does not matter there whether a completion belongs to the graph. To replace the midpoint test by membership in a triangle, I retained the finite graph bound on the number of forced edges and removed the restriction on intercell edges. This enlarges the set of geometric cases. For instance, an intercell bad edge with no active common neighbour need no longer meet a midpoint test. The first trial used the original small angular box contraction alone. A 20000-box limit left a list unresolved on the matching with adjacency masks 34, 193, 24, 196, 36, 17, 138, 74 and labels 00001111. That attempt supplied no exclusion.

I retained a refinement first tested when studying five bad edges. With two endpoints expressed in a fixed coordinate frame, subtraction of their separate boxes is often much less accurate than telescoping along an existing path. Intersecting both bounds gives a shorter interval for the squared norm. A formula for the two unit-circle intersections then gives a pair of separate boxes. Only the final positive case of the square-root bound needs division. If the endpoints could coincide at the current precision I use both coordinate radius bounds and continue. The code and proof are in [relative.py](relative.py) and [the geometric section](triangles.tex). In the new run the deepest surviving subdivision has depth thirteen.

## Scope of the colour argument

At most one forced edge rules out a monochromatic triangle immediately. This restriction applies inside the contradiction proof only. In counting the triangular edges afterward there is no assumption that the four bad edges form a matching. The two other possible path shapes enter the enumeration. The proof also does not assume an equilateral completion absent simply because it is inactive. An edge belonging to a triangle whose third vertex is inactive still gets the upper weight, unless the midpoint test already applies.

## The remaining gap

The numerical table allows all unit pairs to belong to triangles. It does not settle whether any such pattern on eighty-five points exists. To save a further factor, one can condition on an intercell bad pair and ask whether one of its two equilateral completions is itself incident to another bad edge. Conditional on the original pair, the answer depends on the angles of the remaining unit spokes from the completion. Charging each spoke separately loses information when two or more spokes are simultaneously bad. The theorem here uses no estimate for that angular probability.

## Symmetry of the disconnected cases

A first replay applied the reflection test on all centre lists. Its count was 109650. Representatives of an unanchored component are chosen by their lattice class, and that arbitrary choice need not commute with reflection. The revised replay takes every such placement without reflection reduction. All 1748 additional positions are removed during the first contraction. The revised count is 111398 and the subsequent totals are unchanged.
