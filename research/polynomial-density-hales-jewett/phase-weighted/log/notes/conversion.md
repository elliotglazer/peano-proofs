# PL-01 · Deterministic passage to a signed matrix

17 December 2026 UTC. Original note for the R39 extension. The powers below are generous to keep finite error accounting direct.

The estimate [pa:sign](../../../phase-audit/sign.tex) on separated scales already handles random unit arrays. For random disk factors with empty factor one, round independently given all factors to unit phases with the same means. A suitable phase is $1$ or the other intersection with the circle of the chord through $1$ and the given factor. This preserves every product average and the entire law of independently sampled signs with means the real parts, since their joint probabilities multiply single-factor affine expressions.

Take $R=2^{80}$, $J=R^7$, $t_1\ge 2^{160}$, $t_{i+1}=4R^2 t_i$, $k\ge4 t_J$. Assume the expected real value on uniform interval index, uniform size in $[t_i,2t_i]$ and uniform subset is $\le-1/2+1/R$. Lemma pa:negative then bounds the average excess over $-1/2$ in positive part by $19/R$. Hence at least half of the indices obey the same expectation at most $-1/2+1/R'$ for $R'=2^{72}$. These indices suffice in Theorem pa:sign even for an arbitrary mixture. For a uniformly chosen upper-half retained index and its sampled set, the imaginary square has mean at most $2560/R'$.

At interval $[t,2t]$ take $l$ uniformly in $[2t,4t]$ and $S$ a uniform $l$-subset. Uniform independent half-sampling inside $S$ gives a new size law. Each atom has probability at most $2/(2t+1)$, since $\sum_{l=0}^{m}\binom lj2^{-l}\le2$ by Pascal induction. Away from the two end strips of half-size distance $t^{2/3}$, the conditional mean $l/2$ falls at least $t^{2/3}$ inside the desired interval, so Chebyshev bounds leakage by $t^{-1/3}$. The strips have probability at most $2t^{-1/3}+1/t$. Summing the positive excess within the interval costs at most $1/(2t+1)$. Total variation at most $5t^{-1/3}\le2^{-49}$ suffices. Thus for a positive fraction $>1/8$ of the sampled restrictions and phases the uniform-cube phase $F$ satisfies
\[
  |\mathbb EF|\ge 1/3,\qquad E=\mathbb E|F^2-1|^2\le 2^{-26}.
\]
Indeed $\mathbb E|\mathbb E_{\rm cube}F|>.49$ and $\mathbb E E<2^{-46}$, so the two failures cost less than $0.81$.

For each pair write its factor as $\sigma_{ij}\mathrm e(c_{ij}/2)$ with $c_{ij}\in[-1/2,1/2]$ and $\sigma_{ij}\in\{\pm1\}$. For any partition into $I,J$, take four copies of $F^2$ on $(X,Y),(X',Y),(X,Y'),(X',Y')$, conjugating the middle two. Their product has squared distance to one at most $16E$ by telescoping. The expectation over $X,X'$ equals
\[
 \prod_{i\in I}(1-S_i),\quad
 S_i=\sin^2\left(\pi\sum_{j\in J}c_{ij}(Y_j-Y'_j)\right).
\]
Write $L_i=\sum_j c_{ij}^2$, $V=\sum_i S_i$, $u=\mathbb EV$. The mean of $S_i$ is $(1-\prod_j\cos^2(\pi c_{ij}))/2\ge\min(1/4,L_i)$ using $\sin(\pi |x|)\ge 2|x|$ for $|x|\le1/2$ and $\prod(1-s)\le1/(1+\sum s)$. The fourth moment of the linear sum is at most $3L_i^2/4$ by independence. Thus $\mathbb E S_i^2\le\min(1,192 L_i^2)\le192(\mathbb ES_i)^2$. By Cauchy,
\[
 u^2\le\mathbb E\frac V{1+V}\mathbb E V(1+V)
    \le8E(u+192u^2).
\]
So $u\le16E$ and every cross-cut sum of squares is at most $16E$. Uniformly random cuts give $\sum_{i<j} c_{ij}^2\le32E$.

Remove the centered quadratic phase $\mathrm e(\sum c_{ij}(x_i-1/2)(x_j-1/2)/2)$ at $L^2$ cost $\le6\sqrt E$ by orthogonality. The remaining linear-times-signed-quadratic phase $V$ has $\|V^2-1\|_2\le13\sqrt E$. If $f_i\in[-1/2,1/2]$ is the reduced doubled linear coefficient, $\prod_i|\cos(\pi f_i)|=|\mathbb E V^2|\ge1-85E$. The same product bound implies $\sum f_i^2\le85E$. Removing the centered linear phase $\mathrm e(\sum f_i(x_i-1/2)/2)$ costs $\le19\sqrt E$. What remains is a constant times a binary quadratic phase with pair signs $\sigma_{ij}$ and absolute mean $>1/4$. Its alternating binary matrix has rank at most two by differencing, since squared bias is at most $2^{-\mathrm{rank}}$ and alternating rank is even. The sample of independent pair signs with means $\sigma_{ij}\cos(\pi c_{ij})$ disagrees anywhere with probability at most $4\sum c_{ij}^2\le128E$. Thus the matrix has rank at most two on a uniform restriction of size $2t_1$ with probability at least $1/16$, by sampling this restriction inside $S$. Loops are ignored. All uniform choices of subsets and intervals here are independent of the phases before any success test.
