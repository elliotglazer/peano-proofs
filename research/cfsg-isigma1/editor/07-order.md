# Bounding the remaining Lie parameters

**CF-E6 · 18 December 2026 UTC.** Add this to [the seven tables](05-exceptional.md). For each of those families let $H$ be the fixed group, $D=H'$ and $N=|D/Z(D)|$. We have
$$
 q\le \max(3,N).
$$
No simplicity, group order formula, centre formula or identification with an adjoint model is needed.

Use the following data in the sorted zero-based order of [the generator](exceptional.py). For Geck, first list the zero labels in node order and then sort the roots in simple coordinates lexicographically. For minuscule types sort the weights lexicographically, combining all summands. The two labels $a,b$ give the indicated columns of $N_i^+,N_i^-$.

| Type | Node $i$ | $a$ | $b$ | $s$ |
| --- | ---: | ---: | ---: | ---: |
| $G_2$ | 1 | 2 | 3 | 1 |
| $F_4$ | 0 | 4 | 5 | 1 |
| $E_6$ | 0 | 0 | 21 | 1 |
| $E_7$ | 0 | 0 | 44 | 1 |
| $E_8$ | 0 | 14 | 22 | 1 |
| $\,{}^2E_6$ | 1 | 0 | 10 | $-1$ |
| $\,{}^3D_4$ | 2 | 10 | 0 | 1 |

For each row, $N_i^+ e_a=s e_b$, $N_i^- e_b=s e_a$, and $N_i^+e_b=N_i^-e_a=0$. In particular on this plane the two root maps $X(t),Y(t)$ are opposite elementary transvections with parameter $st$. These checks are [reproduced here](exceptional-order.py) with [output](exceptional-order.txt). The chosen node is fixed under the diagram automorphism, so both maps with parameters in $\mathbf F_q$ are fixed by the Steinberg map. They do not need to fix the selected plane under the diagram automorphism separately. The torus element $h(c)$ with only parameter $c$ at node $i$ and 1 elsewhere is fixed for $c\in\mathbf F_q^\times$. Conjugation scales the two parameters by $c^2,c^{-2}$ by the weight differences, on the **whole** module.

If $q>3$, choose $c$ with $c^2\ne1$. Commuting either root subgroup with $h(c)$ then gives that whole subgroup since multiplication by $c^{\pm 2}-1$ is onto. Thus $X(t),Y(t)\in D$. If $t\ne t'$ then $X(t-t')$ does not commute with $Y(1)$, by multiplying on the plane and comparing a diagonal entry. Their nonzero difference is $\pm s^2(t-t')$. Hence the $q$ elements $X(t)$ have distinct images in $D/Z(D)$. The other fields have $q\le3$.

Together with [the classical bounds](../local/classical/order.md), [the half-map bounds](../lie/half/order.md) and the fixed Tits index, this gives a finite search. For a table of order $N$ try variable ranks through $\max(4,2N)$ and all field parameters through $\max(3,N)$, applying the exact index exclusions. Here rank refers only to variable ranks. Fixed types such as $E_8$ stay in the list for every $N$. The possible primes, exponents and odd-iterate parameters are bounded by the respective field orders. Compare the resulting tables by finite bijections. This bounds the Lie part of catalogue membership. The separate [sporadic presentation argument](../structure/README.md) uses certificates of arbitrary length.
