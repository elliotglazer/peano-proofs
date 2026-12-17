# Rational abc with three exponentiations

[Four-level paper](four/abc4.pdf) · [Two conditional reductions](attempt/arrays/PROJECT.md) · [Cyclotomic version](attempt/arrays/checks/cyclotomic.pdf) · [Research history](RESEARCH.md) · [Checks](CHECKS.md) · [Scope](PROJECT.md)

**Three exponentiations remain open.** The [four-level paper](four/abc4.tex) is the strongest complete argument in this working collection. It includes all of its parameter choices, the auxiliary polynomial, the arithmetic obstruction and the application. The present collection is a research handoff. It has no release tag.

For $a,b>0$ coprime, $c=a+b$ and $N\ge2$, let $R=\operatorname{rad}(abc)$, and put $T_0(x)=x$, $T_{i+1}(x)=2^{T_i(x)}$. The desired maximum form is
$$
         c^{N-1}\le \max\{T_j(x)^{N-1}, R^N\}.
$$

| Argument | $j$ | $x$ | What is available |
| --- | ---: | ---: | --- |
| [Earlier PA argument](../../releases/v1.25.0/abc.tex) | 5 | $10^7N$ | Earlier paper and its separate records |
| [Four levels](four/abc4.pdf) | 4 | $168N+590$ | Full paper including the obstruction and the [arithmetic](four/checks/wt4-author.md) and [polarization](four/checks/wt4-polar.md) checks |
| [Basic reduction](attempt/arrays/checks/partial.pdf) | 3 | $2100N+4000$ | Conditional on a new obstruction for a target over real radicals |
| [Several blocks of columns](attempt/arrays/checks/branch.pdf) | 3 | $2100N+4000$ | Conditional on a different obstruction permitting much larger root order and simultaneous blocks |

## What changed at three levels

The four-level paper breaks a large integer into many small integer labels. The number of channels grows exponentially in a polynomial in the Witt length. A $k$th root and an additive residual can do the same arithmetic job with **two** coordinates per record. The first conditional paper works through this substitution, the second pays for the extra row degrees by separating $k$ ordinary centers per nonzero record. Both yield one polynomial matrix at a certificate prime, testing all of the required columns simultaneously.

The hard part is the change of coordinates used in §6 of the four-level proof. At a simulation prime $\ell$ the new shifts are known to sufficient precision at a chosen place of a number field. For the interpolations one also needs a common list of actual offsets with small rank losses at other primes. The integer proof pairs points by exact equalities before reduction. Local divisibility does not give those equalities for algebraic shifts. [The line calculation](attempt/price/notes/dilation.md) works on individual lines. [The polynomial boxes](attempt/price/notes/polynomial-masks.md) handle more motions and expose the problem with the residual.

## A second route

The [cyclotomic construction](attempt/arrays/checks/cyclotomic.tex) uses a Laurent parametrization. With polynomial dependence of the entire array, interpolation at one site recovers the target block exactly. [A new ordinary-polynomial test](audit/ordinary.md) shows that it would suffice to project the Witt certificate to **a single row** of weighted degree at most $kT/16$ in the small label coordinates, for $T=L^{60}$. The elementary argument uses a characteristic-zero kernel with controlled integer coefficients. The [graded calculation](attempt/arrays/cyclotomic/projection.tex) rules out this row on the full Laurent family with the indicated shifted representatives, over every field. A smaller set of helper labels would need a new interpolation argument.

[The working guide](RESEARCH.md) separates these problems and records where to resume. The claim in the [Alpöge comparison](../abc/notes/alpoge-criterion.md) uses a different criterion for a prime at which an entire space vanishes. No such theorem is assumed here.
