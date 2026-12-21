# Working calculations at 85 points

These notes accompany [the supplement](narrow.tex). The [inventory](PROJECT.md) describes the exact checks.

## Changing the order of the distance certificate

An initial extrapolation gave the putative bound $m\le463$. It multiplied the radial weights and odd angular weights by $85/84$ and the even angular weights by $84/83$. This preserves the triple test and the squared terms of the pair potential. It fails to preserve the terms linear in the number $c$ of common neighbours. At $c=1$ and $r$ tending to zero, the value of the resulting potential is

$$
1-2(85/84)(A_1+A_2)-(84/83)(B_2+B_4)
-(85/84)(B_3+B_5)+2(H(1,0)-\gamma)
=-51732531/14525000.
$$

This is below the old bound $-35137/10000$. The proposed 463 and its associated percentage do not follow. [cert.py](cert.py) retains the failed comparison as a negative control.

To maintain the exact triangle certificate while regaining the pair inequality, let the six new weights divided by their new denominators be $\tau_i$ times the old quotients. Divide the corresponding six coefficient functions by $\tau_i$ and set $\lambda'_j=u_j/\tau_j$. The new pair potentials depend on terms such as $-(u_j+a_j)^2/\tau_j$ and $-b_k^2/\tau_k$, both concave for positive $\tau_i$. The edge coefficient in the final inequality depends linearly on the new parameters. On a mesh I optimized the minimum of those functions after adding the contribution of the edge coefficient. For a finite mesh of values $v_i$ the smooth approximation was

$$
             -h\log\left(\sum_i\exp(-v_i/h)\right).
$$

The gradient is a weighted average and the covariance of the individual gradients gives a useful part of the Hessian. The script gradually reduces $h$ and checks trial steps by evaluating the objective. The [search result](search.txt) suggested taking all six multipliers equal to $0.9893$. This simplifies the proof and loses little on the mesh. An arbitrary trial with additional angular frequencies and a second trial with radial frequencies carrying zero coefficient functions did not establish a stronger bound. The latter trial first overstated the gain by computing the special unit row as a grid point near zero. Replacing that grid point by one removed the gain. These exploratory variants were discarded. They are excluded from the final proof and the saved parameter search uses the actual distance one.

The first exact interval attempt on the full range $[0,2]$ failed on the grid interval starting at $2097061/2^{20}$ for $c=2$. The reflected short diagonal changes rapidly there. Complementary diagonals enter symmetrically, so it is enough to start on the shorter side and use the separate exact test at one. This closed every interval. The comparison at $m=465$ has margin greater than four in $S+2F$ for the journal version, with insufficient margin for the older conference version. Only the journal version is used in the deduction of 464.

## The five-pair case

Since $A+2B$ is an integer and $A+3B/2\ge5$, the case $A+2B=5$ requires $B=0$. If that case is absent one need not estimate the midpoint discount integral at all. At the present width the area calculation gives $6/(p_A+2p_B)>497$, which would be enough for the next vertex count. A necessary geometric condition for an obstructing 85-point set is an appreciable probability of the five-pair case. This accounts for the percentage in the paper.

The [width search](width.txt) estimates $5/(p_A+3p_B/2-p_Q/2)$ by midpoint quadrature at denominator one million. Its final column also omits the angular cutoff. The maximum sampled ratios are near 458.2. This search is not a new geometric test at any other denominator or width. Omitting the cutoff is not justified for the actual proof. Additional trials retaining configurations with two forced edges in four-edge graphs did not complete a universal exclusion.

In one tentative simplification a diameter between opposite facet midpoints was to separate the ends of every within-cell unit edge. This fails. The two vertices $(w/2,0)$ and $(-w/2,w/(2\sqrt3))$ of the upper half of a cell are $w\sqrt{13/12}>1$ apart. Only the strict $120^\circ$ criterion in the paper is used. The cut-based simplification is discarded.

## Biased arc selection

For the drawing of §7 of [the companion](../lower.tex), group arcs by their unordered endpoints. Let $c_i$ be the number of crossings of arc $i$ with arcs in other groups, counted with multiplicity, and $C'$ the total number of those crossings. A group has one or two arcs. Put

$$
 L=\sum_{\text{single }i}|37/9-c_i/2|
       +\sum_{\text{double }i,j}|c_i-c_j|/2.
$$

Independently in each group change the probability of retaining the first arc from $1/2$ to $1/2\pm t$, $0\le t\le1/2$. For double groups retain the second arc with the complementary probability. Maximize the linear contribution in each group to $37/9$ times expected edge count minus expected crossings. The total improvement is at least $tL-t^2 C'$. Indeed each crossing between groups gives a product of two probabilities, with quadratic change bounded in absolute value by $t^2$. The other crossings cannot survive.

If $C_*$ is the upper bound on $7140-S-2F$ from the new certificate and $g=C_*/4-(37m-155\cdot83)/9$, contradiction follows whenever $tL-t^2 C_*>g$. The [calculation](crossings.txt) shows that $L\ge835$ at $m=459$ would suffice, using $t=835/(2C_*)$. These same choices from $m=459$ would work for every larger $m$ if a uniform lower bound on $L$ were available. At $m=464$ the target drops to 314. The program also checks the perturbation on every simple crossing relation between three groups of size one or two, for two values of $t$. No universal lower bound of this size for $L$ is known from the present argument.
