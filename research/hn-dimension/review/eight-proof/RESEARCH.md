# A quantitative seven-colour obstruction in three dimensions

This supplement is independent of the text of Corollary 18. [The eight-page paper](eight.pdf) and [its TeX](eight.tex) prove a smaller graph bound for eight colours in dimension three. Together with the [simplex note](../simplex.pdf) they give the target $2d+2$ for every dimension under the same size bound as the proposed corollary. The dimension-only exponential target in the main manuscript remains stronger for sufficiently large dimensions.

## Target, method and checks

| Item | Location | Result and use |
|---|---|---|
| E8-1 | Theorem 1, §§2–5 | Every seven-label periodic grid colouring of three-space has unit agreement strictly above $1/252000$. |
| E8-2 | Theorem 1, §1 | A finite induced eight-chromatic unit-distance graph over $\mathbb Q(\sqrt2)$ has order and polynomial heights at most $2^{2^{448}}$ and degrees at most two. |
| E8-3 | Corollary 2, §1 | Use E8-2 at $d=3$ and the earlier simplex note for $d=2$ and $d\ge4$. This yields $\chi(G)=2d+2$ and order, degree and height below $\max(2^{2^{2^{92}}},2^{2^d})$. No equality for the chromatic number of the full ambient space is asserted. |
| E8-4 | §2, equations (1)–(7) | The Fourier spectrum has total mass one and zero atom at least $1/7$. The addition kernel gives the joint moments and the control of terms involving the unit shell. |
| E8-5 | §3, equations (8)–(12) | Re-rooting, the Boolean inequalities and the two matrix comparisons produce a linear debit $C\delta$, with $C<90$. |
| E8-6 | §4 and the program functions rows, blocks, legendre | Exhaust all Boolean masks, check rational Gram conditions and control the unbounded harmonic degree by the contraction of Legendre energy. |
| E8-7 | §5 and the program functions multipliers, profile | Direct interval coverage proves a floor for the radial profile on the full half-line. |
| E8-8 | [Source inventory](SOURCES.md) and [SHA-256 list](SHA256SUMS) | Attribution, exact versions, dependency applications and executable instructions. |

## Mathematical development

A positive quantitative gap is required for the transfer. A qualitative failure of measurable colouring does not supply the parameter. Combining the existence proof for an eight-chromatic graph in the spherical-projections paper with the four-dimensional simplex test gave $2d+2$ initially, at the price of a tower of three twos on 516 in dimension three. The present proof uses Wong's first certificate to replace that price by a tower of two twos on 448.

Three places in the original avoidance calculation need a new estimate. The configurations can be checked on every Boolean assignment without restricting to masks with no unit edge. The only failing entry is the unit-pair row, with value $-1$ at $(1,1)$. The event of a monochromatic triangle containing a unit chord costs at most $\delta$, the probability of one monochromatic unit pair. Finally the unit row in a matrix of moments need not vanish. Bounding a cross term by Cauchy–Schwarz would typically cost $\sqrt{\delta}$. Instead the projection kernel has absolute value at most $2\ell+1$. Integrating the unit-shell indicator therefore costs at most $(2\ell+1)\delta$, uniformly in the other shell. This is equation (7).

For the last estimate a first sufficient calculation charged both sides including the unit diagonal. That gave a total coefficient below 160. The unit diagonal has a favourable sign in (11) because both factors are nonnegative. Omitting its charge gives the final coefficient below 90. In the shell scale the absolute unit chord coefficients sum to $0.8535561$ and the cross-term contribution equals $194.100091$. The sum is multiplied by $443671020659/10^{12}$, after which the unit row cost $268405195029/10^{11}$ is added. The result is exactly $89.1793355403414954389$. Summing over labels at the outset avoids a loss from choosing a single heavy colour and works for unused labels.

The underlying numerical optimization is unnecessary. The verifier recomputes the finite inequalities and replaces two infinite checks by independent bounds. In the angular calculation the recurrence gives a monotone quadratic energy at each rational angle, so all orders above 128 can be tested at once. In the radial calculation the product identity (3) reduces the curvature estimate to moments of a distance on two spheres. All trigonometric arguments are in radians. The small-angle series and 13 doublings avoid a numerical value of $\pi$.

## Reproduction and limitations

With CPython 3.9.6, Tectonic 0.17.0 and the input [eight.json](eight.json) in this directory the following commands reproduce the computations and compile the manuscript.

~~~sh
python3 -B -E -I verify_eight.py
python3 -B -E -I -O verify_eight.py
python3 -B -E -I controls.py
tectonic --keep-logs eight.tex
~~~

[The independent verifier](verify_eight.py) gave the [same result](verify_eight.txt) with and without optimization. The [control program](controls.py) rejected eight invalid inputs or changed intermediate conditions and checked 72 Bessel values against direct rational power series, including both sides of the switch at argument one. [Control output](controls.txt) records the cases. The first draft of the tail control used an empty product list outside the specified format. The corrected control includes a product and verifies rejection by the intended tail comparison.

The 16,460 accepted intervals cover $[0,4096]$ by construction. The verifier starts with the entire interval, replacing a failed test by both closed halves, and forbids failure at the minimum width. Thus there is no inference from sampling alone. The inverse-power estimate handles the remaining half-line. The calculation trusts Python integers, fractions, JSON parsing and source execution. The numerical file has the v2 digest checked before use. The formulas require no real equality oracle, optimization script or machine proof from a separate project.

The first assembled draft was checked and then revised to state the Hermitian convention explicitly, spell out the even moments used for the Bessel coefficients and include reproduction and attribution on the final page. No sign, input coefficient, degree bound, interval count or threshold changed. The final log showed no warnings or unresolved references. All eight rendered pages were inspected. This is a paper argument with finite arithmetic checks. No formal verification of the new result or expansion of the graph is claimed.

## Second reading

The other Hadwiger–Nelson reviewer compared the paper (TeX digest starting e670904e) against the verifier (e001f381) and its pinned numerical input (9973c274). The full digests are in [the manifest](SHA256SUMS). This reading covered the following issues.

* For fixed centre, the absolute projection kernel is at most $2\ell+1$. Averaging the mass of the matching unit-shell indicator gives $\delta$. This is the linear bound in (7). Removing the unit diagonal from the pairing of $W_\ell$ with $U^\ell$ costs nothing since both diagonal entries are nonnegative. There are exactly two copies of every other entry touching the unit index.
* The coefficients of the two lower bounds in (9) have different effects. The term with $X_a$ adds one occurrence of $h_i$, and that with $Y_a$ adds both $h_i$ and $h_j$, when these terms are brought to the left. The resulting signs of the constant, linear and product coefficients agree with the program, lines 163 and 175–184.
* The estimate for the second derivative of a product uses $\mathbb E(1/d)=1/\max(r,s)$ even at equal radii. The apparent endpoint singularity is integrable. After 13 angle doublings the error is below $2^{37}/P$ per coordinate. The recurrence carries this to below $2^{63}/P$ through order seven before the argument perturbation. This leaves more precision than the stated $2^{-86}$ requirement.
* The JSON leaves are integers or strings. The numerical reader therefore introduces no binary floating-point approximations.

The review found no objection to those steps. This is an independent mathematical and source reading of the same verifier. It is separate from the two executions of the program reported above.
