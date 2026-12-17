# Finite page and annulus tests

The reference texts are the [g4 page](../drafts/g4/page.tex) and the [first planar module](../drafts/cloud/01-cloud-planar.tex). The [g4 manifest](g4-manifest.txt) gives the SHA-256 of the page and related modules. The planar source hash is `ffcf69957487b9969628e4a9099c32874778ae536998659ff40acfc0e7265803`. Inputs are included in the programs. From the project directory run the following with the Python 3.9.6 standard library.

```sh
python3 checks/check_page.py > checks/check_page.txt
python3 checks/check_tracks.py > checks/check_tracks.txt
LC_ALL=C shasum -a 256 checks/check_page.py checks/check_page.txt checks/check_tracks.py checks/check_tracks.txt
```

| File | SHA-256 |
| --- | --- |
| [Page tests](check_page.py) | `5072ee03f7c146e062ea3c110d3dac1870f48f80b82466edc69e414f7396d845` |
| [Page output](check_page.txt) | `106ff8fba38d34ef302d07c7e4cf3f16b79f9a2c1c1566d3cd57bd4e8281dd6b` |
| [Annulus tests](check_tracks.py) | `6fc80e2daf9a1a61ee86f65441bf740971c6aca71d54c54464590dda9feebeb3` |
| [Annulus output](check_tracks.txt) | `44026d045ad9d928c079ff29adb961fe5a2746e6f473691486372998a84bec2a` |

## P4-T02 · Turns and cyclic permutations

Read the rays in `pg:paths` in units of half a period. The linear systems for two lifted intervals have unique solutions unless the directions are opposite, in which case the strict parameter sum lies between zero and two. Testing the indicated finite period vectors suffices in the input coordinate range. There are checks of the cyclic order, marked ends, different branch values, and dot signs for comparison with the regular directions. On the longer chord on $C$, the crossing displacement $2/3$ gives split windings $1,0$ when the return adds $1/3$. The single curve has slope $(3,1)$. Reconnecting by $-2/3$ instead gives $0,1$, hence slope $(-1,-1)$. That alternative is unsuitable since the auxiliary slope estimate by itself reaches only $-1$.

For `pg:twist` form the matchings by ordered translation of periodic endpoint lists in units $1/(8m+4)$. The tests cover $2\le m\le10$, $-7\le b\le7$, four values of $h$ including a half-integer, two terminal bounds $H$, both signs, and shifts $0,\pm1,\pm2$. Compare the count with the floor differences of all pairs and test the terminal bound. For $m\le4$, $|b|\le3$ and $h=H=0$ also enumerate crossings by exact rational interpolation. A through smoothing switches the two outgoing assignments and changes the lift offsets oppositely by the period difference at that event. Compare the result to a single ordered translation of the entire list. There are 10,800 rows in all, 210 in the detailed part with 24,480 events. Negative controls interchange the last two rays, duplicate a branch value, change the reconnection twice and give an insufficient sorting parameter.

## P4-T03 · Top cyclic length and backtracking dots

Generate all planar matchings on $2m$ points through $m=6$ by the partner of the first point and the two remaining intervals. The program computes closure circles from a graph, compares loss of one circle with a flip of two arcs, and tests every local minimum $a,b,c$ of summed arc length. For different endpoints $a,c$ count pairs up to exchange. Every alternative middle has larger area. For $a=c$ the graph of two dot positions per lower middle admits successive deletion by leaves, a linear independence test even with arbitrary nonzero coefficients.

For the arrow tests take two copies of the middle matching. At each surgery remove both copies of one arc and join their corresponding ends. A decrease of the component count records a merge and an increase a split. Distinct endpoints use only merges. In a backtrack the sole split produces two components. Tracking them through subsequent merges puts the possible dots on the two distinct bottom arcs that were changed. Test both orders by increasing and decreasing arc length. The counts at six arcs alone are 132 matchings, 495 backtracks, 1,056 distinct-end valleys and 990 alternative middles. Negative controls use a nonminimal middle at three arcs and a four-edge cycle formed by allowing backtracks in the wrong direction at four arcs. With unweighted dot sums the latter has an alternating linear relation.

These examples are meant to catch convention errors in independent transcriptions. Neither program reads the TeX. No computation is a mathematical premise, and the examples establish no universal statement about PL isotopy, coherent maps, skein homology, unrestricted degree bounds or the four-manifold.


## P4-T08 · Square coordinates at the marked breaks

Run `python3 -I -B checks/check_turns.py` with Python 3.9 or later from the directory containing the [g14 source](../page.tex). This checks the example and the correction in [P4-P11](page-review.md) using rational arithmetic and an explicit counterclockwise square coordinate. It reads no other files.

| File | SHA-256 |
| --- | --- |
| [Source](check_turns.py) | `96f25b20c551f5c9458417daba0f2b760532b22578b427de3574fe05416dc7f6` |
| [Expected output](check_turns.txt) | `4931fba66c93cee7d4fe752e689b3c13c96a3ec092a8d9827dddeeb9100c5ba3` |

For two outer radii sample both prism diagonals at increasing, decreasing and constant lifts, including positive and negative marked half turns. For one diagonal the coefficient of the second lift is $\min(r,Rs)$ at parameter fraction $s$, and the other coefficient is its complement to $r$. Reversing the endpoints and the fraction gives the second diagonal. Verify the sector, monotonicity, outer arclength, end germs and the bound on wraps, then invert the resulting map on several points. The controls reject the displaced half turn at radius $1/7$ under the earlier clipping formula with outer radius one, and a sixth turn in the wrong direction. On Python 3.9.6 the checks passed at 2,520 strip samples, 132 half-integral marks and 12,600 inverses. This is a finite check of conventions. The arbitrary strip and homotopy argument is under “Checking the framings”, [g14 lines 694–729](../drafts/g14/page.tex#L694-L729), after `pg:closures`.
