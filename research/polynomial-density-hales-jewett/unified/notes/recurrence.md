# From a word to a polynomial return

[Section 85](../../../../releases/v1.39.0/density.pdf#page=408) · [Appendix I](../../../../releases/v1.39.0/density.pdf#page=545) · [Earlier recurrence work](../../../../RESEARCH.md#multidimensional-polynomial-szemerédi) · [Record of the two-jump proof](../../../../verification/precision.md#polynomial-recurrence)

These notes record the calculations used in passing from the separate recurrence article to the integrated one. Compare the [first calculation](../drafts/01/applications.tex), [extension to stationary laws](../drafts/02/applications.tex) and [present text](../applications.tex).

## Which dimension has to be uniform?

A reduction by choosing a cyclic image of each coefficient first might introduce the orders of group elements into the dimension. The word construction has no need to identify these orders. Use $D_j=\{0,\ldots,k\}$ for every $j$ and one block. Choose $H$ from the density theorem before forming $G$. For a word $w$ let $S(w)$ be the sum over its addresses of $g_{w(t),j}$, with $g_{0,j}=0$. Then

$$
 |G|^{-1}\sum_{y\in G}\frac{\#\{w:y+S(w)\in A\}}{\#\{w\}}=\frac{|A|}{|G|}.
$$

Indeed, for each word the shift of $y$ is a permutation. The distribution of $S(w)$ itself can even be a point mass. Fix one good $y$ and write $x=y+z$ with $z$ the sum on the common exterior. The number of length-$j$ addresses completely inside $B$ is $|B|^j$. This gives the desired increments at $h=|B|$. The zero word places $x$ itself in $A$. In fact the choices of the index of the coefficient are independent over $j$.

Using a symmetric square here without altering the weights would already be wrong at $h=2$. Three unordered cells including loops give multiplicity three, whereas the quadratic term requires four. The two models have a common density theorem by reading one representative of each orbit. That reduction need not preserve a sum over all ordered addresses.

For the converse choose the universal box in rank $kd$ with polynomials $\sum_j t^j e_{ij}$. In a box of side $L$ a first-degree coordinate forces $h<L$ when $kd>0$. Average the translates of the inverse image under $e_{ij}\mapsto g_{ij}$. One translate has the required density. It is harmless that the homomorphism identifies many source points. For $kd=0$ take $h=1$. From a cyclic group back to a rank-$r$ box, the consecutive moduli $1+r!(b+j)$ are pairwise coprime since a common prime divisor would divide $j-j'$ and be prime to $r!$. Put them between $2N$ and $3N$ to fix the density cost before selecting the time bound. Only afterwards take $N$ above the finite maximum of all coordinate displacements. A period of $N$ itself would allow the displacement $+1$ from $N$ to land at $1$.

## Obtaining an actual lower mean

A time bounded independently of the coefficients still gives only one time. To get a lower mean one needs a quantitative bound on the *sum* of the returns which survives dilation. For a bounded nonnegative $f\le1$ with integral at least $\delta$, write $a(t)=\int\prod_{i=0}^k T^{P_i(t)} f$ and $P_0=0$. Fix the one-block dimension $H$ for density $\delta/4$. Use the same dimension at every dilation $s$, replacing each coefficient of degree $j$ by $s^j p_{ij}$. There are $W=(k+1)^{\sum_{j=1}^d H^j}$ words.

The good event must supply both a positive density of words and a positive lower bound on their values. Put $X=W^{-1}\sum_w T^{S(w)}f$. If the fraction of words at value at least $\delta/2$ is below $\delta/4$ then

$$
 X\le \delta/2+(\delta/4)(1-\delta/2)\le 3\delta/4 .
$$

A threshold of $\delta/2$ for $X$ with the same cutoff for the word values would give no fixed density of good words. For instance, give one word value one and all others value $\delta/2-\epsilon$ with $\epsilon>0$ sufficiently small. The mean exceeds $\delta/2$ while the fraction is $1/W$. This is the reason to leave the extra $\delta/4$ in the comparison. At $X>3\delta/4$ the line gives a summand at least $(\delta/2)^{k+1}$. Replacing the maximum by a sum over $B,w$ gives the continuous pointwise inequality in Proposition 85.5. It avoids choosing an event or a block measurably on the completed space.

Translate away the exterior **in each summand** after integrating. For fixed $|B|=h$ the integral is $a(sh)$, with at most $2^H W$ terms. Since $\int X\ge\delta$, we have

$$
 \sum_{h=1}^H a(sh)\ \ge\ (\delta/4)(\delta/2)^{k+1}/(2^H W).
$$

Each $t$ occurs at most $H$ times for $s\le\lfloor N/H\rfloor$. One factor of $H$ in the final denominator is the multiplicity. The second arises from the number of allowed dilations. No independence of the translates has been used. For rational coefficients the dilation that clears denominators costs another factor equal to that dilation when the estimate is transferred back to all times.

## Why the projections are a separate result

The old ergodic proof used a codimension induction. Retaining that entire proof as a second deduction of finite recurrence would conceal the stronger computability question. The comparison in the paper keeps the directional factors, their restrictions, the conditional kernel estimate, and both bounds for computing the projections. The earlier [application record](../../../../verification/sz.md) remains available for the old descent.

For an absolute word, translated boxes on finite cylinder data give simultaneous Cauchy tests enumerable on a strict violation in the presentation $\xi$. One jump therefore presents the dual functions for every word. The next jump takes projections onto the closed spans of the algebras generated by their products. One cannot justify intersections by formally multiplying orthogonal projections. Apply Proposition I.4 first. A near best intrinsic approximation $p$ to an $A$-measurable bounded $g$ has a residual $r=g-p$. Variation along the dual of $r$ makes the cube seminorm small. The product estimate then makes $r$ asymptotically orthogonal to the ambient dual algebra. Thus the ambient projection preserves $A$, and self-adjointness gives commutation. Increasing joins are taken in the ambient space first. Applying $E_A$ to approximations from the increasing algebra proves $E_Z=E_A E_{\mathcal B}$.

For a relative square, a new Cauchy test on a two-jump presentation would overspend. Use $\mathcal R$ of finite expressions with a translate parameter $s$. Give a fresh summation block to each distinct occurrence of a dual, even when two expressions agree. The resulting scalar products are single joint linear averages and have one-jump names. In the completion for their mean pairing put $h_s=bT^s b$ and project onto the algebra of the indicated dual expressions. The number $M_b=\|\Pi h\|^2$ has a two-jump name. To show that it is the mean of $\|E_Z h_s\|^2$ use $K(A,D,V)$ at a fixed tolerance. The coefficients there are bounded products of duals of subwords, so the product estimate applies with one word containing the finite list. Send the error of approximation to $\Pi h$ to zero **before** decreasing the tolerance in $K$. The constants for that finite list may depend on the tolerance. Now the strict test $\|v_F\|^2<M_b+\epsilon^2$ for averages of $v=b\otimes b$ suffices. This requires no effectiveness of the compact approximation modulus. The result concerns $L_b$ under $K$, with no algorithm asserted for arbitrary relative invariant projections.

## Recovering the second jump

The sign laws in Proposition I.14 switch on changes of the least tentative halting trace. A fixed window of diameter $R$ sees a change of law of at most $R/L_t$ at a switch. This is summable effectively. When there are infinitely many changes, at the corresponding $H_t=P_t/4$ the four positions $0,a,b,a+b$ occupy separate sampled words outside a set of relative size at most $4L_t/H_t$. Later changes cost at most $4H_t\sum_{n>t}1/L_n$. Both terms tend to zero. With only finitely many switches the law is periodic.

Use the two consecutive ones to detect a component, then read the sign bit at offset three. For $q_e=e+6$ the distinguishing pairing is either zero or $c_e=2^{-e-1}/q_e$. A name at error $c_e/16$ changes the pairing by at most $c_e/8$, leaving another $c_e/8$ for cylinder computation. This tests against $c_e/2$. The single projected origin bit computes the whole halting set relative to $0'$. It is essential here that the law is supplied. When one can choose among consistent laws, the low path construction in Proposition I.13 controls the complexity of that choice separately.
