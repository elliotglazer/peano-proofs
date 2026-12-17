# PAL-03 · Rounding and its use in the square

[Original local proof](../round.tex), [first quadratic extraction](../../../phase-weighted/log/drafts/01/phase.tex), [revised extraction](../../../phase-weighted/log/drafts/02/phase.tex), [checks](../checks/rounding.py), [replay](../checks/rounding.txt). The original local lemma is retained separately with label pal:round. Its argument is used in the integrated paper under pt:round. The earlier companion proof with trigonometric estimates required a smaller error.

## Why the number of pairs may disappear

The premise concerns a uniform subset sampled by independent fair bits. A pointwise bound on a single second derivative would have to be summed over all pairs of sites. The four-copy test instead sees an entire cut. Conjugate the two off-diagonal copies of \(F^2\) and keep both diagonal copies. The product of the four units has squared \(L^2\) distance from one at most \(16e\) by the triangle inequality. Given the two copies on the second side of the cut, averaging its first side yields exactly \(\prod_i(1-S_i)\) since each independent difference of two fair bits gives \(|1+Z_i|^2/4\). Consequently \(\mathbb E[1-\prod(1-S_i)]\le8e\).

A row satisfies \(\mathbb E S_i=(1-A_i)/2\) and \(\mathbb E S_i^2=(3-4A_i+B_i)/8\). The factors of \(B_i\) are \((1-2d)^2\). When \(A_i>1/2\), every \(d<1/2\) and \((1-2d)^2\le(1-d)^4\). Otherwise use \(S_i^2\le S_i\). Both cases give \(\mathbb E S_i^2\le4(\mathbb E S_i)^2\). This does not assume the rows independent. Cauchy gives \(\mathbb E U^2\le4u^2\), and \(u^2\le\mathbb E[U/(1+U)]\mathbb E[U(1+U)]\). Thus \(u\le 8e/(1-32e)\), also at zero. It follows that each \(A_i\ge1-2u>0\), so the reciprocal estimate on row products is allowed. This gives total crossing cost at most \(16e/(1-48e)\). An independent random partition counts each edge with probability \(1/2\), giving total squared imaginary part at most \(33e\) for \(e\le 2^{-12}\).

## Centering options

Here is an edited derivation of the intermediate square-root method. Let \(\sigma_{ij}\) be the nearest sign of a pair unit \(z_{ij}\) and \(w=\sigma z\). Then \(w\) lies in the closed right semicircle. Choose \(\rho=(1+w)/|1+w|\). This is the root of \(w\) with nonnegative real part. The switch on bit \(i\) of the phase \(G=\prod w_{ij}^{x_i x_j}\rho_{ij}^{-x_i-x_j}\) has average ratio \(\prod_{j\ne i}\operatorname{Re}\rho_{ij}\). Indeed \(\bar\rho(1+w)/2=\operatorname{Re}\rho\). Now \(1-\operatorname{Re}\rho=(1-\operatorname{Re}w)/(2(1+\operatorname{Re}\rho))\le d/2\), and Walsh variance gives \(\operatorname{Var} G\le \sum d/2\). This suffices with a smaller initial error. The centered ratio matters because without it the imaginary part of \((1+w)/2\) is first order, so a bound on \(|1-(1+w)/2|\) by a constant times \(d\) would fail.

The retained proof avoids square roots of complex inputs. For \(\rho=(3+w)/(3+\bar w)\),
\[
 1-\bar\rho(1+w)/2=(1-\operatorname{Re}w)/(3+w).
\]
The denominator never vanishes. Since \(d\le33/4096\) implies \(x=\operatorname{Re}w\ge7/8\), \((1+x)(3+x)>7\). Therefore the discrepancy is at most \(d/7\). Walsh expansion and telescoping give variance at most \(\sum d/7\le5e\).

Divide by \(G\) and square to remove every remaining signed pair. The squared phase has variance at most \(30e\) by comparing with \(\bar\gamma^2,\ \gamma=\mathbb E G\). For its corrected linear factor \(R\), \(|\mathbb E R|^8\ge1-30e\) because \((1+x)^4/16\ge x^2\) for \(0\le x\le1\). The expansion of \((1-8e)^4\) on \([0,2^{-12}]\) gives \(\operatorname{Var} R\le8e\). Both replacements cost at most \(\sqrt{26e}<1/12\) in total. From original bias at least \(1/3\), the signed quadratic has absolute bias strictly exceeding \(1/4\). Its alternating matrix thus has rank at most two by differencing and the evenness of alternating rank over \(\mathbb F_2\). The probability of disagreement with a nearest pair sign is at most \(d_{ij}/2\), so a union bound costs less than \(17e\). The last conclusion uses only the specified marginals.

## Passing from size intervals to independent fair bits

For \(R=2^{29}, J=2^{37}\), the upper half of intervals gives \(\mathbb E(\operatorname{Im} F)^2\le320/R+104448/J\). The real mean there is at most \(-1/2+2/R+1024/J\). For an interval beginning at \(t\), choose a size \(l\) uniformly from \(2t,\ldots,4t\), then a uniform \(l\)-subset and a fair subset of it. Each resulting atom has probability at most \(2/(2t+1)\) by the finite Pascal sum. This leaves at most \(1/(2t+1)\) excess over the desired probabilities within the interval. The fraction of lengths whose centers are within \(t^{2/3}\) of an endpoint is at most \(2t^{-1/3}+1/t\). Elsewhere Chebyshev gives leakage at most \(t^{-1/3}\). Together these give total variation at most \(5t^{-1/3}\), at most \(5\cdot2^{-24}\) on the upper half. The resulting squared error is bounded by
\[
 4(320/R+104448/J+5\cdot2^{-24})
            =111/16777216 <2^{-17}.
\]
The bias condition passes with probability above \(1/5\). Squared error above \(2^{-12}\) costs at most \(1/32\). Thus simultaneous success has probability above \(1/8\), and at least half of these pass the sampled sign rank test. Restricting to a further uniformly embedded \(2t_1\)-set can only lower rank. Unconditionally this final set is uniform and independent of the array and of the sign sampling, as the length and subset choices precede testing. After conditioning on success that assertion is not required.

Replacing each original disk input by independent units of the same conditional mean preserves every product expectation. It also preserves the full law of conditionally independent signs of means \(\operatorname{Re}z\), because the probability of any fixed pattern is a product of affine functions in the separate factors. Unlike the union bound for a single phase this transfer uses the specified independence.
