# TG-W01. Reserving energy near reduced fractions

17 December 2026. Working notes for a further improvement of [TG-L19](../../local/notes/two.md) using [B](../../../v2/goldbach-isigma1.tex). For the first implementation keep B frozen, including its larger coefficient six. The clean target is $R(N)l(N)^3>N^2$ throughout the same analytic range and under its existing paired-wave hypotheses.

After improving the logarithmic derivative by parity, the normalized minor bound at $L\le26.5$ is $.528$. The net prime weight proved in TG-L19 exceeds $.0806T^2$, where $T=N/2$. A stronger estimate about $.161T^2$ suffices to remove the last factor of two. Improving the worst rational lattice approximation or taking an average Euler sign alone appears to leave a large deficit. A considerable amount of the total energy must already lie near rationals where the pointwise estimate has a much smaller coefficient.

A possible first approach is a dual function localized at the first few hundred frequencies, using its scalar product with the actual wave to force energy there. A problem with a sharply truncated test function is leakage across the many centers. Another direction is to integrate the pointwise lower estimate $|S|\ge |M_q|-E_q$ on the center of each principal arc. At moderately large $q$ this bound loses most of the energy. Summing over the whole unit group before taking absolute values avoids both obstacles.

For one squarefree denominator $q$ and a common offset $\beta$ one has exactly
\[
 \mu(q)\sum_{b\in U_q} S_T(b/q+\beta)
   = S_T(\beta)-
     \sum_{p\mid q}p\log p\sum_{k\ge1}
                        \exp(-p^k/T)\mathrm e(p^k\beta).
\]
A unit argument gives one in the signed Ramanujan sum. A prime power with base $p\mid q$ gives $1-p$. These are all the arguments we need. The correction has modulus at most $q(L+1)$. For $|\beta|\le1/T$, apply the original estimate at modulus one to the right side, then Cauchy on the left. The result gives a lower bound about $.45T/\varphi(q)$ for the integrated energy in these intervals. This does not require agreement of the individual wave phases or a variance calculation across characters. We can reach $q=65536$ while keeping all such intervals disjoint and satisfying B's twist range.

A complementary improvement is to take the tangent at $\log 2$ in the proof of the upper bound for the energy. This uses exactly the same two scales, since
\[
   \log u \le\log\log2+(e^u/2-1)/\log2.
\]
The coefficient $1/(2\log2)$ from the large-scale series cancels against the constant multiplied by the small-scale mass in the upper bound. The remaining loss by using the coarse $1.001$ estimates is harmless. This yields $.495TL$ for $L\le30$.

The only information required about the amount of energy in each band is a lower bound for $\sum \mu^2(q)/\varphi(q)$ there. A first estimate via grouping $1/m$ by its radical uses $\sum_{\operatorname{rad}(m)=q}1/m=1/\varphi(q)$ for squarefree $q$, but discards appreciable tails from each band. Instead compute lower rational bounds on eight fixed intervals by listing the squarefree denominators through $2^{16}$. This is a few integer loops. For the maximal error coefficients, $q\le2^{16}$ gives $\varphi(q)\ge q/6$ by using at most six distinct primes.

The preliminary ranges in $q$ ended at $32,128,625,1024,2048,4096,16384,65536$. On each band use the better of the existing coefficient and the largest possible local coefficient. Retain B's major replacement term proportional to $E_0^3$ on the entire original major region. No change to the periodic model or the cutoffs defining the major arcs is needed. The planned savings at $L\le26.5$ are at least $.076T^2$. This allows a strictly positive margin after the improved energy estimate. For $L\ge30$ no reservation is needed. The middle interval uses the same band information with a smaller uniform minor coefficient.

A related question is how far the threshold itself can be lowered. The two scales of B would require a check below $\log t=24$, either replacing the second scale in the energy proof or extending the paired estimate. Its fixed-exclusion proof has slack there. The separate finite-record argument uses several estimates at the exact endpoint and would need its own review if extended.

