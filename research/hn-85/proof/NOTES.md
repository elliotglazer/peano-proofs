# Findings and integration record

The unaltered [H84 notes](history/H84-NOTES.md) and [H85 working notes](history/H85-NOTES.md) retain the actual research arguments, alternatives and findings, including the changes that led to the midpoint test and the odd harmonics. The identifiers below refer to the standalone paper. The H85 working notes refer to the [earlier supplement](history/H85-supplement.tex.txt). Its §§2–3 correspond to §§3 and 8 of the standalone version.

## Endpoint correction

The original angle calculation used the narrower strip for $Y+\delta$. For the left and right endpoints the independent inequalities are

$$
 |Y-L/2|\le c/2-\delta,\qquad
 |Y+L/2|\le c/2+\delta.
$$

Their intersection has $|Y-\delta|\le(c-L)/2$ and $|Y+\delta|\le(c+L)/2$. To test the change, take $c=1021/1027$, $L=192/1027$, $\delta=(c-w)/4$ and $Y=(c-L)/2$. Then $c^2+L^2/3=1$. Both endpoints fit. The rejected narrow strip excludes the point wrongly. Changing the sign of $\delta$ gives the converse failure.

The projection bound for the equilateral completions now uses $|Y|\le(c-L)/2+|\delta|$. Therefore $X_\pm+Z_\pm\le w+3h-L$. The corrected cutoff is $L>2(1-w)+3h$. The [original trial](history/area-rejected.py.txt) is superseded by the [corrected trial](history/area_fix.py.txt) and the [verified lower sum](area85.py). The amended argument is in §§3.1 and 4. In §8.5 only the average of the two convex completion estimates enters the necessary test. That test uses neither ordering of the strips. C1–C3 cover all three sections.

## Applications checked after the correction

| ID | Affected argument | Resolution |
| --- | --- | --- |
| I01 | H85 F1–F2, restriction on active triangles | The forced set has size at most one. The inter-cell set can have size four. Enumerate every superset, and require both signs in the saving integral. A case that survives the necessary midpoint test is still only a possibility. C2 and C3. |
| I02 | H85 F3 and F7, signed tests | The final absolute threshold is 24 grid units in both directions. The narrower strip and projection cutoff above are common to the proof and C1. C2 compares the strips with the actual endpoints under reflections and permutations. |
| I03 | H85 F4, successive witness choices | The early [branch trial](history/branch.py.txt) lost choices. The [repaired version](history/branch2.py.txt) restored them. The present exclusion tests all unforced edges each time and counts failures. The earlier branch output is unused. |
| I04 | H85 F5–F6, parity and signs | Orders 3 and 5 use denominator 42, with 83 at orders 2 and 4. These choices occur in the linear terms, square penalties and curvature bounds. The signed constant $-33/1000$ is retained. Only the combined coefficient of $m$ must be positive. C4 and C5. |
| I05 | The working supplement took the bound through 83 vertices from the preceding publication. | The standalone article proves the recolouring and sampling arguments. At $n\le82$ the elementary degree estimate suffices. At 83 and 84 the norm estimates use $n\le N=84$ while retaining the true $n$ in the cross term. C4 gives both slopes and both lower bounds. |
| I06 | The supplementary interval checker verified only $n=84$. | The current checker evaluates both smaller-order crossing caps, both larger-order slopes, the threshold 5100 and the diameter alternative. It keeps the same rational coefficient table. C5 read the table from the assembled manuscript. |
| I07 | H84 F07–F08, common points in disconnected components | The two equilateral completions use all three equivalent linear formulas. Independent period translations of components are used only after discarding their deferred requirements. A chosen reflection with a known common neighbour lies within one component. |
| I08 | H84 F13–F16, unit row and triangle multiplicity | The interpolated limit at one and the actual unit value are checked separately, including the reflected unit pair. Exactly one correction per unit pair per triangle is counted. The five-vertex test exercises every labelled pattern. C4 and C5. |
| I09 | The earlier [area verification](history/H85-area.py.txt) tested both sides of the intra-cell margin using the lower endpoint of the square-root enclosure. | The function $1-w/\rho$ increases for $\rho>0$. To prove $w/\rho-u<1-w/\rho<w/2$, test the left comparison with $\rho_0$ and the right with $\rho_1$. The current C1 does so and also checks the independent coarse bounds on $\pi$. Neither the domains nor the lower sum changed. |

All entries above have author resolutions for the stated claim. The historical numerical searches do not supply premises. No bound at 86 vertices or on the number of edges retained by an arbitrary non-induced subgraph is claimed.
