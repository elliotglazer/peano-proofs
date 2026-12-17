# Calculation sheets · 17 December 2026

Edited mathematical notes for the [research guide](../RESEARCH.md). The [original draft](first-assembly.tex) and its [two](draft55.diff) [successive changes](draft57.diff) are separate. These sheets explain particular calculations in the [current paper](../prime-gaps-156-pa.pdf) and record alternatives that failed. They carry no separate verification claim.

## 1. Why the small-conductor estimate may be ineffective

Take $\varepsilon<\min(1/8,\delta/200)$. A real exceptional zero can be tested by quantifying over a primitive character and two rational endpoints. The infimum of the absolute value on that closed interval is computed on a sequence of rational meshes by the tail estimate from periodicity. The predicate “infimum zero” is arithmetical. The endpoints must lie strictly inside $(1-\varepsilon,1)$.

If the predicate is realized, choose one such character $\chi_0$ first. For a second primitive real character $\chi\ne\chi_0$, the nonnegative Dirichlet series used in §9 has four local signs $1,u,v,uv$. If neither sign vanishes, the local inverse polynomial is either $(1-X)^4$ or $(1-X^2)^2$. If one vanishes it is $(1-X)(1\pm X)$, and if both vanish it is $1-X$. Thus the series has nonnegative coefficients even at ramified primes. The product character can be imprimitive. It cannot be principal since the two primitive inducers are distinct.

The estimate obtained after the shift is

$$
  1/2\le \rho Y^{1-\beta}/(1-\beta)+C_{\chi_0}d^3Y^{-1/4}.
$$

Taking $Y=C'd^{32}$ makes the last term at most $1/4$ simultaneously for all $d$. Dividing by the fixed positive factor $L(1,\chi_0)$ and the upper bound for $L(1,\chi\chi_0)$ loses only a fixed multiple of $\log(2d)$. The exponent before this logarithm is $32\varepsilon<\delta/2$. The original character is a single further comparison. Picking a new exception separately when a new conductor enters the sum would invalidate this computation.

## 2. The second-moment obstruction

Let $D$ be geometrically simple of radius one with no constant constituent. After aligning the finitely many phases in the trace formulas, let $b(D)$ denote the number of eigenvalues on the boundary of the elementary upper disk for $H_c^1$. The normalized mean tends to $-b(D)$. Endomorphisms contain the scalar representation with multiplicity one, and the remaining means are nonpositive. Thus $b(D)^2\le1$.

If $b(D)=1$, the mean of $|t_D+1|^2$ tends to zero. The mean of $t_D^2$ must tend to one, by Cauchy applied to $(t_D+1)(t_D-1)$. This forces self-duality and forbids any second occurrence of an extremal constituent in the square. If $J$ is a nontrivial constituent of the square then $b(J)=0$, hence the mean of $t_D\overline{t_J}$ tends to zero. But $D\otimes J^\vee$ has no trivial summand and contains $D$. For the inclusion use self-duality of the square to put $J^\vee$ in it, then tensor adjunction and self-duality of $D$. This gives a negative mean, a contradiction.

The residual rank-one order-two case needs more than the assertion that Frobenius has no root of unity on the Tate module. Absolute value one alone does not imply that an algebraic number is a root of unity. Here simplicity of the extremal eigenvalue and conjugation invariance of the finite-character trace identify the remaining eigenvalue as $q$ or $-q$. This is the step where the Tate module exclusion applies. The argument is conditional on the cohomology and decomposition calculations in §§3–6.

## 3. How the two last prices enter

For $3191\le b\le3477$, let $\varrho_b=q_b^{-1}-q_{b+1}^{-1}$ with the last reciprocal zero. For an outer coordinate in shell $t$ the linear multiplier of the sum of truncated vectors is

$$
 q_t\sum_{b\ge t}\varrho_b=1.
$$

For the sum of their squared norms it is $q_t^2\sum_{b\ge t}\varrho_b=q_t$. In particular the second identity uses a sum of squares, not a square of a sum.

The weights in the witness pay for C4 and C5 at .9782 and 1.2307. The smaller-support calculation needs 1.0400 and 1.3395. The two differences are .0618 and .1088. They cannot be charged just once to an arbitrary outer coordinate. For every inner coordinate and affected prefix, divide the difference by its normalized final share, multiply by $\varrho_b$, and round upward to a multiple of $10^{-18}$. This gives the additional price $d_\ell$. For a sanity check, after multiplication by the unmarked inner shell bounds the cost is at most .000133000692806734. The extra cost from replacing the restricted erasure by the unrestricted one is controlled by the square of a sum of two norms.

To check that square without radicals, let $a=.000133000692806734$, $b=.012167617920776337\cdot .00000097232$. For $c=135521313791279/10^{18}$ test $c-a-b\ge0$ and $(c-a-b)^2\ge4ab$. The same test with $c-10^{-18}$ fails. Squaring first and forgetting the sign would accept $a=4,b=9,c=1$. The [mutation test](../../../scripts/prime-gaps-156/negative156.py) includes the corresponding two-root test.

## 4. Why the signed center cannot be rounded naïvely

For 192 frequencies add the two centers and the total error in units of $10^{-19}$. The separate upward integers are

$$
 -450389518329482132,\quad -7592317831449,\quad 143941485867719.
$$

Round their sum upward after dividing by ten. Then add $999999664309128360$ and $4166011\cdot10^6$. The result is $954978513403983774$. The direct rational evaluation of the sum before rounding gives the same upper integer. Treating the 18-digit output as a binary64 integer can instead display a value ending in 700. This is a presentation error. The two endpoint computations in [check156.py](../../../scripts/prime-gaps-156/check156.py) use integers.

The subtraction in §17 can be checked in two stages. First the base prime gain less the unmarked cost is $529482302186070$ in units of $10^{-18}$. Subtract the prime and ordinary deletions to get $206915651483952$ by these componentwise bounds. The final subtraction uses the exact endpoints in §17. The auxiliary surplus in the original report must not replace this calculation.

## 5. Spatial lower sums and the lost line

A single summand on a polytope with integrand $P e^a/\prod b_j$ can be tested by rationals whenever the lower bounds on the denominators are positive. An indicator of an equality hyperplane can usually be dropped in full dimension. This fails after imposing one of the two equality constraints of the double-mark measure. At $Q=D=0$ the branches $y-y'=D$ and $y'-y=D$ give the same set but their masses add. Dropping one changes the transform. Parameterize the branches first, substitute the fixed marks, then handle the new affine tests. The [polynomial test](../../../scripts/prime-gaps-156/diagonal156.py) keeps both orderings.

A second simplification is to return to $\mathcal P(G,Z)$ before Cauchy's inequality. The factor $1/(Y_J-s+33y_i)$ appears only after using Cauchy. The restricted forms themselves have no such reciprocal. For unmarked coordinates write the logarithmic correction as the integral in the common shift from $\rho$ to the diagonal variable. All nonconstant denominators now have lower bounds among $.01,\delta,\rho,1$. This gives the existential criterion of Theorem 15.2. It is a way to transfer an externally proved strict inequality. It does not predict a practical mesh for 34 sites.
