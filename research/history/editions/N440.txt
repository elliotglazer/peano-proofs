# One depth list by protecting selected sample circles

**Research draft.** The [fixed tower proof](hadwiger-nelson-plane-fixed.md) (TT) admits a single list of disjoint intervals. The key point is that the angular argument needs low exceptional mass only on a **finite** set of chosen sample circles. We remove a thin neighbourhood of every selected circle from the ordinary exceptional set. To preserve properness we add back all targets that can conflict with a protected source. These targets cost little area on average. Their traces on independent circles then cost little too. A circle's own trace requires a separate calculation.

Take $T_1=2$, $T_{j+1}=2^{T_j}$. Using the [branching construction](hadwiger-nelson-branches.md) (BB1)–(BB2), the resulting planar six-chromatic graph has fewer than $T_{16}$ vertices, degrees below $T_{16}$ for each algebraic coordinate, and polynomial heights and dyadic endpoint data below $T_{17}$. Take

$$
 L=T_{11}/2^{32},\qquad u=2^{\lceil(L-13)/2\rceil-6},\qquad
 Z=(65568+u)^{2^{22}},\qquad I=E_3(Z-1).
 \tag{SC1}
$$

One can use all unit edges on $\mathcal C_I^2$ and then minimize as in TT. The certificate uses (B9)–(B11) of the [shell argument](hadwiger-nelson-shell.md) at the depth in (SC1).

The [opposite-pair variant](hadwiger-nelson-plane-opposite.md) uses one fewer family of holes. The [polynomial filling argument](hadwiger-nelson-growth.md) uses the same five families as here and gives the stronger vertex bound in (GN15).

## 1. A single approximation and a finite pole list

Use §§1–1.3 of TT including (TT6), and write $B=B_{\rm fill}$. Fix a rational pole grid in $Q^{+2}$ with each point of $Q^{+1}$ within $r/32$ of a pole. With mesh $r/64$, the number of poles times the ten possible unordered pairs of distinct labels is at most

$$
 P=10(1+\lceil 2^{20}/r\rceil)^2.
$$

Set $W=\min(B,\eta)$, so $W\le\tau$, and $J_h=\lceil 2^{42}/(v_*R_v)\rceil$. Use $1+\lceil(2^{60}/W)^2\rceil$ disjoint intervals $[v,l]$ starting at level 1, with each new interval beginning one level after the preceding endpoint. In each take

$$
 \begin{aligned}
 H&=[\min(r/32,2^{-v-50}W)]_2,\qquad
 h=H2^{-j}\quad (0\le j<J_h),\qquad h_{\min}=H2^{1-J_h},\\
 e_l&=2^{-48}W h_{\min}^4/P^2,\qquad
 d_l=2^{13-l}\le h_{\min},\qquad M\sqrt{d_l}\le e_l .
 \end{aligned}
 \tag{SC2}
$$

Take the least such $l>v$. Let $\epsilon$ be the least $e_l$ in this list.

Suppose a raw five-colour step field $f^0$ on $D$ satisfies $\mathcal E(f^0)\le\epsilon$. By (B6) all terminal averages have conflict at most $2e_l$. Apply (TT12) and its common threshold rounding at the two ends of a selected interval. This gives a hard colouring $f$ on the terminal cells, agreeing with the rounded depth-$v$ field except on area at most $2^{-20}W$, with

$$
 \mathcal E(f)\le 200 e_l<2^{-40}W h_{\min}^4/P^2 .
 \tag{SC3}
$$

Choose $h$ from this interval by (M11)–(M12) of the [one-colouring argument](hadwiger-nelson-plane.md), giving variance squares of total half-side at most $R_v/16$. At this $h$ use (M9)–(M10) to obtain a union $N=N(h)$ of terminal cells of area below $W/4$. The field is proper off $N$. The map $q$ of (M13) has the target exclusion required for the filling lemma with this $N$.

At each pole $y$ and for each label pair $i,j$ put

$$
 \mathcal A_{y,ij}=
 \{p:|p-y|<r,\quad S(f_i+f_j)(p)<\tau/4\}.
 \tag{SC4}
$$

Include the edge at this pole if this open set contains a finite union of closed rational rectangles of total union area at least $h^2$. Fix one such union per included edge. No exceptional set enters (SC4).

If $x$ is outside the interiors of the variance squares and $i,j$ are supported in $q(x)$, then (M14) and (SC3) give

$$
 A_h S(f_i+f_j)(x)
 \le 2\left(\frac{\mathcal E(f)}{4h^2/10}+\sqrt{10v_*}\right)<\tau/16.
$$

Thus the open set (SC4) has area at least $3h^2$ in this averaging square whenever $|x-y|<r/2$, since the square fits in the $r$-ball. Such an edge is included. For a finite check one may keep just the points with $S(f_i+f_j)<\tau/8$, still of area at least $2h^2$, and cover them by sufficiently fine rational grid cells inside (SC4) using the circle modulus of M §4.

## 2. Changing the exceptional set on fine cells

Independently select a centre, uniformly in its rectangle union, for every included edge at every pole. Write $p$ for any one of these random centres. Its density is bounded by $1/h^2$. Let $g=2(2^l+1)$ be the number of horizontal and vertical grid lines of the terminal colouring, including outer boundary lines. Choose a dyadic cell side $\xi$ refining $d_l$ such that

$$
 \xi\le2^{-10},\qquad
 \Lambda=2^{24}g\xi\le 2^{-40}W h_{\min}^4/P^2 .
 \tag{SC5}
$$

In $D^{+4}$ the area within $128\xi$ of these lines is at most $\Lambda$ by counting strips. Whenever a point and its displacement by at most $128\xi$ have different labels, including the dummy label outside $D$, this strip test detects it.

Write $c_U$ for the centre of a cell of side $\xi$. Mark a cell $U$ in $D$ for $p$ if

$$
 \big||c_U-p|-1\big|\le2\xi .
$$

Write $C_p$ for the union of these cells. This contains the entire sample circle, with any fixed half-open convention on the grid. Define $R_p$ to be the union of target cells $V$ in $D$ having a marked cell $U$ of the same label with

$$
 \big||c_V-c_U|-1\big|\le2\xi .
$$

Set

$$
 N_0=\left(N\setminus\bigcup_p C_p\right)\ \cup\ \bigcup_p R_p .
 \tag{SC6}
$$

The field is proper off $N_0$. A conflicting unit pair must have an endpoint in $N$. To survive the deletion of $N_0$ that endpoint would have to lie in some $C_p$. Its other endpoint then lies in $R_p$ by the triangle inequality, since the two cell radii sum to $\sqrt2\,\xi$.

### 2.1. Expected area put back

Let $J_\xi$ be the integral of $\sum_i f_i(x)f_i(z)$ over ordered pairs $(x,z)\in D^2$ with $\big||x-z|-1\big|\le4\xi$. Then

$$
 J_\xi\le 16\pi\xi(\mathcal E(f)+\Lambda).
 \tag{SC7}
$$

Indeed at each radius in the shell, the agreement integral against area and uniform angle differs from $\mathcal E(f)$ by at most $\Lambda$. At fixed angle the displaced target can change label only when the original target lies in the grid strips, whose area bounds that of the corresponding sources by translation. Integrate in polar coordinates, using the exact shell area.

For each possible ordered cell pair $U,V$ of equal labels satisfying the target test, its full Cartesian product contributes $\xi^4$ to $J_\xi$. The probability of marking $U$ is at most $8\pi\xi/h^2$ by the area of the thinner shell around $c_U$. Consequently

$$
 \mathbb E |R_p|
 \le \xi^2\frac{8\pi\xi}{h^2}\frac{J_\xi}{\xi^4}
 \le \frac{2^{11}}{h^2}\big(\mathcal E(f)+\Lambda\big).
 \tag{SC8}
$$

### 2.2. Traces on different circles

Given a centre $q'$ for a different edge occurrence, condition on $p$. The density bound for $q'$ and translation by each fixed unit direction show that

$$
 \mathbb E S1_{R_p}(q')
 \le h^{-2}\mathbb E |R_p|
 \le \frac{2^{11}}{h^4}\big(\mathcal E(f)+\Lambda\big).
 \tag{SC9}
$$

The only distinction needed is between different draws and the same draw. There is no separation requirement on the centres or condition on the angle of intersection of their circles. The area bound survives near tangencies and near coincident centres.

### 2.3. Trace on its own circle

Let $u$ be a uniform unit direction. Suppose $z=p+u$ belongs to a cell $V$ of $R_p$, with witness $U$. Put $b=(c_U-p)/|c_U-p|$. The two marking tests and the distance from $z$ to $c_V$ give

$$
 \big||b-u|-1\big|\le 5\xi .
$$

The smaller angle $\theta$ between $b,u$ has $2\sin(\theta/2)=|b-u|$. Between $\theta$ and $\pi/3$ the derivative of this chord length is greater than $1/2$, by $\xi\le2^{-10}$. Thus $\theta$ differs from $\pi/3$ by at most $10\xi$. For one of the rotations $T_\pm$ through $\pm\pi/3$, the point $p+T_\pm u$ is within $12\xi$ of $c_U$.

For this rotation either $p+T_\pm u$ lies in the strips of (SC5) or the exact unit pair $p+u,p+T_\pm u$ has the same label. Bound these events for both choices of sign. For a fixed $u$ the strip probability is at most $\Lambda/h^2$. The agreement probability averaged over $u,p$ is at most $\mathcal E(f)/h^2$. Indeed use $p+u$ as the variable of area with density at most $h^{-2}$, and $T_\pm u-u$ as the direction. The latter is a rotation of $u$ through $\pm2\pi/3$, hence uniform in the resulting integral. This proves

$$
 \mathbb E S1_{R_p}(p)\le
 \frac{2}{h^2}\big(\mathcal E(f)+\Lambda\big).
 \tag{SC10}
$$

## 3. Simultaneous rational choices

Sum (SC8)–(SC10) over at most $P$ centres and $P^2$ ordered pairs, including all diagonal pairs. By (SC3) and (SC5) we get

$$
 \mathbb E\left(\sum_p|R_p|+\sum_{p,q'}S1_{R_p}(q')\right)
 \le \frac{2^{12}P^2}{h^4}\big(\mathcal E(f)+\Lambda\big)
 < 2^{-26} W.
 \tag{SC11}
$$

There is a tuple of **rational** centres with the expression in parentheses below $W/8$. Indeed the strict condition has positive measure, so we may avoid all rectangle boundaries and all circles $|p-c_U|=1\pm2\xi$ from the marking tests. Off these finitely many boundaries, all marked and returned cell sets are locally constant. For a fixed union of cells the trace varies continuously in its centre, since each grid line has at most two intersections with a unit circle. The strict condition persists in a neighbourhood containing a rational tuple. If no edges occur, the empty tuple suffices.

For that tuple $|N_0|<W/4+W/8<\eta$. Every selected sample circle lies wholly in its marked cells, so at each centre $q'$,

$$
 S1_{N_0}(q')\le\sum_p S1_{R_p}(q')<W/8\le\tau/8.
$$

Consequently (SC4) supplies all the sample conditions (O2) at once for the **same** hard field with the **same** exceptional set. All centres are fixed before defining cycle classes and all the angular estimates of TT §1 apply. In the filling lemma continue to use the original $N$ at radius $h$. The target exclusion there used no information about sample traces. Thus TT §4 applies with just the variance holes of (M12) in the unordered family. Its nearest eligible pole supports every required pair by (SC4), giving the forest condition as before. The resulting contradiction proves $\mathcal E(f^0)>\epsilon$.

The additional arithmetic is finite. Closed rational rectangles strictly inside (SC4) have rational certificates from grid subdivision, using the circle modulus of M §4 and compactness of a finite rectangle union. The eligible edges form a finite list selectable by arithmetic comprehension. For (SC7)–(SC11) all averages reduce to ordinary rectangle, annulus and angular integrals. One can evaluate the expected values by subdivision away from the finitely many marking circles, with discarded strips bounded by their area and the density bound. On each remaining region the trace functions have the same grid-line modulus. In (SC10) the change of variables is only translation for each direction followed by a fixed rotation. Boundary errors for translation are bounded by the strips of (SC5) at arbitrarily fine widths. These arguments also give finite searches for strict rational witnesses. In particular there is no need to treat a region cut out by exact circle incidences as a new type of exceptional set.

## 4. Height and graph

The five families come from TT §1 unchanged and end at the bound $G_{10}$ of TT §5 for $\rho_5^{-1}$. Write $n$ for the number of intervals, and put

$$
 U=1000(2+n+J_h+P+r^{-1}+\tau^{-1}+W^{-1}).
$$

As there, $10U$ fits one block of ordinary operations starting at $G_{10}$. The radii in (SC2) satisfy $\log_2(1/h_{\min})\le v+U$. Hence $\log_2(1/e_l)\le5(v+U)$ and $l+1\le16(v+U)$. The same finite iteration gives $\log_2(1/\epsilon)\le G_{11}$. The refined grid of (SC5) enters only in selecting the exceptional set, after the interval and the conflict threshold have been fixed.

Thus at $L$ in (SC1) we have $2^{11}M\sqrt{2^{13-L}}\le\epsilon$. This proves (B8) and yields the labelled certificate (B9)–(B11) with normalized gap at least $1/u$. As $\log_2 Z\le2^{22}L<T_{11}$, the bounds $E_4(Z),E_5(Z)$ in (BB1)–(BB2) are strictly below $T_{16},T_{17}$ respectively. Using only [matching powers](hadwiger-nelson-powers.md) (A1)–(A2) after the same certificate instead gives bounds $T_{17},T_{18}$.

The [scalar checks](../scripts/check_hn_protected.py) cover the added constants. The geometry, shell integration and averaging are paper arguments.
