# A fixed tower bound for the planar graph

**Research draft.** Let $T_1=2$ and $T_{i+1}=2^{T_i}$. A planar unit-distance graph of chromatic number six exists with fewer than $T_{18}$ vertices. The coordinates have degrees below $T_{18}$ and integer polynomial heights and isolating endpoint data below $T_{19}$. One graph containing such a witness has a short description. Put

$$
 L=T_{12}/2^{32},\qquad u=2^{\lceil(L-13)/2\rceil-6},
 \qquad Z=(65568+u)^{2^{22}},\qquad I=E_4(Z-1),
 \tag{TT1}
$$

where $E_j$ iterates $x\mapsto 2^x$. Take all unit edges on $\mathcal C_I^2$, with $\mathcal C_I$ generated from 0 and 1 by at most $I$ field operations and nonnegative square roots per coordinate. This graph needs at least six colours. An inclusion-minimal induced subgraph needing at least six colours needs exactly six by deletion of one vertex.

We give the quantitative proof, including the schedule underlying this depth $L$ for the finite labelled certificate (B9)–(B11). We use the geometry of Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph* (November 2026 manuscript), as developed in the [one-colouring argument](hadwiger-nelson-plane.md) (M), [angular estimates](hadwiger-nelson-plane-angular.md) (O), [annulus argument](hadwiger-nelson-plane-annulus.md) (I) and [antipodal comparison](hadwiger-nelson-antipodes.md) (AA). We change the order of the cycle classes, use [packing](hadwiger-nelson-packing.md) (X) for the angular estimates and separate the two depth selections using a logarithmic estimate for the exceptional circles.

The [protected sample circles](hadwiger-nelson-plane-protected.md) use just the first section below and shorten the rest of the argument. A [polynomial estimate for filling](hadwiger-nelson-growth.md) then gives a smaller explicit depth. The two-list proof here also gives an independent estimate for the exceptional circles in (TT17).

## 1. Five ordered families

As in M, take $D=[-4096,4096]^2$, $M=2^{26}$, $Q=[-2000,2000]^2$. We work with five label indicators $f_i$ on $D$, extended by zero and proper on unit pairs off a set $N_0$ of area at most $\eta$. This field will be supplied later. Write $A_h$ for square averaging of half-side $h$ and $S$ for unit circle averaging. For now use the sample condition (O2) alone at poles in $Q^{+2}$, with $N_0$ as its exceptional set.

Let $[t]_2$ be the largest power of two at most $t$. For angular row requests and cycle exclusions respectively use the counts

$$
 F(\beta)=\lceil 2^{48}\beta^{-4}\rceil,\qquad
 C(b)=2^{12}(1+\lceil 2^{16}/b\rceil)^2.
 \tag{TT2}
$$

Use five ordered families of squares in (I1)–(I2), with counts $n_j$, budgets $D_j$ and half-sides $t_j$. For each $j=1,\ldots,5$ as soon as $n_j$ is known set

$$
 \begin{aligned}
 D_1&=2^{-80},\qquad \Gamma=2^{336},\qquad
 \rho_j=\frac{D_j}{n_j(8\Gamma)^{n_j}},\\
 t_j&=[2^{-6}\rho_j]_2,\qquad
 D_{j+1}=[2^{-8}\min(t_j,2^{-1410}\rho_j^4)]_2.
 \end{aligned}
 \tag{TT3}
$$

For a row request of accuracy $\beta$ in family $j$, apply (X1)–(X2) at accuracy $\beta/2$ and radius $t_j/8$. Take the covering squares concentric with the exceptional balls. The approximating functions are the averages in (X1), with Lipschitz bound

$$
 \mathcal L(\beta,a)=2^{381}a^{-3}(\beta/2)^{-21},\qquad a=t_j/8 .
 \tag{TT4}
$$

All these choices are made numerically before knowing $f$. Call a pole eligible if its sup distance to each row square centre of family $j$ is at least $t_j/2$ for every row family. We only use cycles at eligible poles.

For cycle classes with upper separation $b$ in family $j$ use $a=t_j/4$ as lower separation. This is less than $b$ by (TT2)–(TT3). In each class and each square of a partition of $Q^{+2}$ of mesh $b/4$ take one representative of the eligible poles carrying that class, if any. Use a square of half-side $t_j$ at each representative. Separation will place every eligible pole of that class within $a$ of one of its representatives. The count (TT2) suffices for up to $2^{12}$ classes since the diameter of a partition square is below $b$. We may fix one order and orientation for each labelled cycle and break ties on rare states.

### 1.1. Schedule for the angular estimates

Use the notation of O, with $B$ in (O10) local to that formula and its contact estimate. To distinguish it, we write $B_{\rm fill}$ for the exceptional area of (I2). Use $J_i=\mathcal P(64L_i/\beta_i)$ as in O, with $L_i$ given by (TT4). The following choices replace the order in (O4)–(O12).

1. Set $n_1=F(\beta_0)+C(b_*)$ with $\beta_0=2^{-4096}$ and $b_*=2^{-1024}$. Use the row request 0 and the binary cycle classes of §1.3. Set $a_0=t_1/4$ and $q(a)=2^{-4096}a/J_0$. Now use

$$
m=\mu=q(a_0)/8,\qquad
\varepsilon_1=\varepsilon_2=2^{-60}m^2.
\tag{TT5}
$$

The odd rotation in O §5.1 is unnecessary.

2. Compute $\beta_1=\beta_2$ from (O6) as adjusted below. Set $n_2=F(\beta_1)$. Use a **single** row request for both coarse masks 1 and 2. Compute (O7), (O8) and (O10) through $w$, omitting the old $b_2$.
3. Set $n_3=C(b_1)$ for four-cycles with both diagonals large. Choose $a_1=t_3/4$. Compute $J_M,E_4$ from (O9), keeping $m$ from (TT5). Use (AA1) and the rest of (O11). This determines $\varepsilon_3=2^{-16}\chi\omega$.
4. Compute $\beta_3$ by the adjusted (O6). Set $n_4=F(\beta_3)$ for the fine mask 3. Enlarge $J=J_3$ to at least $\mathcal P(1/w)$ as in O and compute $b_2$ from (AA2).
5. Set $n_5=C(b_2)$ for five-cycles with every state large. Choose $a_2=t_5/4$. Compute $b_{\min}$ of (AA2).

Finish (O12) as in AA, replacing $q(a_1)$ there by $q(a_0)$, $R_*/16$ by $b_{\min}$ and $\nu/16$ by $2^{-20}\gamma b_{\min}^2$. Decrease $r$ to at most $\min_j t_j/16$. There is no occurrence test. Set

$$
 B_{\rm fill}=D_6,\qquad R_v=[2^{-10}\min(D_6,r)]_2,\qquad
 v_*=[2^{-18}\tau^2]_2.
 \tag{TT6}
$$

The budgets drop by at least a factor $2^8$ at each step, so (I1)–(I2) hold with forest radius $r/4$, including $R_v+\sum_{k>j}D_k<2D_{j+1}$.

### 1.2. Replacing the row assumptions and handling the cap

We detail the adjustment to (O6). The cap argument of O §4.1 applies the binary test at centres $x+e(t)$ that may lie inside the excluded squares. For each distinct raw error $\varepsilon_i$ use a fresh auxiliary request (X1)–(X2) with accuracy $\beta_0/2$ and radius

$$
 a^{\rm aux}=\frac{2^{-24}\varepsilon_i}{F(\beta_0)},\qquad
 J^{\rm aux}=\mathcal P\left(\frac{64\mathcal L(\beta_0,a^{\rm aux})}{\beta_0}\right).
 \tag{TT7}
$$

In computing $u_i$ in (O6) only, replace $J_0$ in $q$ by $\max(J_0,J^{\rm aux})$. This depends on the raw error before choosing $\beta_i$. These auxiliary balls cost no filling budget. On any unit circle they cover length at most $8F(\beta_0)a^{\rm aux}=2^{-21}\varepsilon_i$, by the chord bound.

For an eligible pole and each of its samples, (X2) applies since $r\le t_j/16$. Thus the mean angular error of a raw row at the sample centre against its smoothed row there is at most $\beta_i/2$. At the pole itself it is also at most $\beta_i/2$. For a mask with cell midpoint at the pole, the additional cost for a sample centre at distance at most $R_i$ from that pole is bounded by $L_i(R_i+\pi/J_i)$ for $i\ge1$. This also applies to the common mask for two four-cycle roots. There we first use (X2) at the sample of its own eligible pole and then compare to the mask at the other pole, since $b_1+r\le R_1$. For request 0 the displacement costs at most $\beta_0$ in O §2.2.

These are the uses of (O1) in the starting-interval and raw-error proofs. The bound (O13) for $1_{N_0}$ continues to hold everywhere. For the three-small-row estimate (O23) discard also the auxiliary arcs from (TT7). At each surviving binary centre use its own circle, so the centre error in (O17) is zero. The auxiliary estimate there supplies O §2.2 with the enlarged initial mesh count and §3 with the corresponding smaller $q$. The omitted length fits the raw error. Indeed with $u=u_i$ the terms apart from $20J_*a$ in (O23) and the new arcs cost at most

$$
 6\pi\tau/u+2\pi(10\beta_i/u+
 10\tau+50(2\beta_i+3\tau)/u)
 \le 2^{12}\beta_i/u=2^{-18}\varepsilon_i .
$$

Here $\sqrt\eta\le\tau\le\beta_i$, and $20J_*a=20\cdot 2^{-20}\varepsilon_i$. Thus the conclusions of O §§4.1–4.3, including (O24) and (O25), apply on the eligible poles.

### 1.3. Binary classes before the other separations

For a given cycle at an eligible pole, fix one sample per edge. Use the fine mask and its good set $G_x$ of (O24) for four- and five-cycles. A state is rare if its length on $G_x$ is less than $m$. The first family includes the following classes.

* At a triangle use the complementary pair as in O §4.2. On each valid cell choose the indicated sample and in invalid cells any sample. Failure costs at most $\varepsilon_3$.
* At a five-cycle with a specified rare state, number the states so the rare one is 4. Each other diagonal meets $\{2,3\}$. Choose its prescribed sample for such a label on each corresponding cell.
* At a four-cycle with a specified rare diagonal, take the outsider and one fixed label of the other diagonal. Choose the prescribed sample for the outsider in its cells and for that fixed label in the other diagonal's cells.

In the last two cases choose any sample in remaining cells. The selected points off length at most $m+E$ have one of the stated pair of labels and lie outside $N_0$. The sample choices are fixed on whole cells, even if the good set is disconnected there. This gives exactly the two signs required by O §3 at any two roots of the same class. Indeed $\varepsilon_3,m+E<q(a_0)$ and $rJ\le q(a_0)$, $rL_0\le\beta_0$. Hence such roots cannot have distance in $[a_0,b_*]$. There are at most $10+5\cdot12+2\cdot15$ classes, using fixed orders and a fixed label in the surviving diagonal.

Every remaining four-cycle has both diagonals of length at least $\mu$ by classification. Thus O §5.2 and §6 apply with the new $\mu$ and with lower separation $a_1$ chosen after $b_1$. Those arguments use only the lower mass bound, the common mask, the constants in (O7)–(O9) and the fine estimates. In particular they use no relation between $\mu$ and the mesh of request 0. For a remaining five-cycle all five lengths are at least $m$. The one-root margin from O §5.2 and the contact test of O §7.1 use (O7), (O10) and the same fine estimates. The two new circles in (O29) use the disk estimate, total exceptional area and the original coarse samples. No row approximation is needed at their centres. By (AA3)–(AA12) this gives separation on $[a_2,b_2]$. Thus all the representative covers of §1 are justified for any finite pole list.

## 2. Two disjoint lists of depth intervals

Write $B=B_{\rm fill}$ for the rest of the proof. A raw step colouring $f^0$ on $D$ gives probability vectors $p^v$ by averaging over the dyadic cells of side $d_v=2^{13-v}$. As in M let $\mathcal E(g)=\sum_i\int_D g_i Sg_i$, with extension by zero. Put

$$
 \delta=B/(2^{10}M),\qquad F=B\delta,\qquad
 J_h=\left\lceil\frac{2^{42}}{v_*R_v}\right\rceil .
 \tag{TT8}
$$

For a list with parameter $W$ use $1+\lceil(2^{60}/W)^2\rceil$ disjoint intervals $[v,l]$ of integer depths. Start the first list at depth 1 and every subsequent interval of either list one level beyond the previous terminal depth. No interval contains a further list.

In list one take $W=F$. For each start $v$ choose

$$
 H=[\min(r/32,2^{-v-50}F)]_2,\qquad
 h=H2^{-j}\ (0\le j<J_h),\qquad h_{\min}=H2^{1-J_h},
 \qquad e_l=2^{-30}\delta h_{\min}^3.
 \tag{TT9}
$$

Take the least $l>v$ with $M\sqrt{d_l}\le e_l$ and $d_l\le 2^{-16}h_{\min}$. After planning the whole list, let $h_*$ be its least radius. Put

$$
 A=\left[\min\left(\eta,B/4,
    \frac{2^{-70}\tau^2 R_v}{1+\log_2(1/h_*)}\right)\right]_2 .
 \tag{TT10}
$$

In list two take $W=A$. For each start $v$ choose

$$
 s=[\min(h_*/2,2^{-v-50}A)]_2,\qquad
 e_l=2^{-48}\tau s^3.
 \tag{TT11}
$$

Use the least $l>v$ with $M\sqrt{d_l}\le e_l$ and $d_l\le s$. Let $\epsilon$ be the minimum of all $e_l$ in both lists.

Suppose $\mathcal E(f^0)\le\epsilon$. At every terminal depth we have $\mathcal E(p^l)\le 2e_l$ by (B6) of the [shell argument](hadwiger-nelson-shell.md) on the padded torus. In each list some interval satisfies

$$
 \sum_i\|p_i^l-p_i^v\|_1
 < M\sqrt5\cdot 2^{-60} W < 2^{-32}W .
 \tag{TT12}
$$

Indeed the increases in normalized squared norm, equal to $M^{-1}\sum_i\|p_i^l-p_i^v\|_2^2$, sum to at most one in each list. Use Cauchy–Schwarz on an interval of increase less than $(2^{-60}W)^2$.

Select such an interval in each list. Write $[v,l]$ for the first selected interval and $[v',l']$ for the second. Round $p^{l'}$ and $p^{v'}$ by the same rule, taking the first label of mass at least $(1+U)/10$ with a common uniform $U\in[0,1]$. The expected disagreement area is at most $10\cdot 2^{-32}A$ by threshold crossings and (TT12). Choose a value giving disagreement at most $2^{-20}A$. Write $f$ for the hard field from $p^{l'}$. Then

$$
 f_i\le10p_i^{l'},\qquad \mathcal E(f)\le 200 e_{l'}<2^{-32}\tau s^3.
 \tag{TT13}
$$

Use (M9)–(M10) at $s$ with this approximant of depth $v'$. This gives $N_0=N(s)$ with $|N_0|<A/4$ and $f$ proper on unit pairs off $N_0$.

### 2.1. The first interval controls target exclusions

The first interval need not give a close hard approximation to $f$. We work with the soft vector $P=p^l$. For any $h$ of (TT9) in this interval, if $A_h f_i(x)>1/10$ then

$$
 A_h P_i(x)\ge 1/100-8d_l/h>1/200 .
 \tag{TT14}
$$

Indeed $p_i^{l'}$ averages to $P_i$ on each $l$-cell. In the averaging square their integrals can differ only through partial cells, which lie inside boundary strips of relative area at most $8d_l/h$.

First exclude targets $z$ with label $i$ in $f$ but $P_i(z)<\delta$. Their total area over the five labels is at most $50M\delta$, by (TT13) and the cell averages. For the chosen $h$ also exclude each terminal $l'$-cell with centre $p$ for which some $i$ satisfies

$$
 \frac1{16h^2}\int_{p+[-3h,3h]^2}|P_i(y)-P_i(p)|\,dy>\delta/4000 .
 \tag{TT15}
$$

For every $z$ of such a cell the same strict inequality holds replacing $p$ by $z$ and $3h$ by $4h$, since $P$ is constant on the cell. Integrate the enlarged expressions over $z$ and sum over $i$. Replacing $P$ by $p^v$ at the two endpoints costs at most $8\cdot2^{-32}F$ by (TT12). The grid crossing cost is at most $5\cdot4\cdot2^{v+19}h$ by the line count of (M9), including the outer boundary. Multiplication by $4000/\delta$ gives excluded area below $B/8$ by (TT9). The union $N$ of these two exclusions and $N_0$ has area below $B$.

If $z\notin N$ has label $i$ and $|x-z|=1$, the independent source and angle experiment of (M10) gives

$$
 (A_h P_i)(x)P_i(z)
 \le \mathcal E(P)/h^3+4\delta/4000
 \le (2^{-29}+1/1000)\delta .
 \tag{TT16}
$$

Indeed draw the source uniformly in the averaging square at $x$, and a unit displacement within $h$ radians of $z-x$. The joint density against area times uniform circle measure is at most $h^{-3}$. The target lies within sup distance $2h$ of $z$ with density at most $1/(4h^2)$, so (TT15) bounds the replacement cost for its value by $4\delta/4000$. Since $P_i(z)\ge\delta$, (TT14) and (TT16) now exclude $A_h f_i(x)>1/10$.

## 3. A logarithmic cost for the exceptional circles

We explain why (TT10) suffices. Given any $0<h\le1/32$ a power of two, cover the points of $Q^{+1}$ where

$$
 A_hS1_{N_0}(x)>\tau/4
$$

by open squares with total half-side at most

$$
 2^{50}(1+\log_2(1/h))|N_0|/\tau^2.
 \tag{TT17}
$$

Partition $Q^{+1}$ into fewer than $2^{30}$ squares of side $1/4$. Within each such patch take its dyadic subdivision to side $h$. Mark a final square if at its centre $z$ we have $A_{2h}S1_{N_0}(z)>\tau/16$. The averaging square at this centre contains the smaller averaging square at each point of its cell. All points requiring cover therefore lie in marked cells.

Assign capacity $h$ on marked cells and zero on the others. Working upwards, assign to each square the smaller of its side and the sum of the four child capacities. If the capacity equals the side, cover by the open square of twice that side about the same centre. Otherwise continue to its children. The total half-side spent in the patch equals its root capacity $m_0$. In the opposite direction distribute mass $m_0$ down the tree, giving each child at most its capacity. This is possible by the defining inequalities.

Place the resulting masses at the marked centres to get a measure $\lambda$ of mass $m_0$. For $t\ge h$ any disk of radius $t$ has $\lambda$-mass at most $32t$. For $t\le 1/4$ use at most sixteen dyadic squares with side between $t$ and $2t$, and for larger $t$ use the total mass. Put $\nu=A_{2h}\lambda$. It has density at most $6/h$ and mass at most $128t$ in each disk of radius $t\ge h$, by enlarging by $3h$.

The support of $\nu$ has diameter less than one. On differences in this range the density of $S^2$ from O §2.2 is bounded by $1/|z|$. Hence

$$
 \|S\nu\|_2^2\le
 \iint\frac{d\nu(x)d\nu(y)}{|x-y|}
 \le 2^9(1+\log_2(1/h))m_0 .
$$

For the inner integral the disk of radius $h$ costs at most $12\pi$ by the density bound. Each doubling annulus above $h$ costs at most $256$ by the mass bound. On the other hand, by marking, self-adjointness and Cauchy–Schwarz,

$$
 m_0\tau/16\le\int 1_{N_0} S\nu\le\sqrt{|N_0|}\,\|S\nu\|_2 .
$$

This yields (TT17) upon squaring and summing over the patches. All mass assignments are finite. The singular kernel integral can be truncated at arbitrarily small radius, with the same density estimate bounding the omitted part by $12\pi$ times the radius divided by $h$ in the inner integral.

## 4. Assembly

Apply (M11)–(M12) to $f$ on the $J_h$ radii of the first selected interval. Choose $h$ giving variance holes of total half-side at most $2^{12}M/(J_h v_*)\le R_v/16$. Include also the squares of (TT17) as variance holes. They cost less than $R_v/4$ by (TT10), since $h\ge h_*$. Use closed squares as holes and remove their open interiors. Use $N$ from §2.1 at this $h$ for the filling argument and $N_0$ for the angular estimates.

Define the map of (M13) on $Q^{+1}$ by

$$
 q_i(x)=\frac{(A_h f_i(x)-1/10)_+}{\sum_j(A_h f_j(x)-1/10)_+}.
$$

The denominator is at least $1/2$, with coordinate Lipschitz bound $64/h$ as in M. Its target exclusion follows from (TT14)–(TT16). At a point $x$ off the open variance holes, (M14) gives for each supported label $i$,

$$
 A_h S f_i(x)\le \mathcal E(f)/(4h^2/10)+\sqrt{10v_*}.
$$

The sum for two supported labels plus $A_hS1_{N_0}(x)\le\tau/4$ is below $\tau/2$ by (TT6), (TT11) and (TT13). Thus the averaging square contains a rational sample centre satisfying (O2) strictly. Circle averages of these finite cell indicators are continuous, as in M §4.

Take a finite rational grid of poles in $Q^{+2}$ with every point of $Q^{+1}$ within $r/32$ of one. At each eligible pole include all edges admitting strict rational samples within $r$. Fix one sample per occurring edge, and form the representative squares from §1. Each $y$ off the open interiors of all holes has a nearest pole that is eligible and has no cycle. Ineligibility would place $y$ inside a row square, and any cycle would place it inside a representative square since $t_j/4+r/32<t_j$. For any other such $x$ within $r/4$ of $y$, its entire averaging square lies within $r$ of that pole, since $h\le r/32$. Thus the support of $q(x)$ is a clique in the forest at this pole.

All the hypotheses of (I1)–(I2) now hold. By (I3) we have (M15), since

$$
 B+20(R_v+D_1+\cdots+D_5)<10^{-8}.
$$

The argument of M §§5–6 gives a contradiction. In detail, the component diameter bound for inverse edge midpoints follows from the translated spindle. The exterior polygonal paths give a dominant label excluded everywhere on the punctured inner square. The explicit graph of (M16)–(M17) can be translated off the punctures there and needs at least five colours. Hence for every raw step colouring

$$
 \mathcal E(f^0)>\epsilon .
 \tag{TT18}
$$

## 5. Counting the exponentials

The useful quantities in the depth schedules are the **logarithms** of inverse radii. Define, for $i\ge6$,

$$
 G_i=2^{\lfloor\sqrt{T_{i-1}}\rfloor},\qquad
 U_i=G_i^{2^{20000}}.
$$

We have $2^{U_i}\le G_{i+1}$ since $2^{20000}\sqrt{T_{i-1}}\le T_{i-1}/4$ already at $i=6$, where $T_5=2^{65536}$. These large gaps let us count fixed powers explicitly.

* For the first family, $n_1<2^{16433}$. Thus $\log_2(1/\rho_1)<2^{16443}$ by (TT3), since $8\Gamma=2^{339}$. This gives $\log_2(1/t_1)<2^{16444}$, $\log_2(1/D_2)<2^{16447}$, $\log_2 J_0<2^{16450}$ and $\log_2(1/m)<2^{16451}$ by (TT4)–(TT5). All first-family parameters and reciprocals fit $G_6$.
* In a block starting with positive scalars and reciprocals bounded by $G_i$, allow $10^4$ operations comprising multiplication, division, addition, minimum, maximum, ceiling and rounding to an adjacent power of two. Constants up to $2^{4096}$ and their reciprocals are available. At each operation a bound $X\ge2$ for the numbers and reciprocals increases to at most $X^4$. Thus the block fits $U_i$. Fixed powers are expanded into products. For instance $K(v)$ uses four squarings and one division.
* For each further family $j=2,3,4,5$ start a new block after the preceding $\rho$ is known. Up to the next $\rho_j$, only the factor $(8\Gamma)^{n_j}$ in (TT3) uses an exponential. The ordinary operations including the bound $D_j^{-1}+340n_j$ for $\log_2(1/\rho_j)$ fit one block. To see the operation budget, each use of (TT2)–(TT4) omitting that exponential takes fewer than 100 operations together, each (TT7) and (O6) pair fewer than 100, and each displayed tag in (O7)–(O12), (AA1)–(AA2) fewer than 100. Even counting all five families and all three mask requests in a single block leaves more than half the budget. The variable exponential in (O5) has disappeared in (TT5). Thus $\rho_2^{-1},\rho_3^{-1},\rho_4^{-1},\rho_5^{-1}$ fit $G_7,G_8,G_9,G_{10}$ respectively.

For the first list start with $G_{10}$ and for the second with $G_{11}$. In each case finish the scalar calculations preceding the list and bound the number $n$ of intervals. Let $v_0$ be its starting depth. For list one put $b=0$ and omit $A^{-1}$ below. For list two put $b=\log_2(1/h_*)$. Use

$$
 U=1000(1+n+v_0+J_h+b+r^{-1}+\tau^{-1}+F^{-1}+\delta^{-1}+A^{-1}).
$$

The calculations including $10U$ fit one ordinary block. In (TT10) we use $b$ directly. In particular no inverse radius $1/h_*$ enters this block. For each interval starting at $v$, the logarithm of the reciprocal of $h_{\min}$ or $s$ is at most $v+U$, and $\log_2(1/e_l)\le4(v+U)$. Hence $l+1\le16(v+U)$ by the mesh tests in (TT9) and (TT11). Since $n,v_0\le U$, successive starts and all those logarithms are bounded by $32^{n+1}U<2^{10U}$. This proves that list one returns depths and logarithms at most $G_{11}$, including $b$, and list two at most $G_{12}$. The saving here uses precisely the logarithm in (TT17).

Consequently $\log_2(1/\epsilon)\le G_{12}<T_{12}/2^{42}$. At $L$ from (TT1),

$$
 2^{11}M\sqrt{2^{13-L}}\le\epsilon .
$$

Thus (TT18) proves (B8), giving the finite labelled certificate (B9)–(B11) with gap $3/4$, local margin above $87/128$ and Fourier margin at least $17/80$. Its normalized gap is at least $64\cdot2^{-\lceil(L-13)/2\rceil}=1/u$. The [power sum bound](hadwiger-nelson-powers.md) (A1)–(A2) now applies directly. Since $\log_2 Z\le2^{22}L<T_{12}$, we have $Z<T_{13}$. The vertex and degree bound $E_5(Z)$ is below $T_{18}$ and $E_6(Z)<T_{19}$ bounds the remaining coordinate data.

All choices use the finite arithmetic procedures of M §7, X §4 and the angular and filling arguments. The additional soft-cell comparisons and tree capacities are rational. The strict centre tests of §3 use arithmetic comprehension on a finite grid, with square and circle averages approximable by the boundary-strip bounds of M. The tower estimate concerns certificate depth and graph data. It does not require an algorithm that explicitly lists the graph in feasible time. The [scalar replay](../scripts/check_hn_fixed.py) checks the numerical margins and the height calculation, leaving the analytic and geometric inequalities as paper arguments.
