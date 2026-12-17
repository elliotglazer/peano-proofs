# From agreement on one sphere to a finite graph

## The question

How many vertices can one use to attain the exponential rate in Davies, Theorem 1.4? The previous Corollary 18 stops at $2d+2$ after taking an induced subgraph of a graph with $\lceil 9(19/14)^{(d-2)/2}\rceil-3$ colours. Keeping the whole graph would give exponential rate $\sqrt{19/14}$. The new target has rate two. The lower bound for the ambient chromatic number and the least order of a graph proving a specified bound are different questions.

## The difficulty with radial differentiation

A compact subset of a distance-avoiding set misses an annulus. This gives the derivative identities in Davies, §8. A set contributing very little unit agreement can have points at every nearby distance. In particular, replacing an indicator by a sufficiently smooth average and differentiating a small *value* at one does not suffice. The nonnegative function $(r-1)^2$ exhibits the obstruction even at order two. A Fourier cutoff imposed directly on the indicator may also erase most of its variance. No modulus of translation continuity independent of the grid mesh can be used.

## Spatial differentiation

Write $E$ for a largest class and $g$ for the spherical mean of its indicator. The data give an integral of $|g|$ on $E$. The radial multiplier $s^{2j}\phi(s)$ is the multiplier of $(-\Delta)^j g$. Average the directional derivatives over lines. For each fixed direction, all but an $\alpha$ fraction of the ambient torus in $E$ have an $\alpha$ fraction of their forward segment in $E$. This follows by sweeping a segment from its left endpoint and looking at its remaining occupied length. On a good segment take $2j+1$ separated low-value samples and use the divided difference. Rolle's theorem then leaves the integral of the *next* derivative with no reciprocal spacing factor. Placing that factor on the derivative error as in a direct Taylor interpolation would cost a further power of dimension in the exponent.

For the mixed odd derivatives, replace $g$ by the first angular moment in the line direction. Its absolute value is bounded by $g$. If the last available derivative lacks a spare order, choose a multiplicative frequency interval with little mass, truncate below it, and discard only the derivative portion above it. This last step needs a separate nonnegativity or tail estimate on the part kept above the cutoff.

## Rates

To keep one full order of differentiability for the asymptotic construction, use a dimension divisible by four. Then $\nu=D/2-1$ is odd. A polynomial of degree $(\nu-1)/2$ uses at most $\nu-1$ spatial derivatives. The elementary integral for $J_\nu$ gives the extra one. Appending up to three zero coordinates costs a factor at most eight in the colour count.

Davies's root distribution can be made effective. With $a^2=\nu^2-1/4$, the transition variable $t=(s^2-a^2)^{1/2}$ gives phase element $t^2/(t^2+a^2)\,dt$. Begin at $t=a^{2/3}$. The phase perturbation is then at most $1/2$ and its squared integral is at most $1/12$. Integrating the first oscillatory term by parts gives bounded error, whereas integrating its absolute value would lose a logarithm. Fill the remaining roots by midpoint quantiles. A uniform tail-count error of two costs at most four roots per interval. Truncating the logarithm at distance $\nu^{-2}$ then costs $8\log\nu+6$. The colour count loses a polynomial factor.

## Scope of the rate

An exponential base is a statement about a sequence, with no particular value prescribed by the notation $2^{d-o(d)}$ at small $d$. Individual dimension records require their actual multipliers or a different proof. The 3-dimensional ten-colour claim and the 4-dimensional fourteen-colour claim in particular involve other methods. The argument here does not infer a bound on witness order from those numbers alone.
