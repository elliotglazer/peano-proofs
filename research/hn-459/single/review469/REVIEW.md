# Independent check of the bound of 469 pairs at order 86

The proposed bound $m(P)\le469$ for $|P|=86$ passes my mathematical and numerical review. It uses two earlier inputs. The [preceding distance argument](../reviewline/REVIEW.md) bounds $m(P)$ by $5|P|+40$ for $|P|\le85$. The circle drawing and **journal** crossing estimate are as in the [earlier review](../reviewcap86/REVIEW.md). In this refinement the stronger journal coefficient matters. The earlier review specifies the scope of those external references. I have not independently consulted the journal paper.

The new numerical inputs are [biased.txt](../../lower/eighty-six/five/after466/limit469/biased.txt), [biased.py](../../lower/eighty-six/five/after466/limit469/biased.py) and [results.txt](../../lower/eighty-six/five/after466/limit469/results.txt). [INPUTS.sha256](INPUTS.sha256) pins them relative to their directory with CRLF normalized to LF. [RELATED.sha256](RELATED.sha256) pins the earlier material relative to the parent of this folder in raw bytes. [SHA256SUMS](SHA256SUMS) covers all other files here in raw bytes. The argument below specifies my interpretation of the new geometric gain. A consolidated article was outside this review.

## The drawing

Suppose that $n=86$ and $m\ge470$. Deletion and the earlier cap of 465 at order 85 give minimum degree at least five. Write $S=\sum_x\binom{d_x}2$ and $F=\#\{\{x,z\}:|x-z|>2\}$. Let $C$ count interior crossings, with multiplicity, in the perturbed circular drawing of the earlier proof. It suffices to use any integer pairwise upper counts that sum to at most $n(n-1)-S-2F$ and cover the crossings of every retained subdrawing. The perturbation may be fixed before any choices. Let $s$ denote the number of arcs whose unordered endpoints support a single arc. Each of the other supports has two arcs. Set $a=37/9$.

In the intersection graph of the $s$ single arcs take a maximal matching of size $b$. Declare an intersection when its pairwise crossing count is positive. From each matched pair retain one arc uniformly. Also retain one arc from each doubled support uniformly. Make these decisions independently and initially include each unmatched single arc with probability $1/2$, independently. Every arc has inclusion probability $1/2$. The expected edge count is therefore $m$, and the expected number of counted intersections is at most $(C-b)/4$ because each matched pair contributes zero.

For fixed choices on the pairs, the remaining single arcs are pairwise disjoint in their interiors as far as the counts are concerned. Their contributions to the score $a|E|-\text{counted intersections}$ are additive. For each such arc let $d$ be the sum of the counts against the retained arcs in pairs. Choosing the better of inclusion and omission improves the conditional expected score by $|a-d|/2\ge1/18$. All subdrawings under consideration give simple graphs. By the quoted crossing estimate the score never exceeds $155(n-2)/9$. Hence

$$
 am-C/4+b/4+(s-2b)/18\le155(n-2)/9.
$$

In particular

$$
 S+2F+\frac29s\le J(m):=n(n-1)-\frac49(37m-155(n-2)).
$$

If the diameter exceeds six, the two closed neighbourhoods have at least six points each, so the earlier argument gives $F\ge6(n-6)$. Together with $S\ge20m-55n$, at $m=470$ this exceeds $J(m)$ by $2360/9$, and the gap increases with $m$.

## A lower bound for the number of single arcs

Fix any point $w$ and put $p(y,x)=(y-w)\cdot(y-x)$ for an oriented unit edge. Over the circular arcs at every centre $x$, sum $p(y,x)+p(z,x)$ for arc endpoints $y,z$. The total is $2m$ since each ordered incidence occurs twice and $p(y,x)+p(x,y)=1$.

For doubled endpoints $y,z$ the two centres are $x,x'=y+z-x$. The sum of all four contributions is $|y-z|^2$. For the corresponding two arc angles $\theta,\theta'$ the chord length gives

$$
 |y-z|^2=(1-\cos\theta)+(1-\cos\theta')
 \le(29/40)(\theta+\theta').
$$

Here is a rational check of the angle inequality, including major arcs. For $t\ge3$ use $1-\cos t\le2$. On $[0,3]$ use the alternating series through degree ten to bound $(1-\cos t)/t$ by

$$
 Q(t)=t/2-t^3/24+t^5/720-t^7/40320+t^9/3628800.
$$

At zero extend by continuity. Since $t^2\le9$, we have $Q''(t)=-t/4+t^3/36-t^5/960+t^7/50400\le0$. The tangent at $2331/1000$ takes values less than $72431/10^5$ and $72473/10^5$ at zero and three respectively. Both rational comparisons are included in the check. The doubled supports therefore contribute at most $(29/40)2\pi n$.

At each remaining incidence use $p\le3/2+(p-3/2)_+$. The sum over the single arcs is at most $3s+2\sum_{(y,x)}(p(y,x)-3/2)_+$ since every ordered incidence occurs at most twice and the extra terms are nonnegative. For an unordered unit edge put $r=|y-w|$, $t=|x-w|$. The two orientations together contribute $(|r^2-t^2|-2)_+$ to the extra terms, by $2p(y,x)=1+r^2-t^2$. This is zero at either endpoint. Averaging $w$ over the $86$ points gives

$$
 \frac29 s\ \ge\
 \frac4{27}\left(m-\frac{29}{40}\pi n\right)
 -\sum_{\{x,y\}:|x-y|=1}\sum_{w\ne x,y}
     E(|y-w|,|x-w|),\qquad
 E(r,t)=\frac{(|r^2-t^2|-2)_+}{1161}.
$$

There is only one summand per unordered edge and third point. The denominator is $27\cdot86/2$.

## The modified kernel

In the two-distance check use $K(r,t)=H(r,t)+H(t,r)-E(r,t)$. This yields a lower bound on $S+2F-\sum E$ by subtracting $\sum E$ from the two sides of the quadratic estimate. The repeated endpoint contribution $2mH(1,0)$ is unchanged. For a pair with $c$ common neighbours the correction is $c(2-\mathbf1_{r=1})(K(r,1)-\gamma)$, so the extra deduction inside the parentheses is $(r^2-3)_+/1161$. This vanishes at the exceptional unit row.

The modified kernel need not be differentiable along $|r^2-t^2|=2$. Write it as the minimum of the unmodified kernel and its two smooth modifications by $(2\pm(r^2-t^2))/1161$ on each affine rectangle. At the point of evaluation choose a branch attaining the minimum. All its corner values dominate the tested minimum. Along any segment with each component of the velocity at most one in modulus, the second derivative of the added polynomial is bounded above by $2/1161$. Taylor's inequality for this single branch and a convex combination of feasible corners therefore gives the required bound with the added curvature $2/1161$. This argument needs no differentiability of the minimum across its switching curves.

## Exact replay and conclusion

The [independent check](check.js) extends the earlier separate implementation to the new table, two-distance and paired corrections. It uses the same Euclidean and Bessel embedding and angular frequencies one through five as the [earlier line calculation](../reviewline/REVIEW.md). The 65 near rows have spacing $1/32$, the 65 far rows have spacing $1/16$ and one row applies only at distance one. Each initial square has side $1/32$. The distance grid has step $2^{-25}$. Both penalty calculations are exact after scaling. A total of 170820 polygons passed from 227221 visits, with maximum depth five. The interval results agree with the production table.

| Pair test | Accepted intervals | Maximum depth |
|---|---:|---:|
| Zero common neighbours through two | 1850 | 17 |
| One common neighbour | 100580 | 18 |
| Two common neighbours, paired | 106209 | 18 |
| Right extension from two to six | 38504 | 20 |

The distance calculation gives

$$
 S+2F-\sum E
 \ge \beta\binom{86}{2}+mD(86),\qquad
 \beta=-35850384/10^7,\qquad
 D(86)=143340165794173587/3655000000000000.
$$

At $m=470$ add the lower bound $38366/945$ for the remaining gain, using $\pi<22/7$. Subtracting $J(470)=48310/9$ gives the strictly positive margin

$$
 \frac{121369491159973321}{69079500000000000}.
$$

The margin increases with $m$. At $m=469$ it is negative as expected. This proves the claimed bound and leaves 468 and 469 unit pairs as the numerical possibilities at order 86 for a six-chromatic set under the earlier 468-pair theorem.

I ran the independent implementation in memory. The [recorded output](check.txt) can be reproduced with the command `node check.js` in this folder with the pinned input available. The production Python was read and its recorded outputs compared. It was not launched here. No build or external verifier was used.
