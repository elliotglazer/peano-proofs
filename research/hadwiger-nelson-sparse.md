# A fixed-height bound in every dimension

**Research draft.** This strengthens the bounds for the [universal graph](hadwiger-nelson-universal.md). It uses the sparse sampling idea of Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph*, Appendix A.19 (November 2026 manuscript). We give the argument for the simultaneous character estimate needed here. It works with the single-root cubes of the [planar proof](hadwiger-nelson-planar.md) and finite lazy random walks. There is no assumption on the five-colour geometry.

Put

$$
 E_0(x)=x,\qquad E_{j+1}(x)=2^{E_j(x)} .
$$

**Theorem.** Given any accepted certificate (1)–(3) of the [main theorem](hadwiger-nelson-quantitative.md), set

$$
 \rho_*=\frac{(k-1)g}{ka},\qquad u=\lceil 1/\rho_*\rceil,\qquad
 X=65536+16n+u .
\tag{D1}
$$

Write $E_j=E_j(X)$. The following graph has chromatic number greater than $k$.

* Set $B=E_{11}$. Take the set $\mathcal R_B$ of all real roots of nonzero integer polynomials of degree at most $B$ and coefficients of absolute value at most $B$.
* Take all points of $\mathcal R_B^n$ and join every pair whose squared distance is exactly one.

The vertex count, absolute numerators and denominators for isolating intervals are at most $E_{12}(X+1)$. The smaller weighted construction (U8)–(U10) uses at most $E_9(X)$ vertices and retains its directional estimate. One may equally start with a positive integer $u$ satisfying $1/u\le\rho_*$. The same bounds hold for **all** inputs meeting this threshold. In particular the tower height depends on neither $n$ nor $u$.

The main issue is repeated growth. The full set of possible rotations must be kept in the final average. Passing that full set into each new reference list, or using a new plane in series for every coordinate, would make the number of exponentiations variable. We give the sparse construction first, followed by the counts.

## 1. Uniform finite sampling

Let a probability on a finite set of integer vectors in dimension $d$ have $\ell^1$ lengths at most $B$. For rational $0<\beta<1$ there is a uniform empirical list, with repetitions, of length

$$
 D=\lceil64(B+1)/\beta\rceil,\qquad
 C(d,B,\beta)=\left\lceil 1024(1+dD)/\beta^2\right\rceil
\tag{D2}
$$

whose Fourier multiplier differs from the given one by at most $\beta$ on the entire frequency torus. The length is $C$, and $D$ is the side of the testing grid.

Indeed for independent draws, each real or imaginary average differs from its expectation by more than $\beta/4$ with probability at most $2\exp(-C\beta^2/128)$. For a real variable $Y\in[-1,1]$ use an independent copy $Y'$, Jensen and $\cosh(2t)\le e^{2t^2}$ to bound $\mathbb E e^{t(Y-\mathbb EY)}$ by $e^{2t^2}$. Apply Markov with $t=\pm\beta/16$. A union bound over both parts and $D^d$ tests gives probability below one. The difference of the two multipliers has Lipschitz bound $16B$ for sup distance. The grid therefore suffices. For algebraic probabilities the first successful list can be found by exact comparisons at roots of unity. Tensoring both measures with the same independent uniform cyclic tag preserves the operator bound. An estimate on the full torus works on every eventual cyclic word box and every action of that box.

**Line targets.** Use P1–P3, including the original margins $d_j,\rho=d_G,q,h$ and cap $H_*$. In this planar calculation $a,\delta,\rho$ are the local parameters of P2, distinct from the input coefficient, graph tolerance and $\rho_*$ in (D1). For $b$ normalised references the redundant list in P3 has length at most

$$
 X_0=2M^4 b(S+1)(2M^2)^S .
$$

Pad with zero entries. Every target $t$ of the line law $\tau$ has an integer expression in $1/L$ and the $X_0$ fractional parts $\{x\}$, with coefficient sum at most $4LQ(X_0+1)$. Indeed $t$ is the fractional part of $j/L+\sum n_x\{x\}$, and the integer to be subtracted is at most $1+QX_0$. The law itself is unchanged by this calculation. Apply (D2) to the coefficient vectors with the probabilities of P3. This gives a list of

$$
 t_0=C(X_0+1,4LQ(X_0+1),\rho/32)
\tag{D3}
$$

targets from the positive support. Its uniform law $\tau^\sharp$ approximates the original average on **every additive character** of the line to within $\rho/32$, since evaluation on the generators gives one point of the frequency torus. Thus the conclusion of (P5) holds with $\rho/16$ for the empirical list whenever its original hypothesis holds. No approximation of the physical target lengths takes place.

## 2. The finite probabilities on words

For ordinary integer words in $m$ coordinates use the product of $A$-step walks in each coordinate with one-step probabilities $1/8,3/4,1/8$ at $-1,0,1$, respectively. Tensor with the uniform tag of odd order $M$. Denote this ideal main law by $K^0$. Its ordinary support is in $[-A,A]^m$. On tag-invariant frequencies the multiplier is a product of the $A$-th powers of

$$
 w(x)=1-\tfrac12\sin^2(\pi x),\qquad
 0<w(x)\le1,\quad w(2x)\ge w(x)^4 .
\tag{D4}
$$

For the last inequality put $s=\sin^2(\pi x)$. The difference is $s^2/2+s^3/2-s^4/16\ge0$.

Write $D^0=[2]_*K^0$. Take a sparse ordinary sample for $K^0$ by (D2) and supply the exact tag, giving $K$. Write $D=[2]_*K$, and denote reflection of a probability by a check accent. Use the following probabilities for the cube directions, with $P_{\rm tag}$ the uniform tag at ordinary word zero.

$$
 J=(P_{\rm tag}+K*\check K+D*\check D)/3,\qquad
 J^0=(P_{\rm tag}+K^0*\check K^0+D^0*\check D^0)/3 .
\tag{D5}
$$

In operator norm $\|D-D^0\|\le\beta$ and $\|J-J^0\|\le4\beta/3$. The second inequality follows from $||z|^2-|z'|^2|\le2|z-z'|$ on the unit disk. Positivity is required of $J$ but not of the sampled $K$.

**Cube estimates.** The multiplier $j$ of $J$ vanishes on nontrivial tag frequencies and lies in $[1/3,1]$ on the rest. Thus $j(k+l)\ge j(k)j(l)/3$. The diagonal argument of (P12) gives the stronger right side $3^{-s}M_s(A)M_s(B)$, so (P12) holds unchanged. The positivity arguments (P10) and (P11) apply as written.

For the overlap calculation let $r=v-w'$ for independent $v,w'$ of law $K$, and let $\nu_r$ be the conditional law of $w'$ at any occurring difference. Its tag is uniform, independently of the ordinary component. For $b\in\{\pm1,\pm2\}$ the pushed-forward law of $br$ is bounded by $3J$. The conditional average at shift $bw'$ has squared norm operator bounded by $P_{\rm tag}\le3J$, since multiplication by $b$ preserves uniformity of the tag. In the proof of (P13) these two comparisons bound the average squared norm after dropping the root restriction by $9\mathcal Q_2(F_j)/\alpha$. Hence

$$
 |I|\le(9\mathcal Q_2(F_j)/\alpha)^{1/4}+d_b+\sqrt{d_{c'-b}} .
$$

This implies (P13), since $0\le\mathcal Q_2(F_j)/\alpha\le1$. For negative shifts the same exit estimates below apply by stationarity. The proof uses only the support bounds on $K$ and its exact tag in this step.

**Smoothing.** Let $H$ be a full product walk of length $T$ on an enlarged list, with the uniform tag. An ordinary unit shift changes this probability in sum norm by at most $8/\sqrt T$. In one coordinate the walk is symmetric unimodal, by convolution or directly by induction on successive differences. Its change under a unit translation is twice its peak. By Fourier integration of an integer polynomial the peak is

$$
 \int_{-1/2}^{1/2} w(x)^T\,dx
 \le\int_{-1/2}^{1/2}(1+2Tx^2)^{-1}\,dx
 \le 4/\sqrt T .
$$

Here $\sin(\pi |x|)\ge2|x|$, and the final bound follows by splitting at $1/\sqrt T$. Products, pushforward and telescoping give the bound for a shift of any specified length.

## 3. One box for a normalised query

For the moment fix an arbitrary normalised reference list $B'$ of length $b$ and the distinguished query $1$. Apply P2 separately for each of the $t_0$ targets. In particular the greedy packing in P7 will only need to cover directions belonging to a **single** target at a time. Upper bounds per target on the directions, recipes and gate occurrences are

$$
 P_*=(4J_0+1)(J_0+1),\quad
 R_*=(J_0+1)^2\big(P_*(4J_0+1)^4\big)^{J_0+1},\qquad
 G_*=G R_* .
$$

Use the second input of every gate and $1$ as the mixing list, padding with copies of $1$. All orders $0\le s\le S$ are included. For the following choices $N$ counts statistics for **one** target.

$$
 N=(S+1)(G_*+1),\qquad
 v=\frac{a h^2}{2^{24}N(S+1)^2},\qquad
 R=\lceil2/v\rceil,\qquad \beta=\frac v{16(S+1)} .
\tag{D6}
$$

The number $R$ of scales is independent of $b$. The energy will be an average over targets, so a single unsuccessful target will be allowed to lose its entire contribution.

**Construction at each of the $R$ scales.** Start at $m=1,A=128$ with generator $1$. Use $K,D,J$ from §2 of this note. Take

$$
 \ell=C(m,mA,\beta),\qquad U=M(1+2\ell^2).
$$

The sample for $K$ has $\ell$ ordinary words. The support of $J$ has at most $U$ words including tags, of ordinary sup norm at most $4A$. Include the fixed comparisons of P6.1 within each target and the comparisons (P17) for every main word and every gate for that target. The actual main words, including their tags, are known **before** these quotients are taken. The enlarged list can be padded by identities to

$$
 m'=m+t_0(2P_*^2+G_*M\ell).
$$

Keep the old generators first. Allow for one extra function in the binning below and set

$$
 L_*=1+t_0 N U^S,\quad
 L_{\rm word}=100(m'+1)(S+2)(A+1),\quad \xi=v^2/(32 L_*) .
$$

Use

$$
 T=\left\lceil(8L_{\rm word}/\xi)^2\right\rceil,\qquad
 c_i=C(m',m'T,\beta)
\tag{D7}
$$

at scale $i$. Let $H_i$ be the full smoothing walk with these $m',T$ and let $H_i^\sharp$ be its $c_i$-word approximation, with the exact tag. The full walk is used in the energy and the partition. The sparse approximation only enlarges the next reference list. For the next scale take one square root of every enlarged generator, and replace $(m,A)$ by $(m',T+4A)$.

As in P6.1 use one final ordinary word box with these last generators, odd side $P_0$ and the same tag. Embed an ordinary shift at scale $i$ by multiplying it by $2^{R+1-i}$, leaving its tag unchanged. If $m_f$ is the final generator count, take

$$
 L_{\max}=2^{R+1}\max_i\{L_{\rm word}(i)+m'_i T_i\},
 \quad P_0=2\lceil8(m_f+1)(L_{\max}+1)/v\rceil+1 .
\tag{D8}
$$

Here $T_i$ denotes the length in (D7). An ordinary root within $L_{\max}$ of any endpoint has probability at most $v$. Away from this set all required physical products of the shifts are exact. In particular a sum of at most $S$ cube words, a main shift or its double, and a comparison generator has length at most $L_{\rm word}$ before rescaling. All partial sums and the corresponding negative shifts are included. The sparse smoothing shifts have lengths at most $m'_i T_i$. They are covered by (D8) but need no bin invariance. This distinction prevents a circular definition of $T_i$.

**Energy.** The ideal operators on this final box obey

$$
 J^0_{i+1}\le J^0_i,\qquad
 D^0_{i+1}\le H_iD^0_i\le D^0_i .
\tag{D9}
$$

Write $k$ for a frequency in the next coordinates. On tag invariants, the old factors see doubled frequencies. The multiplier of $H_iD^0_i$ is the product of the $w(2k_j)^{T_i}$ on all enlarged coordinates and $w(4k_j)^{A_i}$ on the old ones. By (D4) this dominates the product of $w(2k_j)^{T_i+4A_i}$ on all coordinates, the next doubled walk. The identical comparison for the undoubled walk and squaring give the $J^0$ order. All these multipliers vanish off tag invariants.

As in P6.2 take a stationary source uniform on the box, with independent auxiliary variables. For each target and each of its $N$ statistics $(z,s)$, average $\langle G_{z,u},D_i^0G_{z,u}\rangle$ over the old directions of law $J_i^0$, where $G$ is the unmasked face of P5. Give all $t_0N$ statistics equal weight. The resulting energy decreases in $[0,1]$ by (D9), including the comparison to the scale $R+1$ at the final generators. At a drop of at most $1/R$ we claim

$$
 \mathbb E_{z,s,u}
 \|(1-H_i)D_iG_{z,u}\|_2^2
 \le 1/R+2\beta+(8/3)S\beta\le v .
\tag{D10}
$$

Here and below $u$ in the expectation denotes the tuple of directions, now of actual law $J_i$, and the statistic average includes the target.

Indeed replace $(1-H_i)D_i$ by $(1-H_i)D_i^0$ inside the squared norm at cost at most $2\beta$, using that both are contractions. The resulting squared operator is bounded in positive order by $D_i^0-D_{i+1}^0$, since for multipliers $0\le h,d\le1$ one has $(1-h)^2d^2\le d-hd$. Split this difference into **two** averages with final operators $D_i^0$ and $D_{i+1}^0$. In each replace one old direction at a time by the ideal law, at cost at most $4\beta/3$ per direction by (D5). With the other shifts fixed it is a quadratic form of a function bounded by one. Both final operators have probability kernels, which justifies this argument. The squared difference operator itself could have a signed kernel. Finally replace the ideal old directions in the subtracted term by $J^0_{i+1}$, decreasing that term. The resulting upper bound is the chosen energy drop. This proves (D10).

## 4. Sparse enlargement of the references

Let the initial planar list $\mathcal D$ have $d>0$ entries, all of length at least $c$. Use the identity for the empty list. Start at $B_0=\mathcal D$ and take

$$
 r_*=\lceil2^{20}/(a\rho)\rceil
$$

stages. At stage $j$ take an independent box as above for every $z_*\in\mathcal D$, with $B'=B_j/z_*$. In each of these boxes at every scale compute the physical multipliers $\sigma$ of the sparse smoothing words, including their tags. Put into $B_{j+1}$ the whole of $B_j$ and every $\sigma z$ with $z\in B_j$ from these lists. The full product of uniform box rotations over every stage and query is the returned sampler. The size recursions with padding are

$$
 b_0=d,\quad b_{j+1}=b_j\left(1+d M\sum_{i=1}^R c_i\right),
 \qquad \mathcal P_{\rm sp}(\eta,d)
        =\prod_{0\le j< r_*}(M P_{0,j}^{m_{f,j}})^d .
\tag{D11}
$$

The $c_i$ in a stage are computed from its current $b_j$. In particular the large product in (D11) does not enter the recursion for the $b_j$.

Fix any additive character on the algebraic plane. For each full product word evaluate the character after that product rotation, and write $\mathcal A_j$ for the event that its values on $B_j$ agree within strictly less than the planar tolerance $\delta$ turns with a single linear form of norm at most $H_*/c$. The events decrease. Select $j$ such that

$$
 \Delta=\Pr(\mathcal A_j)-\Pr(\mathcal A_{j+1})\le a\rho/2^{20}.
$$

Write $f=1_{\mathcal A_j}$. We show that the unnormalised mean of each initial character value on $\mathcal A_j^c$ has modulus below $a$.

Suppose it is at least $a$ for $z_*$. Work with its box at stage $j$, keeping all other words as auxiliary variables on the full source. In the notation of (P14) the normalised character is the current one evaluated on $z_* z$, so the tested value is $f_1$. Plane rotations commute, so a word shift acts by the stated physical multiplier on this character whenever it does not wrap. The ordinary band for the normalised character on $B'=B_j/z_*$ implies $\mathcal A_j$, by composing the form with division by $z_*$.

At every scale and every shift $w$ of $H_i^\sharp$, a root in $\mathcal A_{j+1}$ off the wrap set is sent into $\mathcal A_j$. Indeed the new values on $B_j$ are the old ones at $\sigma B_j$, and the approximating form can be precomposed with the rotation $\sigma$. Consequently

$$
 \|U_w f-f\|_2^2\le2(\Delta+v),\qquad
 \|H_i f-f\|_2\le\sqrt{2(\Delta+v)}+\beta .
\tag{D12}
$$

The first inequality uses equality of incoming and outgoing mass under a permutation. The second uses the convex combination and the operator approximation. This argument takes place on the unrestricted uniform source.

**Choosing the cell.** Use the scale of (D10). Make the partition of P6.3 by binning $H_iD_iG_{z,u}$ for all targets, statistics and direction tuples in the actual supports. Include $H_i f$ as the extra coordinate. There are at most $L_*$ coordinates. Every one is exactly tag invariant and varies by at most $\xi$ under all embedded shifts of the enlarged list at scale $i$ whose ordinary length **before** the embedding (D8) is at most $L_{\rm word}$, by (D7). Later generators need no such estimate. Bin with width $v$. With at least $\lceil32 L_*/v\rceil$ equally spaced offsets per bin the averaged probability of lying within $\xi$ of any boundary is at most $4L_*(\xi/v+v/(32L_*))\le v$. Choose offsets attaining this bound. Off this boundary set all the indicated shifts preserve the cell.

For conditional expectation $\Pi$ on this partition we have

$$
 \mathbb E_{z,s,u}\|D_iG_{z,u}-\Pi G_{z,u}\|_2^2\le64v .
\tag{D13}
$$

In fact $\|\Pi(G-D_iG)\|_2^2\le8v$ by the incoming and outgoing boundary estimate as in (P22), now with no omitted words. Also $\|(1-\Pi)H_iD_iG\|_2\le\sqrt2 v$. Decomposing the difference into these errors and $(1-\Pi)(1-H_i)D_iG$ gives (D13) by (D10).

Write $\alpha_C$ for the cell masses and $p_C=\Pr(\mathcal A_j\mid C)$. By best approximation using $\Pi H_i f$ and (D12),

$$
 V=\sum_C\alpha_C p_C(1-p_C)=\|(1-\Pi)f\|_2^2
   \le\left(\sqrt{2(\Delta+v)}+\beta+v\right)^2
   \le a\rho/1024 .
$$

For example $v\le a\rho/2^{24}$ and $\beta\le v$. On the union $B$ of cells with $p_C\le\rho/64$, the error in replacing $1_{\mathcal A_j^c}$ by $1_B$ is small. On these cells charge $p_C$ against $p_C(1-p_C)/(1-\rho/64)$ and on the others charge $1-p_C$ against $64p_C(1-p_C)/\rho$. The total sum norm error is at most $128V/\rho\le a/8$.

The unnormalised mean of $f_1$ on $B$ therefore has modulus at least $7a/8$. The cells there with conditional mean of modulus at least $a/2$ have total mass at least $3a/8$. Discard cells with conditional boundary or wrap probability above $h$, losing at most $2v/h$. Discard cells whose conditional average in (D13) exceeds $h^2/(8N)$, losing at most $512Nv/h^2$. By (D6) these losses leave a cell $C$. Its conditional band probability is at most $\rho/64$.

**Applying the gates.** For at least $7/8$ of the target list, every one of its $N$ statistics on this cell satisfies

$$
 \mathbb E_u
 \|D_i G_{z,u}-\mathbb E_{\mu_C} G_{z,u}\|_{L^2(\mu_C)}^2\le h^2 .
$$

Indeed each bad target contributes more than $h^2/N$ to the within-target average. This proves (P23) on the good targets by Cauchy–Schwarz. The common boundary and wrap estimates give (P24)–(P25) with the same bounds as before. The directions now have finite support entirely within the declared shifts. In particular all $d_l$ in (P13) for $|l|\le2$ are at most $2h$.

For each good target carry out the greedy assignment of P7 just on its own directions. The positive definite kernel at order one is the same for all targets. All its requested comparisons and every possible gate of that target were included. Equations (P26) and (P27) therefore give $M_S(t)\ge\rho$ on the good targets. On the others $M_S(t)\ge0$ by positivity. Thus $\mathbb E_{\tau^\sharp} M_S(t)\ge7\rho/8$.

For the opposite bound, remove the mask and expand the face into the product of $1-r(u_i)$ factors as at the end of P7. The cost is at most $6h$. The cell is exactly invariant under the tag. Each old direction has an independent uniform tag by (D5), including for the zero ordinary word. If the tag-suppressed root is in the band on $B^+$, every root tag puts it in the band on $B'$ and hence in $\mathcal A_j$. This costs at most $\rho/64$. Otherwise apply (P6) on the original redundant list and the empirical line bound of §1. The result is

$$
 \mathbb E_{\tau^\sharp}M_S(t)
 \le 6h+\rho/64+(S+2)/M+\rho/16<7\rho/8 .
$$

This contradiction proves the simultaneous discarded-mean bound. Keep the fitting forms on $\mathcal A_j$ at their original word masses. The error per initial vector is at most $a+2\pi\delta<\eta$. This is precisely (P1), including its common subprobability weights and list-independent frequency cap. The optional rational rounding in P8 still fits. The calculation does not discard different sets for different initial queries.

## 5. Two layers for the full sphere

Retain the good pairs, quadrature $S$ and all parameters in (9)–(11) of the main proof. In even dimension, split the coordinates into disjoint pairs $(1,2),(3,4),\ldots,(n-1,n)$. Apply §4 above separately on the projections of $Sw$ onto each of these planes, for all good pairs. All projected norms are at least $c$. The rotations on disjoint planes need only the original list of projections. Their lists can be computed independently. For a given character replace the corresponding factors by their mixtures from (P1). Multiplying the mixtures gives one mixture on the whole vector, with error at most the sum of their errors since each mass is at most one.

In odd dimension use the planes $(2,3),(4,5),\ldots,(n-1,n)$ in the first construction layer. In the second layer use $(1,2)$ on the projections of **all** $U_{23}Sw$ for the good pairs and every first-layer word on $(2,3)$. The first coordinate has not moved. Its magnitude is at least $c$, so (P1) applies again. The resulting product is

$$
 R=U_{12}U_{23}U_{45}\cdots U_{n-1,n}S .
$$

Average $U_{12}$ first, then $U_{23}$ as in §3.2 of the main proof. This replaces the second frequency twice. The other planes use disjoint coordinates. The final mixture is independent of the good pair, its total mass is at most one, and the ordinary frequency norm is at most $\sqrt n H$. The same exceptional-strip and Taylor estimates give (7). Only the **order of construction and averaging** of the two overlapping planes matters. No commutation of their matrices has been used.

For explicit counts, start at the quadrature word count $D_{\rm in}=\mathcal Q=2^{n-1}(D+1)^{n(n-1)/2}$. In one layer take $d=|W|D_{\rm in}$ as a common upper bound on the length of every plane list, padding shorter nonempty lists with duplicates or using the identity on an empty list. With $t$ planes in this layer set

$$
 D_{\rm out}=D_{\rm in}\,\mathcal P_{\rm sp}(\eta,d)^t .
\tag{D14}
$$

Use the result as $D_{\rm in}$ in the possible second layer. The final value replaces $D_{\max}$ in (U14). All test points and rotations remain algebraic. In particular the common-frequency theorem is obtained for arbitrary finite lists, before any bound on the geometry of a particular certificate is imposed.

## 6. Counting exponentiations

Use (U8) with tolerance $1/u$, $\epsilon=1/(32u)$ and $\eta=\epsilon/(8n)$ as before. We give a deliberately loose account. For positive thresholds we bound both their magnitudes and reciprocals. $x^{4096}\le 2^x$ for $x\ge65536$. Binary logarithms used for the comparisons below can equivalently be replaced by integer power comparisons.

To retain polynomial slack write $\mathcal T_j(b)=E_j(X^b)$. For $1\le b\le4000$ we have $\mathcal T_j(b)\le E_{j+1}(X)$. Two useful rules are

$$
 \mathcal T_j(b)^X\le\mathcal T_j(b+1)\quad(j\ge1),\qquad
 \mathcal T_j(b)^{\mathcal T_{j-1}(b)}\le\mathcal T_j(b+1)\quad(j\ge2).
\tag{D15}
$$

The first follows by induction starting with equality at $j=1$. For the second take a logarithm and use the first rule at $j-1$ with exponent two.

### 6.1. Before the planar lists

1. The grid parameters $p,T,N_{\rm grid}=pT$, reciprocals of $\epsilon,\eta,c=1/(4r)$ from (9), stencil up to $J_0,B,c_0^{-1},24B^4$ in P2 and the number $P_*$ in §3 fit $X^{341}$. For example the successive bounds on $\eta^{-1},a^{-1},a_0^{-1},\theta^{-1},J_0,B,100B^4$ are $X$ raised to $3,4,9,19,20,85,341$, respectively.
2. Put $y=X^{341}$. The factorial $D_0$ and lcm in P2 are bounded by $y^y$, $g\le3y^2$ there, and $N_0$ is at most four times the lcm. The remaining $B_1,w^{-1},G,S,4^g$ from P2 and $R_*,G_*,N$ from §3 fit $2^{y^{10}}\le\mathcal T_1(3500)$. Indeed $\log_2 R_*\le y^3$, $\log_2 B_1\le 10y^2$ and $\log_2 G\le y^4$.
3. With $y=\mathcal T_1(3500)$, put $a'=16\cdot32^S$, $c'=16S+40$. The recurrence in P2 gives $\rho=2^{-c'((a')^G-1)/(a'-1)}\theta^{(a')^G}$. Thus $\log_2(1/\rho)\le(c'+\log_2(1/\theta))(a')^G\le2^{y^4}$ and $\rho^{-1}\le\mathcal T_3(3501)$ by (D15). The intermediate margins are in $[\rho,1]$.
4. The reciprocals of $q,h,\delta'$ from P2–P3 and $v,\beta$ in (D6), as well as $M,H_0,L,Q$ from P3 and $r_*,R$ fit $\mathcal T_3(3502)$. They are bounded by $\mathcal T_3(3501)^{100}$ since $2^{S+30}\le\mathcal T_2(3501)$.
5. Put $y=\mathcal T_3(3502)$. The cap $H_*$ and coefficient $X_0/b=2M^4(S+1)(2M^2)^S$ fit $\mathcal T_3(3503)$, since their bases are at most $2y^2$ and $4S+20\le\mathcal T_2(3502)$. The frequency cap and degree in (9) fit $\mathcal T_3(3504)$ by fixed powers. For the quadrature use exponent at most $n^2$ to obtain $\mathcal Q\le\mathcal T_3(3505)$. With $|W|\le(2p+1)^n$ the product $|W|\mathcal Q$ fits $\mathcal T_3(3506)$. Separately $2^{R+1}\le\mathcal T_4(3503)$.

Start the first layer at $Z=\mathcal T_4(3510)$. This includes the preliminary sums in the P9 budget, bounding the sum over margin indices by their number times the largest reciprocal ceiling.

### 6.2. One layer

Suppose $Z\ge\mathcal T_4(3510)$ bounds the preliminary parameters and budgets, $D_{\rm in}$ and $|W|D_{\rm in}$. With $P=4096(S+1)$ allow one update $y\mapsto y^P$ at the start of a reference stage, one per scale, and one to close that stage. The bound $y$ starts at $Z$. At the start $X_0\le y^2$, $t_0\le y^{20}$ since

$$
 C(d,B,\beta)\le 2^{20}(d+1)(B+1)\beta^{-3}.
$$

The following bounds follow by substitution in (D6)–(D8). We leave room for the initial $t_0\le y^{20}$ even within the scale.

| Quantity at a scale | Upper bound |
| --- | --- |
| $\ell$, $U$ | $y^{10}$, $y^{22}$ |
| $m'$ | $y^{34}$ |
| $L_*$, $L_{\rm word}$ | $y^{24(S+1)}$, $y^{38}$ |
| $\xi^{-1}$ | $y^{28(S+1)}$ |
| $T$, $T+4A$ | $y^{136(S+1)}$, $y^{140(S+1)}$ |
| $c_i$ | $y^{210(S+1)}$ |
| $L_{\rm word}+m'T$ | $y^{176(S+1)}$ |

Include a running maximum for (D8), a running sum for $c_i$, and running sums of the integer parameters and ceilings as in P9. These fit the same update. At stage closure $2^{R+1}\le Z$ was already available, so $L_{\max}\le y^2$, $P_0\le y^8$, and $b_{j+1}\le y^5$. Count the final word products separately. In a plane there are at most $t=(R+2)r_*+2$ updates. Crucially this uses the parameters in (D6) and §4, independent of the input list length. Put

$$
 Y=Z^{P^t},\qquad
 P^t\le\mathcal T_4(3503).
\tag{D16}
$$

Indeed $R,r_*\le\mathcal T_3(3502)$ and $P\le\mathcal T_1(3501)$, so $t\log_2 P\le\mathcal T_3(3502)^6\le\mathcal T_3(3503)$. Thus $Y$ bounds the entire recurrence within a plane up to the final word products.

The product in (D11) is at most $2^{Y^6}$, since its binary logarithm is at most $dr_*(1+Y)\log_2 Y$. The full candidate sets before sampling, of sizes at most $LQ^{X_0}$ and $(2T+1)^{m'}$ or $(2A+1)^m$, fit this bound as well. Only the selected indices enter the coordinate descriptions. Each selected target has a tuple $j<L$, $0\le n_x<Q$ as in P3. Main words have ordinary coordinates of magnitude at most $A$ and smoothing words at most $T$. These exponent bounds are needed in addition to the sample counts.

For the P9 operation budget include all selected counts, lengths, reference counts, final word counts and positive parameter ceilings and reciprocal ceilings. Take a sum $B_{\rm op}$ of at least 65536. Its terms are bounded by $2^{Y^6}$, with at most $Y^{20}$ terms when summing over the loops up to stages, queries, scales, targets, recipes, gates and margin indices. The word products are recorded by their counts. Hence $B_{\rm op}\le2^{Y^7}$. The P9 allowance $B_{\rm op}^{100}\le 2^{Y^8}$ suffices. In detail, the stencil, directions and gates for a single target take fewer than $B_{\rm op}^{10}$ operations by P9. At each scale each sampled word uses at most $100(B_{\rm op}+1)^2$ operations by repeated multiplication. The tag loop, pair products, at most $m'$ comparisons and $m'$ square roots fit $B_{\rm op}^7$. Repetition over boxes, stages and scales, together with forming the new references and tabulating the final products, still fits $B_{\rm op}^{20}$. This is an operation count for describing the chosen algebraic coordinates. The empirical search may take much longer.

Finally multiply at most $n$ independent plane counts and $D_{\rm in}$ as in (D14). The product $|W|D_{\rm out}$ and the accumulated sums for all plane operations and list sizes are at most $2^{Y^{10}}$.

* At the first layer $Z=\mathcal T_4(3510)$. By (D16), $\log_2 Y=P^t\log_2 Z\le\mathcal T_4(3510)^2$. Thus $Y\le\mathcal T_5(3511)$, and the output bound is $\mathcal T_6(3512)$.
* For the possible second layer take $Z=\mathcal T_6(3512)$. The exponent in (D16) is unchanged and is at most $\mathcal T_5(3512)$. Thus $Y\le\mathcal T_6(3513)$ directly by (D15). The output bound is $\mathcal T_7(3514)$.

### 6.3. Heights and sizes

Take $j=7$ in general or $j=6$ for even $n$, when there is just one layer. With $z=\mathcal T_j(3514)$ the substitutions in §4 of the universal proof give $Y_{\rm main}\le z^4$ in (16), $I\le z^{400}$ and $H_{\rm quad}\le2^{z^{30}}$. The support size $N_{\rm grid}^{nD_{\max}}$ and the common edge denominator of (U14) fit $2^{z^{10}}\le\mathcal T_{j+1}(3515)\le E_{j+2}(X)$. Put $F=\mathcal T_j(3516)$. It bounds $I,d^{(0)}$ and $3+\log_2 H^{(0)}$ in (17).

Let $d_l=d^{(l)}$ and $V_l=3+\log_2 H^{(l)}$ in (17). Then

$$
 d_l=(I+2)^{2^l-1}d_0^{2^l},\qquad
 V_{l+1}=3+16d_{l+1}V_l\le17d_{l+1}V_l .
$$

Consequently $\log_2 d_I\le2^{2F}$ and $\log_2 V_I\le\log_2 V_0+I(5+\log_2 d_I)\le2^{3F}$. Degree and height are bounded by

$$
 2^{2^{2^{3F}}}\le\mathcal T_{j+3}(3517)\le E_{j+4}(X)\le B .
$$

The full induced graph on $\mathcal R_B^n$ contains the weighted support, and (U7) and (U13) exclude a proper colouring there. The count $[B(2B+1)^{B+1}]^n\le2^{B^4}\le E_{12}(X+1)$ and the isolating intervals (18) give the claimed bounds, since $E_{11}(X+1)\ge E_{11}(X)^4$ by induction from $E_2(X+1)=E_2(X)^2$. Adding vertices preserves the chromatic conclusion. The conflict estimate uses the original weighted edges.

All comparisons in the construction use finite words and exact algebraic calculations. The multiplier estimates use only finite averages and elementary real bounds with rational slack. The arithmetical interpretation of §6 of the main theorem applies without a hierarchy of sets indexed by dimension. In fact (D1) describes a graph by a fixed elementary bound even when the certificate itself is given by a much larger table.

**Application to the five-colour depth.** Under the two hypotheses of [the single-shell application](hadwiger-nelson-shell.md), take $L=T_{32}$ where $T_1=2$, $T_{i+1}=2^{T_i}$. In (B12) one has $q=\lceil(L-13)/2\rceil$ and $X=65568+2^{q-6}$, so $X+1<T_{33}$. Use $j=6$. The universal support then has fewer than $T_{41}$ vertices and coordinate degrees and heights below $T_{43}$. The simpler graph on all roots in (D1) has fewer than $T_{45}$ vertices. This uses the geometric exclusion and the numerical depth planning of that manuscript, with the transfer and its bounds supplied here. Neither finite graph is enumerated.
