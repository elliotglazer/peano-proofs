# Optional smaller conductor range at the lower threshold

17 December 2026. **TG-S11.** Replace $13N$ by $12N$ in
[the 8192-bit proof](smaller.tex), Theorem 1.1. The resulting
conditional estimate in $I\Sigma_1$ for every odd $N\ge2^{27}$ is
$$
 \big(\forall d\ge1\ \forall w\
    (d^2\le12N\to\neg\operatorname{Bad}_\Phi(d,w))\big)
        \quad\Longrightarrow\quad 100R(N)l(N)^3>N^2.
$$
Heights are unrestricted. Above $2^{28}$ use
[the conductor note E](../../twelve/twelve.md), TG-E01–03.
The [finite calculation](checks/cover.py) through $2^{27}-1$
is unchanged. This note gives a separate deduction on the
intervening range. The [appendix](appendix.tex) and the
[main supplement](smaller.tex) retain the $13N$ version.

## TG-S12. A stronger cumulative estimate

For $x>0$ write $J(x)=2\sum_{m\le x,\ m\text{ odd}}1/m$,
where all harmonic sums start at one. I first show
$$
 \log x+1.26-\frac{1.3}{x}
 \ \le\ J(x)\ \le\
 \log x+1.31+\frac1x . \tag{1}
$$
For integer $k\ge1$ set $a(k)=J(2k)-\log(2k)$. With
$z=1/(2k+1)$ the positive series for $\log((1+z)/(1-z))$ gives
$$
 0\le a(k)-a(k+1)
 =\log(1+1/k)-2z
 \le\frac{2z^3}{3(1-z^2)}
 =\frac1{6k(k+1)(2k+1)}
 \le\frac1{24k^2}-\frac1{24(k+1)^2}.
$$
The last comparison is $4k(k+1)\le(2k+1)^2$.
Thus $a(k)\le a(1)=2-\log 2<1.31$ and
$a(k)\ge a(2)-1/96=8/3-\log4-1/96>1.26$
by finite telescoping, with $k=1$ immediate.
For $2k-1\le x<2k+1$ use $J(x)=J(2k)$ and
$\log(2k/x)\le1/x$.
For $k\ge2$,
$\log(x/(2k))\le1/(2k)<1.3/x$. For $k=1$ use
$\log(3/2)<1.3/3$. This proves (1) for $x\ge1$.
At $0<x<1$ the sum is empty and the lower expression is
negative. The upper expression has its minimum at $x=1$.

Apply the odd-prime additions in
[O](../../odd/short.tex), §4, to the doubled harmonic sum,
first at 3 and then at 5. Each changes a current sum $J$ to
$$
 J(x)+\frac{J(x/p)-J(x/p^2)}{p(p-1)}.
$$
The identity uses multiplication of arguments by powers of
a prime that has yet to be adjoined. It holds at all positive
rational cutoffs, including those below $p$. If a lower
comparison is $\log x+a-b/x$ and an upper one is
$\log x+A+B/x$, their new constants are
$$
 \begin{aligned}
 a'&=a+(a-A+\log p)/(p(p-1)),&
 b'&=b+(b+pB)/(p-1),\\
 A'&=A+(A-a+\log p)/(p(p-1)),&
 B'&=B+(B+pb)/(p-1).
 \end{aligned}
$$
Starting from $(a,b,A,B)=(1.26,1.3,1.31,1)$ gives
$b'=B'=3.45$ at 3. At 5 it gives $b''=8.625$ and
$a''>1.51$ by $\log3>1.098$, $\log5>1.609$.
Further additions are nonnegative as in O. Taking $x=(y/j)^2$
in the resulting comparison proves
$$
 H_j(y)\ge 2\log(y/j)+1.51-8.7j^2/y^2,\qquad
 F_j(y)=2y\log(y/j)-.49y+8.7j^2/y .
$$
Here $F_j$ is the new primitive used in the lower bound.
This requires no harmonic table. In particular all comparisons
may be applied first on the rational samples of O, §4.

## TG-S13. New comparisons

Assume $2^{27}<N<2^{28}$ odd and the displayed premise at $12N$.
Use the scale and proof of the [main supplement](smaller.tex)
in this range, subject to the following changes.

* Use E, TG-E01 with the switch at $1.65$ and the horizontal
  test at 6. The two possible outputs are $q$ odd,
  $X\le1.65\sqrt T$, and $4\mid q$, $X\le5.19\sqrt T$,
  $q^2\le24T$. The comparison $5.19\sqrt T<3.142T$
  still excludes a vertical vector. In the even case the
  horizontal test gives the required bound on $q^2$.
  For the major and local estimates we have $X\le8192$
  directly. Hence every use has $d^2\le q^2\le24T=12N$
  and $d,r\le T$. The auxiliary masses use $d=r=1$ as before.
* With this explicit bound on $q$, the estimate $q<60000$
  remains valid, even at $T$ just below $2^{27}$.
  The full wave bound now holds up to $X=1.65\sqrt T$,
  and the half-list bound up to $5.19\sqrt T$, each with
  $q^2\le24T$. In the residual comparison the numerator
  $35(1.62)$ becomes $35(1.65)$. This still exceeds
  $(2\log4+35)(5.19)/4$, and
  $$
  \frac{1.7(19/18)+3.5+23/18+35(1.65)/18}{8192}<.0012 .
  $$
  Keep the full-list subtraction $2.17$. For the half-list
  use $X\ge13500$, where the unramified Euler increase is
  below $.022$ since $\log13500<10$.
  This permits the subtraction $2.148$.
* With $y^2=X/\sqrt T$, the small range through $.2$ is
  unchanged. On $[.2,1.65]$ the bound is
  $$
   \frac{1.5U}{(8192y^2)^{.9}}
      +\big(.595(.5-1.66/U)+.0012\big)\sqrt{A_0}\,y+.007
  $$
  since $\log1.65<.51$. Above $1.65$ one has
  $X>1.65(8192)>13500$ and $\log5.19<1.648$.
  Use
  $$
    \big((.595/2)(.5-.50/U)+.0006\big)\sqrt{5.19A_0}+.00004 .
  $$
  Direct substitution at the two endpoints of the middle
  comparison, which is convex in $y$, and in the last bound
  gives the following $D$. The $C$ values follow from the
  same increasing ratio in §3, now retaining one more digit.

| $U$ | $A_0$ | $D$ | $C$ | $G_1$ | $G_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $18.2$ | $12.89$ | $1.155$ | $.4705$ | $8.724$ | $7.179$ |
| $18.72$ | $12.26$ | $1.128$ | $.4714$ | $8.459$ | $6.952$ |

The major and local calculations remain unchanged up to the
integral of $D-d(s)$ against the retained weights. The extra
intervals still use $s\le64$, so $D-.84$ is positive.
Substitute the new $F_j$ from TG-S12 in the unexpanded expression
$$
 (D-.84)F_j'(64)+.02(2j+F_j(14)-F_j(2j))
                         +(.48/37)(F_j(64)-F_j(27)).
$$
This gives the listed lower bounds $G_1,G_2$. The weighted score
has lower comparison
$$
 .3569-.0044-.007-DC+(.315G_1+.124G_2)/U.
$$
The two results are $71951/36400000$ and $5029397/2340000000$,
both above $.0019$. Since $100(2.71828)^2(.0019)>4(.7)^3$,
the same estimate with $\log N<.7l(N)$ proves the count.
The changes involve arithmetic on rational samples, a telescoping
estimate on integers and two fixed prime additions. The reasoning
with names, prefix induction and conservation is unchanged.

I checked E's companion argument independently in these units.
For $s=|v|^2$ after division by $\sqrt T$, write $b_0=3.142$.
If the first chosen companion $w_0$ has horizontal square
above six, then $|w_0|^2=b_0^2/s+a^2s>6$ with $1/2\le a\le1$
as in E. Its other choice has squared length
$$
 b_0^2/s+(2-a)^2s
 <6+4s-4\sqrt{6s-b_0^2}
$$
by $as>\sqrt{6s-b_0^2}$ and decrease in $a$ up to one.
The horizontal square of that other choice is at most six
by the elementary minimum of the two possible absolute sums.
Both this length bound and $b_0^2/s+s$ are convex on the
switching interval. They are below $5.19^2/4$ at both
endpoints. This justifies the first bullet at the new scale.
In particular $X^2$ itself need not be bounded by $12N$.

[The exact checks](checks/twelve.py) rerun the corrected
common comparisons and verify every changed bound using
rational endpoints, with [output](checks/twelve.out).
The input note E has SHA-256
`edcff242aa4cb79cbfe960419c2826caa504fcccbad8a1044b41e6fb267827d7`.
The scope is the stated numerical implication. It assumes no
test on a height-restricted family of records.
