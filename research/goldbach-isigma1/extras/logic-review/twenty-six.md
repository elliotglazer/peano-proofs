# TG-LG16. The conductor refinement also at the 4096-bit cutoff

17 December 2026. This additional calculation is independent of the general arithmetic argument. The [scope and hashes](PROJECT.md) and [independent check](../short-review/review.md) fix the inputs.

**Claim.** The following implication is provable in $I\Sigma_1$ for all odd $N\ge2^{26}$, in the notation of [the fourth paper](../../v4/goldbach-isigma1.tex).
\[
 \big(\forall d\ge1\ \forall w\
     (d^2\le12N\ \longrightarrow\ \neg\operatorname{Bad}_\Phi(d,w))\big)
                    \quad\Longrightarrow\quad
             100R(N)l(N)^3>N^2 .
\]

Use [the previous conductor refinement](../odd-finite/smaller/twelve.md), TG-S11–13, for $N\ge2^{27}$. For $2^{26}<N<2^{27}$ use the [4096-bit proof](../odd-finite/shorter/drafts/02-appendix.tex) with the following changes. Keep $T=N/2$, $L=\log T$, $X=qr$, $P=L^2\sqrt{X/T}$, $A=L^4/\sqrt T$ and $c=.595$. Keep $K=14$, $Q=155$, the two ranges and the same $U,A_0,C$. In each row use the new $D,G_j$ below.

## The conductor

Apply [TG-E01](../twelve/twelve.md) exactly, in the lattice $(k,3.142T(2k\alpha-a))$. The two outputs are
\[
 \begin{array}{ll}
 q\text{ odd},&X\le1.65\sqrt T,\\
 4\mid q,&X\le5.19\sqrt T,\qquad q^2\le24T.
 \end{array}
\]
For clarity, in coordinates scaled by $1/\sqrt T$ put $b=3.142$ and write $s$ for the squared length of the shortest vector $v$. Switching to a companion arises only for $v$ odd, $1.65^2<s\le2b/\sqrt3$. A reduced companion $w$ has squared length at most $b^2/s+s/4<6$. Take it if even. Otherwise both $w\pm v$ are even, meaning their first lattice index is even. Choose the shorter unless its first coordinate in the scaled plane has square greater than six, in which case choose the other. One of the two meets the coordinate constraint because the smaller of $|x\pm y|$ is at most $\max(|x|,|y|)$. The shorter has squared length $b^2/s+a^2s$ for $1/2\le a\le1$. In case of the change this exceeds six, hence $as>\sqrt{6s-b^2}$. The other then has squared length
\[
 b^2/s+(2-a)^2s<6+4s-4\sqrt{6s-b^2}.
\]
This last bound and $b^2/s+s$ are convex functions of $s$. At $1.65^2,2b/\sqrt3$ their maximum multiplied by four is below $26.885,26.864$ respectively. The old even shortest-vector case already meets both bounds. Verticality is impossible. The selected even vector is doubled in the conversion to a wave. The horizontal bound, before doubling, is crucial in obtaining $q^2\le24T=12N$. Using just $q\le X$ would be insufficient. All comparisons are rational after returning to unscaled coordinates and clearing $T$.

For every conductor $d\mid q$ we have $d^2\le12N$ and $d,r\le T$. The additional intervals and the major arcs have $q\le4096$ and $X\le7660$, already in the first range. The auxiliary mass estimates require only $d=r=1$.

## The two error estimates

Keep the full and selected estimates of the 4096-bit proof, lines 95–114, including $g=1$ or $2.17$ on the full list, $2.138$ on the selected list and $v=.00172$. Enlarge the two upper bounds on $X/\sqrt T$ to $1.65$ and $5.19$ respectively, retaining $X\ge9300$ on the selected list. Indeed $q\le5.19(8192)<60000$, so deletion, the proportion of characters that require restoration at each prime and the gamma and Euler estimates are unchanged. The vertical contribution is controlled by
\[
        (2\log q+35)r/\sqrt T\le35(1.65)
\]
because $(2\log q+35)/q$ decreases, and $(2\log4+35)(5.19)/4<35(1.65)$. Thus the combined allowance in units of $\eta P$, $\eta=1$ or $1/2$, is at most
\[
 \frac{1.7(1+1/17.32)+3.5+23/17.32+35(1.65)/17.32}{5792}
     <.00171969<v .
\]
The other coefficients, both pole allowances and the entire argument on the major and retained portions stay valid.

On the minor arcs the old small bound at $y^2=X/\sqrt T\le.2$ suffices. For $.2\le y^2\le1.65$ and $1.65<y^2\le5.19$ respectively use
\[
\begin{aligned}
 &\frac{1.5U}{(5792y^2)^{.9}}
        +\left(c(.5-1.66/U)+v\right)\sqrt{A_0}\,y+.010,\\
 &\left(c(.5-.488/U)+v\right)\sqrt{5.19A_0}/2+.00007.
\end{aligned}
\]
Here $\log1.65<.51$, $\log5.19<1.65$, and the second range uses $4\mid q$, $X>9300$. Upper bounds by convexity in the first range are given at its endpoints.

| $U$ | $.2$ | $1.65$ | Selected | New $D$ |
|---:|---:|---:|---:|---:|
| 17.55 | .486 | 1.250 | 1.273 | 1.273 |
| 18.03 | .476 | 1.220 | 1.236 | 1.236 |

Each comparison is strict. Increasing $D$ in the tangent argument of the 4096-bit proof preserves $t+2a<D$ and $h'(a)\ge0$ for $h(t)=Dt^2-t^3$. Thus the same proof gives the averaged saving $(D-d(s))a^2$ with the new $D$ on the minor portions. The major saving uses the same increase in $D$ on both sides of the estimate.

## Enough cumulative mass

For $j=1,2,4$ apply [TG-S12](../odd-finite/smaller/twelve.md) at $x=(y/j)^2$. Put
\[
                  F_j(y)=2y\log(y/j)-.49y+8.7j^2/y .
\]
Then $F_j'(y)=2\log(y/j)+1.51-8.7j^2/y^2$ is a lower bound on $2\sum_{q\le x,\ q\ {\rm odd}}\mu(q)^2/\varphi(q)$. The proof there uses only the cutoff $x$, hence works also at $j=4$. Indeed the two odd harmonic estimates with constants $(1.26,1.3)$ below and $(1.31,1)$ above give a lower constant greater than $1.51$ and error $8.625/x$ after the changes at 3 and 5. With $k_j=\max(4,5j/2)$ the new credits $G_j$ are strict lower bounds on
\[
   (D-.36)F'_j(64)+\frac{.26}{7}
       \big(2(k_j-4)+F_j(11)-F_j(k_j)\big).
\]
As before, $q=1$ alone contributes mass two on $[4,k_j]$. The three portions and the widths in $s=j\sqrt q$ remain unchanged.

| $D$ | $G_1$ | $G_2$ | $G_4$ | Normalized lower comparison |
|---:|---:|---:|---:|---:|
| 1.273 | 10.33 | 8.57 | 6.93 | $12001/3900000$ |
| 1.236 | 9.97 | 8.26 | 6.67 | $770629/225375000$ |

The final column is exactly
\[
   .3557-.0041-.0095-DC+
           (.314G_1+.125G_2+.034G_4)/U .
\]
Both entries exceed $.003$, hence exceed the $.0029$ used in the 4096-bit proof. This gives the claim by that proof and the same first-order transfer. The finite calculation for odd inputs through $2^{26}-1$ makes no record assumption.

[Exact checks](checks/twelve.py), [output](checks/twelve.out). The extra comparisons use rational brackets of width $10^{-10}$ for positive roots and reciprocal ninth-tenths powers. Logarithms use powers of two followed by the first 16 terms of the positive series for $2\operatorname{arctanh}v$ at $0\le v\le1/3$, with error at most $3(1/3)^{33}$ for each such logarithm. For all unchanged comparisons see [TG-SR01–06](../short-review/review.md).

