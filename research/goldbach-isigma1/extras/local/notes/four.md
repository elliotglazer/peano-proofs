# TG-L08. Optional count with coefficient four

This is a refinement of the proof in [the second version](../../../v2/goldbach-isigma1.tex), TeX SHA-256 `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d`. Use the same notation and the same assumptions of its Theorem 7.1. The following argument is separate from its stated count. All decimals denote exact rationals.

Keep the minor-arc lattice argument and move the split in the bound for $X$ to $.25\sqrt T$. With $X\le.25\sqrt T$, the proof of `cf:budgets` gives $P^2\le1.18(.25)<.55^2$. The principal term still costs at most $.4T/L$. Therefore the normalized bound for $|S_T|$ is at most $.321(.55)+.0016+.4<.59$. In the other range $X\ge130L^2$ by $130(.00189)<.25$. Hence
\[
        \varphi(q)r/L\ \ge\ 130^{3/4}L^{1/2}/2 > 1/.011 ,
\]
by fourth powers at $L=25$. Use the full-range bound $P\le1.79$ to get the normalized bound $.321(1.79)+.0016+.011<.59$. The two cases share this final closed inequality. In `cf:replace` the major-arc coefficient $4.5(.042)$ is already below $.59$. The combined replacement error is now at most
\[
               (.59\cdot.507+2.5\cdot.042^3\cdot4.2)T^2.
\]

For the odd singular sum of `cf:singular` we have $Q\ge625$ and both relevant cutoffs $Y\ge312$. Use the proved all-negative lower assignment. Through $3,5,7$ its value is $.68359375$. For every prime $11\le p\le43$ the subtraction in the recurrence has coefficient
\[
      F(P,\lfloor Y/p\rfloor;-\eta)
        \le F(\{3,5,7\},\lfloor Y/p\rfloor;-\eta)
        \le .68359375+\eta_3\eta_5\eta_7<.685 .
\]
The first comparison uses nonnegativity of the smaller-cutoff expressions in the recurrence while adjoining the earlier primes. For the second, all three negative singleton terms occur since $\lfloor Y/p\rfloor\ge7$. The positive pairs can only be omitted relative to the full product. The only remaining possible gain is omission of the negative triple.

The sum of $\eta_p$ over $11,13,17,19,23,29,31,37,41,43$ is $93293861/3073593600<.031$. All higher primes $p=2j+1$ have $j\ge23$ and contribute at most $\sum_{j\ge23}1/(4j^2)\le1/88$ by telescoping over the finite list. Every odd sum is therefore at least $.68359375-.685(.031)-1/88>.65$. There is no need for monotonicity in the cutoff, which could fail for signed sums.

Consequently the normalized prime weight exceeds
\[
   2.60/2.71829^2-.0012-.59\cdot.507
           -2.5\cdot.042^3\cdot4.2-.0043>.046.
\]
Use $T=N/2$ and $.046\cdot2.71828^2>.694^3$ in the integer conversion of §8 to obtain
\[
                            4R(N)l(N)^3>N^2.
\]
The arithmetic transfer is unchanged, including the use of rational samples and finite lists. The same modification works under the bounded record condition of [the local supplement](../local.tex) by its paired estimate. The original bound $.60$ in the minor calculation with the stronger singular sum alone does not suffice for this final comparison.

The [exact scalar checks](../checks/scalars.py) include both improved estimates and this last negative control. The actual second version retains coefficient six.
