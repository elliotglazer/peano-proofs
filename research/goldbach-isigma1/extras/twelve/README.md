# Horizontal-coordinate note and verification

17 December 2026. See [the exact target](PROJECT.md), [proof TG-E01–03](twelve.md) and [obstruction TG-E04](test.md). This is a supplementary derivation, separate from the main article. It shortens the conductor range of the common argument for the threshold $2^{28}$, leaving the rest of the estimate unchanged. No change is made to the earlier articles.

## Checked sources

| Role | SHA-256 |
|---|---|
| [TG-E01–03](twelve.md) | `edcff242aa4cb79cbfe960419c2826caa504fcccbad8a1044b41e6fb267827d7` |
| [TG-E04](test.md) | `e7c4ba2560cb0a7dea74a7182811b76242f3d475400d41bf930d75ee13f40769` |
| [Even companion method](../lower/lower.tex) | `4a83f84dcc924fe304c0fc9f317520aee0a8a3d051b8f1f5915af85182192f62` |
| [Five rows](../lower/notes/common.md) | `80ab3208f9c5bb29e3a391a87a45de19f9249d69bf923f93584e0c9307efe1a3` |
| [Odd frequencies](../odd/short.tex) | `3c433097b1aa675f155b1621e6b577f75de69959adf524ce77251fa9cb39d4cf` |

The [TG-D checks](../lower/checks/ledger.md) and [TG-T checks](../odd/checks/ledger.md) identify the project proofs for the odd-frequency energy, primitive character estimates and arithmetic transfer. The change here is exactly to the entries and arguments in TG-E01–03. I checked the final mathematical text and its applications. No new preprint, computational premise or general external theorem is used.

## Application checks and findings

TG-E01. The lattice normalization is used for inequalities only. After clearing $T$ all selection tests use rational arithmetic on the original integer pairs. If the horizontal coordinate of the nearer even companion is too large, the other choice has horizontal magnitude at most the larger of the two original horizontal magnitudes. Each is below $\sqrt6$ in normalized units. The normalized squared length of that alternative is bounded by $6+4s-4\sqrt{6s-b_0^2}$ only under the strict failure of the horizontal test. This function is convex on the switching interval, and the endpoint lengths after doubling are below $5.18504,5.18302$. Vertical candidates are too long. Both the original companion and its translates by the shortest vector give determinant-one pairs up to sign, so parity and the conductor bound are preserved in passing to a reduced fraction. At odd denominators no doubling is needed. On the major and extra intervals even the smaller $X$ bounds of the common schedule imply $q^2<12N$. The new paired estimate may therefore be invoked at each actual $d\mid q$.

TG-E02. Distinct prime factors yield $q\ge2\cdot3^{\omega(q)-1}$ for $q>1$. Taking logs gives the indicated bound, and the empty case $q=1$ is immediate. The sharper $1.54L^2$ allowance includes both the mass and the zero residue. The vertical term uses $X/q=r$ exactly after normalization. Since $L\ge18.7$, $\sqrt T>11585$ and $X\le5.19\sqrt T$, the two additional coefficients are at most $.004286773$ and $.001471397$, using $q\ge4$ for the latter. The one-unit shift in the trapezoid estimate follows from the digamma recurrence in the primitive gamma proof. Differentiating after substituting $r=(u-1/2)/.65$ gives the displayed negative derivative. At $u=1.15$ the subtraction exceeds $2.17453$. The exceptions with one parity have the required bound when $r\ge100$, including the selected list at $q=4$ in the large-$X$ case. Ramified credits use disjoint prime factors within the logarithm of each $q/d$ exactly as in TG-D02. The unramified term is still below $.02$ by the same comparison from $X=18500$ onwards.

TG-E03. In the middle range the normalized pole and the odd adjustment are at most the old $.0048$. The logarithm bounds $\log(1.65)<.51$, $\log(5.19)<1.65$ give the respective subtractions $1.66,.50$. I checked all 15 endpoint roundings against the printed table. In the small range and on the major and additional intervals one can weaken the current estimates to the old ones. The old clauses use their own $X$ cutoff only at those applications, all of which are below the new limit. None of the changes affects the mean square, local savings, model coefficient, proper powers, final count or inductions. This proves the claim as a conditional mathematical implication.

TG-E04. I checked the example using the integer determinant and the rational bounds for $\pi$ from O. The nearest even companion in the example has horizontal square above 6 after normalization, and the opposite has twice its length in $(5.184,5.185)$. The larger interval endpoint suffices for the method. The [initial test](provisional.py) tried too weak a lower bound on separation from the major arcs. The corrected argument uses orthogonal projection. The independent rational test in [test.py](test.py) checks every relevant denominator by rounding to the nearest numerator. Reducing $5.19$ to $5.18$ in the simultaneous two-branch assertion fails at this example.

## Reproduction

Use CPython 3.9.6 with assertions enabled. From this directory run

```sh
python3 -I -B twelve.py
python3 -I -B test.py
```

The [first script](twelve.py) uses the rational comparison routines of [the earlier check](../lower/checks/lower.py), including geometric tail bounds on the logarithm series and integer root tests. It checks the new convex endpoint and scalar inequalities. Compare the [endpoint output](twelve.out) and [obstruction output](test.out). The arithmetic of the proof is elementary and independent of either invocation. The [manifest](files.sha256) binds each file. This record is Protocol A tracked author verification. It does not assert formal verification or unconditional exclusion of the numerical witnesses.

