# Working calculations on the upper estimate

These notes continue [R9–R11](../moment/NOTES.md). All the estimates used in the proof are in the [full paper](upper.tex). [The inventory](INVENTORY.md) gives the applications, sources, diagnostics and the precise scope of the checks.

## R12. Using the full moment in the empirical tail

In the argument with top exponent 46, a transition was rare if $\Pr(F>0.335\omega)<2^{-6.12r}$. The scalar tests were then applied by bounding the $2r$-moment below on that event. The empirical bound counted the number of values above a nearby threshold. The available rate was $4Tr$ in the logarithm of the probability, with $T=J\omega$.

The factor four came from retaining only one event in the distribution of $F$. The moment calculation works directly for any parent with large $2r$-norm. If a child is rare in the sense that the whole norm is small, one can use this stronger fact in the tail bound. For a rounded rare child take $\mathbb E F^{2r}\le2^{-36.38r}$. For $v\ge v_0$ the inequality

$$
                    2^{crv}\le 2^{cr}v^{2r}
$$

holds when $cv_0-2\log_2 v_0\le c$. The left side after taking logarithms and moving the power of $v$ across is a convex function, so the two endpoint comparisons suffice. For $v<v_0$ bound the exponential by its value at $v_0$. With $c=36.3$ one can take $v_0=1/288000$. This leaves a fixed margin of $0.08r$ in the exponential moment. The resulting empirical coefficient is above 33 even at $\omega=1/25000$.

An initial numerical trial used $\omega=83/10^6$ and the old degree, with an expected top exponent of 43. It was unnecessary to assemble that intermediate manuscript once the shorter degree calculation below was available. The [moment calculation](tail.tex) in the final article uses the smaller value of $\omega$. Using $1/125000$ instead of $1/288000$ would consume too much of the empirical mean at this new value. The control checks this specific loss.

## R13. Signed binary indices

For an angular list with $M$ groups the old exponents of $b$ were $0,32,\ldots,32(M-1)$. The line argument uses their spacing, while the root count depends on the largest absolute exponent. I first considered rotating each list by another factor to centre its valuations, with an additional rational correction to keep the directions near one. A simpler choice is to use exponents $2i_j-1$ of the binary factors $B_j$ and halve the valuation of each $B_j$. This produces $32i-16(M-1)$ directly.

Both halves are now rotated. The fixed higher digits contribute at most $16(M_R-M_t)$ in absolute exponent for the rotation to a block of scale $t$. The lower and higher digits use disjoint sets of correction denominators. A rational unit and its inverse have the same coordinate denominator. Hence the denominator of the aligned-block rotation multiplied by $D[t]$ divides $D[R]$. The grid comparison in the first sampling step uses the resulting factor of two in the denominator logarithm. Using the old uncentred list would give a root count beyond the tail allowance even with the new concentration argument.

## R14. The diagonal cost of the second projection

After the first projection let the retained pair weights be $\lambda_{s,l}$, over and above the factor $w_a(l)$ coming from interval overlaps. The diagonal term in the second projection is exactly

$$
                    \sum_{s,l}w_a(l)\lambda_{s,l}^2 .
$$

When all weights are one, bounding this by $nW_a$ loses the effect of the first partition. If the two classes within one parity are balanced, the fraction of potential pairs they retain is near one half. If a class is large it contributes many of the retained pairs. Reducing the weight of the larger class lowers the diagonal cost quadratically while decreasing the first projection linearly.

For a window and parity normalize the larger and smaller sizes to $p,q'$ and the real projections to $x,y$. If the larger has weight $\alpha$ and the smaller weight one, the local first projection and diagonal terms are bounded by

$$
 F=\alpha(x^2-p/a)+y^2-q'/a,\qquad
 G=\alpha^2p^2+(q')^2.
$$

A pair may be in the larger class on some intervals and in the smaller class on others. Averaging the weight first, then using Jensen, gives the upper bound by $G$. It would be incorrect to choose a separate second-stage angular mean for each interval. The coefficient of a given pair must be formed before the next application of Cauchy–Schwarz. The second class division depends on the half-gap $l$ but does not depend on the averaging interval used to produce that coefficient.

To combine different windows use the tangent $tC-t^2/2$ to $C^2/2$ after the second projection. A second supporting line of slope $2tu$ on $x+y$ reduces the remaining calculation to maximizing $2tu(x+y)-tF+G/(b-1)$. The case of maximal size $p+q'=1$ is worst, since increasing $p$ alone adds a nonnegative term. With $y\le 1-p$ the quadratic in $y$ has its peak at $\min(u,1-p)$. Omitting that constraint would lose the gain from the rarity of the smaller class.

A floating search first allowed the weight of the larger class to depend on its size. It suggested a worst point near $p=0.923$. A fixed $\alpha=0.66$ suffices. At $a=896,b=5248$, $u=0.081,t=0.015$ the exact critical point is $6389820607/6923338240$. The cost is below $331/10^6$ on the whole interval. At this same point $\alpha=1$ fails that comparison. The final normalized second sum exceeds $1/25000$, with degree $a+b=6144$. The [weighted interval proof](weighted.tex) is independent of the floating search.

## R15. Matching the error allowances

The earlier $\delta=0.197$ is insufficient for the last lower estimate with these particular values of $a,b,t,u$ and the rounded cost $331/10^6$. The new value $0.199$ works. To retain the same agreement theorem I used $\tau=0.1999$ in the weights of the labels. This gives $\kappa=1/2000$ and raises the Lipschitz constants substantially. The error relative to the common pairing remains below $1/10000$ since the frequency transport term is small. The final margin $0.999-5.003\cdot0.1992=0.0024024$ exceeds the required $0.002$.

There are three main comparisons. The first two are in units of $2^{30}$ times the scale of the root and the parameter $r$ of a large child respectively. At the root the cost is below $7.13$ and the available exponent above $7.15$. For a large child the cost is at most $5.24\cdot1.01$ and the gain above $5.36$. For a small child, reducing the exceptional denominator allowance to $2^{35}$ makes the coefficient $2(2^{29}+2^{30}+2^{22}h)$ affordable. The slope of $33T$ in $h$ is greater than $2^{23}$.

The [exact diagnostics](checks.txt) give $J+1400m+4=4366622785540$ at the five-colour input. Any remaining work on the order 85 geometry or on the growth of the common denominator is independent of this estimate.
