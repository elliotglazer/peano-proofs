# TG-G23. A denominator bound by mediants

17 December 2026 UTC. This is an independent variant of the rational approximation in [the fifth Fourier draft](../../cloud/drafts/05-large.tex), SHA-256 `2eab3ee68328555aa1ce0f77543b2f2ad27deb377cedf4f331cac240e79255f2`. The [weighted gaps](../../cloud/notes/03-weighted-gap.md) already give the denominator bound $2\sqrt N$ used there. This note determines the asymptotic threshold for a particular stronger requirement on *all* rational samples. It also gives exact rational tests for the improvement. No part of the fifth draft depends on this variant.

## The numerical choice

Write $M=3.55$ and $P=3.14160$. For any $N\ge132\cdot10^{12}$ and rational sample $\alpha$ we want integers $q>0,a$ with
\[
  (a,q)=1,\quad q\le C\sqrt N,\quad
  X^2=q^2+(2\pi N)^2(q\alpha-a)^2<M^2N .
\]
Replacing $\alpha$ by its fractional part changes $a$ by an integer multiple of $q$. Use any fixed rational $1<C\le2$ such that
\[
                 C^2(M^2-C^2/4)>4P^2.
\]
For $C=11/6$ the left side is $640453/16200$, greater than the right by $14056933/253125000$. Even $C=1.83195$ works. Then the left side is $25266401117756824959/640000000000000000$ and the right side is $39.47860224$.

Let $m$ be the greatest integer with $m^2\le C^2N$. Bracket $\alpha\in[0,1]$ between $a/k=0/1$ and $b/l=1/1$. As long as $k+l\le m$, compare $\alpha$ with $(a+b)/(k+l)$ and replace one endpoint by this mediant so that the bracket persists. Equality can be assigned either way. Throughout, $bk-al=1$. In particular endpoints are reduced. Each denominator stays at most $m$ and their sum increases strictly, so $2m$ steps suffice. At the end,
\[
 k+l>m,\qquad
 l(k\alpha-a)+k(b-l\alpha)=1,\qquad
 k\alpha-a,\ b-l\alpha\ \ge0.
\]

Put $x=k/\sqrt N$, $y=l/\sqrt N$, $s=x+y$, and $r_v=\sqrt{M^2-v^2}$ for $v=x,y$. Here $s>C$ and $s\le 4$. Since $x,y\le2$ and $M^2>8$, we have
\[
 0< r_xr_y-xy
 \le \tfrac12(r_x^2+r_y^2)-xy=M^2-s^2/2 .
\]
Therefore
\[
 \begin{aligned}
  (yr_x+xr_y)^2
   &=M^4-(r_xr_y-xy)^2\\
   &\ge s^2(M^2-s^2/4)>C^2(M^2-C^2/4)>4P^2 .
 \end{aligned}
\]
The strict inequality follows by factoring the difference as $(s^2-C^2)(M^2-(s^2+C^2)/4)>0$. Consequently at least one of the two tests
\[
   2P\sqrt N(k\alpha-a)<r_x,\qquad
   2P\sqrt N(b-l\alpha)<r_y
\]
succeeds. Otherwise multiply the reversed first inequality by $y$ and the second by $x$, and add to obtain $2P\ge yr_x+xr_y$. Each test is a strict rational comparison after squaring. Its successful endpoint gives the asserted $X$ by $\pi<P$. The primitivity of the endpoint and the bound $d\mid q$ are preserved when the fraction is reduced modulo one for the Fourier argument. Take the rational offset from the *original* endpoint.

All searches have bounded integer tests. None requires sorting or an oracle for real equality. In weak arithmetic one can eliminate all square roots from the identities by working with named nonnegative square roots, or retain them via [the elementary calculus construction](../drafts/05-uniform.tex). Only the two comparisons selecting the endpoint need decisions, and each uses rational data. In the large-number argument the other denominators are $1$ and $q\le Q\le1.02(\log N)^2<\sqrt N$, since $(\log N)^4\le .098\sqrt N$. Thus when the fifth draft is used with this replacement, the same local implication from failed $n$ to a record holds with $36d^2\le121n$, or with $400000000d^2\le1342416321 n$ using $C=1.83195$. This statement concerns the previously checked restriction of the Peano record formula. It assumes no proof of exclusion of those records.

## Limitation of the approximation argument

For ordinary asymptotics, set
\[
        C_*=\sqrt{2M^2-2\sqrt{M^4-4\pi^2}}.
\]
The preceding proof works for any fixed rational $C_*<C\le2$ after choosing a sufficiently close rational upper bound $P$ on $\pi$. This is the increasing branch of $C^2(M^2-C^2/4)=4\pi^2$. For fixed $0<C<C_*$ no uniform choice of endpoints satisfying the displayed $X$ and $q$ bounds can work even if arbitrary rational approximations are allowed.

In fact choose an integer $k$ tending to infinity and let $N$ be the smallest odd integer at least $(2k/C)^2$. Then $C\sqrt N=2k+O(1/k)$ from above, so its floor is $2k$ for sufficiently large $k$. Set $\alpha=2/(2k+1)$. For any $1\le q\le 2k$, the integer $|2q-(2k+1)a|$ is at least one for every integer $a$. When it is one we have $q=k$ or $q=k+1$, giving
\[
 \frac{X^2}{N}\ \ge\ \frac{k^2}{N}+\frac{4\pi^2N}{(2k+1)^2}
    \longrightarrow \frac{C^2}{4}+\frac{4\pi^2}{C^2}>M^2.
\]
When it is at least two the analogous lower bound $16\pi^2N/(2k+1)^2$ tends to $16\pi^2/C^2>M^2$. Thus both possibilities eventually fail uniformly in $q,a$. These are minor samples for the fifth draft. They have size comparable to $1/\sqrt N$, greater than every arc radius $O(\log N/N)$ while falling short of $1/Q$ by more than those radii. Every nonzero reduced center modulo one has circular distance at least $1/Q$ from zero.

This is a limitation of the specified pointwise approximation at scale $N$ with fixed $M$. It places no lower bound on the conductor needed for a proof using another wave estimate, averaging over a set of rational samples or treating a special family of denominators separately.

## Exact checks and a failed smaller constant

In the preceding obstruction take $C=1.83193$, $s_0=12000007$, $N=s_0^2=144000168000049$ and $k=10991586$. Then $2k\le Cs_0<2k+1$. At $\alpha=2/21983173$ both lower bounds for $X^2/N$ exceed $M^2+1/10000$ even with $\pi$ replaced by $3.14159$. Here $\log N<33$ by $N<2.7^{33}$. Hence $Q<1111$ and every arc radius is at most $67/N$, while
\[
              67/N <\alpha<1/1111-67/N.
\]
So this failure occurs on the minor arcs at an odd $N$ in the actual range. The strict inequality $C^2(M^2-C^2/4)<4(3.14159)^2$ and the earlier successful endpoint together bound $C_*$ between $1.83193$ and $1.83195$.

I checked the rational calculations by [this diagnostic](../checks/mediants.py) with [this output](../checks/mediants.out), using CPython 3.9.6 and `python3 -I -B mediants.py` in the checks directory. SHA-256 digests of the code and output are respectively `21708fbc81128bc445056e9728dd5b173fdbfa917433d0f4729c758354d04c82` and `776979c4d2595cbd4e0c9fe431c632b84e88df21f1fa090623234bcae381bea4`. It also exercises the two choices of side on equality on small brackets, including both endpoints, and checks 5,520 cases per admissible constant. In each set 2,230 admitted only the left endpoint, 2,230 only the right endpoint, and 1,060 both. The test is supplementary to the inequalities above.
