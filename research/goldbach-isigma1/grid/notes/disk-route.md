# TG-G01. A disk route to the primitive estimate

Working mathematical notes, 17 December 2026 UTC. The target is the primitive component of the Palomar rational wave estimate, at conductor $d$ and $r=|1-2\pi iN\beta|$, $L=\log N\ge31$, $dr\le3.55\sqrt N$. The analytic input considered here is the arithmetic exclusion of the records for cyclotomic fields only. The underlying Peano preprint is a proposed proof. Excluding the records is a premise of this calculation.

## Separating induction problems

The restriction to cyclotomic fields allows a short proof for the direction of the record equivalence needed here. Continue
$(s-1)\zeta_K(s)$ by the product over the characters modulo $d$ and the missing finite Euler factors. Its domain can be just $\Re s>0$. Indeed, after fixing a zero and a nearby rational center $a+iT$ with $2r_0<a$, the record polynomial only has to approximate on $|s-a-iT|\le2r_0$. This disk lies strictly inside $|s-2-iT|<2$. The tail there converges by Cauchy on any intermediate disk. Increase $J$ simultaneously to make the *prescribed numerical* allowance $9B(8/9)^{J+1}$ small. It need not majorize the actual tail there for this direction of the arithmetic implication. Then take $L_0$ (the record cutoff), $U,V$ large to make all remaining terms small. Use the actual error for the coefficient comparison and subtract the prescribed allowance independently. This bypasses general Dedekind continuation, sharp left-line estimates, regulator, class field theory, and the reverse implication from records to analytic zeros.

For each $d$ all the character sums are uniformly named, whether or not the zeros can be chosen in one table. Obtain a *finite* complete list for one disk by maximizing the number of disjoint disks with a successful contour test, following the weak Peano zero-list argument. False route: asking for a maximal tuple of points at some positive separation makes the separation existential before closed feasibility. Another false route: requiring one list of zeros for every disk in a sequence. None of the inequalities at fixed input use a coherence of such lists. The eventual sum over all characters uses the resulting inequalities on the explicit names only.

## Replacing the large-square calculation

Write $F$ for the completed primitive function, cleared at $0,1$ for $d=1$. For integers $D\ge2$ the theta integral and factorial bound give $\log|F(s)|\le C_d D\log(2D)$ on $|s-2|\le 4D$, and hence that same order for the number of zeros in $|s-2|<D$. Divide by the finite Blaschke product for exactly these zeros at the scale $D$. The resulting function $G$ has modulus bounded by $\max |F|$ on the disk and $|G(2)|\ge|F(2)|$. The analytic logarithm of $G/G(2)$ has real part bounded above by $M=O_d(D\log(2D))$. Its coefficient in degree $j\ge1$ has modulus at most $2M D^{-j}$ by integrating the nonnegative boundary deficiency on inner circles. Thus for $|s-2|,|w-2|\le D/2$,
$$
 \frac{F'}F(s)=\sum_\rho\frac1{s-\rho}+E(s),\qquad
 |E|\le(8M+2n_D)/D,\qquad
 |E(s)-E(w)|\le(32M+4n_D)|s-w|/D^2.
$$
Here each reflected factor contributes at most $2/D$ and $4/D^2$ to the respective coefficients, and $n_D$ counts zeros with multiplicity. Keep the reflected terms in the error even if a zero is close to the boundary.

At $s=1/2+R$, $w=1/2-R$, the difference of the main fractions on RH equals the positive Poisson sum. The previous display controls the difference with an error tending to zero. Every finite partial sum is thereby bounded by the real-axis slope of $F$. At $s=0,w=3/2$, the absolute difference of each fraction is at most $3/(1+t^2)$, giving control of $F'/F(0)$ by that same bound at radius one. In a rectangular contour for the wave, use $D=8(T+2)$, and choose a height $H\in[T,T+1]$ avoiding both signs of every ordinate by $1/(8(n_D+1))$. The logarithmic derivative on the horizontal sides has at most polynomial growth by the first estimate. An exponential factor $\exp(-T/(2r))$ suffices at fixed $r$. This replaces both the auxiliary height selection on large squares and the separate Jensen bound for the canceled weight at zero.

## No subtraction in the Mellin transform

A direct Mellin inversion of $e^{-zn/N}$ on $\Re s=3/2$ suffices. Shift to $-1/2$. In addition to the pole term and critical sum, the residue at zero involves the finite part of $L'/L$ and possibly $\log N-\log z-\gamma$. The slope bound above shows this costs at most $3.5L+23$, easily inside $5.25L^2$. On the left, gamma recurrence and reflection give
$$
 |\Gamma(-1/2+it)|\le\sqrt{2\pi}e^{-\pi|t|/2}/\sqrt{1/4+t^2}.
$$
Euler's derivative formula for $\psi$ gives $|\psi(x+iy)|\le6+18|y|$ on $1/4\le x\le5/4$. Move the negative quarter by one recurrence. Thus $|L'/L|\le\log d+13+9|t|$. Integrated against the preceding factor this costs at most $(2\log d+35)\sqrt{r/N}\,r$, much less than $580\sqrt d\, r$. For the critical sum retain the Palomar radius $R=\max(1,5r/6)$ and the coefficient $1.045$. The real-axis slope used here follows from $\psi(x)\le\log x$ and the simple quotient estimate $-\zeta'/\zeta(3/2)\le2.1$.

At the endpoint this gives the requested interface without requiring a prime-interval calculation. All verification of the finite prefix is separate.
