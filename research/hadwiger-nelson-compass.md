# Unit-distance witnesses with straightedge and compass coordinates

**Research draft.** Every labelled Fourier obstruction of the [main theorem](hadwiger-nelson-quantitative.md) yields a finite witness whose points are constructible from one unit segment. This works even if the sites of the input certificate have arbitrary algebraic coordinates. The proof uses the [universal graph](hadwiger-nelson-universal.md) to remove those sites before building rotations. It modifies three parts of the [planar argument](hadwiger-nelson-planar.md) and its [sparse version](hadwiger-nelson-sparse.md), both based on Benjamin Przybocki’s finite rotation method.

* Recover a prescribed length by interpolation of shifted Chebyshev polynomials. The calculation uses only the two gates of P2, with no division of an angle by an arbitrary integer.
* Use nested groups of dyadic rotations. The doubled shifts now average on a smaller group. The next scale restores the lost factor of two.
* Round the normals of reflections to rational vectors **before** constructing any planar words. All character tests are performed on the resulting exact rotations.

For the qualitative planar five-colour result over constructible coordinates see [the earlier ruler-and-compass proof](https://github.com/decalion89/chromatic-number-of-the-plane/blob/main/notes/six_over_fields.md). It adapts the factor argument to a smaller field and uses compactness for a finite graph. The present construction starts from a gapped finite input and gives an instruction count in every dimension.

For shorter programs see §9 and (K14). The [dyadic grid refinement](hadwiger-nelson-slices.md) uses only two such coordinates and saves another exponential for odd dimensions. That section changes the length calculation and reuses the rest of the proof. Its graph uses only the dimension and the normalised gap.

## 1. The output

As in (D1), let $n,k\ge2$, let $g>0$ be the remaining objective gap in (2), and write $a$ for the unit coefficient. Define

$$
 E_0(x)=x,\qquad E_{s+1}(x)=2^{E_s(x)},\qquad
 u=\left\lceil\frac{ka}{(k-1)g}\right\rceil,\qquad X=65536+16n+u .
$$

Use the following instruction limit.

$$
 j=\begin{cases}5&n\ \text{even},\\6&n\ \text{odd},\end{cases}
 \qquad I=E_j(X^{3600}).
\tag{K1}
$$

Start with registers $0,1$. Append at most $I$ registers. An instruction applies $+,-,\times,/$ to two previous registers or takes the nonnegative square root of one previous register. Skip undefined computations. Let $\mathcal C_I$ consist of all values obtainable this way, with equality of real algebraic numbers. Each coordinate may use its own program.

**Theorem.** For every certificate (1)–(3), the induced unit-distance graph

$$
 V=\mathcal C_I^n,\qquad x\sim y\quad\Longleftrightarrow\quad
 \sum_{h=1}^n(x_h-y_h)^2=1
\tag{K2}
$$

has chromatic number greater than $k$. The following bounds hold.

| Quantity | Even $n$ | Odd $n$ |
| --- | --- | --- |
| Vertices | $E_7(X)$ | $E_8(X)$ |
| Degree of a coordinate | $E_7(X)$ | $E_8(X)$ |
| Integer polynomial height | $E_8(X)$ | $E_9(X)$ |
| Absolute numerator and denominator of isolating endpoints | $E_8(X)$ | $E_9(X)$ |

Every coordinate degree over $\mathbb Q$ is a power of two. The construction is uniform in $\mathsf{ACA}_0$. Any larger positive integer $u$ works as well. A minimal induced subgraph excluding this palette has chromatic number exactly $k+1$. Finding it is a bounded search. The size estimates allow no inference that this search is practical.

In (U8)–(U13) use tolerance $1/u$. It suffices to realise every coordinate in (U10), including the final sums, within the register bound, and to retain the same estimate (U9). Indeed their weighted support will lie in (K2). A proper colouring there would have weighted cost zero. By (U13) some periodic table would have unit conflict at most $3/(8u)$, contradicting (U7). The estimate in every direction holds for the weighted support with the original weights. Additional edges in (K2) are used only for the chromatic conclusion.

## 2. Interpolation in place of general roots

We work in P2 with its **local** $a,\delta,a_0,\theta,J_0,B,D_0,c_0,g,\gamma,\lambda,B_1,w$. These symbols, in particular $a,g,B$, differ from the data in §1 and the sphere parameters. Put $J=J_0$, $K=J^2+1$, $F=D_0=(24B^4)!$ and $L_b=\operatorname{bitlength}(B_1)$. The input of this step is a single target $w<t<3w$. Set

$$
 x=\frac{(t/\lambda)^2}{F},\qquad y_j=x+\frac{j}{2K},\qquad
 b_j=y_j+i\sqrt{1-y_j^2}\quad (0\le j<K).
\tag{K3}
$$

Here $0<y_j<1$ since $3w/\lambda<3/200$ by (P2). Everything in (K3) is constructible if $t$ is. The question is how to certify a lower bound on $M_S(t)$ from P7. A direct computation of $t$ from the data would say nothing about that bound. The permitted **length gates** are just

$$
 (A,B)\longmapsto |A-B|,\qquad (A,B)\longmapsto\sqrt{AB}.
$$

Use the directions $u_r b_j^k$ for $1\le r\le4J+1$, $0\le k\le J$ and all $j$ in (K3), where $u_r$ are the rational-basis columns of P2. The greedy positive definite argument of P7 assigns each direction to one of at most $J$ centres from this same list. For each assigned direction $p$ with centre $q$ the length $|p^2-q^2|$ is available. This means that its first-order mean is at least $\theta$. We carry out the following calculation for **every possible winning choice** before selecting a cell.

### 2.1. Two complex numbers at each shift

For each $j,k$ choose five columns with the same centre, and a basis of four among them by P2. For each $j$ two powers $k<l$ have the same chosen centre $q$. With $d_j=l-k$ the two basis calculations supply the scaled absolute real and imaginary coordinates of

$$
 z=b_j^k/q,\qquad z'=b_j^l/q,\qquad z'\bar z=b_j^{d_j}.
$$

For precision, in either basis the available values $2|\operatorname{Im}(u_r z)|$ or $2|\operatorname{Im}(u_r z')|$ have maximum $p\ge2c_0>4\lambda$. Signed integer sums with coefficient sum at most $B_1$ give $\lambda$ times each absolute coordinate, by the expressions for $\gamma,i\gamma$ in P2. Choose the signs from the actual algebraic data. Work modulo $p$ to add and double by absolute differences as in P2. Replace a residue equal to $p$ by zero. Reading the four coefficients in binary together, double the running residue and add at most four signed terms per bit. The final value is below $p$ and so is exact. This changes the cost from proportional to $B_1$ to proportional to $L_b$.

Write $T_d$ for the Chebyshev polynomial defined by $\operatorname{Re}(v^d)=T_d(\operatorname{Re} v)$ on the unit circle. From the two pairs of coordinates we can obtain the length

$$
 \lambda\sqrt{|\operatorname{Re}(z'\bar z)|}
    =\lambda\sqrt{|T_{d_j}(y_j)|}.
\tag{K4}
$$

Indeed take geometric means of the real-coordinate pair and the imaginary-coordinate pair. Call the results $A,B$. According to the signs we need $\sqrt{|A^2-B^2|}$ or $\sqrt{A^2+B^2}$. Use

$$
 D(A,B)=\sqrt{(A+B)|A-B|},\qquad
 C=\sqrt{2AB},\qquad
 \sqrt{A^2+B^2}=\sqrt{(A+B+C)(A+B-C)} .
$$

All ordinary sums are at most $4\lambda<p$ and take at most three differences, using $p$ as in P2. In particular $C$ is the geometric mean of $2A$ and $B$, and $C\le A+B$. Applying the same computation to $z\bar z$ supplies $\lambda$ itself.

### 2.2. A common exponent and an integer identity

Among the $K$ shifts at least $J+1$ have the same $d_j=d\in[1,J]$. Choose $d+1$ of them, with index set $A$. The coefficient of $Y^{d-1}$ in $T_d(x+Y/(2K))$ is $d x/K^{d-1}$. Indeed $T_d$ has leading coefficient $2^{d-1}$ and vanishing coefficient of degree $d-1$, also for $d=1$, by $T_{d+1}=2XT_d-T_{d-1}$. Lagrange interpolation at the distinct integers in $A$ gives

$$
 Fx=\sum_{j\in A} C_j T_d(y_j),\qquad
 C_j=-\frac{F K^{d-1}\sum_{i\in A\setminus\{j\}}i}
                  {d\prod_{i\in A\setminus\{j\}}(j-i)}.
\tag{K5}
$$

The absolute product in the denominator divides $j!(K-1-j)!$, hence divides $(K-1)!$. Also $J!(K-1)!$ divides $(J+K-1)!$ and thus divides $F$. Every $C_j$ is an integer. Its modulus is at most $FK^J\le F^2\le B_1$, since $F$ contains at least $J$ factors at least $K$ and $F\le2^g$.

For $0\le r\le1$ encode $r$ by $\lambda\sqrt r$. The operation $D$ above is absolute subtraction in this encoding. In particular $D(\lambda,Z)$ gives the complement. Only at the boundaries of modular operations replace an encoding of one by the encoding of zero. Intermediate complements such as $D(\lambda,0)=\lambda$ must retain their actual values. For inputs encoding $r,s\in[0,1)$, form $D(D(\lambda,Z_r),Z_s)$, which encodes $|1-r-s|$. Complement once more if $r+s<1$. This is addition modulo one using at most three applications of $D$. Negation uses a complement, with zero treated separately.

Use the signs of $C_j T_d(y_j)$ and (K4) to accumulate (K5) modulo one, again by binary doubling and addition. Since $0<Fx=(t/\lambda)^2<1$, its encoding is exactly $t$. In particular no reciprocal of an accumulated length, division by a factorial, angle extraction or numerical approximation is used **by the gates**.

### 2.3. Bounds and choice before the word experiment

Use the following per-target parameters in place of the ones in §3 of the sparse proof.

$$
\begin{aligned}
 P_*&=K(4J+1)(J+1),\\
 R_*&=J\left[KJ P_*(4J+1)^8\right]^{J+1},\\
 G&=256(J+2)(L_b+1),\qquad S=1+2G,\qquad G_*=GR_* .
\end{aligned}
\tag{K6}
$$

Here $P_*$ counts directions. For $R_*$ choose $d$ and, for each of $d+1$ indices, the shift $j$, lower power $k$, common centre and two ordered bases. The upper power is $k+d$. Discard invalid choices. No other part of the centre assignment enters the calculation. One may choose the first listed basis cap when a single cap is needed for sums. The binary calculations for four coordinates at a shift take at most $60L_b+24$ differences, including sign changes and zero. The rooted real product takes fewer than 32 more gates per shift and another 32 once for $\lambda$. A single encoded addition costs at most fifteen gates, including sums inside $D$. Thus at most $15(d+2)L_b+5(d+1)+2$ further gates suffice for (K5). These counts fit $G$ even with dummy steps. Signs and branches in each recipe are fixed by algebraic comparisons independently of the character.

Use the margins $d_0,\ldots,d_G,\rho,q,h$ of P2 with the new $G,S$. The proof of (P26)–(P27) will apply at every gate. Retention by (P11) pads the shorter calculations. Thus the order is the same for all targets. The new recipes use solely field operations, comparisons, integer choices and nonnegative square roots to generate the actual physical data. The older rooted-product tree of P2 is not used.

## 3. Nested dyadic tags

The odd tag in (D5) served two purposes. It spread a character on the line, and doubling acted as a permutation in the three-term estimate. We keep a fixed common subgroup for spreading, and use different subgroups in successive averages. This allows every physical tag to be a dyadic root of unity.

### 3.1. Choice of the groups

For P3 take $M$ the least power of two at least $1024(S+2)/\rho$. Use its group of roots $\mathcal U$ for **all** the descendants and chords, hence also for $B^+,X_0,H_*,H_0,L,Q$ in P3 and (D3). The arguments (P4)–(P6) need only distinct roots and the distance between them. In particular their bounds use this $M$. Compute $N,v,R,\beta$ as in (D6) using (K6). No parameter used so far depends on the full tag size.

In additive notation let

$$
 A_0\subset A_1\subset\cdots\subset A_{R+1},\qquad
 |A_i|=2^i M,\quad 2A_i=A_{i-1}\quad(i\ge1).
\tag{K7}
$$

Use the full cyclic group of size $M_f=2^{R+1}M$ on the final box, with its indicated subgroups. The physical map is the corresponding root of unity, and $A_0$ acts by $\mathcal U$. Write $P_i$ for uniform averaging over $A_i$ at ordinary shift zero, an orthogonal projection. Use the ordinary sparse walks of (D4)–(D8), with the following tags at scale $i$, $1\le i\le R$.

* The main law $K_i$ and its ideal version $K_i^0$ use the uniform tag on $A_i$. The smoothing laws $H_i,H_i^\sharp$ use the same subgroup.
* The doubles $D_i=[2]_*K_i,\ D_i^0=[2]_*K_i^0$ have uniform tag on $A_{i-1}$.
* Use the cube laws

$$
 J_i=(P_{i-1}+K_i*\check K_i+D_i*\check D_i)/3,\qquad
 J_i^0=(P_{i-1}+K_i^0*\check K_i^0+D_i^0*\check D_i^0)/3 .
\tag{K8}
$$

Define the ideal walks and (K8) at $R+1$ too. This is why the final group includes that scale. In counts of support and shifts use $M_f$ in place of $M$ throughout (D7), (D8), (D11) and the lines introducing them, including $U,m'$. In (D11) it suffices to include the actual smoothing tags, padding the reference count by copies. These changes leave (D2)–(D3) intact. The sparse empirical error in the operator norm is at most $\beta$ for a main or doubled walk and $4\beta/3$ for a cube law as before. The ordinary embedding in the final box is by $2^{R+1-i}$ while each tag embeds by inclusion. The tags thus never wrap incorrectly. Every main generator and the word comparisons (P17) are prepared for all the actual main words, including every permitted tag.

### 3.2. Positivity and the three-term estimate

In (K8), $j_i=\widehat J_i$ lies in $[1/3,1]$ on the frequencies trivial on $A_{i-1}$ and vanishes elsewhere. Those frequencies form a subgroup. Hence $j_i(s+t)\ge j_i(s)j_i(t)/3$. This proves the diagonal comparison used for (P12), including the stronger sparse version. The quadratic forms for (P10)–(P11) remain nonnegative.

In the overlap calculation take independent $v,w'$ of law $K_i$, put $r=v-w'$ and condition on $r$. The ordinary conditional law of $w'$ can be arbitrary. Its tag is independent uniform on $A_i$. For $b=\pm1,\pm2$, the tag of $bw'$ is therefore uniform on $A_i$ or $A_{i-1}$. Its squared averaging operator (adjoint times operator) is bounded in positive order by $P_{i-1}\le3J_i$. The law of $br$ is bounded **pointwise** by $3J_i$, since it is one of the two convolutions in (K8). These are exactly the two comparisons in the sparse proof of (P13). No inverse for doubling on the full tag group is assumed.

### 3.3. Energy and the selected cell

For the ideal operators the inequalities

$$
 J_{i+1}^0\le J_i^0,\qquad
 D_{i+1}^0\le H_iD_i^0\le D_i^0
\tag{K9}
$$

hold on the final box. On the ordinary factors these are the inequalities proved in (D9). On the tags the three summands of $J_i^0$ have projections $P_{i-1},P_i,P_{i-1}$, respectively. All decrease at the next scale. For the middle product in (K9), $P_iP_{i-1}=P_i$, precisely the projection for $D_{i+1}^0$. This equality makes smoothing by $A_i$ possible although $D_i$ averages only on $A_{i-1}$.

The proof of (D10) thus applies, including the replacement of old directions separately in the two nonnegative final averages. The reference enlargement includes the actual smoothing shifts at every scale, so (D12) holds. At the selected scale the binned functions $H_iD_iG_{z,u}$ and $H_i1_{\mathcal A_j}$ are invariant under **all of $A_i$**. The variation and wrap estimates for ordinary shifts are unchanged. All main shifts, their doubles, the cube directions and the comparison shifts have tags in $A_i$. The boundary argument for (D13), the choice of one cell and the estimates (P23)–(P27) follow with the very same constants. In particular the exit estimate for a single main shift is available even though the doubled walk has a smaller tag group.

Apply §2 on the selected cell separately for each of the good targets. As in §4 of the sparse proof they occupy at least $7/8$ of the empirical list. Positivity on the remaining targets gives a lower bound $7\rho/8$ for the empirical mean of $M_S(t)$.

For the upper bound expand the unmasked face as at the end of P7, paying at most $6h$ in total. Under the cell law the root is invariant under translations by $A_i$. Each independent direction has tag law invariant under $A_{i-1}$, also conditionally on its ordinary component, by (K8). Freeze the ordinary data, the auxiliary variables and the cosets of **all** these tags modulo $A_0$. The residual tags are independent uniform on $A_0$. Absorb each direction coset representative into the corresponding multiplier $r_l$ of (P6), and absorb the root representative into the frozen character.

If the latter character lies in the band on $B^+$, then every residual root tag places the actual character in the band on $B'$, implying $\mathcal A_j$. Thus this case has conditional mass on the selected cell at most $\rho/64$. For the rest apply (P6) to $A_0$ and the empirical line estimate after (D3). The upper bound is

$$
 6h+\rho/64+(S+2)/M+\rho/16<7\rho/8 .
$$

The contradiction proves (P1) with the new cap. In particular the mixture is still common to the entire prescribed list. The physical operations on the tags use only half angles from a full turn, with quadrants fixed by the dyadic index. The odd ordinary box side $P_0$ indexes integer exponents of the physical generators. Its primitive roots of unity occur only in the auxiliary Fourier proof. Likewise roots used to search the frequency grid of (D2) enter no coordinate. One can even round that grid side $D$ up to the next power of two since $4(2D)^d\exp(-8(1+dD))<1$ in that union bound. All other scale roots are square roots of unit complex numbers and use ordinary real square roots too.

## 4. A rational spherical sample

We only need the universal list (U8), for which $m=1/2$ and the upper length bound is $B=2$. Take $\epsilon=1/(32u)$ and use (9) with the new $H_*$. Keep $r,c,\eta,H,T,D$ as written there. The exact quadrature of §3.1 of the main proof is used as an auxiliary distribution. Replace each rotation in its support by a nearby rational rotation as follows.

In dimension two as well, the rotation with columns $v$ and its positive quarter turn equals $Q_v$ of §3.1. In each factor $Q_v$ round the coordinates of the **unit normal**

$$
 z=\frac{e_1-v}{|e_1-v|},\qquad
 L_0=\left\lceil\frac{2^{12}Bn^2(T+1)}{c\epsilon}\right\rceil,
 \qquad b_l=\lfloor L_0 z_l\rfloor .
\tag{K10}
$$

The nodes are internal, so the normal exists. Now $|b_l|\le L_0$, $|b/L_0-z|\le n/L_0<1/2$ and $|b/|b|-z|\le2n/L_0$. Replace the reflection by $I-2bb^t/(b^tb)$ and retain the sign flip. This is exactly rational orthogonal and the product is a rotation. Its operator norm difference from the original factor is at most $8n/L_0$ by expanding the two outer products. By telescoping, for the new product $\widetilde S$,

$$
 |(\widetilde S-S)w|\le 8Bn^2/L_0\le c\epsilon/(512(T+1)).
\tag{K11}
$$

Use the original probabilities on the indices. The bound in (10) for **ordinary** frequencies of norm at most $T$ costs at most $\epsilon/64$ extra by (K11). Declare a pair good when all coordinates of $\widetilde S w$ have modulus at least $c$. Failure implies some original coordinate has modulus below $2c=m/r$. In (11) the old test $(1-x^2)^r$ on that strip is at least $(1-1/r^2)^r\ge1-1/r\ge1/2$. The same bound $2n\sqrt{n/(n+2r)}<\epsilon/32$ applies by (9).

Now construct the planar lists using $\widetilde S$ from the outset, with the one or two layers of (D14). In three dimensions the $23$ words are constructed first. The $12$ list tests the projections of every $U_{23}\widetilde S w$ at the good pairs. Average in the opposite order. The first coordinate is unchanged by $U_{23}$, which supplies the length bound in this second list. The resulting error in (7) before rounding the probabilities is at most

$$
 (n-1)\eta+2\epsilon/32+\epsilon/8+\epsilon/64<\epsilon .
$$

The final rounding in (U8)–(U9) still fits. Crucially no discontinuous character was evaluated approximately. The change of quadrature was estimated only on ordinary frequencies and on the exceptional coordinate strips. It precedes every word comparison. Thus all lists in the proof of (U9) now start with rational vectors and use constructible rotations.

## 5. Counting instructions

We give the details of how the smaller gate count changes §6 of the sparse proof. Use $\mathcal T_l(b)=E_l(X^b)$ and the two elementary rules (D15). The extra level in passing from $\mathcal T_l(b)$ to $E_{l+1}(X)$ is allowed since $X^{4096}\le2^X$.

### 5.1. Before the planar lists

Set $y=X^{341}$. The bounds of §6.1, item 1 of the sparse proof through $J\le X^{20}$, $B\le X^{85}$ and $24B^4\le y$ still hold. In particular $K\le X^{41}$, $P_*\le y$, $F\le y^y$, $g\le3y^2$ in (P2), and $L_b\le10y^2+2$. Thus

$$
 G\le y^3,\qquad S\le y^4,\qquad
 \log_2 R_*\le y^2,\qquad N\le 2^{2y^2}.
$$

For the recipe bound use $\log_2 R_*\le\log_2 J+(J+1)\log_2(KJ P_*(4J+1)^8)$. The margins from P2 are

$$
 \rho=2^{-c'((a')^G-1)/(a'-1)}\theta^{(a')^G},
 \qquad a'=16\cdot32^S,\qquad c'=16S+40 .
$$

Since $G\log_2 a'\le 6y^7$, we have $\log_2(1/\rho)\le 2^{y^8}$ and $\rho^{-1}\le\mathcal T_2(3500)$. This is the level saved by the shorter gate calculation. The remaining preliminary bounds are as follows.

| Quantities | Upper bound |
| --- | --- |
| $M,H_0,Q,L$, reciprocal thresholds of P2–P3 and (D6), $r_*,R$ | $\mathcal T_2(3501)$ |
| $H_*$ and $X_0/b=2M^4(S+1)(2M^2)^S$ | $\mathcal T_2(3502)$ |
| $H,T,D$ of (9), $L_0$ of (K10) | $\mathcal T_2(3504)$ |
| $\mathcal Q=2^{n-1}(D+1)^{n(n-1)/2}$ and $\lvert W\rvert\mathcal Q$ | $\mathcal T_2(3506)$ |
| $M_f$, $2^{R+1}$ | $\mathcal T_3(3503)$ |

For the first row, $w^{-1}=100\cdot4^g$ and $2^{S+30}$ fit $\mathcal T_1(3500)$. The new $M$ is less than twice its threshold. The formulas in the row cost at most the hundredth power of $\mathcal T_2(3500)$. The second row raises bases at most $2\mathcal T_2(3501)^2$ to exponents at most $4S+20$ and uses (D15). The third uses fixed powers. The fourth uses $|W|\le(2p+1)^n$ and exponents at most $n^2$ for the quadrature. The last is (K7).

### 5.2. One or two layers

Start at $Z=\mathcal T_3(3510)$. Use the layer calculation in §6.2 of the sparse proof. We specify the substitutions to make the dependence on the tag count and the number of shifts explicit. Use $M$ for the line list (D3), $M_f$ for the ordinary word calculations with tags, and (K6) for the per-target counts. All are initially bounded by $Z$, as are $|W|D_{\rm in}$, the largest input integers in the recipes and the preliminary budgets. Use

$$
 P=4096(S+1),\qquad t=(R+2)r_*+2,\qquad Y=Z^{P^t}.
$$

The update $z\mapsto z^P$ there still applies. Indeed $t_0\le z^{20}$ at stage entry, $U\le z^{22}$, $m'\le z^{34}$, $T+4A\le z^{140(S+1)}$ and $c_i\le z^{210(S+1)}$ at each scale by the same table. These estimates only require $M_f\le z$ for support counts. The tag now changes with the scale but each subgroup element uses an index below $M_f$, and no group of larger order is needed. The factor $2^{R+1}$ in (D8) was included at entry. In particular the stage closure $b_{j+1}\le z^5$ uses the sparse reference rule, without the full word product. Since $P\le\mathcal T_1(3501)$ and $R,r_*\le\mathcal T_2(3501)$,

$$
 t\log_2 P\le\mathcal T_2(3501)^6\le\mathcal T_2(3502),
 \qquad P^t\le\mathcal T_3(3503).
$$

The operations to form the physical words obey the same allowance $2^{Y^{10}}$ for the layer. To see this directly, the product count (D11) is at most $2^{Y^6}$ by the logarithm bound there. In each target the directions use powers at most $J$, and there are at most $R_*$ recipes of at most $G$ gates. For each gate the coordinate of its output takes at most ten real operations given its inputs. Integer signs and choices can be fixed in advance. Each tag of order dividing $M_f$ can be produced with at most $100(M_f+1)^2$ operations by half angles and multiplication. These bounds fit the per-target and per-word polynomial allowances in §6.2. As there, the sum of the numerical bounds and counts used at all stages fits $2^{Y^7}$ and its hundredth power fits $2^{Y^8}$. Multiplying the rotation counts for at most $n$ planes and accounting for the input lists fits $2^{Y^{10}}$. The estimate counts descriptions of the selected words. An exhaustive search for sparse empirical samples need not run in that many steps.

At the first layer $\log_2 Y\le\mathcal T_3(3510)^2$, so $Y\le\mathcal T_4(3511)$ and the output bound is $\mathcal T_5(3512)$. For the possible second layer start at $Z=\mathcal T_5(3512)$ and reuse the same exponent $P^t\le\mathcal T_4(3512)$. Now (D15) gives $Y\le\mathcal T_5(3513)$ and output bound $\mathcal T_6(3514)$. These counts give the index $j$ of (K1).

### 5.3. Removing auxiliary instructions

Let $z=\mathcal T_j(3514)$. Use the substitutions of §4 of the universal proof together with the new layer counts and operation allowances of §5.2 here in place of the full-box plane counts and $\mathcal L$ in (16). Then (16) has $Y_{\rm main}\le z^4$. Its budget $z^{400}$ covers all the word and matrix operations for one coordinate, initially treating integer literals and integer parts as single instructions. In this calculation the spherical quadrature matrices are the rational matrices in (K10), each built with at most $100 n^5$ operations using integers bounded by $L_0$. Selecting these integers can use the original algebraic quadrature off line. No node of that quadrature occurs in the output programs.

Here is why no arbitrarily large integer part has to be inserted. In each plane all initial projections have length in $[c,2]$, and the reference enlargement only rotates them. After normalization their lengths are at most $2/c$. The descendants in P3 have length at most $2M^S/c$. The chord vectors have lengths at most two and the determinant has magnitude at least $M^{-3}$. Thus each real entry on the line list has modulus at most $4M^{S+3}/c$. Integer parts for these entries and their sums in P3 or (D3) are bounded by

$$
 2+4(QX_0+1)M^{S+3}/c\le z^{10}.
$$

Here $M^{S+3}\le H_*$, $Q$ is the line parameter and $X_0$ includes the current reference count. Other input integers, such as indices, factors of $F$, exponents and the coefficients of (K5), fit the same bound. The choices of signs, comparisons and indices simply select which instructions to write. Half angles use real arithmetic and square roots, and the integer parts can be written as integer literals. Produce each literal of magnitude at most $z^{10}$ from $0,1$ by binary doubling and signed addition with at most $100z$ instructions. The resulting length is below $z^{500}\le\mathcal T_j(3600)=I$ by (D15).

This proves the support inclusion used in §1. In particular one need never solve a recognition problem for arbitrary constructible numbers. The specified graph uses programs of bounded length and exact equality.

## 6. Degree, height and enumeration

For (K2) pad programs by unneeded instructions and select any final output register. With $I+2$ available indices there are at most $5(I+2)^2$ instructions per line. Including the choice of register, the number of points is at most

$$
 \left((I+2)[5(I+2)^2]^I\right)^n\le2^{I^4}.
\tag{K12}
$$

Adjoin successive square roots in one program. The resulting field has degree a power of two at most $D_*=2^I$. Every coordinate degree divides this power. The following elementary height calculation uses the degree of the field of the **whole program**, avoiding a loss from treating the two operands of every instruction as independent.

Maintain a bound $Y\ge2$ such that each value $x$ so far has a positive integer denominator $b\le Y$, with $bx$ an algebraic integer and $|\sigma(bx)|\le Y$ at every embedding of the field so far. Start with $Y=2$. Extension of the field preserves the previous estimates.

* Addition, subtraction and multiplication use the product denominator and bound $2Y^2$.
* For the square root, $(b\sqrt x)^2=b(bx)$ is integral and has all conjugates of modulus at most $Y^2$. Thus $b\sqrt x$ is integral and has conjugates bounded by $Y$.
* To invert a nonzero $x$ in a field of degree $d$, use denominator $|N(bx)|$ where $N$ is the field norm. The product of the other $d-1$ conjugate values of $bx$, with multiplicity, equals $N(bx)/(bx)$ and is integral. At each embedding the same estimate gives numerator bound $bY^{d-1}\le Y^d$ for the reciprocal. Multiplication now gives division.

Hence $Y\mapsto (2Y)^{2D_*+2}$ works at every instruction. After $I$ steps $\log_2(2Y)\le2(2D_*+3)^I\le2^{I^3}$. The product of $bZ-\sigma(bx)$ over the embeddings is a nonzero integer polynomial of degree at most $D_*$ and coefficient sum at most $(2Y)^{D_*}\le 2^{2^{I^4}}$. With these two bounds the discriminant argument (18) gives dyadic isolating intervals of denominator $2^{J'}$ where

$$
 J'=10+4D_*^2\left\lceil\log_2\left(4(2^{2^{I^4}}+1)\right)\right\rceil
       \le 2^{I^5}.
$$

Both numerator magnitude and denominator fit $2^{2^{I^6}}$. The bounds in §1 now follow from $I^6\le\mathcal T_j(3601)$ and $\mathcal T_l(3601)\le E_{l+1}(X)$.

Every enumeration in (K1)–(K2) is finite. For example evaluate the registers by integer polynomial operations and isolating intervals as in (17)–(18). Check the domain of a division or square root before using it. The [distance test](hadwiger-nelson-root-grid.md) applies once root descriptions have been obtained. Alternatively evaluate a difference or the squared-distance test in a shared quadratic tower, retaining the actual ordered embedding. Each of these is arithmetic on finite codes. Real approximations in the proof have the same fixed types as in §6 of the main theorem. The increasing groups in (K7) are finite lists, not a new comprehension at each scale.

## 7. Transfer of an arbitrary finite obstruction

Write $\mathcal C=\bigcup_I\mathcal C_I$. Even an input consisting just of a finite unit-distance graph on real points, with no height data, admits a quantitative change of coordinates in the following sense.

**Corollary.** Suppose $G$ has $m>0$ unit edges in $\mathbb R^n$ and no proper $k$-colouring. Take $u=m$ in (K1). The graph (K2) has no proper $k$-colouring. This makes no claim that $G$ itself embeds in $\mathcal C^n$.

Indeed every assignment has at least one agreeing edge. If the sites are algebraic this gives (1)–(3) immediately. Use one local table with $A=m/k-1$, put $(k-1)/(2k)$ in each oriented edge entry of $S$ and zero elsewhere, and use $a=(k-1)m/k,z=0$. Then $F(t)=0$ identically, $g=1$ and the normalised gap is $1/m$.

For arbitrary real sites, take a periodic grid colouring $f$ and translate a rotated copy of $G$ by a uniform shift in the period. For each rotation the sum of the $m$ directional agreement probabilities is at least one. Averaging over rotations gives $m\mu(f)\ge1$. This last average needs only the finite calculation of (U3)–(U5). Approximate the directional correlation uniformly by its finite Fourier sum. Use the moment quadrature (10) with degree high enough for that finite list, once for all edges. Each displacement has length one, so the averaged contribution of each edge is within a common error tending to zero of $\mu(f)$. The calculation works also for Cauchy names of real unit vectors. The graph of §1 with $u=m$ now excludes a proper colouring by (U13).

In particular, classically

$$
 \chi(\mathcal C^n)=\chi(\mathbb R^n)=\chi_{\mathrm m}(\mathbb R^n)
 \quad(n\ge2).
\tag{K13}
$$

For the first equality take a finite obstruction by graph compactness and apply the corollary. For the second use the [finite search and cover proof](hadwiger-nelson-search.md), §§1–5. A successful test gives a finite obstruction on constructible points. If there is none, the disjoint independent Borel cover misses only a null set, and the classical compactness argument there completes it. These appeals to uncountable compactness are separate from the finite arithmetic statement. For the ordinary and measurable equality compare [Bass, result 2](https://github.com/outsidetext/euclidean-chromatic-transfer).

### Applications

* Given a Fourier obstruction (1)–(3) to a measurable $k$-colouring of $\mathbb R^n$, even the unit graph on the constructible points of $\mathbb R^n$ has no $k$-colouring. All that is used of the obstruction is the finite certificate. For the quantitative [three-dimensional seven-colour test](hadwiger-nelson-eight.md), combine (E1)–(E2) and (U18)–(U19) with (K1).
* In the conditional planar application (B12) take $u=2^{q-6}$. If the geometric exclusion and depth planning in [the shell argument](hadwiger-nelson-shell.md) give $L=T_{32}$, then $X<T_{33}$ for $T_1=2$, $T_{s+1}=2^{T_s}$. Formula (K2) gives fewer than $T_{40}$ constructible vertices and degree below $T_{40}$, with heights and isolating endpoints below $T_{41}$. It does not require enumerating the shell. This numerical instantiation retains both external hypotheses.
* The argument also applies to (U13) for a given rational tolerance, independent of the palette. Thus its periodic conflict bounds can be approximated by a weighted graph on constructible points. The rational rotations used in the Cartesian-power argument of §5 of the universal proof preserve constructibility.

## 8. Running the construction

Run the [compass checker](../scripts/hn_compass.py) from the repository with Python 3.9 or later. It first performs all checks of the [radial program](hadwiger-nelson-compiler.md). Without a point program the result is the entire graph specification (K1)–(K2) and the verified arithmetic of the input. For example the [six-colour input in dimension three](hn-radial/sphere3.json) yields $X=68728,j=6$, so its [graph](hn-compass/sphere3-graph.json) has at most $E_8(68728)$ vertices. The non-colourability guarantee for the large graph is the paper theorem.

```console
cd research/hn-radial
python3 ../../scripts/hn_compass.py sphere3.json
python3 ../../scripts/hn_compass.py sphere3.json --replay ../hn-compass/sphere3-graph.json
python3 ../../scripts/hn_compass.py spatial4.json --program ../hn-compass/bipyramid.json --test-nodes 1000
python3 ../../scripts/test_hn_compass.py -v
```

An optional program file has fields `operations` and `vertices`. Number the initial values $0,1$ by indices 0 and 1. Each operation appends one register. For example `[["+",1,1],["sqrt",2]]` appends $2,\sqrt2$ at indices 2 and 3. The other binary instructions are `"-"`, `"*"` and `"/"`. Vertex rows are lists of register indices. This file uses a single program for the whole subset. A successful check gives a short description for each of its coordinates. The optional node limit starts a symmetry-reduced colouring search on just that subset. An exhausted limit stops the check. The [point examples](hadwiger-nelson-root-grid.md) give a second way to verify the edge sets using polynomials.

| Radial input | Program | Instructions | Vertices | Edges | Result with subset |
| --- | --- | ---: | ---: | ---: | --- |
| [Plane](hn-radial/plane2.json) | [Spindle](hn-compass/spindle.json) | 31 | 7 | 11 | [Excludes 3](hn-compass/plane2-graph.json) |
| [Three-space](hn-radial/spatial4.json) | [Bipyramids](hn-compass/bipyramid.json) | 38 | 9 | 19 | [Excludes 4](hn-compass/spatial4-graph.json) |
| [Four-space](hn-radial/sphere4.json) | [Octahedra](hn-compass/fourteen.json) | 18 | 14 | 57 | [Excludes 6](hn-compass/sphere4-graph.json) |

The programs use explicit geometric examples. To regenerate a row use its raw input and program with `--test-nodes 1000`. Add `--output file.json` to save a result or `--replay file.json` for exact comparison.

**Exact evaluation.** Store a value formally as $a+b\sqrt r$ over earlier registers with $r>0$ in the indicated real embedding. If the two summands have opposite signs, the sign of their sum is the sign of $a$ times that of $a^2-rb^2$. Otherwise the answer is immediate. This recurses only to earlier roots. For inversion of a nonzero sum, rationalise when $a^2-rb^2$ is nonzero. When that expression vanishes, the other factor is zero, so the sum equals $2a$ and we invert this earlier value. This last case matters for dependent roots. The formal presentation need not be a field basis. All distances, coincidences and domains of the operations are decided by this signed arithmetic.

The [tests](../scripts/test_hn_compass.py) exercise dependent generators, invalid programs, interpolation on 9,780 sets of indices, 1,024 encoded additions, tag projections, the saved outputs and agreement of the two graph evaluators. They check finite instances of the proof identities.

## 9. A smaller bound by parallel evaluation

The proof above charges every arithmetic operation against the precision of a character average. Equations (P26)–(P27) allow all operations with the same input order to share the same precision. This gives a smaller graph. We give the calculation because the number of possible preparations still has to enter the energy argument.

**Theorem.** With $X$ and $j$ from §1 set

$$
 \ell=\lceil\log_2 X\rceil,\qquad Y=2^{56}\ell^2,\qquad I=E_j(Y-1).
\tag{K14}
$$

Use this $I$ in (K2). The conclusion of §1 and the corollary of §7 hold. The number of vertices and each coordinate degree are at most $E_{j+1}(Y)$. Polynomial heights and isolating endpoint numerators and denominators are at most $E_{j+2}(Y)$. Thus the vertex bound has six exponentials for even $n$ and seven for odd $n$, with the same argument $Y$ for both. The elementary inequality $Y<X^{3600}$ for $X\ge65536$ also gives strict improvement of the permitted program length.

### 9.1. A common scale without large coefficients at the input gates

Return to P2 and §2. Keep $J=J_0,K=J^2+1,B,c_0$, and write $A=24B^4,F=A!$. Here $A$ denotes an integer. Write $H$ for a set of interpolation indices. Replace the local parameters of (P2) by

$$
 g'=\lceil\log_2(32 A/c_0)\rceil,\quad
 w=4^{-g'}/100,\quad
 \lambda_D=2D(\sqrt2-1)^{g'}\quad (1\le D\le A).
\tag{K15}
$$

At any chosen basis take $D$ to be the absolute determinant of its four integer numerator columns in P2. Cramer's rule for this **one** basis needs just $D$ to clear denominators. Consequently the binary calculation of §2.1 gives both scaled absolute coordinates with scale $\lambda_D$ and coefficient sum at most $100B^4 A 3^{g'}$. Indeed the coefficients of the expansion of $(\sqrt2-1)^{g'}$ in the rational basis have absolute sum at most $3^{g'}$. By the bounds in §5.1,

$$
 A,c_0^{-1}\le2^{341\ell},\qquad g'\le683\ell,\qquad
 100B^4 A3^{g'}<2^{5000\ell}.
$$

For every such basis its high cap is $p\ge 2c_0>8\lambda_A$, and $3w/\lambda_D<3/200$. Getting the coordinates takes at most $2^{20}\ell$ gates per basis by the binary calculation in §2.3. The factorial $F$ is still used for interpolation. Its size has no part in the binary calculation at these input gates.

### 9.2. Choice of the directions

Let $e=512\ell$ and $N_0=2^e$. For a target $w<t<3w$ first list the $4J+1$ unmodified directions $u_r$. For **each** possible $D_*\in[1,A]$ include the directions of §2 with

$$
 \lambda_*=\lambda_{D_*},\qquad
 x=\frac{(t/\lambda_*)^{N_0}}{F^3},\qquad
 y_i=x+\frac{i}{2K},\qquad b_i=y_i+i_{\mathbb C}\sqrt{1-y_i^2}
 \quad (0\le i<K)
\tag{K16}
$$

where $i_{\mathbb C}$ is the imaginary unit. All the new lengths and directions are constructible and $0<y_i<1$.

Apply the greedy assignment of P7 to the combined list for this target. Five unmodified directions have the same centre. A basis amongst them determines $D_*$, and the calculation with $z\bar z$ in §2.1 supplies $\lambda_*$ itself. Use just the corresponding family from (K16). At each shift find two powers with a common centre as in §2.1. As in §2.2 there are $d+1$ shifts $i\in H$ with the same difference $d$. At each such shift write $D_i,D'_i$ for the two basis determinants, $z_i,z'_i$ for the two quotients by the common centre. We have the four scaled absolute coordinates, the two scales possibly different. Use (K5) for $H$. Now

$$
 \begin{aligned}
 B_i&=\frac{F^2D_*^2}{D_iD'_i}C_i\in\mathbb Z,\\
 \lambda_*^{N_0-2}\sum_{i\in H} B_i\lambda_{D_i}\lambda_{D'_i}
         \operatorname{Re}(z'_i\bar z_i)
   &=\lambda_*^{N_0} F^2\sum_{i\in H} C_i T_d(y_i)
     =\lambda_*^{N_0} F^3 x=t^{N_0}.
 \end{aligned}
\tag{K17}
$$

Indeed each determinant divides $F$ and the scales in (K15) are exactly proportional to the determinants. Since $|C_i|\le F^2$, we have $|B_i|\le F^5$. The bit length of each coefficient is at most $1+5A\log_2 A<2^{350\ell}<N_0/4$.

### 9.3. Recovering the length with the two gates

For each nonzero bit $2^b$ of $|B_i|$ use two products, one for the real components and one for the imaginary components in (K17). For each product form a balanced tree of geometric means with $N_0$ leaves as follows.

* Use the two scaled absolute components at $i$.
* Use $b$ copies of $2\lambda_*$, obtained by adding under the high cap.
* Fill the remaining leaves with $\lambda_*$.

The $N_0$-th power of its output is exactly the magnitude of that contribution to (K17). Signs, including the sign of the coefficient, are fixed by the algebraic data. Pad with zeros up to a power of two. In a balanced tree combine nonnegative lengths $r,s$ by $|r^{N_0}\pm s^{N_0}|^{1/N_0}$ according to the signs of the two partial totals. Record the new sign for the next level. These signs too are determined before any character is given. At the root (K17) gives $t$.

There are at most $N_0^2$ leaves of this last tree including padding, since $2(J+1)(N_0/4)\le N_0^2/2$. The absolute value of any partial total is at most $N_0^2\,2^{N_0/4}\lambda_A^{N_0}$, so the stored roots are at most $2\lambda_A$. For each combination use the rooted sums of P2 with this upper bound. All their internal lengths are at most $8\lambda_A<p$. In particular all ordinary additions are legal. The factors involving a dyadic root of unity use the recursion in P2, which computes the scaled cosine by differences and geometric means.

The following are bounds on the depth and total number of gates in one recipe.

$$
 G=2^{32}\ell^2,\qquad W_0=N_0^6 .
\tag{K18}
$$

Indeed for a single rooted combination the quadratic factors can all be formed in parallel. Repeated squaring of the root of unity reaches a real sign in at most $e+1$ steps. Each step of the scaled cosine recursion needs at most two ordinary additions, one subtraction and one geometric mean. The factor calculation and the final balanced tree thus use depth at most $100(e+1)$ and fewer than $100N_0(e+1)$ gates. The initial coordinate calculations and production of $2\lambda_*$ take depth at most $2^{21}\ell$. Each product tree has depth $e$ and fewer than $N_0$ gates. The signed tree has at most $2e$ levels. Hence the total depth is at most $2^{21}\ell+e+200e(e+1)<G$, and summing all gate counts gives less than $W_0$.

### 9.4. Simultaneous preparation

Use the following replacements for (K6).

$$
 \begin{aligned}
 P_*&=(4J+1)(1+AK(J+1)),\\
 R_*&=P_*(4J+1)^4 J\left[KJ P_*(4J+1)^8\right]^{J+1},\\
 S&=1+2G,\qquad G_*=W_0 R_*,\qquad N=(S+1)(1+G_*).
 \end{aligned}
\tag{K19}
$$

The extra factor in $R_*$ chooses a centre and a basis for the original directions. This fixes $D_*$. The remaining choices are those in §2.3. Discard invalid choices. In (D6)–(D7) include the second input of **every** gate at every order and prepare its comparisons against every main word. This uses the total count $G_*$ in (K19).

Use the stronger diagonal estimate of §3.2. Since $j_i(s+t)\ge j_i(s)j_i(t)/3$, the replacement in (P12) uses $J_i\otimes J_i$ directly and gives $3^{-s}M_s(A)M_s(B)$. Thus (P26)–(P27) hold with left term $4^{-s}M_s(A)M_s(B)$, with the same errors and the same $1/8$ exponent on the output. In the margin recursion of P2 use

$$
 d_0=\theta,\qquad b_l=4^{-S}d_l^2,\qquad
 d_{l+1}=(b_l/32)^8=2^{-16S-40}d_l^{16}.
$$

Keep $\rho=d_G,q=\rho\,2^{-S-30},h=q^2$. Then $64q<b_l/2$, $2h<d_l^2/16$ and $d_l^4/64\ge d_{l+1}$ at all preceding stages as required in P7.

On the cell supplied by §3.3 take a good target and the recipe given by its assignment. At depth zero the inputs have $M_1$ at least $\theta$. Inductively every length available by depth $l$ has $M_{1+2l}$ at least $d_l$. Indeed (P26)–(P27) apply to each new gate on this same cell and with the same order, and two applications of (P11) retain all older lengths. The hypotheses for the entire induction already hold together on the good target. There is no further union bound over gates. This proves $M_S(t)\ge\rho$ for each good empirical target, the version of (P28) needed here. By positivity on the other targets the empirical mean is at least $7\rho/8$. All other steps of §§3–4 apply unchanged, including the common cap for all tests.

### 9.5. The smaller tower

For $0\le b\le 20$ use $V_r(b)=E_r(2^{35+b}\ell^2)$. For $r\ge2$ and $b<20$ we have

$$
 V_r(b)^{V_{r-1}(b)}\le V_r(b+1).
\tag{K20}
$$

In fact $V_1(b+1)=V_1(b)^2$, the squaring inequality persists for all positive indices, and taking one logarithm gives (K20).

From $J\le X^{20}$ and (K19), $P_*\le X^{450}$, $\log_2 R_*\le X^{1000}$ and $\log_2 N\le X^{1001}$. For example the logarithm of the bracket is at most $700\ell$, and $\log_2 W_0=3072\ell$. These bounds, $F^5$ and all the per-recipe integers fit $V_2(0)$ since $X\le 2^\ell$. For the new margins use the geometric sum with ratio $16$ to obtain

$$
 \log_2(1/\rho)\le(16S+40+\log_2(1/\theta))16^G
 \le 2^{2^{35}\ell^2},\qquad \rho^{-1}\le V_2(0).
$$

Here $\theta^{-1}\le X^{19}$, $S=1+2G$ and $\log_2(16S+40+19\ell)\le G$, so the exponent after two logarithms is at most $5G$. The factors $w^{-1}$ and $2^{S+30}$ fit $V_1(0)$. The table of §5.1 now holds with $V_r(b)$ in place of $\mathcal T_r(3500+b)$. For the first row take the hundredth power of $V_2(0)$, for the second use $4S+20\le V_1(1)$, and for the quadrature use $n^2\le V_1(4)$. The full tag size is at most $V_3(3)$.

For clarity rename the within-layer quantity $Y$ of §5.2 to $Y_0$. We still have $t\log_2 P\le V_2(1)^6\le V_2(2)$, so $P^t\le V_3(3)$. The bound on the operation count per target in that section now uses $W_0$ in place of $G$ and allows $N_0$ multiplications in (K16). Both fit the same polynomial allowance, since they are already included at entry. The table gives the resulting layer bounds.

| Layer | Entry $Z$ | $Y_0=Z^{P^t}$ | Output $2^{Y_0^{10}}$ bounded by |
| --- | --- | --- | --- |
| First | $V_3(10)$ | $\le V_4(11)$ | $V_5(12)$ |
| Second if needed | $V_5(12)$ | $\le V_5(13)$ | $V_6(14)$ |

Use $\log_2 Y_0\le V_3(10)^2$ in the first row and (K20) directly in the second. The remaining operations in §5.3 fit $V_j(14)^{500}\le V_j(15)\le E_j(Y-1)$. The new coefficient bound $F^5$ covers every extra literal of (K17). Since $E_j(Y-1)^6\le E_j(Y)$ for $j\ge3$ by the argument for (K20) starting from $E_2(Y)=E_2(Y-1)^2$, (K12) and §6 give the stated bounds. This proves (K14).

### 9.6. Two instances

* For the [two tetrahedra](hn-radial/sphere3.json), $X=68728$, $\ell=17$ and $j=6$. The [new output](hn-compass/sphere3-parallel.json) has at most $E_7(2^{56}17^2)$ vertices and excludes six colours. This is an exact specification. The vertices are not listed individually.
* Under both external hypotheses for (B12), $L=T_{32}$ gives $\ell<T_{32}$ and $Y<T_{33}$. The induced graph then has fewer than $T_{39}$ constructible vertices and degree below $T_{39}$, with heights and isolating endpoints below $T_{40}$.

The [tests](../scripts/test_hn_compass.py) verify (K17) on 396 small cases, varying the determinants and summing signed contributions on the level of powers. Use `--parallel` with either program to request (K14). This option refers to the gate proof. It does not require parallel hardware.

```console
python3 scripts/hn_compass.py research/hn-radial/sphere3.json --parallel --replay research/hn-compass/sphere3-parallel.json
python3 scripts/hn_near.py research/hn-near/bipyramid.json --parallel --recover-height 128
```
