# A division-free Horner invariant for the first ERH pilot certificate

Take $J\ge0$, $0\le k\le J$, $a,e,x_i,y_i$ integers and $b,d,c_i$ positive integers. Consider the rational comparison $\sum_{i=0}^J (s_i/c_i)(a/b)^i>e/d$ in [ERH §3.2](erh.tex#L713-L759). This note checks only the algebraic identity.

**Proposition.** Put $s_k=\max(|x_k|,|y_k|)$ and $s_i=-|x_i|-|y_i|$ for $i\ne k$. Starting at $(N_J,D_J)=(s_J,c_J)$, use the old pair on both right sides of
\[
(N_j,D_j)=(a c_j N_{j+1}+b D_{j+1}s_j,\ b c_j D_{j+1}).
\]
Then $dN_0-eD_0$ equals the expanded integer margin exactly. The strict test accepts iff the margin is positive.

**Proof.** Descending induction gives
\[
D_j=b^{J-j}\prod_{i=j}^J c_i,\qquad
N_j=\sum_{i=j}^J
s_i a^{i-j} b^{J-i}\prod_{\substack{j\le\ell\le J\\\ell\ne i}}c_\ell .
\]
The empty product gives the base case. The first summand in the update supplies all $i>j$; the second supplies precisely $i=j$. The denominator update supplies the required product. Taking $j=0$ and forming $dN_0-eD_0$ proves the identity. Since $dD_0>0$, dividing by that factor recovers the retained rational difference without changing its sign. The scan and integer invariant require no division.

Scaling $(a,b)$ by $u>0$, $(e,d)$ by $v>0$, and each $(x_i,y_i,c_i)$ by its own $t_i>0$ scales the margin by $u^J v\prod_i t_i$. For the distinguished term as well as the losses, scaling $s_i$ supplies the factor missing from the omitted product. This preserves ties.

**Earlier finite examples.** On the earlier test inputs (unavailable in this edition), the BigInt scan and a separately evaluated omitted-product formula agree on all eight valid exact margins, in file order: 0, −4, −2, 1, 320, 92160, −2, 100. The six invalid fixtures were rejected by fixture validity checks. The interior fixture and its unreduced variant differ by the factor 288. A further deterministic replay agreed on exact margins and the exact scaling identity in 4,096 synthetic cases (3,772 negative and 324 positive; the supplied fixtures include a tie).

The scan has a linear number of big-integer operations, not a linear bit-complexity claim. This is a paper identity and finite replay, not a checked PA/MM0 theorem. Coded-list induction, total decoding, construction and interpretation of actual field records, and the full Dedekind ERH claim remain separate.
