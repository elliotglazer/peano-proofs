# First test for a replacement transport

[Parameters](RESEARCH.md) · [Other approaches](LIMITS.md) · [Checks](CHECKS.md)

## T3H-08. One displacement, two different requirements

Start with a single channel and the three-by-three upper unitriangular matrices. Write $(x,y,z)$ for entries $12,23,13$ with product

$$
 (x,y,z)(u,v,w)=(x+u,y+v,z+w+xv).
$$

Let $e_x(u)=(u,0,0)$ and $e_y(v)=(0,v,0)$. Their commutator in the order $e_x e_y e_x^{-1}e_y^{-1}$ is $(0,0,uv)$. The [integer proof](../../../releases/v1.28.0/abc4.tex#L1971-L2037) replaces a displacement divisible by $\ell^s$ at step $w\le s$ by $w-1$ factors $\ell$ and the remaining quotient. Each first-step shift is divisible by $\ell$. A corrected interpolation then agrees with the identity to high precision at the simulation prime. To move a first-step grid with prefix $u_0$, the *actual* input index $h'$ must also match

$$
 h''=h'u_0 e(j)u_0^{-1}.
$$

Where it matches, use the same pairing in reverse on the output. Completing the unmatched pairs arbitrarily preserves the identity congruence after conjugating by a permutation and its inverse. The rank cost depends on how many actual matches were lost.

**A small rejection test.** Take $\alpha^3=2$ real and $\ell=5$. Since $3^3-2=25$ and $3\cdot3^2$ is a unit modulo five, the lift at the degree-one place with residue $3$ satisfies $\alpha\equiv3\bmod25$. In fact

$$
 (\alpha-3)(\alpha^2+3\alpha+9)=-25,
$$

and the second factor is a unit there. The underlying assertion follows also by successively solving for one new digit with derivative $3\alpha^2$ a unit. Put $u=5$ and $v=(\alpha-3)/5$. Both have valuation one there and the commutator gives the correct central shift $\alpha-3$. Nevertheless

$$
 e_y(v)e_x(j)e_y(-v)=(j,0,-jv).
$$

This is also conjugation by the actual third-move prefix $e_x(5)e_y(v)$, since $e_x(5)$ commutes with $(j,0,-jv)$. For every integer $j$ prime to five, $-jv$ has coefficient $-j/5$ on $\alpha$. It lies outside $\mathbb Z+\mathbb Z\alpha$, and even outside $\mathbb Z[\alpha]$ since $1,\alpha,\alpha^2$ are rationally independent by the rational-root test. No enlargement of a box **within this lattice** restores these pairs. Taking only nodes $5j$ puts the $x$-shift $5$ at distance one in node units. The correction towards zero in [Lemma 6.4](../../../releases/v1.28.0/abc4.tex#L1773-L1818) can no longer use a parameter divisible by five.

This specializes [AX3-4](../audit/parameters.md). It tests the matching rule on a two-step group. It is not a full-size choice of the parameters of Theorem 4.1. In particular the numerical values $s=2$ and $k=3$ for this diagnostic do not belong to the large-length regime of the conditional reductions. [The finite check](checks/examples.py) also tests a larger grid and an intentionally invalid common-kernel inference.

**What to ask of a new construction first.** Write the two node lists, the prefix, and the actual map on the hidden indices for this example. Check which substitutions are exact in characteristic zero, which use a residue, and what fraction of the original grid matches. If introducing $1/5$ in a new direction, repeat the calculation with a second prime and say which directions or maps are shared. A proof using only packet ranks may bypass literal matching. In that case calculate its discrepancy directly. Passing this test would not imply a rank or height bound at scale.

## T3H-09. Full-size transport problem

A precise target for the **basic** route is a replacement for [R32 Proposition 6.1](../../../releases/v1.28.0/abc4.tex#L1532-L1583) for the [specific algebraic labels](../attempt/arrays/checks/partial.tex#L1459-L1512), followed by the comparison checks below. Here is the form to test if retaining that proof architecture.

* Choose a common number field extending $\mathbb Q$ for the characteristic-zero data, allowing a further imaginary extension for the price construction. Keep track of the **total normalized weight** of the simulation places where the comparison is valid. Ordinary helper congruences at one specified place of $K$ keep that weight on further extension if used at all places above it.
* Write $\mathcal L(\mathcal R)=\sum_v n_v\log^+\max_{R'\in\mathcal R}\|R'\|_v$. This takes the maximum over helpers **before** summing over places. Choose a size $D_{\rm addr}$ with $\log D_{\rm addr}\le H'$ and common input and output mask maps $m^\pm$ of equal fiber sizes onto their respective alphabets. For each label $i$ and channel $j$ choose an invertible matrix $R_{ij}$ of this size, fixed before $p$, integral at all selected simulation places. Require
  $$
  \begin{aligned}
   R_{\ell j}&\equiv R_{*j}\pmod{\mathfrak l^{b_{\rm sim}}},\\
   \sum_j\mathcal L(\{R_{*j}\})&\le \zeta h/4,\qquad
   \sum_j\mathcal L(\{R_{ij}:i\in I\})\le e^{-200X}h ,
  \end{aligned}
  $$
  where $I$ indexes the helpers and $h=TH'$. These are reference budgets, not necessary conditions for every alternative proof. The [local scalar lemma](../attempt/arrays/modules/clearing.tex) clears denominators over $\ell$ in the specified radical fields once a full matrix is regular at the assigned place. If multiplication by $\ell^a$ would clear them, it gives a nonzero integral scalar congruent to one at the desired precision $b$ there and vanishing to order $a$ at the other places over $\ell$. Its archimedean log cost is at most $\max(a,b)\log\ell+f\log k+\sum_i\log^+|v_i|$ for generators $v_i^{1/k}$. It supplies no identities on the mask lists.
* At a certificate prime the packet of a mask $g$ is an image of a section $F_g:\mathbb F_p^{b_0}\to V$ of a **common** projection $\pi$, built from coefficient tests of a translated polynomial. Here $b_0$ denotes R32's packet dimension $b$. A step-$w$ entry retains the first $w$ Witt slots after [normalization](../../../releases/v1.28.0/abc4.tex#L1310-L1392). The center at step $s$ retains all slots. Take the block diagonal $\mathbf F^-$ on the common input masks and $\mathbf F^+_{ij}$ on the common output masks translated by $\iota(y_{ij})$, where $y_{ij}$ is the signed sum of the label coordinates for that channel. See [Lemmas 5.4–5.5](../../../releases/v1.28.0/abc4.tex#L1393-L1529). For the exact alphabet sizes use the R32 mask scales with $r_0=1+1/(8s)$, $L_-=B/(2W_0)$, $L_+=C_{\rm mask}L_-$, and $C_{\rm mask}$ the least $r_0^j$ for $j\ge0$ with $\lambda r_0^j\ge\kappa+1$. Both maps and both alphabets are common to the helpers and the target. For all sufficiently large usable certificate places require
  $$
  \begin{aligned}
   \Delta_{ij}
   &=(R_{ij}\otimes I_V)\mathbf F^- -
       \mathbf F^+_{ij}(R_{ij}\otimes I_{b_0})=E_{ij}+E'_{ij},\\
   \operatorname{codim}\bigcap_{i\in I\cup\{*\}}\ker E_{ij}
   &\le e^{-\lambda B}D_{\rm addr}b_0,\qquad
   \operatorname{rank} E'_{ij}\le e^{-\kappa B}D_{\rm addr}b_0 .
  \end{aligned}
  $$
  With $W_0=\binom{s+2}{3}$ the R32 parameters are $\lambda=1/(128sW_0)$, $\kappa=10J_{\rm lab}/\beta$, $J_{\rm lab}=1000$. The basic count of labels fits $\lceil e^{J_{\rm lab}X}\rceil$. The branch version uses $J_{\rm lab}=2000Q$ and many centers. It would also require controlling the dependence of $R$ and the index maps on the column block.

The R32 common kernel comes from a **common first factor** in a product of motions, via [the composition identity](../../../releases/v1.28.0/abc4.tex#L1584-L1611) and [its application](../../../releases/v1.28.0/abc4.tex#L2038-L2089). If all one knows is a small rank for each label, the intersection could be zero. On $M$ coordinates, the $M$ separate coordinate projections have rank one and zero common kernel.

## T3H-10. From these matrices to the contradiction

The following checks explain why solving a single algebraic displacement is only the first step. The cited estimates are those proved for R32. Revalidate the altered inputs in each one.

1. **Reconstruction.** For $x,y$ length-$n$ words in the address alphabet use the array
   $$
   W_i(\alpha,x,y,\delta)=
      \mathbf 1_{\alpha=m^-(x)}\mathbf 1_{\delta=m^+(y)}
       \prod_{j=1}^n(R_{ij})_{y_j,x_j}.
   $$
   The four sites $A,L,M,T_0$ see $\alpha,x,y,\delta$ respectively. For $W_i\otimes D_i$ put the matrix column and helper index at $M$, its row at $T_0$. The [stack $U$](../../../releases/v1.28.0/abc4.tex#L2564-L2639) contains the helpers. Append $W_*\otimes D_*$ to obtain $U'$. At each simulation place the needed copy of a helper block is a map at $M$ alone. Write $\mathcal H$ for the geometric price, the log-size functional on arrays used in §7 with its tensor product, local map, direct sum and movement rules. The [entropy estimate (7.4)](../../../releases/v1.28.0/abc4.tex#L2253-L2292) for rational inputs uses the sum of positive log norms of $U'$ divided by the number of places times the common precision. To repeat it over a field use the local weights throughout, including the numerator. With a common lower precision $a'$ the denominator becomes $a'\sum_{v\in\Sigma}n_v$ by weighting the same sum of local bounds. Check integrality and all norms, including the Euclidean correction at infinity. At one unramified degree-one place per $\ell$ of the basic field, $\sum n_v\ge |I|e^{-X/10}$ and $a'\ge e^{-410X}h/2$. This numerical observation does not supply a new price or motion.
2. **Insertion.** With $C_{\rm ins}=W_*\otimes S_1$ and fixed tag at $M$, form the [word (8.8)](../../../releases/v1.28.0/abc4.tex#L2683-L2733) with $m=\lceil e^{100X}\rceil$ positions. It is the sum over positions of $C_{\rm ins}$ in one place and $U$ elsewhere, recording the position only at $M$. The savings must pay for the full target movement and $m-1$ helper heights. The unweighted price of appending the block must satisfy $m(\mathcal H(U')-\mathcal H(U))\le1$ in this comparison. An extra index needed at another site must be supplied and charged.
3. **Two cuts.** The decoder erases a helper and recovers the target column for up to $\beta n$ arbitrary channels. For more errors, expand the discrepancies on the horizontal cut. If $u$ channels use $E$ and $v$ use $E'$, the stacked rank is bounded by
   $$
   (D_{\rm addr} b_0)^n e^{-\lambda B u}
      \min(1,N_{\rm lab}e^{-\kappa B v}),\qquad
      N_{\rm lab}=\lceil e^{J_{\rm lab}X}\rceil .
   $$
   On the vertical cut keep $\Delta$ **unsplit** to obtain $N_{\rm lab}(m_-+m_+)^n$ from the span of input and output sections, where $m_\pm$ are alphabet sizes. The two estimates act on the same rectangle. Here the horizontal inequality applies to one fixed pattern of the $u$ and $v$ positions. Sum these horizontal ranks over the at most $3^n$ patterns. The vertical estimate applies directly to the whole error array, since it need not apply to the two summands separately. See [Lemma 8.2](../../../releases/v1.28.0/abc4.tex#L2773-L2898). For an additional index shared across channels, see [AX3-5–6](../audit/parameters.md) before charging its cardinality only once.
4. **Comparison.** In [R32 Lemma 7.3](../../../releases/v1.28.0/abc4.tex#L2369-L2410) the finite list of characteristic-zero arrays, the width cap and the exponent bounding the number of entries by a power of $p$ are fixed **before** passing to arbitrarily large $p$. One price must handle the entire list. [The residue-field extension](../attempt/arrays-next/variable.tex#L1990-L2071) retains this condition. If the characteristic-zero construction uses extra algebraic numbers, arrange suitable reductions while retaining the same successful certificate tests. In particular arbitrary unbounded families of primes need not have an unbounded intersection. [The finite-prime variant](../attempt/arrays/checks/partial.tex#L2086-L2120) gives at least $e^{Y/2}$ primes with $Y<\log p\le e^{2X}Y,\ p\equiv2\bmod3,\ Y=e^{-800X}H'$, one unramified degree-one place of weight at least $e^{-X/10}$ for each. It also permits the specified sign-matrix rank tests. It supplies no uniform comparison for a new stack built after seeing $p$.
5. **Position gain.** The ideal output reveals the position at $A,M,T_0$. Copying to $L$ and accounting for the outside wire leaves a gain proportional to $e_{\rm gap}\log m$, $e_{\rm gap}=w-|AT_0|>0$ for the width $w$ in [R32 (8.1)–(8.2)](../../../releases/v1.28.0/abc4.tex#L2528-L2563). Recheck [the final comparison](../../../releases/v1.28.0/abc4.tex#L2900-L2970) with the actual row ratio. For the basic construction at the unchanged R32 placement, $|MT_0|\le4R_0,\ e_{\rm gap}^{-1}\le2^{18}R_0^4$. Thus
   $$
   \frac{6QRB\,|MT_0|}{e_{\rm gap}X}
      \le 2^{23}QR R_0^5/n=2^{209}s^{-68}\le 2^{-335}.
   $$
   This is the [AR3-F04 estimate](../attempt/arrays/notes/roots.md) for that one expense. Replacing $R_0$ by the larger $R$ in the geometric estimate loses the saving. Branch changes to $J_{\rm lab}$ or to the mask alphabets also require their own detour and rank estimates.

The practical goal is either all these comparisons on one common construction, or a direct contradiction avoiding them. No implication from the separate tests to simultaneous existence is asserted.
