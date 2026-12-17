# Referee record for the dimension-only corollary

Scope covers the 17 December 2026 addition to *Finite six-chromatic unit-distance graphs in the plane*. [Source digests](source-sha256.txt) identify the baseline from the Astra Hadwiger–Nelson project. Its Peano counterpart agrees through the end of Corollary 17, with only bibliography links differing. I relied on the previous project proof records and reread the statements and the applications used here. This review covers the new corollary and alternative note. The earlier proofs have not been independently reverified in full.

## Versions and findings

* **First review.** Assembly SHA-256 2a1cc79822ca444b7e421fede293b44f65af4efda513337ad7d5f2448eb6e65c. The bound involving the ceiling is true. Multiplying the interior by a number below two needs an additive margin. I requested the explicit inequality $r(B_d+1)<2B_d$ and attribution for the simplex method.
* **Second review.** Assembly 69a07d01b72712f6ab3958a95ba383297822526e42661d8632bb1d138970055c, PDF d0b1d6f671e8440138f8d69570da3aeffb2047375d45f2dd425a799f22590bf6. Both changes are present. I checked the supplemental pages 22–25 and the label and citation resolutions.
* **Third review.** Assembly 430c42cc577a577ffc08cb7601922f764934f59f4c90a7db1d46415f2ca98624, inserted section 04772996b42ce341f7eb21ab14cdfb0a1124e7a98992ba22e8f68da35877c8af, PDF a17e9d6ef23b2c029c288c4fb0c18e3d3b792254fe3545af69e44a6d3996fd49. The final shortening makes the tetrahedron coordinates explicit and preserves every coefficient. I checked the changes, reran both exact checks and read the rendered pages 22–24. Corollaries 2, 17 and 18 and Sections 10.2 and 10.3 resolve correctly. I found no outstanding objection to the new claim at this scope.

## Mathematical checks

**R1. Dimension and quantitative scope.** For $r=19/14$, put $k=\lceil6r^{(d-2)/2}\rceil-1$. The integer test $k^2 14^{d-2}<36\cdot19^{d-2}\le(k+1)^2 14^{d-2}$ handles equality. The first values of $k+1$ are $6,7,9,10,12$. Only the chromatic number of a finite induced witness is specified. The chromatic number of the ambient space may be larger. One cannot drop the gap parameter from Corollary 17 for unrestricted certificates. This proof supplies specific tests or a separate witness for every dimension.

**R2. Plane.** Corollary 2 gives strict order, degree and height below $2^{2^{2^{92}}}$. At $e=259025$ one has $m=778259$ and $J+1400m+4=3675224216591647215455397868<4\cdot10^{27}<2^{92}<2J$. The last inequality rules out using the coarser planar row of Corollary 17 alone. The sharper estimate follows the displayed size bound in Section 9. The new maximum equals the headline in dimension two.

**R3. Three-space.** The four vectors $(s,t,st)/\sqrt8$ for $s,t=\pm1$ have squared norm $3/8$ and distinct inner product $-1/8$. Relative to $7v/4$, the squared distances are $27/128,251/128,251/128,251/128$. Ordered coefficients give $w/4$ for each equal-label unordered vertex pair and $-w/4$ per match to the anchor. Thus $A=w/4$ suffices. The unit coefficient loses $12(2/5+7/10)/8=33/20$ from $53/20$, leaving one. The scalar symbol in radians has $H(0)=2189/1000$. At the barycentre $H(0)/6-89/1000-11/40=1/1200$, with normalized gap $1/3180$.

The finite sum coefficients after clearing the common denominator $1000\cdot127!\cdot(2^{17})^{63}$ are generated in [check_cor18.py](check_cor18.py). The polynomial is in $i^2$ since $(\sqrt{p/128}\,i/32)^2=p i^2/2^{17}$. The alternating tail starts positive because $251\cdot960^2<2^{17}\cdot128\cdot129$. The $961$ evaluations give the minimum at $549$ with floor $193$ in millionths. The curvature bound is $(1+(2/5)(48/128)+(7/40)(27+3\cdot251)/128)/3<1$. The chord error is at most $1/(8\cdot32^2)$. The angular tail uses $R>3/5,S>9/20,T>4/3$ and $|\sin x|\le1$. Independently [check_simplex.py](check_simplex.py) proves positivity throughout by transformed polynomial coefficients.

The periodic agreement implication in the proof of Corollary 17 applies without rounding the gap. In the newer squarefree rotations paper, Theorem 1, take the singleton length list with $b_0=a_1=B_0=1$, weight one, $u=3180$ and $h=\max(32,\lceil\log_2(1024u)\rceil,1)=32$. Parts 2 and 3 give the induced graph and defining polynomials of degree at most two for coordinates in $\mathbb Q(\sqrt2)$. The order and heights are at most $2^{2^{448}}<2^{2^{2^{92}}}$. The separate sparse conclusion is unnecessary.

I checked the historical attribution in [de Oliveira Filho and Vallentin, JEMS 12 (2010), 1417–1428](https://ir.cwi.nl/pub/17059/17059D.pdf), §3.1, pp. 1422–1423, equations (9) and (10). The article considers a unit-avoiding set and simplex anchors. The quantitative penalty for arbitrary labels, the two specific anchors and all inequalities used here are proved directly.

**R4. Higher dimensions.** The radial ODE follows by differentiating bounded plane waves twice. The even series follows by termwise integration of the exponential on bounded intervals. Both dimension identities follow termwise. The transformed equation for $y(s)=e^{ns/2}f_{n+2}(e^s)$ has positive coefficient up to $e^s=n/2$ and negative coefficient thereafter. The function and its derivative are positive at sufficiently negative $s$. The left endpoint of a negative component is therefore finite and past the transition. On that component $y''\ge0$, so the tangent estimate at its left endpoint is a lower bound. The derivative there is $n e^{ns_0/2} f_n(e^{s_0})$. The maximum of $u e^{-u/2}$ for $u\ge0$ is $2/\mathrm e$, and $\sum_{j=0}^5 1/j!>19/7$.

The initial shifted polynomial coefficients, lower and upper alternating partial sums and energy comparisons were checked by exact fractions. The energy derivative is $-2(n-1)(f_n')^2/x$. Projection to five coordinates averages the multiplier over the random projected radius, with a continuous value at zero. Both parity classes follow by induction. The needed strict comparison is $(4/45)\cdot6(19/14)^2<63/64$. Dimension four uses $k=8$ and $9/64=63/(64\cdot7)$. With $D=63I_k/(64(k-1))$ the normalized gap is $1/(64k)$ without local tests.

**R5. Size.** For $d\ge4$, put $B_d=2^{\lceil d/2\rceil+1}$. Since $B_d\ge8$, $r(B_d+1)<2B_d$ establishes the ceiling bound with bases $4,5$. The chosen $e$ therefore suffices. In dimension four $96\cdot2^{14}\cdot512\cdot25<2^{35}$. For $d\ge5$, $32\lceil\log_2d\rceil\le32d<2^{26+e}$, since $d\le2^{\lceil d/2\rceil}$ starting at $5,6$. Thus the double logarithm is below $\log_2d+34+\lceil d/2\rceil$. Up to $127$ the latter is at most $7+34+64<128$. At $128$ and above it is bounded by $d/8+34+(d+1)/2<d$. These give the claimed strict maximum. Tests through dimension 512 are diagnostic only.

## Alternatives and corrections

[Simplex tests and finite unit-distance graphs](simplex.tex) proves a separate linear target $2d+2$ using the existing three-space project theorem for eight colours. It gives a four-dimensional test for ten colours by combining the regular simplex centre with nonnegativity of agreement at distance $31/32$. Its $d=3$ size bound for eight colours is much larger than the planar headline. The seven-colour test gives the smaller alternative used in Corollary 18. Its positive transformed coefficient proof is independent of the interpolation argument printed there.

The initial trial $6(9/100)(19/14)^{3/2}<5/6$ fails by direct squaring. The final $63/64$ comparison with $4/45$ is checked instead. A four-dimensional trial with negative coefficient $3/4$ at distance $31/32$ looked adequate near the first frequency minimum but failed near the second. The chosen coefficient $29/40$ passes throughout. The C files in [exploration](exploration/) are floating-point searches only. Their output is unnecessary for the proofs.

## Reproduction

I ran both programs with CPython 3.9.6 and the standard library. The saved outputs are [check_cor18.txt](check_cor18.txt) and [check_simplex.txt](check_simplex.txt). Both returned identical output with optimization enabled. The second script rejects deliberately excessive target margins and verifies all 52 and 203 equality partitions in the local tests. The first checks failure at a raised node threshold of 194 millionths. Continuous bounds in the separate note use every transformed coefficient on every subinterval. The verification trusts Python integer and rational arithmetic. The finite graphs are specified by generators and bounds.

~~~sh
python3 -B -E -I check_cor18.py
python3 -B -E -I check_simplex.py
python3 -B -E -I -O check_cor18.py
python3 -B -E -I -O check_simplex.py
tectonic --keep-logs simplex.tex
~~~

The separate [PDF](simplex.pdf) was built offline with Tectonic, the project cache and the same source. Its log showed no unresolved references, overfull boxes or warnings. I checked all four rendered pages. [SHA256SUMS](SHA256SUMS) identifies the exact source, checks and outputs.
