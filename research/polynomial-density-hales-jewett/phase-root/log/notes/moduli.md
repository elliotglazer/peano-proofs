# PRL-02 · Bin by modulus instead of by direction

17 December 2026 UTC. Joint observation with the author of the finite phase comparison. The [angular estimate](separated.md) uses only a real projection of the derivative means. One can use their complex magnitudes even though the constant term is the phase at the removed set. For $i<j$ this gives control of $|b_j||b_i-2c|$ by $1-2c$ and the same derivative and sampling losses.

I first considered classes according to the scalar $|b_i|$ of width $1/R$. The induction and cost are at least as good. A much better partition follows from the self-product surplus. Write
\[
 a=1-2c,\quad s_i=|b_i|^2,\quad
 u_i=|b_i-c|^2-(1-c)^2 .
\]
At a violation $s_i>a^2$, $s_i\le1$. Expansion gives
\[
 s_j|b_i-2c|^2-a^2
  =(s_i-a^2)(1-s_i)+2s_i u_i+(s_j-s_i)|b_i-2c|^2.
\]
Thus it costs little to use bins of width comparable to the distance to the nearer endpoint of $[a^2,1]$. The first term pays the drift unless $s_i$ is very close to an endpoint. More precisely, split each of the two halves by $2^{-l}$ intervals in distance from its endpoint, subdividing each interval $16\cdot2^d$ times. At distance below $1/J$ use one bin of width $1/J$. Then the cost of drift there is at most $4/J$ for the squared excess. At any other bin let the distance from the closer endpoint be $x$. The first term is at least $cx$ since $1-a^2=4c(1-c)$. The drift is bounded by $4x/(16\cdot2^d)$. This retains the $2s_i u_i$ term. Divide by $2s_i$ and bound the sum by the same derivative comparison as before with constant factors. A direct bound is $u_i\le 6(|b_j||b_i-2c|-a)_++8/J$. The positive distance to the disk is bounded by $u_i$ in degree at least two.

At each step the number of classes is $O(2^d\log(2J))$. Thus the deterministic sum of positive disk excesses is $O_d((\log(2J))^{d-1})$, and for the negative real deficits it is $O_d((\log(2J))^{d-2})$. The degree-two real estimate already had no logarithmic factor in the numerator. In particular the new full dimensional error is of order $(1+\log\log\log n)^{d-2}/\log\log n$ for all fixed $d\ge2$. No appeal to a subgroup structure or limiting law occurs here. Use the conditional variance calculation, two elementary chord decompositions and the integer estimate with the log count given by bit length for the uniform arithmetic statement.
