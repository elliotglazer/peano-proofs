# Reducing the required conductor range

This note records the refinements following
[the first local argument](../drafts/04-large.tex). There
$m=\lfloor 2.5\sqrt N\rfloor$ and an ordinary shortest-gap
comparison give
$$
  q\le m,\qquad X^2\le(2.5^2+(2\pi/2.5)^2)N<3.55^2 N .
$$
The major arcs use much smaller denominators, and the energy has
conductor one. Therefore any gain in this approximation can go
straight into the bound on the cyclotomic index of the local
implication. No new zero hypothesis is needed.

## Why changing one numeral fails

For $m=\lfloor2\sqrt N\rfloor$ a shortest gap only gives
$X^2\le(4+\pi^2)N$ by the same calculation. This really can exceed
$3.55^2N$. Put $s=12000001$, $N=s^2=144000024000001$,
$m=2s$, $h=m+1$ and
$$
        \alpha=\frac1h+\frac1{100hm}.
$$
This is a rational minor point in the paper's partition. Indeed
$\log N<33$ by $N<2.7^{33}$, so $Q<1111$ and all radii are
below $67/N$. We have $67/N<\alpha<1/1111-67/N$.
The listed residues already increase in the order $0,1,\ldots,m$.
The unique shortest gap is across zero, of length $.99/h$.
Its fraction is $1/m$, already reduced. Consequently
$$
      X^2/N=4+4\pi^2N(.99/h)^2>3.55^2 .
$$
All the interior gaps have larger length $\alpha$, but index
difference one. Each gives a wave parameter within the desired
bound.

## Linear weighting in the manuscript

For arbitrary rational $\alpha$ sort the residues of $j\alpha$
for $0\le j<h$. Write $g_i$ for the consecutive gap lengths,
including the gap across zero. Let $\Delta_i$ be the absolute
index differences. Regard the indices as a cyclic permutation.
Each appears twice in the pairs. Center the indices at $c=(h-1)/2$
to obtain
$$
   \sum_i\Delta_i\le2\sum_{j<h}|j-c|
      =2\lfloor h^2/4\rfloor\le h^2/2 .
$$
Equivalently each cut between indices $j-1,j$ is crossed at most
$2\min(j,h-j)$ times. Because $\sum_i g_i=1$, some gap satisfies
$$
          h g_i\le 1.1-.2\Delta_i/h .
$$
Thus for $u=\Delta_i/h$ the resulting reduced fraction gives
$X^2/N\le4.001u^2+\pi^2(1.1-.2u)^2<12$
by checking the endpoints of the convex quadratic.
Here $4N<h^2<4.001N$ and $q\le\Delta_i\le2\sqrt N$.
This is the version in [draft 05](../drafts/05-large.tex).
Its conductor condition is $d^2\le4N$.

## Optional quadratic weighting

A modest further gain uses the same argument with second moments.
This observation is outside the theorem statement in draft 05.
Take $m=\lfloor\sqrt{7N/2}\rfloor$, $h=m+1$ so
$3.5N<h^2<3.501N$ for the given range. The inequality
$(i-j)^2\le2(i-c)^2+2(j-c)^2$ gives
$$
       \sum_i\Delta_i^2\le4\sum_{j<h}(j-c)^2=h(h^2-1)/3 .
$$
Therefore choose a gap with
$hg_i\le1.055-.165v$, $v=\Delta_i^2/h^2$.
Indeed the right sides sum to at least $h$.
Convexity now gives
$$
 \frac{X^2}{N}\le 3.501v+\frac{8\pi^2}7(1.055-.165v)^2
 \le\max\left\{\frac{8\pi^2}7\,1.055^2,\
                   3.501+\frac{8\pi^2}7\,.89^2\right\}<3.55^2.
$$
All remaining local denominators are at most
$Q\le1.02\cdot10^{-4}\sqrt N$ or one. Thus this variant
would suffice with $2d^2\le7N$. The gap test is rational,
and the square root floor uses only integer squares and comparison.
The weighted sum bound uses the finite sum-of-squares identity by
number induction. There is no selection indexed by irrational
frequencies. The [finite diagnostic](../checks/gaps.py) checks both
sets of constants, examples including ties and fractions that reduce,
and the explicit failure of the naive shortest-gap replacement.
