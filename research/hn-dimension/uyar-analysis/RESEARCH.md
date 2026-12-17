# Research guide and mathematical working notes

17 December 2026. The [brief](PROJECT.md) gives the exact scope. The final paper is [Latitude pairs and a bound for nine colours in three dimensions](latitude.pdf), with [source](latitude.tex) and a [verification and findings ledger](VERIFICATION.md). The companion [nine-colour note](../editor/nine/nine.tex) and its [certificate appendix](../editor/nine/BASE.md) give the shared matrix calculations. The [companion research notes](../editor/nine/RESEARCH.md) cover the first quantitative argument. No earlier release is changed.

The following are edited mathematical notes from the development. L1–L3 reconstruct the early parameter choices with the eventual notation. The [dyadic calculation](dyadic.py) is the original exploratory computation. The [latitude calculation](check_latitude.py), [negative controls and optional variant](challenge.py) and their outputs are original project files, pinned by [SHA256SUMS](SHA256SUMS). No private correspondence is part of the handoff.

## L1. The derivative difficulty

A compact set avoiding all unit distances has a forbidden interval about one. A colour class with very rare monochromatic unit pairs need have no such interval. In the Gram method this matters twice. First the unit shell can interact with any ordinary shell. Second, in the stronger certificate a radial derivative row is also present at degrees through 134. Charge the first interaction by $\sqrt{\eta}$ times a finite constant using absolute summability over all degrees. Remove both special indices together from the occupied matrix and use positivity on their common principal block. Only their interactions with the ordinary and background fields remain. This avoids treating the product of the two special rows as if one vanished.

An early idea cut off the derivative $t j_\ell'(t)$ and the associated cosine at frequency $1/h$. For $b_\ell=1+\ell(\ell+1)/2$, the recurrences in §5 give $|t j_\ell(t)|\le b_\ell$. In fact $t j_\ell=z_{\ell+1}$, so the coefficient sum is bounded by one plus $2k+1$ summed over $k=\ell-1,\ell-3,\ldots\ge0$. The weighted central difference from §2 then differs from the truncated multiplier by at most $b_\ell\varepsilon^2/6$ if $ht\le\varepsilon$, and at most $2b_\ell\varepsilon$ if $ht\ge1/\varepsilon$. On the transition band the crude bound $2(1+b_\ell)$ gives an $L^2(\mu)$ error of at most $2(1+b_\ell)\varepsilon$ provided that band has mass at most $\varepsilon^2$. In the adopted approach the central difference itself is the field. The need to pass through this approximation disappears.

For the original comparison of tower sizes put $E_1(x)=2^x$ and $E_{j+1}(x)=2^{E_j(x)}$. Take $\varepsilon=2^{-36}$, $h_j=2^{-(100+90j)}$ for $0\le j<2^{72}$. The bands $[\varepsilon/h_j,1/(\varepsilon h_j)]$ are disjoint, so one has mass at most $\varepsilon^2$. Here is a direct retrospective check using just the final finite differences. The estimates of Lemmas 2 and 3 of the [companion proof](../editor/nine/nine.tex) work for each $0<h\le2^{-40}$ individually. Their derivations use the upper bound on $h$ and positivity of a fixed $h$. They imply
\[
 \rho\le .1241+5\eta+80\sqrt\eta+10^{-6}
          +.505\bigg(\eta/h+\int g(ht)\,d\mu(t)\bigg)
\]
with $g(s)=(1-\cos s)/s$ extended by zero at zero. Use $g(s)\le\min(s/2,2/s)$ for $s>0$. At the chosen scale the integral costs at most $2\varepsilon+2\varepsilon^2$. If agreement is at most $1/u$ with $u=2^{49+90\cdot2^{72}}$, then $\eta\le8/u$ and $\eta/h\le\varepsilon$. This contradicts $\rho\ge1/8$. The resulting graph order via part 2 of the rotation theorem has double-exponential exponent $14(59+90\cdot2^{72})=826+1260\cdot2^{72}<2^{83}$. Even this rough argument fits the proposed $E_3(85)$ allowance and hence the planar cap $E_3(92)$.

## L2. Dyadic averaging

Dyadic averaging makes the separate small-band selection unnecessary. At each $t>0$, choose $k$ with $x=2^{-k}t\in[1,2)$. Splitting at $k$ gives
\[
 \sum_{j\in\mathbb Z}g(2^{-j}t)\le x+2/x\le3 .
\]
For a uniform average over $40\le j\le1839$ this gives cost $.505\cdot3/1800$. Agreement at most $2^{-1858}$ forces $\eta\le2^{-1855}$, hence $\eta/h\le2^{-16}$. In the L1 inequality these costs and the small errors sum to less than $.0009$. The order exponent is $14(1858+10)=26152<2^{15}$.

A second working estimate used scales $h_j=2^{-42-j}$, $0\le j<75$ with mass proportional to $q^j$, $q=33/32$. Write $x=2^{-42-k}t\in[1,2)$, allowing integer $k$ outside the sample. Extending the sum in both directions gives the bound
\[
 q^{-k}\sum_j q^j g(h_jt)
 \le g(x)+\frac{g(2x)}q+\frac{g(4x)}{q^2}
       +\frac{qx}{2(2-q)}+\frac1{2q^2x(2q-1)} < 2.54 .
\]
For the first inequality use $s/2$ on indices above $k$ and $2/s$ below $k-2$. For the last inequality multiply the difference from $2.54$ by $x$. Bound each $1-\cos s$ from above by the Taylor polynomial through degree 22. This direction follows from the alternating remainder after degree 22 for $0\le s\le8$. On $1\le x\le2$ substitute $x=(1+2z)/(1+z)$ and multiply by $(1+z)^{22}$. The line beginning `11 1 2` in [the original output](dyadic.txt) checks all 23 coefficients divided by $\binom{22}j$. The minimum exceeds $.019645$. In contrast degree 18 misses at the right endpoint. The exact floor in millionths is the relevant diagnostic. The floating-point columns display approximations only.

For $t>2^{24}$ the single-scale spectral gain is at least $.0021+.045\,\mathbf1_{\{ht\ge8\}}$. For $k\le76$, all indices $j\le k-3$ in the sample give this extra gain. If $S=(q^{75}-1)/(q-1)$, the averaged gain minus the $g$ cost is therefore bounded below by
\[
 .0021+\frac{.045}{S}\frac{q^{k-2}-1}{q-1}
             -\frac{.505\cdot2.54}S q^k
 \ \ge\ .0021-\frac{.045}{q^{75}-1}>-.002871 .
\]
The geometric numerator can be negative for small $k$ and still gives a lower bound. The coefficient of $q^k$ is positive. For $k\ge77$ all scales qualify, while the average of $g$ is at most $2^{1-k}((2q)^{75}-1)/(S(2q-1))<.017$. At $0<t\le2^{24}$ the debit is at most $10^{-6}+.505\cdot2^{-19}$. At most $.31$ of the mass has $t>2^{24}$ by the argument in (10) of the latitude paper. Thus $\eta\le2^{-133}$ suffices, using $\eta/h\le2^{-17}$. This approach also fits $E_3(11)$, but the continuous calculation in [the companion note](../editor/nine/nine.tex) is shorter and avoids this polynomial check.

## L3. Continuous scales and the latitude refinement

The companion proof uses $h^{-1/20}$ uniform on $[4,64]$. A large frequency benefits at many scales from damping of its derivative, while the cost of the occupied derivative is concentrated near $ht\asymp1$. This bounds the graph order by $2^{2^{2044}}$. The new calculation combines scales before computing the Gram matrices. In the high-frequency part of (2), the negative squared derivative then involves $(\mathbb E_h\operatorname{sinc}(ht))^2$. Jensen's inequality puts this below the mean of the squares. The change gives room to shorten the range of scales. The density $\psi$ is proportional to $.1+1-(1-F)^2$, precisely the shape of the gain in (9) up to a small regularizing constant. Controlling the tilted cosine integral with the tangent to $\log\psi$ keeps the error comparable to this gain at every frequency.

A second gain comes from angular averaging. For any eligible latitude, compare two points on it a unit apart instead of a single unrestricted bit. The normalized cost for the signed term in (6) drops below $.28$. Without the latitude argument, the same bound by absolute bin means would already cost more than $.3786$ before adding the variation error. The [checker](check_latitude.py) proves both inequalities. This countercheck concerns this estimate, leaving open other ways of bounding the conditional expectation.

## L4. A further constant improvement

This optional consequence uses the same analytic inequalities. It is separated from the manuscript to keep the largest-class proof simple.

For any individual nonempty class with $\rho\ge.1234$, the proof through (10) remains applicable with $0\le\eta\le1$, except for the numerical conclusion $p<.31$ there. The density threshold suffices to increase the background entry of the full Gram matrix. The first inequality of (10) now gives
\[
 p\le\frac{.22-1.22\rho+\eta}{.22-2^{-21}}\le .316+5\eta.
\]
Also $\ln(\sqrt{11}+\sqrt{10})<15/8$ by summing the first eight exponential terms. Since $15/8<32.5\cdot.69\cdot.08\cdot1.048$, the support length $\tau$ in §4 is below $32.5\ln2$. Consequently $\overline{1/h}\le .088\cdot(3/4)2^{54}$. The argument in §6 gives
\[
 \rho\le .1241+.000023+.316\cdot.00238+80\sqrt\eta
             +7\eta+.761\cdot.088\cdot(3/4)2^{54}\eta .
\]
For classes of density below $.1234$ the displayed inequality holds trivially. Give each class weight $\rho_i$, writing $P=\sum_i\rho_i\eta_i$ for the total agreement and omitting empty classes. The weighted left side $\sum_i\rho_i^2$ is at least $1/8$, and the weighted $\sum_i\rho_i\sqrt{\eta_i}$ is at most $\sqrt P$. At $P\le2^{-63}$ the right side is below $.124974$, as checked in [challenge.py](challenge.py). Hence $P>2^{-63}$.

In the [rotation theorem](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/hopflight.tex), part 1 gives **strict** trace-norm error below $1/(32u)$ for each colouring of its finite set against a mixture of grid tables. Use $u=2^{58}$. The mixture has trace at least $2^{-63}$ and the absolute trace difference is bounded by the trace norm. Thus the weighted monochromatic probability is positive even at this endpoint. Vertex deletion and part 3 yield order and defining polynomial heights at most $2^{2^{952}}$, since $14(58+10)=952$. This endpoint argument uses the matrix assertion of part 1. Its separate non-strict inequality on the two optima alone would only give a lower bound of zero.

## L5. Status and next question

The paper uses the simpler $1022$ exponent, and the optional L4 calculation uses $952$. Both are below $E_3(10)$ and the common cap. No proof of an analogous finite quantitative result for ten colours has been obtained here. The separate geometric deduction in Part II of Uyar's preprint would need its own quantitative stability analysis. Nothing in the eight-label calculation licenses substituting that assertion in the rotation theorem.

