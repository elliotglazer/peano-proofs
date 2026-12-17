# The constant in the root product

Development note, 17 December 2026. The older [polynomial-loss calculation](first-draft/phase.tex) uses $t=\nu^2/j^2$. Its logarithmic error comes from charging an absolute discrepancy on every scale. This note records the replacement.

## Where the logarithm went

Put $x=\nu/s$ and prescribe the positive roots $b_i=\nu/j_i$ when $j_i\le2\nu$. The factor $\nu-2m=1$ is essential. Instead of controlling the isolated monic product in $x^2$, keep the leading $x$ together with it. This gives an odd polynomial of degree $\nu$, with the node zero accounting exactly for the remaining factor. Reflect the square roots of Davies's measure in zero. Its density is bounded even at the origin.

The target set is $0\le x\le1/2$. Moving a positive node $r$ from above $1/2$ towards $1/2$ decreases $|x^2-r^2|$ for every target point simultaneously. Thus the prescribed roots need to be on only one side of the reference nodes. We use decreasing positive quantiles. At a zero $j_i$, the inequality

$$i<1/2+\nu(1-F(\nu/j_i))$$

puts the actual root **below** the reference node $r_i$ with upper-tail mass $(i-1/2)/\nu$. Both are at least $1/2$. Any unused reference node above $1/2$ can be moved all the way to $1/2$. A node at the endpoint creates no intervening sign change.

## Counting from the turning point

The original phase $\arg(Y'+ipY)$ has a signed oscillating error. For a one-sided estimate replace $Y$ by $V=\sqrt p Y$ and use phase time $dw=p\,dx$. The extra potential is $-b_w-b^2\ge0$. Its integrated contribution from $t=a^{2/3}$ onwards is bounded by $b(w_0)=1/2$. The required offset after converting to the count is less than $\pi/2$.

The sign of $Y'(x_0)$ matters here. Merely continuing a positive solution a short distance past $a$ leaves open the possibility that this derivative is negative. Integrating the tangent bound on the convex side gives $Y'(a)/Y(a)\ge(3/5)a^{-1/3}$. The constant-coefficient comparison then keeps the derivative positive through $x_0$. As a result the angle for $V$ starts below $\pi/2-1/3$. The start time already exceeds $1/4$ and changing $a$ to $\nu$ costs less than $1/12$.

## Why a midpoint sum costs only a constant

In the mass variable $v=F(t)$ factor the logarithm into a singular function of $v-F(x)$ and the logarithm of the average density between $x$ and $t$. For the pure logarithm, recenter at the closest grid boundary. Extend on the shorter side using concavity of the added cells. In the two central cells the error then falls by at least $4h^2$ relative to its value at the boundary. All the other pairs together cost at most $4h^2/3$ in the opposite direction. This proves a uniform estimate including arbitrarily close approaches to a node.

The average density can have at most two peaks. The peak on the opposite side of zero is at most $3/4$ because that interval splits into two intervals starting at zero. Bounding both peaks by the global maximum would waste a factor of $3/2$. The half-variation bound gives the factor $147/32$. Combining it with the pure logarithm, the square-root factorial bound and the integral for $J_\nu$ cancels all powers of $\nu$.

[The proof in D18.2](../drafts/d18-2.tex) gives the resulting multiplier bound $60\cdot 2^{-2\nu}$. The [optional numerical probes](diagnostics.txt) are useful for catching reversed quantile order or a missing factor of two. The argument above works without a root-finding routine.

**Editorial note for D18.3.** This is the D18.2 development note with the link directed to its original argument. The [revised proof](../sources/quantiles.tex) lowers 60 to 15. The diagnostic output uses the same probes with the strengthened check.
