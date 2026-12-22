# Independent mathematical review of the bound on 86 points

I approve the two results of the combined article [lower.tex](../../lower/eighty-six/five/edition149/lower.tex), SHA-256 after LF normalization `d699d82cb590419c2ebc2a5848df559163ae68a19a7d9bdac3c525162fcde773`. In particular the article proves $m(P)\le5n+42$ for **every** finite planar set of order $n\le86$ and $m(P)\ge468$ for every finite planar set requiring six colours. A set of order 86 requiring six colours could still have any of the edge counts 468 through 472 as far as these two estimates are concerned. Here $m(P)$ counts every unit pair on the vertex set, even if one is interested in a graph with fewer edges.

This review covers the changed proof, the algebra of the combination, the interfaces of the historical arguments and the displayed tables. I used the exact integer and rational checks below and the prior [review of the 468-pair estimate](../review468/REVIEW.md), [review of the earlier full proof](../review466full/REVIEW.md) and [distance review](../review46/REVIEW.md). The new checks do not need the Python certificate as an executable dependency. I inspected its source. No external verifier, receiver, build, PDF page inspection or fresh literature check is part of this review. The cited crossing inequality is used in the same simple-graph form as in the preceding paper. The prior reviews give their own scopes and pins.

## Version record

* [INPUTS.sha256](INPUTS.sha256) and [ASSEMBLY.sha256](ASSEMBLY.sha256) use SHA-256 after converting CRLF to LF. Paths are relative to the new article's folder. The latter records the three source inputs of its assembly program.
* [ARCHIVE.sha256](ARCHIVE.sha256) uses the same normalization relative to the Peano Proofs archive containing the public v1.46.0 calculation. Its distance module is also pinned by the new Python program.
* [RELATED.sha256](RELATED.sha256) uses raw-byte SHA-256 relative to the parent folder of this review. The linked prior reviews separately bind their own inputs.
* [SHA256SUMS](SHA256SUMS) covers the present folder except itself, in raw bytes. All source and numerical inputs remain in the original locations.

## The combined 468-pair argument

The former paper forced two active completions on the four-edge event. The new score uses $F_4$ only on that event. The distinction matters for the single-incident-edge calculation. The four-edge classification and the exclusion of a type A edge in a triangle of active vertices imply that a counted apex in $\mathcal R$ has exactly one active ray. Replacing $F$ by $F_4$ leaves the lower bound of five unchanged. The maximum over competing chains is taken separately per base ray. It excludes events only in the complement of the relevant region. The other end gives another valid bound and averaging these gives the factor $1/2$. There is no independence assumption. The packing term uses the count $v=d-n_1$ of triangular rays, and the single-hit cap uses the number $t_x$ of triangles. They are different counts. The two upper bounds on $C'_x-Z_x^*/2$ can be combined by a minimum because both bound the same expression.

I checked the added material against the earlier reviewed supplement, including the orientation of each angle, the truncation to $X=4$, the common parameter in the subset inequality, rounding and interpolation, the six degree-two triple rows and the 21 quartet rows at six parameter values, and the degree recurrence. The [numerical table comparison](tables.js) verifies all 132 entries against the supplement and all 210 entries of the distance table against an independently recorded copy. The earlier independent check gives 228807 as the largest degree sum in thousandths, at order 87. The exact upper score $9999499523517/2000000000000$ is strictly below five, a gap of $500476483/2000000000000$. The min-degree assumption here is five and concerns a minimal non-five-colourable subset.

## The uniform distance estimate

For the other theorem choose a counterexample of least order to the linear edge bound, with $m\ge5n+43$. Deleting a vertex of degree at most five would leave $m'\ge5(n-1)+43$. Thus the minimum degree for this argument is at least **six**. The circular drawing gives at most two arcs for any supported pair. A crossing of two distinct underlying pairs survives independently with probability $1/4$, and two arcs on the same pair cannot both survive. Consequently the crossing inequality in its conference form implies

$$
 S+2F\le U(n)=n(n-1)-\frac{2}{9}\bigl(73(5n+43)-305(n-2)\bigr).
$$

Here $F$ counts pairs at distance greater than two. The integral degree bound $\binom d2\ge10d-55$ gives $S\ge45n+860$. This exceeds $U(n)$ through order 80 with minimum gap $358/9$ for $3\le n\le80$. When the diameter exceeds six, the two closed neighbourhoods have sizes $a,b\ge7$, with smaller size $h\le n/2$. Their mutual pairs and the remaining points give $F\ge ab+h(n-a-b)=h(n-h)\ge7(n-7)$. The minimum gap of $59n+762-U(n)$ on orders 81 through 86 is $4552/9$.

At diameter at most six the two quadratic identities permit increasing the coefficient of the sum of squares from $n$ to $N=86$. The mixed radial term retains $n$, and the two angular normalizations are now $85$ for even frequencies and $43$ for odd ones. The products $A_j a_j/N$ and $B_k b_k/D_k$ still use the old table unchanged. Therefore the two-distance calculation and $H(1,0)=20643/1328000$ are unchanged. The single-distance terms change with $\tau=9775/10000$, $(u_1,u_2)=(64257,158205)/10000$ and $\eta=-337/10000$. The integer implementation multiplies by $2tT$ with $t=9775,T=10000$ before clearing the common table denominator. Thus linear terms involving $\tau$ have multiplier $2t^2$ and inverse terms $2T^2$. The doubled angular denominators $170,86,170,86$ are correct.

The [independent calculation](check.js) uses fixed-point interval recursion at precision $10^{-48}$ on Bessel series terms and direct Chebyshev polynomials. It rounds the reflected interval outwards and tests the special unit row with its companion at $\sqrt 3$. The shorter diagonal suffices because the diagonal lengths are complementary and at most one is exactly one. The endpoint convention at distance two uses the near row, and the far extension is also checked. There were 26184 accepted polygons at depth at most six. The four one-distance tests accepted 335, 5993, 9466 and 683 intervals at maximum depths 13, 14, 14 and 13 respectively.

I computed the affine coefficient separately by slope and intercept, obtaining

$$
 D(n)=\frac{49968871}{100000000}n-\frac{21125540319}{4648000000}.
$$

It is positive over the required interval. The quadratic $\beta\binom n2+(5n+43)D(n)-U(n)$ has leading coefficient $-1757/1000+5(49968871/100000000)-1<0$. Its values at the two endpoints are $336753114583/2334375000$ and $2741481348829/1045800000000$. Both are positive, and the independent calculation checks all six orders individually. As a negative control, reducing the tested count at order 86 to 472 fails even against the stronger journal crossing estimate. No further exclusion at order 86 is claimed.

## Reproduction

The [check output](check.txt) and [table comparison](tables.txt) were generated in memory and rechecked from saved sources. From this folder the corresponding commands for a reader with Node.js are `node check.js` and `node tables.js`. The first reuses the separately pinned independent interval engine of the earlier review. It replaces its four numerical parameter choices and diagonal range, then runs the new crossing tests. The second reads the article, angular bounds and that independent engine's table. Braces, environments and internal citation and reference targets were checked in the source. I inspected the source joins and mathematical changes directly without running the author's article assembly or the production Python checker.
