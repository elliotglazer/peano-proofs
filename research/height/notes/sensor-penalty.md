# Moving the perturbation and bounding a power penalty

Original working note, 17 December 2026. The method references are the [pinned sources](scope.md), S §§11.1–3,13.3–4 and W §§6.2,6.5. The versions before assembly are retained in `drafts/sensor/`. No verification by software is required.

## A growing alphabet

For a sector $I$, a positive height difference $d$ and a score $F/b$ use $S_b=\int(d-F/r)_+\,d\mu_b$. In a slot of $m=p^a\ge b^2$ labels carrying roots of $X^m-X$ the missing capacity at threshold $N_0=\lambda_b\log p$ is bounded by two terms. The finite circle estimate gives the losses $b_d(m F/b)$ and $b_d(F/b+N_0)$ with $b_d(t)=-d\log(1-e^{-t/d})$. The second loss need not tend to zero. To remove it, dilate the sites and score at fixed $b$ by $\tau$, using a new formal variable. The resulting increment is convex in $\tau$ and bounded above by $\tau S_b$, so its ratio to $\tau$ is nondecreasing. The estimate after division now has second loss $b_d(F/b+N_0/\tau)$. Taking the smaller scale at each $b$ separately removes this term. Substitution of a second $1$ for $0$ is paid by the entropy of the changed-symbol indicator, and translating the other slots up shows that their restoration can only increase the increment.

## Extra generators for arbitrary inner charges

In [W, lines 4186–4216](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L4186-L4216) the comparison of test values before and after adjoining extra generators takes the numbers $b\lambda_b$ to have rational ratios. Then the rescaled perturbing valuation $B$ can be taken algebraic in every system. One can avoid that requirement. For every $b$, choose $q_b>0$ rational with $B_b=b\lambda_b q_b\log p$ within $1/b$ of $B$. Use the same algebraic $p^{q_b}$ in the two systems, and keep $A$ fixed. Every estimate uses only $A+B_b\ge A$ for the seed, and the profiles and baseline integrands vary by at most $|B_b-B|/r$ above $A/d$, vanishing below. The integral of $dr/r^2$ on that tail is $d/A$. Exact equality of polynomial prices between these two systems at the same $b$ is enough. We do not compare that price with an unevaluated formal perturbation by approximating its weight.

For the lid profile with piece top $h$, put $X=H-h-(A+c)/r$, $Y=S+h-(B-c)/r$, where $c=k_D+s$. The identity $(X+Y)_++\min(X,-Y)_+=X_++Y_+$ requires the zeros in the correct order. For $X<0<Y$ it would instead fail by $\min(-X,Y)$. The condition $0<l<u$ with fixed shifts guarantees the ordering once $H,S$ are large. Nominal subtraction must precede the unbounded-radius integral. The baseline difference has an integrable $1/r$ tail against $dr/r$, whereas its individual terms diverge in the limit. Exterior pieces of a mask still contribute to this correction.

## A finite penalty schedule

The power leg has $b^2$ entries, with penalties $f(k/b)$, $0\le k<b^2$, $f(0)=0$ nondecreasing. On adjoining all powers for the comparison, instead of introducing infinitely many multipliers fix every later one equal to the last available multiplier. The binomial transfer needs only monotonicity of valuations, and retaining the later penalties at this level can only reduce the determinant loss. The assignment from the comparison model is mixed by a unit $r$, with interpolation at zero applied to the resulting polynomial of degree at most $b^2-1$. Use the one root $\pi=p^{1/b^3}$ in the exhaustion of the field at fixed $b$. Base-$p$ digit nodes $1+\pi\sum l_i\pi^i$ cost at most $2w(b^2-1)/b^3$ per copy, $w=\lambda_b\log p$. This tends to zero even with the root order fixed as this explicit function of $b$ before the precision limit.

## No geometric limit law needed

The first part $W$ in a uniformly chosen weak composition of $D$ into $n\ge2$ parts satisfies
\[
  \Pr(W\ge h)\le\left(\frac D{D+n-1}\right)^h
      \le \exp\left(-\frac{h}{1+D/(n-1)}\right).
\]
This follows by subtracting $h$ from that part and comparing counts, then using $1-z\le e^{-z}$. With $L=1+D/(n-1)$, multiply these bounds by the successive differences of $f(h/b)$ up to $b^2-1$. Summing gives
\[
 \mathbb E f\left(\frac{\min(W,b^2-1)}{b}\right)
 \le\int_0^\infty f\left(\frac{Lx}{b}\right)e^{-x}\,dx,
\]
since the right side bounds the integral of the step function $f(\min(\lfloor Lx\rfloor,b^2-1)/b)$. Only a finite sum changes places with the integral. At fixed $b$, the successive limits in number of copies, rear size and ring precision give $L\to 1+a_b$, where $a_b$ is minus the derivative of the capacity with respect to the unscaled score. The capacity measure then gives $a_b/b\to m=(t-d)\omega(I)/A$. Continuity of the last integral in $L/b$ on bounded sets follows by compact approximation and a uniform exponential tail. This yields the desired exponential integral directly, without any countable product construction or distributional convergence theorem.
