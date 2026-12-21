# Two refinements to the selection argument

These notes continue [R1–R8](../NOTES.md). All claims for publication are stated and proved in [the complete manuscript](final.tex).

## R9. An effective mean-value argument

In R7–R8 the two exponent windows reduced the degree to $k=12288$. At a large-list frequency the logarithm of the cost of two qualifying scalar phases contains the term $4wzr$, where $2^{-zr}$ is the required modulus of one scalar sum. The elementary mean-value estimate used $w=32k^2$. Reducing this coefficient would let the selection use much shorter lists of cosines. The critical point is a power saving of the form $L^{-d+\rho}$, $d=k(k+1)/2$, with explicit constant, for $L$ already above a specified large lower bound.

The first attempt used the normalized maximum of the conditioned moments at two depths $a<b$. Let $s=\ell k$, $w=s+k$ and $P_0=2w-d+\rho$. If $X$ is the smallest integer violating the proposed estimate, the value $C=V(X)/X^{P_0}$ bounds $V(Y)/Y^{P_0}$ at *every* smaller $Y$ and at $X$ itself. Including the largest $Y$ matters for depth $a=0$. The first normalization was

$$
             U_{a,b}=I_{a,b} q^{2ka+2sb}/(C X^{P_0}).
$$

After lifting modulo $q^{kb}$ and applying Hölder the right hand side for $\log_q U_{a,b}$ contains

$$
 d(a-b/\ell)-\rho(1-1/\ell)b +\ell^{-1}\log_q U_{b,kb}.
$$

The $d$ terms cancel on putting $z_{a,b}=\log_q U_{a,b}-da$. Tracking $z/b$ rather than $z$ separates the two growth rates. A conditioning step at fixed $a$ increases $b$ by one but raises $z$ by about $2s$. A lift takes $b$ to $kb$ and multiplies $z$ by $\ell$ after adding at least $\rho b/2$.

The first target $\ell=k$ would improve the ratio only additively. The elementary upper bound on $z/b$ is near $d$. Closing that gap at rate $\rho/2$ would require an impractically large number of iterations even for the sizes of $L$ here. Taking $\ell>k$ gives geometric growth with factor $\ell/k$. After $\ell=9k/8$ and 640 rounds in [the first proof](efficiency.tex), I tried $\ell=65k/64$. The old 640 rounds do not suffice for this ratio. The new 4096 rounds suffice and $\log_2(2k)^{4096}<61440$. Choosing $q$ just above $X^{1/U}$ with $U=2^{65536}$ keeps $q^{kb}\le\sqrt X$ in all attempted steps. The cost of the small-$X$ base case is an exponent $2^{67100}$ in the logarithm. This is negligible next to the bottom of the permitted range of $\log L$.

I originally expected each test fibre of the lifting map to attain the upper bound. For $k=2,q=3,a=1,b=2,\xi=2,\eta=4$ the maximum fibre is 18 against a bound of 54. With $\eta=2$ it is 54. When the centres are different, the earlier lift choices can force a repeated residue. The proof counts these choices only as possible lifts. The final control demands the upper bound in all examples and checks sharpness in the selected equal-centre and depth-zero examples. The full lifting argument is algebraic and does not depend on sharpness.

## R10. Keeping digits from both sides

The first approach to a line equation kept one sample from each occupied group on the more numerous side of a valuation crossing. This discards at least half the available *positions* in a worst-case estimate even when most occupied positions on opposite sides do not interfere. The [first congruencing revision](double.tex) used that argument and obtained top exponent 47. To go further it is useful to take $r$ moderately larger than the effective list scale $u$. More terms make a single collision more likely, so the line estimate has to be strengthened.

Take the smaller valuation in each sampled group apart from the one possible exception. Equal valuations can occur on opposite sides. Expose one representative per distinct start, in order of increasing start, with the other internal indices already fixed. Only the digits up to the next start and at most 32 digits are available. Their total number $H'$ is exactly the length of the union of the 32-digit intervals based at the occupied starts. This handles every collision pattern, including equal starts. Since the starts on one side are spaced by 32 or more, the total length with multiplicity is at most twice $H'$.

For a randomly shifted partition into blocks of 32 digits, the expected number of occupied blocks is $H'/32$. This follows by testing the final digit of each block against the union. The probability of success after the exposures is at most $(5/4)^z 5^{-H'}$ for $z$ distinct starts. It is therefore at most $v_0^{H'/32}$ with $v_0=(5/4)^2 5^{-32}$. Convexity bounds this by the mean of $v_0$ to the number of occupied blocks. Now mark blocks as in R3. With $M=2^{13}u$ each block has mass at most $1/M$. The exceptional index is always marked, costing $39/2$ in the exponential moment. The net exponent after all losses is above 36.45 per $r$. The complete argument appears in [line.tex](line.tex).

## R11. Sampling constants

The final value $r=\lfloor4u/3\rfloor$ lets the two controlling costs nearly agree. The complete grid costs less than $28.25\cdot2^{30}R$ bits, with a tail above $28.5\cdot2^{30}R$. Each large-list parent costs less than $21\cdot1.01\cdot2^{30}r$ bits, with a tail above $21.4\cdot2^{30}r$ at the child. The true probability cutoff $2^{-6.12r}$ is used all the way down to the smallest list. This requires a scalar estimate for $2^{-50t}$, since $36.45r_t\le48.6t$. The prime-power denominator charge remains below $2^{22}t$ and the estimation near the bottom uses $(\log q)/D>60t_0$ at $q>2^{100m}$.

The exact computations give $J=69990787055616$ and $J+1400m+4=69993723068420<2^{46}$ at the fixed five-colour obstruction. Decreasing this number of radicals further gives diminishing gains in the uniform problem. With $m$ linear in $e$ the coefficient-box term $1400m$ still prevents a single-exponential result.
