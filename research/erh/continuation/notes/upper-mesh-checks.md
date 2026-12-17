# Finite differences, assignment and normalization checks

16 December 2026. Supplement to [the constructive estimate](upper-mesh.md) and [the spectral notes](../spectral-cuts.md).

### A pointwise test that fails

A single vector of one-sided differences evaluated at the nominal profile does not give the needed estimate. For the increasing convex function $B(u)=1+\max(u_1,u_2)$ in the box $|u_i|\le1/2$, both backward coordinate differences at the origin are zero. The backward and forward common differences in direction $(1,1)$ are both one. Thus replacing the sum of common differences by a sum of backward coordinate differences at a fixed point can discard the entire activation even for one sensor. Differentiability at some point would handle that issue. The averaging in the paper uses only bounded first differences and counts the grid boundary explicitly.

A second tempting identification is to use the intercept derivatives of the ordinary pressure. The unmarked sector rate includes every excursion along a private row. The dummy costs the same at two shifts differing by a common scalar per sensor. It need not cost the same for a shift of just a single facet. For example the one-row dummy of a sensor with two affine clauses $f,g$ has integral $\int(f-g)_+\,d\nu_t$. Its value changes with the intercept of $f$ even if the actual input vanishes identically. The finite prime inequalities and the grid coordinate differences must use the normalized pressure.

### Positive and negative displacements

One fixed grid size satisfies the two competing requirements. It must be large in lattice units to make the boundary negligible. Its physical diameter must be small enough that each active facet continues to have its certificate. Choose the downward rounding precision $1/M$ first. This determines the maximal path length in lattice units, including all assigned places at all facets. Then choose the side length $L$ of the grid and finally shrink the step $h$. The price charge uses $Mh/t$, which makes the finite-place estimate exactly compatible with the path lengths. The slope gains have factors $d_p\log p$ independent of $t$. The resulting grid comparison holds at the prescribed nominal intercepts without selecting a nearby family.

For the extraction on auxiliary labels the first available read on $z'-cw$ has profile $\min(f,g,s/100)$. The mask to be inserted has that same profile. The strict inequality at zero in the mask theorem requires using the maximum of this minimum with the central zero read. This gives strictness since $f(0)<0<g(0)$. After insertion no extra taps involving $c$ are retained. The only remaining $c$-dependent indices outside the mask inputs are ordinary basis addresses. This permits extraction at the single output site by a Vandermonde matrix.

### Countability after the spectral rescaling

A common normal field suffices for the original profiles and the split masks. In the convolution elimination, each surviving inequality is a convex combination with cancelled slope difference. All weights are formed from slope coordinates. No intercept enters a denominator for this operation. After the spectra are divided by $\sigma$ the prior closed sets have explicit new negative descriptions by pulling open boxes back along coordinate multiplication by $\sigma$. Every normal retains a dense list of offsets, sufficient for subsequent thresholds. Arbitrary secondary sensor slopes and marked comparison perturbations are needed only outside the extraction of the virtual algebra.
