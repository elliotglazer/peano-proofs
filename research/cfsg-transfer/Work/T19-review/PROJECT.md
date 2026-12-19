# Four-group local audit and abelian orbit problem

This work supplements [T19](../T19/PROJECT.md) in [PLAN-30](../../PLAN-30.md), at baseline `a353e318d13a88a08780c78c7e65853d8389bec6`. The ambient objects are finite nonabelian simple tables $G$ in the second case of [Part IV, Corollary 22.5](../../FinalRank/22-catalogue.tex#L426), with the empty faithful-local test, at least two maximal full $2$-locals through a Sylow subgroup $T$, and a greatest member $M$ in the sense of T19. Assume the orbit $V=\langle Z^M\rangle$ for $Z=\Omega_1 Z(T)$ is a four with full $\mathrm{GL}_2(2)$ action.

* [Hexagon](Hexagon.md) independently checks the conditional nine-letter calculation in T19/08 and 09, with its local hypotheses, input dependencies, arithmetic and interface to [the triality comparison](../Generation/triality.tex). The finite example [hexagon.py](hexagon.py) and [observed output](hexagon.txt) are supplementary.
* In a separate branch take $C=C_G(Z)$ and $H$ minimal among $T\le H\le C$ outside $M$. Write $P=O_2(H)$ and $U_A=\langle V^A\rangle$ for $H\le A\le C$. Assume $U_C$ abelian and $D_0=H/P$ nonsolvable. The objective is to exclude this configuration or give a witness for the original table, with any remaining premise stated precisely. This is independent of the $q=8$ assumption in the first item.

The required proof is a finite-table argument in $I\Sigma_1$ with no external classification and no recognition from an order or local isomorphism alone. Proper simple sections may use their supplied indexed answers. No separate release or change to earlier tags is planned.
