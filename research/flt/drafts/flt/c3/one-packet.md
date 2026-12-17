# A direct packet for the rational mark

Original mathematical note, 17 December 2026. This supplements [one-mark.md](../../../notes/one-mark.md) and [triangle-grid.md](../../../notes/triangle-grid.md). Here H denotes the [absolute spectral height source](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex), TeX SHA-256 `4d673ba425def965b955bb45a11b4313a7dc436b6a56e2169c65fb58eb5eb98e`.

## Why a direct specialization works

For $I=[1,2)$ use $\lambda=(A,B)$ primitive and the determinant-one triangular metric from the earlier note. The order in the rank-two flag is $a=2\mathbf1_I$. H §9.1 suggests a degree $n$ symmetric power with mean profile $t$, monomials $\lambda^i\mu^{n-i}$, orders $nt+(i-n/2)a$, and factor $J=n(n+1)(n+2)/6$. A rational orthogonal $\mu$ would suffice because only a common irrational factor enters the metric, and $\mu$ can be chosen of determinant one. The main expense in H §§9.2–6 comes from changing the order across slots while retaining fixed packets. Here the same monomial prefix works on every slot and there is a numerical margin.

The first simplification is to use $t=\mathbf1_I$, never trying to make its scalar energy arbitrarily small. Write $A_0=A_\Gamma(\widehat{\mathbf1_I})/e$, $W_0=\mathcal W(\widehat{\mathbf1_I})/e$, $e=2$, over $\mathbb Q(i)$. Then $W_0=A_0+\frac12\log2$. The contacts at equal frequency on different embeddings cancel the entire discriminant term, and two different frequencies in $I$ cannot be related by a positive prime power. H 3260–3267 gives $4A_0=2\log2-\gamma-\log(2\pi)-D$, with $D=\iint_{[1/2,1]^2}(s+t)^{-1}ds\,dt>0$.

For $n=2$ the orders are $4,2,0$. With four leaves of share $1/4$ each, use all leaves on the first packet and two on the second. Dispersion on the first vanishes, while $2\cdot4-2^2=4$ gives $4eW_0$ on the second. Dividing by $eJ=4e$ gives $W_0$. The trace costs another $3W_0$, so the resulting correction in H 14430–14436 with an orthogonal weighted frame is $2A_0+4W_0$, already negative. This reduction uses no auxiliary orders, though it would still require the symmetric-pivot argument.

In fact H 12041–12068 permits $N=r_h-1=1$ directly. The positive even degree convention in H 13781 and 14423 belongs to a later construction. In the earlier comparison H 12103–12122 use $N=1$, $a=2\mathbf1_I$, $b=0$. There is exactly one nonzero row $\lambda$. Thus $k=1$, and the factor $\sqrt{k}$ contributes nothing. Shares $1/2,1/2$ and both leaf indicators $\widehat{\mathbf1_I}$ give dispersion zero. Dividing by $e$, the block contributes $\log2$ and the packet $4A_0+D_E$. The change of coefficients on the left contributes precisely $D_E$, giving total correction
\[
 \log2+4A_0\le3\log2-\gamma-\log(2\pi)<0 .
\]
Indeed $\gamma\ge1-\log2$, $\pi>3$, $\exp(1)>8/3$. The two-layer formula needs only rational entries in the tilt calculation. Write the ratio $t=p^m z$ with $z$ a rational unit at $p$, use $P=[p^\flat]$ and $\xi=p-P$, and subtract $zP^m$ from $t$. The remaining quotient by $\xi$ evaluates to $mzp^{m-1}$. It has valuation at least $(m-1)\log p$ for $m>0$, irrespective of divisibility of $m$ by $p$. This also handles the residue prime two.

## Status

The working lemma [rational.tex](rational.tex) derives the estimate assuming the arithmetic construction of the filtered jet volume comparison and its local and archimedean formulas in the linked height paper. It invokes none of H §9 as a theorem. No numerical approximation to a kernel or software calculation is needed. A full check requires verifying the exact height-paper statements and their author evidence at final assembly.
