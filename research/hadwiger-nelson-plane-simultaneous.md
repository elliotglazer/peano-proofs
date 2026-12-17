# Simultaneous scales for the planar obstruction

**Research draft.** The planar unit-distance graph bound can be reduced by one further exponential. We use the five families in the [fixed tower argument](hadwiger-nelson-plane-fixed.md) (TT), the [sample-circle construction](hadwiger-nelson-plane-protected.md) (SC) and [polynomial filling](hadwiger-nelson-growth.md) (GN). The other references below are the [one-colouring argument](hadwiger-nelson-plane.md) (M), [annular crossings](hadwiger-nelson-plane-annulus.md) (I) and the [shell estimate](hadwiger-nelson-shell.md) (B).

Put $T_1=2$, $T_{j+1}=2^{T_j}$ and let $E_j$ denote $j$ iterations of $x\mapsto2^x$. We obtain the labelled certificate (B9)–(B11) at the depth

$$
 L=T_6/2^{32},\qquad
 u=2^{\lceil(L-13)/2\rceil-6},\qquad
 Z=(65568+u)^{1024} .
 \tag{SM1}
$$

Use the [two-chord graph](hadwiger-nelson-chords.md) (CC24) on $\mathcal S_{h_0}^2$ with $h_0=2^{\lfloor Z/8\rfloor}$, joining pairs at distance exactly one. It has fewer than $T_{10}$ vertices and needs at least six colours. Coordinate degrees are below $T_{9}$ and polynomial heights and dyadic endpoint data below $T_{10}$. As in TT one obtains chromatic number exactly six by taking a minimal induced subgraph still needing at least six.

The earlier schedule selects a depth interval on which one coarse field is unusually accurate in area. Here each target point may fail the local test on a small fraction of the intervals, with the failed indices depending on the target. A square-root estimate for conditional probabilities gives exponentially small area where this fails. To use such a conclusion we keep a separate map on **every** interval. We show that they give the same reduced graph word on each loop. At a nontrivial word the crossing paths for a positive fraction of the maps have matching exit directions to fixed angular accuracy. This is enough to apply all the band tests of GN with pointwise label exclusions. A separate finite choice of locations gives the final diameter argument.

## 1. The schedule

Keep $D=[-4096,4096]^2$ of area $M=2^{26}$ and $Q=[-2000,2000]^2$. Use all five families, the angular data and the budgets of GN §6.1. In particular use $B=D_6$ for the filling area, $R_v$ for the variance allowance, $v_*$ for the variance cutoff, $r$ for the pole radius and $\tau,\eta$ for the angular tolerances. The pole grid and the bound $P=10(1+\lceil2^{20}/r\rceil)^2$ on its number of edge occurrences are as in SC §1. Write $[t]_2$ for rounding down to a power of two.

Set

$$
 \begin{aligned}
 W&=\min(B,\eta),& \delta_0&=2^{-16}W/M,\\
 \kappa_0&=2^{-1024},& \theta&=2^{-2200},& \lambda_0&=\theta^2/16,\\
 n&=2^{5500}\big(100+\lceil\log_2(1/W)\rceil\big),&
 J_h&=\left\lceil\frac{2^{42}n}{v_*R_v}\right\rceil .
 \end{aligned}
 \tag{SM2}
$$

Plan $n$ disjoint depth intervals starting at depth 1, each subsequent start being one level beyond the preceding endpoint. Write $[v,l]$ for an interval and $d_v=2^{13-v}$ for the cell side at depth $v$. Take

$$
 \begin{aligned}
 H&=[2^{-2220-v}r]_2,\qquad
 h=H2^{-j}\quad(0\le j<J_h),\qquad h_{\min}=H2^{1-J_h},\\
 e_l&=2^{-48} W\delta_0^2 h_{\min}^4/P^2,\\
 d_l&\le 2^{-16}h_{\min},\qquad M\sqrt{d_l}\le e_l .
 \end{aligned}
 \tag{SM3}
$$

Use the least such $l>v$. Write $l_*$ for the last terminal depth and $h_*$ for the last $h_{\min}$, which is the least of all radii. Set $\epsilon=e_{l_*}$.

Let $f^0$ be a five-colour step colouring of $D$ extended by zero, and $p^j$ its vector of cell averages at depth $j$. Suppose

$$
 \mathcal E(f^0)=\sum_i\int_D f^0_i S f^0_i\le\epsilon
$$

with $S$ the unit circle probability average. At each terminal depth (B6) gives $\mathcal E(p^l)\le 2 e_l$. Form a single hard field $f$ by choosing a largest coordinate of $p^{l_*}$ on each last cell, breaking ties by index. We have

$$
 f_i\le5p_i^{l_*},\qquad
 \mathcal E(f)\le 50\epsilon<2^{-40}W h_*^4/P^2 .
 \tag{SM4}
$$

For **each** interval choose a radius $h$ by (M11)–(M12) for this same field $f$. Use the variance test throughout $Q^{+2}$. It gives variance squares of total half-side at most $R_v/(16n)$ per interval. Here and below a scale means one interval with its chosen radius. The area estimates will hold for any choice of one radius per interval. We can fix this whole list before making the estimates. Indeed (M12) costs at most $2^{12}M/(J_h v_*)\le R_v/(16n)$ by (SM2), with the mesh extended to $Q^{+2}$ and the same global integral bound.

## 2. A local estimate on most scales at each target

Fix a label $i$ and an interval $[v,l]$. In a depth-$v$ cell $C$ put $a=p_i^v|_C$ and $b=p_i^l|_C$. For $a>0$ mark as defective the following depth-$l$ cells of $C$, writing $z_0$ for the cell centre.

1. Mark if $z_0$ is within $4h$ of the boundary of $C$.
2. Otherwise mark the cell when

$$
   \frac1{16h^2}\int_{z_0+[-3h,3h]^2}|p_i^l(y)-a|\,dy>2^{-18}a .
   \tag{SM5}
$$

Write $D_i^{v,l}$ for the indicator of this defect, using zero on cells where $a=0$. The defects are constant on depth-$l$ cells. We first bound the count $Z_i=\sum_{[v,l]} D_i^{v,l}$.

### 2.1. Conditional square roots

On $C$ use normalized area and write $R=b/a$, $V=\mathbb E_C|R-1|$ when $a>0$. Then $\mathbb E_C R=1$ and

$$
 1-\mathbb E_C\sqrt R
   =\tfrac12\mathbb E_C(\sqrt R-1)^2\ge V^2/8.
$$

Indeed factor $R-1$ and use $\mathbb E_C(\sqrt R+1)^2\le4$ in Cauchy–Schwarz.

If $V\ge\theta$, the loss in the square root is at least $2\lambda_0$. If $V<\theta$, the defective fraction of $C$ is at most

$$
 20 h/d_v+4\cdot 2^{18}V<\kappa_0^2/16 .
 \tag{SM6}
$$

Indeed all boundary cells lie in a strip of width $5h$. Throughout a cell marked by (SM5) that inequality holds with any point $z$ of the cell in place of $z_0$ and with $4h$ in place of $3h$, using the integrand restricted to $C$ and extended by zero. Integrating this enlarged test over $C$ gives the second term. For the strict bound use $h/d_v\le 2^{-2233}$.

In either case we get the estimate

$$
 \mathbb E_C\left[(1+\lambda_0)^{D_i^{v,l}}\sqrt{p_i^l}\right]
 \le (1+\lambda_0\kappa_0/4)\sqrt{p_i^v|_C}.
 \tag{SM7}
$$

For high $V$ use $(1+\lambda_0)(1-2\lambda_0)\le1$. For low $V$, the extra term divided by $\sqrt a$ is at most $\lambda_0\sqrt{\Pr_C(D_i^{v,l}=1)}$ by Cauchy–Schwarz. The zero case gives two zero sides.

Take the conditional averages successively starting with the last interval. Earlier defect indicators are constant on the starting cells of a later interval. In gaps between intervals, averaging a square root gives at most the square root of the coarser average. Consequently

$$
 \int_D (1+\lambda_0)^{Z_i}\sqrt{p_i^{l_*}}
 \le M(1+\lambda_0\kappa_0/4)^n .
$$

By (SM4), $f_i\le5\sqrt{p_i^{l_*}}$. The area with label $i$ and $Z_i\ge\kappa_0 n$ is therefore at most

$$
 5M\frac{(1+\lambda_0\kappa_0/4)^n}{(1+\lambda_0)^{\kappa_0 n}}
 \le 5M\,2^{-\lambda_0\kappa_0 n/2}.
 \tag{SM8}
$$

Here $t\le\log_2(1+t)\le2t$ on $[0,1]$. In particular the number of intervals needs to grow only as the logarithm of the inverse area budget.

### 2.2. The good indices of a point

For each label $i$ exclude the points of this label counted in (SM8) and those where $p_i^v<\delta_0$ at some starting depth. The latter have area at most $5M\delta_0$ by (SM4). Indeed take the disjoint cells of the first such drop, on each of which the average of $p_i^{l_*}$ is below $\delta_0$. The union $N$ of all exclusions has

$$
 |N|\le 25M\big(2^{-\lambda_0\kappa_0 n/2}+\delta_0\big)< W/4
 \tag{SM9}
$$

by (SM2). It is a union of last cells. Use a fixed ownership rule on all cell boundaries, nested across depths, so this is a pointwise convention even at grid vertices.

For $z\in D\setminus N$ of label $i$, call an index good for $z$ if $D_i^{v,l}(z)=0$. Fewer than $\kappa_0 n$ indices fail. At each good one $a=p_i^v(z)\ge\delta_0$, and for **any** probability measure supported in $z+[-2h,2h]^2$ with area density at most $1/(4h^2)$ we have

$$
 \Pr_y\{p_i^l(y)<a/2\}\le 2^{-15}.
 \tag{SM10}
$$

This follows directly from the reversed (SM5), because the averaging box there contains the indicated support.

## 3. Unit neighbours and the scale maps

Given $|x-z|=1$, draw a source uniformly in $x+[-h,h]^2$ and an independent unit direction within $h$ radians of $z-x$. The translated target satisfies the distribution bound in (SM10). The joint density of source and direction with respect to area times uniform angle is at most $h^{-3}$. Hence for the source $X$ and target $Y$,

$$
 \mathbb E\big[p_i^l(X)p_i^l(Y)\big]\le
 \mathcal E(p^l)/h^3\le 2 e_l/h^3\le 2^{-47}\delta_0^2 .
 \tag{SM11}
$$

If $x,z$ both lie off $N$ in $D$ and have the same label $i$, choose an index good for both. By (SM10) at each end the left side is at least $(1-2^{-14})\delta_0^2/4$, impossible. Thus $f$ is proper off $N$.

At each scale use the continuous map of (M13) on $Q^{+2}$,

$$
 q_i^h(x)=\frac{(A_h f_i(x)-1/10)_+}{\sum_j(A_h f_j(x)-1/10)_+}.
$$

Here $A_h$ averages on a square of half-side $h$. If $q_i^h(x)>0$, then

$$
 \mathbb E[p_i^l(X)]=A_h p_i^l(x)
 \ge 1/50-8d_l/h>1/100 .
$$

This uses (SM4) and equality of averages of $p_i^{l_*}$ and $p_i^l$ on all complete depth-$l$ cells of the square. Partial cells are contained in the indicated boundary strips.

If $z$ has label $i$ and this index is good for $z$, (SM10) now bounds the left side of (SM11) below by $\delta_0(1/100-2^{-15})/2$. This proves

$$
 q_i^h(x)>0,\quad |x-z|=1,\quad z\in D\setminus N,\quad
 h\text{ good for }z
 \quad\Longrightarrow\quad f(z)\ne i .
 \tag{SM12}
$$

The radii in (SM3) can agree at different indices only if their lists overlap. In fact the next starting depth exceeds $l$ and its largest radius is below this list's least one. We use $h$ interchangeably with its index.

## 4. One local forest for all scales

Use the same grid of poles as in SC. At a pole $p$ define a **full graph** as in (SC4), with radius $r$ and required witness area $h_*^2$. More explicitly, a pair $i,j$ is an edge if the open set

$$
 \{w:|w-p|<r,\quad S(f_i+f_j)(w)<\tau/4\}
$$

contains a finite union of closed rational rectangles of total union area at least $h_*^2$. Define the **restricted graph** by the same rule with $r/2$. These graphs are defined once, independently of the scale.

Fix one rectangle union per full edge occurrence. By (SM4) and (SM9) the argument (SC5)–(SC11) applies with $h=h_{\min}=h_*$, $l=l_*$ there. It requires just properness off the cell union $N$ of area below $W/4$ and the small terminal conflict in (SM4). Thus we have simultaneous strict rational samples in (O2) and a common angular exceptional set $N_0$ of area at most $\eta$. Use the row and cycle holes of TT §1 with the growth parameters (GN1). Off these ordered holes, every pole within $r/32$ of a point has a full graph which is a forest. Indeed a row failure or a cycle at such a pole puts the point inside an ordered square by the margins in TT §4.

Merge all the variance squares first by (I16), resolving every contact between them before any absorption by ordered squares. The resulting disjoint closed squares have total half-side at most $R_v/16$. Let $V$ be $Q^{+2}$ off their open interiors. At any $x\in V$ and any scale, a supported pair of $q^h(x)$ is an edge of the restricted graph at every pole $p$ within $r/4$ of $x$. To see this, (M14) gives

$$
 A_h S(f_i+f_j)(x)\le
 2\big(\mathcal E(f)/(4h^2/10)+\sqrt{10v_*}\big)<\tau/16 .
$$

The averaging square lies in the $r/2$-ball at $p$. The rectangle test now follows exactly as in SC §1, since $h^2\ge h_*^2$.

### 4.1. A common component

Write $U$ for $V\cap Q^{+1}$ off the open interiors of the ordered holes. For any $y\in U$, take a pole $p$ within $r/32$ of $y$. All maps $q^h$ on $V\cap B(y,r/8)$ have image in the restricted forest at $p$. Indeed their supports are cliques there, even at points inside ordered holes. We claim all $q^h(y)$ belong to the **same connected component** of this forest.

Use the square $K$ centred at $y$ of side $r/32$. Every $x\in K\cap V$ can be connected to $y$ in $V\cap B(y,r/8)$ by a path along the segment with detours around the disjoint variance squares. Their diameters are at most $2\sqrt2 R_v<r/128$. In fact the square $K$ is within distance $r/32$ of $y$ and every detour stays within the diameter of its square of the original segment. The lost fraction $|K\setminus V|/|K|$ is below $1/64$ since the lost area is at most $4R_v^2$ and $R_v\le 2^{-10}r$.

If the component for a given $h$ has vertex set $C$, continuity implies that $q^h$ is supported on $C$ throughout $K\cap V$. On this set

$$
 A_h\Big(\sum_{i\in C} f_i\Big)\ge 1-4/10=3/5 .
$$

Integrating on $K$, replacing the averaged indicators by the actual indicators costs at most a fraction $8h/(r/32)<1/64$ by translating $K$ and counting boundary strips. Consequently the area in $K$ of labels from $C$ exceeds half its area. Two distinct components for different scales are impossible. This proves the claim.

### 4.2. A common boundary word

Apply the finite triangulation of I §6.1 on $U$ with mesh below $r/128$ and fine enough for all scales. Form piecewise linear maps $g^h$ as in (I15), using the largest coordinates of $q^h$ at vertices. The support inclusion preserves (SM12). For every polygonal loop in $U$ the cyclically reduced word of its image is independent of $h$, up to cyclic shift.

In fact, on each closed simplex choose a vertex $y$ and a pole $p$ as in §4.1. All the maps on that simplex lie in a single component tree of the restricted forest at $p$, by the component claim and continuity. For two maps interpolate between their values along the unique tree path at constant speed, taking the original graph edges to have length one. These paths agree on shared faces. The poles chosen on two incident simplices are at distance at most $2(r/32+r/128)<r/2$, so **both** restricted forests lie in the full forest of the first pole by the rectangle test. A path between the same two endpoints is unique there if it has no backtracking.

This gives a continuous homotopy. At an endpoint vertex the tree paths from neighbouring pieces agree by uniqueness in the larger forest. They approach the same path as the endpoint reaches that vertex. On each piece of a polygonal loop the two endpoints run affinely on fixed edges after subdivision. The path between distinct edges uses fixed intervening edges with variable initial and final lengths. On the same edge use ordinary linear interpolation. These formulas agree when an end length vanishes. At a fixed interpolation time they have finitely many affine pieces, obtained by splitting where a graph vertex is passed. At a fixed loop parameter the interpolation likewise has finitely many affine pieces. Thus the grid argument of I §6.1 applies, proving the assertion on words.

## 5. Filling all the maps

Perform the ordered growth and variance fillings of I §§7.1–7.2 with the parameters of GN. When the variance squares already merged in §4 hit an ordered square, absorb them according to (I16) as usual. Use one rectangle and the same square histories for all scales. We keep two properties.

1. The cyclically reduced words agree on every polygonal loop in the domain of the current maps.
2. The label exclusion (SM12) holds for every $g^h$ on its current domain, with the original $N$ enlarged by the annuli of all actual filled squares. The good indices for any remaining target still come from §2.2.

Restriction of the maps preserves both properties. The surviving variance squares have fillable boundary words at each scale by I §7.2, since each is smaller than the common forest radius and the restricted graph contains all required cliques. More generally, the first property persists whenever we fill disjoint squares with trivial boundary reductions by the procedure of I §6.1. A polygonal loop entering a new filling can be cut at its boundary and each interior segment replaced by a boundary path with the same endpoints. The image has the same reduced path between these endpoints, since the closed difference has a filling in the square. If the entire loop lies in one filling its word reduces to the empty word. After the replacements the loop is in the old domain and the first property applies. This works also when the new filling overwrites earlier maps. The second property follows by charging the same entire unit-neighbour annulus as in I §7.2, once for all scales.

### 5.1. A common cycle in the growth argument

Use GN §5 at a surviving terminal square. At the times (GN13), all boundaries under study already have maps with a common classification as trivial or nontrivial by property 1. The induction on the minimum weight of a nontrivial square is identical through (GN14). In particular, if all predecessors are trivial, filling them gives a filling at every scale. Two nontrivial predecessors or a single one of weight at most half already give the required weight. In the remaining case there is exactly one nontrivial predecessor of more than half the weight. Translate its centre to the origin and make the temporary fillings of GN §5 at every scale.

In (GN2)–(GN4) the number of temporary squares is bounded by $M_j$, independently of the number $n$ of scales here. We now have the concentric annulus of (GN14) with outer half-side $\rho$. The inner boundary has a common nonempty cyclic reduction. Each outer boundary has that same reduction by homotopy in the filled annulus. Fix **one** simple cycle in this word, with at most five edges. For each scale and each of these edges take a path across the annulus in the corresponding midpoint fibre by I §6.2. It begins within $\rho/\Gamma$ of the origin and reaches radius at least $\rho$. Along it the two labels of that edge are excluded at good unit neighbours for which this scale is good, outside the temporary annuli of (GN3). This is property 2, with the extra annuli accounting for the temporary fillings only. The current common exception area satisfies (GN12), hence (GN2). The hard field is proper off this exception for **all** unit pairs by §3.

### 5.2. Simultaneous signs on the bands

At each scale take on each path a point at radius $t=\rho/2$ as in GN §2. Split the direction circle into $2^{170}$ equal arcs and record the arc of each of these at most five directions. There is one joint choice of arcs on a set $\mathcal H$ of scales with

$$
 |\mathcal H|\ge 2^{-850}n>\kappa_0 n .
 \tag{SM13}
$$

For each edge let its reference direction be the midpoint of its recorded arc. Use the bands of GN §2 with $\gamma=2^{-160}$, $\eta_{\rm band}=\gamma/2$ and $\delta=t\eta_{\rm band}/16$. At an angle at distance at least $2\gamma$ from the perpendiculars to a reference direction, the sign of the projection is the same at every corresponding path point in $\mathcal H$ and its magnitude on the unit vectors is at least $\eta_{\rm band}$. Indeed the direction change is below $8\cdot 2^{-170}<\gamma/100$.

Consider any good target in a band outside the additional annuli of (GN3). Choose a scale in $\mathcal H$ good for that target, possible by (SM13). For each positive sign with the stated margin, a target in the outer band has distance greater than one from the start of the corresponding path and less than one from its point at radius $t$. For the negative sign and the inner band the inequalities reverse. These are the sign tests of I §2, using only $\rho/\Gamma<\delta/2$, $t\le\eta_{\rm band}/8$ and the projection margin. By a unit crossing and property 2 **both labels of that edge are excluded** at the target.

This gives common pointwise band lists. We spell out why they suffice even though the paths may depend on the chosen index.

* Use the perpendiculars of the reference directions to form the clusters and gaps of I §2. The list at every gap position is valid at every good point of the band outside the extra annuli. The same holds on the unaffected positions across a single-residue cluster in I §3, since those perpendiculars retain their margins.
* The construction of safe central disks and the four-edge paths (GN4)–(GN11) use only these lists and properness off the current common exception. Thus all the binary, adjacent-disk and test-graph conclusions there are unchanged.
* The triangle, four-cycle and pentagon contradictions of I §§3–5 with GN §4 use these same conclusions. For example the translated test graph needs the represented labels on its neighbour disks and properness at its finitely many vertices. The disk representations already refer to the single hard field $f$. There is no demand that one scale work at all of those vertices.

Hence the heavy single-predecessor case is impossible. This proves the weight induction of GN §5 and gives the actual fillings at every stage. Restrict to $Q$ and let $N'$ be the resulting common exception, with

$$
 |N'|\le B+20(R_v+D_1+\cdots+D_5)<10^{-8}.
 \tag{SM14}
$$

We retain property 2 and properness outside $N'$.

## 6. The final exterior label

Call a scale long if some connected component of some edge-midpoint fibre of $g^h$ in $Q$ contains two points $a,b$ of distance at least $1.95$. If at least half the scales are long, for each such scale choose one such edge and pair. Record the edge and the square of side $2^{-10}$ containing $a$ in a fixed partition of $Q$. There are at most $10(4000\cdot 2^{10}+1)^2<2^{48}$ records. A common record occurs at more than $\kappa_0 n$ scales.

Take the disk of radius $0.915$ centred at the centre of this one small square. Every point of the disk is within $0.92$ of each selected $a$ and has distance greater than one from the corresponding $b$. For a point outside $N'$ choose a scale of this record good for that point. The midpoint component has a path from $a$ to $b$ which crosses the unit circle about that point. Its two edge labels are excluded by property 2. The record fixes these two labels throughout the disk off $N'$.

The spindle of M §5 lies in a disk of radius $0.91$. An additional common translation by at most $0.005$ avoids $N'$ at all seven vertices, since $7|N'|<\pi(0.005)^2$. The three remaining labels cannot properly colour it. Thus more than half the scales have the midpoint diameter bound of M §5.

For each of these scales perform the polygonal neighbourhood and exterior path construction of M §5 independently. It gives one label dominant along the exterior paths, such that for **every** $z\in[-1900,1900]^2$ one of the paths contains a point a unit from $z$. This part uses just the finite piecewise linear map and the diameter bound. One label $i$ is obtained on more than $n/10$ scales. For each $z$ in this square outside $N'$, choose one such scale good for $z$. The corresponding point of positive $i$-coordinate excludes $i$ at $z$ by property 2. Thus the whole punctured square has a proper colouring with the other four labels. The finite graph and translation of (M16)–(M17) give the final contradiction.

We have proved for every raw step colouring the bound

$$
 \mathcal E(f^0)>\epsilon .
 \tag{SM15}
$$

## 7. Counting and arithmetic

Let $X=2^{\,2^{20012}}$ as in (GN16). The unchanged angular and geometric scalars and their reciprocals, as well as $W^{-1},P$, fit $X$. Consequently $n<2^{25514}$ by (SM2). For convenience put

$$
 U_0=10^4\big(1+n+J_h+P+r^{-1}+W^{-1}+\delta_0^{-1}\big).
$$

We have $U_0<X^{16}$ by (SM2), since $n<X$, $J_h\le 2^{43}X^3$ and $\delta_0^{-1}\le 2^{42}X$. At each interval,

$$
 \log_2(1/h_{\min})\le v+U_0,\qquad
 \log_2(1/e_l)\le 5(v+U_0),\qquad l+1\le16(v+U_0)
$$

by (SM3), including both terminal mesh tests. Hence the terminal logarithms are below $32^{n+1}U_0$. Here we keep the actual number $n$ of applications of this linear recurrence. It follows that

$$
 \log_2\log_2(1/\epsilon)
 \le 5(n+1)+\log_2 U_0 <2^{25520},
 \qquad
 \log_2(1/\epsilon)<2^{\,2^{25520}}<T_6/2^{42}.
 \tag{SM16}
$$

The last inequality uses $T_5=2^{65536}$. At (SM1), $2^{11}M\sqrt{2^{13-L}}\le\epsilon$, proving (B8). Thus (B9)–(B11) have local margin above $87/128$, gap $3/4$, Fourier margin at least $17/80$ and normalized gap at least $1/u$. Since $\log_2 Z\le 1024L<T_6$, the bounds $E_3(Z),E_2(Z)$ for (CC24) are below $T_{10},T_{9}$ respectively.

The conditional averages in §2 are finite sums on cells. The selected radii are fixed before the defect count, so the argument uses no independence of these choices from $f^0$. In (SM8) the powers in the first bound are integers and the displayed logarithmic comparison can also be proved by elementary power inequalities. The additional maps are a finite list of the same type as in I. For the homotopy of §4.2 the finitely many formulas on a segment give a common modulus by bounding their slopes in each variable. In §5.2 the fibre paths are polygonal and their first radius-$t$ intersections are obtained by quadratic equations. Direction bins can be taken half-open with comparisons of circle coordinates at roots of unity. These choices and the final records are finite arithmetic operations or arithmetical tests as in M §7 and GN §7. The [scalar checks](../scripts/check_hn_simultaneous.py) verify numerical inequalities, including the scale count, and leave the geometric and analytic steps as paper arguments.
