# Final author check of §16

**16 December 2026.** I read §16 in the assembled *Primitive Recursive Schanuel in Peano arithmetic* and rechecked its hypotheses, outputs and numerical tolerances. The line numbers below are in the assembled source. The detailed proofs and source locations remain in PS-R01–22 and the finite-precision review. This is a paper-level check with the stated internal dependencies.

| Text | SHA256 |
| --- | --- |
| `schanuel-pa.tex` | `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1` |
| §16, lines 18020–19731, identical to `rank.tex` | `0099da4f3a2dae025ff3ba7a27d0f3de0dfa4d5fae971950c4bfa504d21f6f2e` |
| §16 as reviewed in PS-R01 | `3c14ab5e0a5ffdbe84b4103d9f62ada6c575403a3114c440ab0ebec303792c2f` |
| `record-rank.md` | `09b814ca8847b5df98562670524dce0c7a2a013f7f7516de91ee0375609ad444` |
| `review-explicit.md` | `b3d2a41c914c382c9e54c28032284b5676d356b480a6f24e61a04a064f9d6542` |

## PS-R23. Changes and qualification of PS-R04

The comparison with the PS-R01 source found two changes.

1. Lines 18090–18092 now count at most $(b+1)^n$ coefficients in $n$ variables. Here $n=D$ for the ambient tuple, while the enlarged jets use $D+1$. Both counts are already covered at 19179–19185, 19465–19475 and 19483–19534. The reverse request with $v'=F_1^{[6]}(v)$ covers the operation exponent because $v(100v)^{100}<v'$. No count of subsets of the exterior basis enters the number of distinct calls.
2. **The last paragraph of PS-R04 must read “primitive integral minimal polynomial” in the formula for the finite contribution to the height of an individual root.** Lines 18233–18238 now make this explicit. For a minimal polynomial with leading coefficient $A>0$ and degree $d$, the finite Gauss norm is one at each prime. Its factorization gives $\sum_{\sigma}\log\max(1,|\sigma\alpha|_p)=-\log|A|_p$ over the $d$ embeddings. Summing and dividing by $d$ gives $\log A/d$. A reducible primitive equation would give only a total over all its roots. For example $(X-1)(2X-1)$ has leading coefficient two, but the root $1$ has height zero. The denominator clearing in §1 and §16.2 and the nonunit case in §16.4 use minimal polynomials. The general root inequality and the prolongation and content arguments used at 3921–3939 and 19964–19979 are unchanged.

## PS-R24. Final interfaces and arithmetic conclusion

The marked summand precedes interpolation at 18913–18945. Its loop uses $\theta$ even when $U$ varies. The mass from §5.2 gives the weaker lower bound used at 18951–18960 on the same field. At 19564–19580 the inequality is uniform in the sampled height $M$. Since $\epsilon=100\lambda$ and $b_0\le k^\lambda$, one gets $L_0\le\delta k^{1-99\lambda}$. This permits the distinct-call cost at 19115–19129 even after retaining half the mass for Proposition 15.1. The one-copy minor tests and the elimination with $L^2=0$ at 19211–19267 avoid a determinant estimate growing with the replication count. The common Tate shift cancels in the large-band size and on the transported maps at 19271–19339.

The grid and kernel requirements at 19689–19695 give the prescribed digit width and $2v_*\log 2/\log k\le1/y$. The finer $Y=100y\,2^{1000(v+1)^6}$ is included at 17542–17550 and 21211–21224. With $y=2^{20}(v+1)^{10}$ the total of the row, grade and size errors is below one. Thus 19667 and 21268–21280 contradict the jet lower bound if $r<h$. The period cases at 19387–19419 give $a-u$ independent rows with a common zero and one selection before the polynomial tests.

Finally §§3 and 20 use $H_\infty=H$, $H_1=H_2\ge H$ and $k^4\le H^C$. The separated alternative at 979–995 gives both hypotheses at 18041–18051. With $B=\lfloor k^{1/3}\rfloor$, the integer tests have the required margin $k^{1/20}\le B/8$ and the projection is at most $\sqrt a\,e^{-k^2}\le2^{-4B^2}$. The larger coefficient list follows separately at 295–316 and 862–875 via the norm at the enlarged height. I found no remaining issue in §16 or these applications, conditional on the internal comparison and finite estimates identified in PS-R01–22.
