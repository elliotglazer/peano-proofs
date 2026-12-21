# Fewer generators for the planar six-colour obstruction

[Complete upper manuscript](upper.tex) · [Inventory and findings](INVENTORY.md) · [Working notes](NOTES.md) · [Research guide](RESEARCH.md) · [Arithmetic output](checks.txt) · [Source pins](SHA256SUMS)

The proposed estimate is

$$
                        85\le n_6<2^{2^{2^{42}}}.
$$

Here $n_6$ is the least number of vertices of a six-chromatic unit-distance graph in the real plane. The [companion lower paper](../lower.tex) proves that its point set has at least 459 unordered unit pairs. The [order 85 supplement](../continuation/narrow.tex) constrains the possible point sets of that order. These counts refer to all the unit pairs. The existence or impossibility of an 85-vertex example remains open here.

The upper theorem uses arbitrary integers $e\ge0$, $m=\max(2^{21},3e+1184)$, $h=\lceil\log_2m\rceil$ and

$$
              J=127\cdot2^{35}+2^{33}(h-21).
$$

There is a finite algebraic set and a rational probability on its unordered unit pairs. For every $1\le k\le5$, if the infimum $\mu_k$ of the agreement probability in periodic square-grid colourings with $k$ labels is at least $2^{-e}$, every labelling of the generated graph with those labels has agreement probability above $2^{-e-21}$. The order, the heights of defining polynomials and the dyadic isolating denominators and absolute endpoint numerators are bounded by $2^{2^{J+1400m+4}}$. One common field has degree at most $2^J$. The rectangular five-colour inequality gives $e=259025$, hence $J=4363686772736$ and $J+1400m+4=4366622785540<2^{42}$. Minimality supplies an induced obstruction of chromatic number exactly six.

The generator is effective. It has not been expanded. This estimate still contains $1400m$ in the inner exponent and leaves a bound of $2^{\mathrm{poly}(e+2)}$ open. The uniform finite interpretation in $\mathsf{ACA}_0$ is the same one stated in §9 of the paper. The supplementary improvements in this directory concern the plane. Earlier results in higher dimensions retain their scope.

The TeX and arithmetic checks are frozen on 21 December 2026. The [manifest of inputs](FROZEN-SHA256SUMS) identifies the previous three working packages and their release pins. This is an author submission for review. Typesetting, visual inspection, independent review and publication are separate steps for the maintainer.
