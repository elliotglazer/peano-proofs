# A certificate checker with a closed graph specification

**Research draft and executable examples.** The [main construction](hadwiger-nelson-quantitative.md) gives relatively detailed bounds. This note gives a graph whose entire definition, once the certificate has been checked, fits in a few lines. The [program](../scripts/hn_transfer.py) checks the finite labelled and radial inequalities and writes this specification. The deduction of non-colourability uses the paper proof, including the [planar lemma](hadwiger-nelson-planar.md). The program neither evaluates the enormous vertex bound nor runs a colouring search on this graph. For small graphs with additional lattice input the [other checker](hadwiger-nelson-witness.md) can actually list all vertices and edges.

## 1. Graph returned by the checker

Let $g$ denote the **remaining** objective gap after any increase of $z$. Use the notation of (1)–(3). Define

$$
 \rho=\frac{(k-1)g}{ka},\qquad R=\lceil1/\rho\rceil,\qquad
 \delta=1/R,\qquad X=65536+16n+R .
\tag{G1}
$$

Here $0<\rho\le1$ by (U6) or just by the constant assignments and (3) at zero. The default uses the [fixed-height tower proof](hadwiger-nelson-sparse.md). Set $E_0(t)=t$ and $E_{j+1}(t)=2^{E_j(t)}$. The optional full-box calculation uses $F_0(t)=2^t$ and $F_{j+1}(t)$ equal to $t$ iterations of $F_j$ starting at $t$. With either bound $B$, use

$$
 B=\begin{cases}E_{11}(X)&\text{by default},\\ F_2(F_1(X))&\text{with full boxes},\end{cases}\qquad
 \mathcal R_B=\bigcup_{\substack{P\in\mathbb Z[t],\ P\ne0\\
                      \deg P\le B,\ \max_i|P_i|\le B}}
                  \{x\in\mathbb R:P(x)=0\}.
\tag{G2}
$$

**Output theorem.** The graph on $\mathcal R_B^n$ with all edges at distance exactly one has chromatic number greater than $k$. Its number of vertices is at most

$$
 \big(B(2B+1)^{B+1}\big)^n\le
 \begin{cases}E_{12}(X+1)&\text{by default},\\ F_2(F_2(X))&\text{with full boxes}.\end{cases}
\tag{G3}
$$

An individual coordinate can be given by its polynomial and an isolating interval with dyadic endpoints of denominator $2^J$, where $J=10+4B^2\lceil\log_2(4(B+1))\rceil$. Numerators of magnitude at most $2^J(B+3)$ suffice. These are bounds for actual real roots, including roots on the mesh. Use (18) for separation, and the product of two input polynomials when testing equality across different descriptions. Thus (G2) is an exact enumeration algorithm by integer polynomial arithmetic. Duplicate roots are identified.

Indeed the weighted graph $H(n,\delta)$ of [the universal construction](hadwiger-nelson-universal.md) has no proper $k$-colouring by (U7) and (U13). The two implementations use different lists of rotations. Section 6 of [the sparse argument](hadwiger-nelson-sparse.md) bounds the default coordinate degrees and heights by $B$. Section 4 below proves the alternative bound for the full rotation boxes. Its support is therefore a subgraph of the graph in (G2). We use only this inclusion. The approximation to the least periodic conflict uses the **original weights** on $H$. It need not hold for the uniform distribution on the enlarged edge set.

## 2. File format and examples

Run from the repository root with Python 3.9 or later. The only import outside the standard library is [hn_witness.py](../scripts/hn_witness.py) in the same directory.

```console
python3 scripts/hn_transfer.py research/hn-radial/sphere3.json --output result.json
python3 scripts/hn_transfer.py research/hn-radial/sphere3.json --replay research/hn-radial/sphere3-graph.json
python3 scripts/test_hn_transfer.py -v
```

The four supplied inputs and their saved outputs use the default bound. Pass `--full-boxes` for an alternative proof of the graph guarantee using only the original planar construction. This option also replays graph files saved before the introduction of the fixed-height bound.

| Input | $n$ | $k$ | $g$ | $\rho$ | $X$ | Specification |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Circle](hn-radial/plane2.json) | 2 | 3 | $1/12$ | $1/18$ | 65586 | [Graph](hn-radial/plane2-graph.json) |
| [One marked label](hn-radial/spatial4.json) | 3 | 4 | $4/75$ | $1/25$ | 65609 | [Graph](hn-radial/spatial4-graph.json) |
| [Two marked tetrahedra](hn-radial/sphere3.json) | 3 | 6 | $1/1000$ | $1/3144$ | 68728 | [Graph](hn-radial/sphere3-graph.json) |
| [Three-sphere](hn-radial/sphere4.json) | 4 | 6 | $1/30$ | $1/36$ | 65636 | [Graph](hn-radial/sphere4-graph.json) |

The [point checker](hadwiger-nelson-root-grid.md) expands selected induced subgraphs of (G2) and verifies their edges and colourings. Three small examples attain the respective palette exclusions. The proof of the six-colour exclusion in dimension three uses the symbolic graph.

The two-tetrahedron input checks $2\cdot6^5=15552$ labelled assignments. At the 513 Taylor nodes the lowest polynomial bound occurs at index 73. **After** the between-node error the compact-interval lower bound is at least $1346400/10^9$. The tail is certified separately. See [the three-dimensional examples](hadwiger-nelson-three.md) for the geometry and a second implementation.

* Use integers for `dimension` and `colors`, rational numbers for `constant` ($z$) and `unit` ($a$) and a list `tests`. Supply rationals as integers or strings such as `"3/25"`. Floating-point numbers are rejected.
* The optional `field` gives a squarefree rational `polynomial` in order of increasing degree and an `interval` with rational non-root endpoints isolating exactly one real root $\alpha$. A coordinate is rational or a list of rational coefficients in ascending powers of $\alpha$. All sites share the embedding. The default is $\alpha=0$. A signed remainder sequence checks the isolation. Equality at the selected root is decided by a gcd and root counting, so irreducibility is unnecessary.
* Each test gives `points`, a rational `constant`, and any number of terms. In `pairs` an entry `[i,j,w]` adds $wL(c_i,c_j)$. In `label_pairs` an entry `[i,a,j,b,w]` adds $w1_{c_i=a,c_j=b}$. Each entry is counted **once**. Site and label numbers start at zero. Diagonals, repeated points and signed weights are allowed.
* The original sum including its constant must be nonnegative on **every** assignment. This is checked by clearing denominators and enumeration before averaging permutations. A labelled term of weight $w$ with labels $a',b'$ then contributes $w/k^2$ to $A_q$ and $w(k1_{a'=b'}-1)/k^2$ to the coefficient of $L(c_i,c_j)$. This is (4) in single-entry notation. Repeated sites cause no problem because the check includes even assignments distinguishing copies. One may merge copies after the check.
* The optional `radial` object gives positive integers `radius`, `subdivisions` and even `terms`, with optional `bits` (default 32) and rational `increase` (default zero). The increase must be nonnegative and strictly below the original gap. Omitting the entire object chooses the bounds in §3. Command-line guards `--max-assignments` and `--max-work` bound enumeration and the main Taylor calculation. They default to two million and five million respectively. Raising a guard changes no inequality. The interpreter's independent limits on memory, time and decimal integer conversion still apply. Common positive scaling of all weights and constants preserves the mathematical argument. A stopped check gives no conclusion about existence of a colouring.

The replay option recomputes the whole record including a SHA-256 digest of the parsed input encoded in sorted compact JSON. It compares the result with the saved record. No assertion in the saved record is taken as a premise.

## 3. Rational verification of the radial symbol

Work in angular units $\Phi_n(x)=\Omega_n(x/(2\pi))$. Collect the symbol after the increase as

$$
 z_\infty+\sum_i c_i\Phi_n(d_i s),\qquad s\ge0,\quad d_i>0 .
\tag{G4}
$$

The $d=0$ terms go into $z_\infty$. The objective is computed separately with the original local constants and the increased $z$. Enclose $d_i^2$ by rational interval evaluation and bisection at the specified algebraic root to width at most $2^{-2b}$ for precision $b$. The interval must have positive lower endpoint. Round the square roots outwards on the mesh $2^{-b}$ to obtain $0<l_i\le d_i\le u_i$. A zero rounded lower endpoint requests more precision. Use $q_i=d_i^2$, $e_i=0$ if the interval for the square was exact. Otherwise use $q_i=l_i^2$, $e_i=u_i-l_i$. These choices give $|\sqrt{q_i}-d_i|\le e_i$.

**Tail.** Write $C=\sum|c_i|$, $A=\sum|c_i|/l_i$. For a nonempty sum require $z_\infty>0$. The cutoff $T$ is a positive integer satisfying

$$
 \begin{array}{ll}
 n=2: & T\ge\max\{6/\min_i l_i,\ 16CA/(25z_\infty^2)\},\\
 n=3: & T\ge A/z_\infty,\\
 n\ge4: & T\ge 2nA/z_\infty .
 \end{array}
\tag{G5}
$$

In the plane apply [the circle estimate (L1)](hadwiger-nelson-lacunary.md) and $(\sum |c_i|/\sqrt{l_i})^2\le CA$. For $n=3$ use $|\sin x/x|\le1/x$. In higher dimensions integrate by parts, using the total variation of the one-coordinate density extended by zero, at most $2n$ as in (6). Thus (G4) is nonnegative on $[T,\infty)$. For an empty sum test just the constant.

**Compact interval.** Use the nodes $s=jT/N$, $0\le j\le N$. At each node integrate the cosine series using (5). With $a_0=1$ the terms for the approximating square $q_i$ satisfy

$$
 a_{h+1}=-\frac{q_i s^2}{2(h+1)(n+2h)}a_h .
$$

Take even $L\ge2$ with $T^2 q_i\le2(L+1)(n+2L)$ for every term. Truncate through index $L-1$ for positive coefficients, through $L$ for negative coefficients. The omitted terms alternate in decreasing magnitude, so both signed products are bounded **below**. The sum with $z_\infty$ is a polynomial in $j^2$ with rational coefficients. Clear denominators once and evaluate by Horner's rule. Require its least node value after restoring the denominator to be at least

$$
 E+\frac{T^2 D}{8N^2},\qquad
 E=T\sum_i |c_i|e_i,\qquad D=\frac1n\sum_i |c_i|u_i^2 .
\tag{G6}
$$

Here $|\Phi_n'|\le1$ charges at most $E$ for moving the distances. The true symbol has second derivative bounded by $D$ by the second moment. The chord error is at most $D$ times the squared step divided by eight, proving the claim.

**Automatic parameters.** Start from a certificate with objective gap $g_0>0$ and nonnegative symbol. Set $\sigma=\min(g_0,1)/16$ and increase $z$ by $4\sigma$. Take the least positive integer cutoff satisfying (G5). Start at $b=20$, doubling it and recomputing the cutoff as needed until all lower endpoints are positive and $E\le\sigma$. This stops since the positive distances form a finite list, the cutoff stays bounded once $l_i\ge d_i/2$, and $e_i\le3\cdot2^{-b}$. Set

$$
 N=\max(1,\lceil T\sqrt{D/(8\sigma)}\rceil),\qquad
 L=2\left\lceil2(MT+1)+\operatorname{bits}
                     (\lceil(1+C)/\sigma\rceil)\right\rceil ,
$$

where $M=\max(\{1\}\cup\{u_i\})$ and $\operatorname{bits}$ is binary length. The first omitted term has magnitude at most $(3MT/(2L))^{2L}\le\sigma/(1+C)$ by the factorial bound, also for the later truncation. The increased symbol is at least $4\sigma$ at all nodes. Moving the distances and truncating the series lose at most $\sigma$ each. The result passes (G6). Thus the arithmetic prescription succeeds on valid inputs, disregarding machine resources and the two explicit work guards. A hand-tuned mesh can keep more of the gap.

## 4. Alternative bound using the full planar boxes

Here $B=F_2(F_1(X))$ throughout. We give the accounting for the second case of (G2). All iteration levels here are fixed. Only their numbers of repetitions vary. In this section symbols in (P2)–(P30) refer to the [planar proof](hadwiger-nelson-planar.md). In particular $\rho_{\rm P}=d_G$ there is unrelated to the objective ratio $\rho$ in (G1).

Start with a bound $y\ge65536$ on the integers and on the absolute numerators and positive denominators of the rational parameters at hand. Put $K=F_0^{\circ4096}$. A field operation, integer power, factorial, lcm of an initial segment, integer part, ceiling, or binary length costs at most two applications of $F_0$ to such a bound. Indeed the elementary bounds $2y^2$, $y^y$ and $2y$ suffice. Rounding up to a power of two also fits. Maxima cost nothing. Thus $K$ allows 2048 successive such operations, with the bound increasing after each one. We use the following two inequalities for $y\ge65536$.

$$
 K(y)\le F_1(y),\qquad
 K^{\circ t}(y)\le F_1^{\circ 2}(y)\quad(0\le t\le y).
\tag{G7}
$$

For the second, $4096y\le F_1(y)$. The following counts specify which sums and iterations are included. We bound numerical parameters, not the time used to tabulate the actual lists.

**Preliminary parameters.** At most sixteen applications of $K$ to $X$ suffice, hence $A_*=F_1(X)$ suffices. Here are the groups of formulas, using one application per row and allowing a second for sums and ceilings.

| Group | Parameters |
| --- | --- |
| Grid | (U8), $(2p+1)^n$, $\epsilon=\delta/32$, $m=1/2$, upper length $2$, $r,c,\eta$ in (9) |
| Stencil | P2 through $B,D_0,c_0,g,B_1,w$ |
| Arithmetic | P2 through the lcm, $N_0,G,S$ |
| Margins | $d_G,q,h$ as below, and the reciprocal bounds on intermediate margins |
| Cap | (P3), the $\delta',Q,L$ of P3, the number $r_*$ of P8 |
| Quadrature | $H,T,D$ in (9), $Q=2^{n-1}(D+1)^{n(n-1)/2}$ of §3.1 of the main proof |
| Loop count | $L_{\rm tot}=(n-1)(4r_*+2)+6$ |

The margin row uses $a'=16\cdot32^S$ and $c'=16S+40$. Exactly

$$
 d_{j+1}=2^{-c'}d_j^{a'},\qquad
 d_G=2^{-c'((a')^G-1)/(a'-1)}\theta^{(a')^G}.
$$

Thus the margin loop needs no further iteration of $K$. The $d_j,b_j$ of P2 decrease interleaved from $\theta$ to $d_G$, so $2(G+1)(1+\lceil1/d_G\rceil)$ bounds the sum of the reciprocal ceilings for these terms. For the two algebraic constants in (P2) simply use $1/\gamma<4^g$, $\lambda=2\gamma<1$. Counts in P9 include no actual values from the list of probes.

**One stage of P8.** Given a bound $y$ at the start of the stage including the current reference count $b_i$ and the initial count $d$, use one $K$ to form $X_0,T_0,P_*,R_*,G_*$ of P9 and $N,v_*,R_{\rm sc}=\lceil1/v_*\rceil$ of (P16). Start the scale parameters at $1,128$. There are at most $K(y)$ scales. At each scale use one $K$ for the following operations.

1. Compute $W,U$ in P6.1 and $m'=m_i+2P_*^2+G_*U$ in P9.
2. Compute $L_*,L_{\rm word},\xi,T$ of (P18), update the width by $2(T+4A)$ and update the maximum of the word lengths.
3. Add these numerical bounds, ceilings and reciprocal ceilings of the positive thresholds to the running budget in P9.

The choice of generators in (P17) enters the count only through $m'$. From (G7) the scales together cost at most two $F_1$ applications to $K(y)$. Use one final $K$ for (P19), $V(b_i)$, $v_i=V(b_i)^d$, $b_{i+1}=b_i v_i^2$, the running product in (P30) and the accumulated budget. Identical bounds for the $d$ boxes may be counted by multiplying their sum by $d$. This bounds the entire stage by $F_1^{\circ4}(y)$.

For clarity on the slack in these counts, each fixed row or scale above expands fewer than 32 displayed parameter definitions, each with at most 32 scalar operations counting powers and factorials as specified. Recording a value, its ceiling and its reciprocal ceiling in a sum needs fewer than ten more per parameter. All sums over a variable number of stages, scales or planes are accumulated inside those loops. The sum over margin indices was bounded separately. The potentially large products over all words are **counts** such as $M P_0^{m_{R+1}}$ in these calculations. The operations for constructing the words themselves are charged by $\mathcal L$ in P9.

**Planes and final heights.** For each plane allow one $K$ before the stages for $d_j=|W|D_{j+1}$ and one afterwards for $\mathcal L=Y^{100}$ in P9, $D_j$ in §5.1 of the main proof and the running sum in (16). The number $r_*$ is independent of $d_j$. This uses at most $4r_*+2$ applications of $F_1$ per plane. Use the substitutions of §4 of the universal construction in (16), in particular $N_A=1+nD_{\max}$, $b=N$ and $H_{\rm in}=p$. Computing $Y,I,H_{\rm quad},d^{(0)},H^{(0)}$ takes one $K$. Each of the $I$ steps of (17) takes one $K$, so together they cost at most two more $F_1$ applications by (G7). Even allowing a final $K$ for (18), this fits the six reserved in $L_{\rm tot}$.

Consequently both degree and height are bounded by

$$
 F_1^{\circ L_{\rm tot}}(A_*)\le F_2(A_*)=B,
$$

since $L_{\rm tot}\le A_*$. This proves the inclusion required in §1. Each of the at most $(2B+1)^{B+1}$ coefficient lists other than the zero list contributes at most $B$ distinct real roots. As $n\le B$, the first bound in (G3) is at most $F_1(B)$ by the elementary power bounds above. Finally $F_1(B)=F_1^{\circ(A_*+1)}(A_*)\le F_2(F_2(X))$ since $A_*+1\le F_2(X)$. This proves (G3) with a fixed primitive recursive majorant.
