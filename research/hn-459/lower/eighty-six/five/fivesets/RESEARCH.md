# Working record for the five-pair calculation

The starting point is the positive-probability configuration from [the 85-point supplement](../../../continuation/narrow.tex). The question was whether the whole case of five in-cell bad edges could be removed as in the earlier calculation for four. The following are the intermediate arguments and failed tests.

## Small covers

The old two-part recolouring argument gives more than independence of a cover. A three-vertex cover containing an in-cell bad edge gives one common colour from that edge, at most two from the other crossing pair, and hence a contradiction. This uses that both equilateral completions of an in-cell edge have the same colour. A weaker argument using only the fact that neither is active does not give this count. Thus even a five-cycle is excluded.

For the four-edge path plus a separate edge, the two required rhombi force opposite middle vertices to be separated by at least $2-2w/\sqrt3$. Using only the circumdisk bounds the chord between two same-cell unit neighbours by one, which is too weak. On passing to facet directions, one sees that two unit steps cannot approach the same facet normal to within $\arccos w$. If there is a normal between the two directions, the supporting inequality for the two adjacent normals gives the additional restriction on the sum of the angles. This yields the strict $\pi/4$ estimate in the paper and removes the path.

## Three and four components

[The earlier components article](components.tex) handles only the cases of at most three components. Its first geometric run, before adding the three-edge path, is in [checks.txt](checks.txt). The signed index of the middle edge is unnecessary. An unsigned normal index suffices because the two completion cells have opposite centres. Supplying the common colour without checking membership in the point set is a safe weakening. The full three-component verification then finished with the counts in [verification.txt](verification.txt).

For a path on three vertices with three additional independent edges the main difficulty was interval propagation. The two roots determined by the middle coordinate are monotone on $[-R,R]$. The middle coordinate as determined by either extreme is monotone on the appropriate half-interval too. Intersecting these bounds in both directions avoids treating the radical and the linear part as independent. The added [arc section](arcs.tex) records this argument. The root tables and the corresponding search are preserved in [arc.py](arc.py) and [solver.py](solver.py).

A diagnostic case explains why the interior qualification matters for the calculation. [The closed-cell program](probe.py) can be run as follows.

~~~sh
python3 -B probe.py "$PROOF" 20000 63
~~~

The zero-based coloured case 63 has adjacency masks $(258,45,130,18,72,66,176,324,129)$ and colour word $000112233$. Its centres in component order are $(0,0,0),(1,-2,1),(2,-1,-1),(1,1,-2)$. In witness list 46 the reflected points $p_0+p_5-p_1$ and $p_1+p_6-p_5$ have colours 3 and 1. In the surviving box their second coordinates have lower bounds $0$ and $S$, respectively. Adding the two expressions gives $p_0+p_6$. The corresponding upper bounds on the two active coordinates are $S$ and $0$. Equality forces two cell boundaries. In fact the unresolved box in the [original diagnostic](boundary.txt) has second coordinates of points 0, 2 and 6 locked to $S,S,0$. The diagnostic records a failure of a closed relaxation. It supplies no realizable example. Requiring the active points to be in cell interiors disposes of it and all other trials in the [complete replay](short.txt).

## Five components

For the final matching the independent-cover test becomes a Boolean problem. The five variables are the choices of endpoints. The geometric ban on active apices says that the forbidden choices within each pair of variables form a partial matching. Searching first on the lexicographically least uncovered transversal and requiring a private transversal for each previously selected cross edge reduces the search to 30832 irredundant families. The [cross-edge section](cross.tex) and [verification program](cross.py) give the exact counts. This step alone does not determine the entire active unit graph. A putative graph can add more cross edges.

The larger search over such graphs in the surrounding research folder remains exploratory. In particular, some geometric subdivisions of five-component graphs exhausted their budgets, including cases in which the full active graph is connected. The earlier calculation uses only connected full graphs when relative translations are needed. Disconnected full graphs in the matching case require an additional argument. An independent period translation of components preserves local checks but can lose a common neighbour on a cut across two components. No exclusion of the matching is claimed in [the article](matching.tex).
