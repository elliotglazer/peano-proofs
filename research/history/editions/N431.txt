# Filling with a polynomial loss in the number of holes

**Research draft.** We improve the ordered growth in the [planar annulus argument](hadwiger-nelson-plane-annulus.md), denoted by I. This changes the final depth estimate in the [sample-circle proof](hadwiger-nelson-plane-protected.md). The annulus argument is adapted from Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph* (November 2026), §4 and Appendix C.

The issue in I §7.3 is that a surviving square could have many mergers. We prove that a nontrivial boundary word at a given time requires twice the minimum weight of a nontrivial predecessor at a fixed earlier time. The proof temporarily fills all predecessors with trivial boundary word. Unit neighbours of these temporary fillings occupy a family of thin annuli. Their **sum of widths** is small compared to the width of the two bands in I. This is enough even when their area is large compared with the area of the small disks used in the proof.

## 1. Improved parameters

In (I1)–(I2) take $R_j\le 2^{-300}$ and use

$$
 \begin{aligned}
 \Lambda&=2^{1024},\qquad l_j=\lceil\log_2(2M_j)\rceil,\qquad
 \rho_j=\frac{R_j}{M_j\Lambda^{l_j}},\\
 0<a_j&<\rho_j/16,\qquad
 B_j^0=\frac{2^{-1700}\rho_j^4}{(M_j+1)^2}.
 \end{aligned}
 \tag{GN1}
$$

Replace $2^{-1410}\rho_j^4$ at both occurrences in (I2) by $B_j^0$. Keep the remaining assumptions and use a measurable cell colouring as in the [one-colouring proof](hadwiger-nelson-plane.md).

**Theorem.** With these hypotheses the conclusion (I3) holds. In particular the reciprocal losses in a single family are polynomial in $M_j$ and $1/R_j$, since $\Lambda^{l_j}\le(4M_j)^{1024}$. The number of families in the planar application is fixed.

## 2. The annulus claim with temporary fillings

In the geometric claim at (I4) use $0<\rho\le 2^{-300}$ and an integer $n\ge1$ bounding the number of temporary squares. As in I take $\Gamma=2^{336}$. Each edge of a simple cycle on three to five labels has a path from within $\rho/\Gamma$ of the origin to distance at least $\rho$. Unit pairs are proper outside a measurable set of area at most

$$
 B_*=\frac{2^{-1600}\rho^4}{(n+1)^2}.
 \tag{GN2}
$$

There are at most $n$ additional annuli with centres $c_i$ and half-widths $2d_i$ satisfying

$$
 |c_i|\le16\rho,\qquad \sum_i d_i\le 4\rho/\Lambda .
 \tag{GN3}
$$

The path for each edge excludes both its labels at every good target a unit away **outside** the additional annuli $\big||x-c_i|-1\big|\le2d_i$. Good means outside the original set of area at most $B_*$. In particular properness of the original colouring is still available between good targets inside the annuli. We claim this configuration is impossible.

Use (I5), with $\gamma=2^{-160}$, $\eta=\gamma/2$, $t=\rho/2$ and $\delta=t\eta/16=2^{-166}\rho$. Change the disk parameters and put

$$
 b=\frac{2^{-80}\delta^2}{n+1},\qquad
 A=\pi b^2,\qquad \lambda=2^{-8}\delta,\qquad
 L=\sum_i(2d_i+2b).
 \tag{GN4}
$$

In particular $A>1000B_*$, $b\le2^{-64}\lambda^2$, and $L<2^{-220}\delta$. We call a centre $q$ safe if

$$
 \big||q-c_i|-1\big|>2d_i+2b
 \quad\text{for every }i .
 \tag{GN5}
$$

Every radius-$b$ disk at a safe centre avoids all the additional annuli. The sign tests of I §2 hold outside them as before. Work at the same gaps and positions as in I. We test disks with safe centres at angular trim at least $40\delta$ and offsets between $5\delta/4$ and $7\delta/4$ on the prescribed side of the unit circle. Call these the central disks. The given label lists hold at every good point of such disks. A disk represents a label with error $u$ if all but area $u$ in the disk consists of good points of that label.

**Available radii.** At any given angle in this range a safe radius exists in the central range. One can also require a unit edge from an already fixed centre in either adjacent position, allowing the target angle to vary by (I7) and spending the same angular trim as there. The same holds for choosing an exact neighbour of a test vertex in (I9)–(I10).

Indeed in each case the proposed point $q(r)$ of variable radius $r$ has speed at most $2^{132}$, with the angle staying in the required interval. For a fixed angle this is immediate. For the adjacent position use the derivative of $\Theta$ in (I7), bounded by ten here since the two radii differ from one by at most $2\delta$. For the test vertex use the cosine formula and derivative estimate in I §2.3, which applies on the entire range. Because the radial speed is one,

$$
 \left|\frac{d}{dr}|q(r)-c_i|-1\right|
 \le \frac{2|c_i|}{|q(r)|}\,|q'(r)|<1/2 .
$$

Thus failure of (GN5) costs length at most $4L$ in an interval of length $\delta/2$. In particular the label propagation of I §2.1 works with central disks. Given a target central disk, choose the source disk at exact centre distance one as just shown, then translate. For (I10) use this choice for each neighbour separately before the common translation. This leaves the original union bounds unchanged.

## 3. Four unit edges through the safe region

The binary inference of I §2.2 needs a separate argument. Fix two adjacent bands with the same two labels throughout a common interval of length at least $\gamma$. Use slightly more centres in the first band, at trim at least $32\delta$ with radial offsets in $[6\delta/5,9\delta/5]$. These ranges include the central ones. For such a point $q$ let $e=e(q)$ be the unit vector to the middle radius of the second band, using the adjacent branch of (I7). Let $f=Je$ be its quarter turn. Neither endpoint needs to be safe for the definition.

Suppose we wish to move from $q$ to $q+h$ with

$$
 h=x e+z f,\qquad |x|\le2^{-16}\lambda^2,\qquad
 |z|\le2^{-16}\lambda .
 \tag{GN6}
$$

There is a path of four unit edges with **all three intermediate centres safe**, alternating between the two bands. At all vertices the bands and their angular restrictions still hold after any common translation by at most $b$. The endpoints themselves must be checked for safety separately.

### 3.1. Coordinates of the path

Use orthonormal coordinates $e,f$ based at $q$. Write $B(s)=\sqrt{1-s^2}-1$. Choose independent parameters $y\in[\lambda,2\lambda]$ and $s\in[-\lambda,\lambda]$. Use the following intermediate points.

$$
 \begin{aligned}
 p_1&=(1+B(s),s),\\
 p_2&=(B(s)-B(s-y),y),\\
 p_3&=(x+1+B(t-z),t).
 \end{aligned}
 \tag{GN7}
$$

Solve for $t$ by

$$
 B(s)-B(s-y)+B(t-y)-B(t-z)=x .
 \tag{GN8}
$$

The first, second and last edges have length one by inspection. Equation (GN8) gives $p_3-p_2=(1+B(t-y),t-y)$, settling the third.

On $|u|\le5\lambda$ one has $|B'(u)|\le2|u|$ and $1\le-B''(u)\le2$. At $t=s$ the error in (GN8) is at most $|x|+4\lambda |z|\le5\cdot2^{-16}\lambda^2$. For $|t-s|\le\lambda/128$ the derivative of the left side in $t$ is in $[y-z,2(y-z)]$. There is a unique solution on this interval, with

$$
 \frac13\le\frac{\partial t}{\partial s}\le 3
 \tag{GN9}
$$

because the negative of its partial derivative in $s$ before substitution is in $[y,2y]$. Each odd vertex is within $4\lambda$ of $q+e$ and the even intermediate vertex within $4\lambda$ of $q$. The band and angular margins follow since $4\lambda+b<\delta/32$, and (I7) spends at most $20\delta$.

### 3.2. Avoiding the additional annuli

The scalar product of $f$ with either of the radial unit vectors at $q$ and $q+e$ has absolute value greater than $3/4$. Indeed for $r=|q|$, $r'=|q+e|$ the cosine between $e$ and $q$ is $(r'^2-r^2-1)/(2r)$, within $10\delta$ of $-1/2$. At $q+e$ the projection onto $f$ is unchanged before normalising. The following variations have derivative in the $f$ coordinate one and derivative in the $e$ coordinate of magnitude at most $6\lambda$.

* Vary $s$ for $p_1$ at fixed $y$.
* Vary $y$ for $p_2$ at fixed $s$.
* Vary $t$ for $p_3$, after solving (GN8) at fixed $y$.

Along each variation the distance to any $c_i$ has derivative of absolute value greater than $1/2$, since the radial unit vector changes by less than $1/16$ under displacements of size $4\lambda+16\rho$. Thus for the first and second variations, failure of (GN5) costs probability at most $4L/\lambda$ each. For the third use (GN9) to pull back to the uniform parameter $s$, at cost at most $12L/\lambda$. Their sum is less than one. This proves the four-edge assertion.

### 3.3. Which label occurs on a disk

For a safe $q$ in the slightly enlarged range let $D$ be its radius-$b$ disk. For every displacement $|h|\le 2b$, (GN6) holds. Choose the intermediate centres using §§3.1–3.2 for this $h$. Vary the start $q'$ in $D$ with $q'+h\in D$, translating this one path by $q'-q$. All five vertices avoid the additional annuli. At most $3B_*$ of the area of starts has a bad intermediate point. Therefore the area of good starts with good endpoint of **different** colour is at most $3B_*$ since otherwise there is a proper binary four-edge path with different endpoint colours.

Integrate this last inequality over $|h|\le 2b$. It concerns only the endpoint colours, so it needs no measurable selection of intermediate paths. In $D^2$ the exceptional pairs have measure at most $12B_*A$. There is a good start such that all but $24B_*$ of the good endpoint area has its colour, since the good starts occupy more than $A/2$. Thus this disk represents a unique label with error at most $25B_*$.

For any two safe centres $q,q+h$ in the enlarged range satisfying (GN6) we obtain the same represented label. Use a path joining the two centres, then translate by a common vector in the radius-$b$ disk. The two endpoint errors and three intermediate exceptions cost at most $53B_*<A$. This gives the required equality even if the disks are disjoint.

## 4. A constant choice on each interval

The annuli can disconnect the set of safe centres. We connect the choices of label by allowing a short displacement parallel to $f(q)$. Consider any two central disks in the first band. Connect their centres by a curve of angles and radii in the trimmed central ranges, ignoring (GN5) for the interior of the curve. Subdivide into a finite chain with consecutive distances at most $b$.

For each point $q$ of the chain choose a safe point

$$
 p=q+s f(q),\qquad |s|\le 2^{-22}\lambda ,
 \tag{GN10}
$$

keeping the two endpoints unchanged. This is possible because distance to each $c_i$ changes at speed at least $1/2$ in absolute value, by the same projection bound as in §3.2. The loss of length is at most $4L$. Every $p$ belongs to the enlarged ranges.

On distances at most $\lambda$ the functions $e,f$ here have Lipschitz bound 8. Indeed use the above cosine with fixed $r'$ in the expression for $e$ in the moving radial frame. Its derivative in $r$ is bounded by two, its absolute value is below $3/5$, and differentiation of the moving frame costs at most two. The chosen branch extends along the straight segment in this neighbourhood. For consecutive points $q,q'$ and the corresponding $p,p'$ in (GN10), we have

$$
 \begin{aligned}
 |p'-p|&\le b+2^{-21}\lambda<2^{-16}\lambda,\\
 |(p'-p)\cdot e(p)|
 &\le b+8\cdot 2^{-22}\lambda (b+2\cdot 2^{-22}\lambda)
 <2^{-16}\lambda^2 .
 \end{aligned}
 \tag{GN11}
$$

The second line subtracts $f(p)$ in each of the two displacement terms. Thus (GN6) at $p$ applies. All safe central disks on this band represent the same label. On the second band the proof uses the inverse adjacent branch, with the same bounds. The choices are opposite by §2.

This proves precisely the binary conclusion used in I, with the term “disk” restricted to safe central disks. We specify the remaining substitutions.

* In I §3, on overlapping angular intervals the choices agree because each retained angle admits a safe disk for the prescribed band. Alternation and the argument about a cluster with one residue are unchanged. The seven-vertex test uses (I10) with the varying radii from §2 above.
* In I §4.1, use the binary conclusion on identical lists, and the safe-radius version of (I7) for each forced label on adjacent bands. The three-position and parity deductions use only these assertions. In §§4.2–4.3 the two test graphs have exactly the same vertices as before. For each prescribed neighbour we choose a safe disk with the available radii. The trim for the neighbour still fits by (I9)–(I10). Thus the exclusion near a rotation through $\pi/3$ and the flip count in §4.4 still hold.
* In I §5 choose central disks for the singletons and propagate to arbitrary central disks on the adjacent pair bands. All the argument uses is $A>5B_*$ and (I7) for those disks. Nonemptiness of a list follows since its central range contains a safe disk.

These three contradictions prove the claim of §2 with (GN2)–(GN3).

## 5. Weight growth of a nontrivial word

Use the growth procedure of I §7.1 and the map and variance fillings of I §§6–7.2 with (GN1). Recall that within stage $j$ the active squares have half-side $kt$ at time $t$, with weight $k$ initially one, additive at each merger. We retain the distinction between actual fillings, which affect the exceptional area as in I, and temporary ones, which will be discarded inside this argument.

At this stage the true exception area, including all previous actual fillings, is at most

$$
 B+20\left(R_v+\sum_{i>j}R_i\right)<21 B_j^0 .
 \tag{GN12}
$$

Fix any surviving terminal square inside the rectangle of I §7.1. In its ancestry consider the times

$$
 t_i=\rho_j\Lambda^i\qquad (0\le i\le l_j).
 \tag{GN13}
$$

These begin after growth starts and end at $R_j/M_j$. Use the squares after resolving all contacts at each time. A boundary word is called nontrivial if its cyclic reduction is nonempty.

**Induction.** Every nontrivial square at $t_i$ in this ancestry has weight at least $2^i$. The first case is clear. At $t_{i+1}$ take such a square of weight $k$ whose predecessors at $t_i$ have weights $k_m$. They sum to $k$. Their squares are disjoint, and the region between them and the current boundary already carries the map of I. Indeed, after contact resolution at $t_{i+1}$ each active square of time $t_i$ is contained in this current square, in another disjoint active square, or in an obstacle disjoint from the current square. Two current squares may merge later. Disjointness is used here only at the indicated time. The predecessor squares are strictly interior because their weights give positive growth between these two times.

There must be a nontrivial predecessor. Otherwise fill all by I §6.1 to obtain a filling of the current boundary. If two or more are nontrivial we have $k\ge 2^{i+1}$ by induction. If only one is nontrivial, of weight $k_0\le k/2$, we have the same bound. We rule out the remaining case $k_0>k/2$.

Translate the centre of this single nontrivial predecessor to the origin. The current square contains the concentric square of half-side

$$
 \rho=k t_{i+1}/4\in[\rho_j,R_j].
 \tag{GN14}
$$

Indeed along this line of descent the half-side grows at speed at least $k_0$ between contacts. Each merger preserves the whole square by (I16). In particular the margin around the predecessor increases by at least $k_0(t_{i+1}-t_i)>\rho$.

Temporarily fill all the other predecessor squares at time $t_i$ by I §6.1. Their half-sides $d_m=k_m t_i$ sum to at most $k t_i=4\rho/\Lambda$. Their centres have distance at most $8\sqrt2\rho$ from the origin since all lie in the same current square. A point one unit away from anywhere in a temporary square lies in the corresponding annulus of (GN3). This records **all** possible losses of label exclusion from the temporary maps.

Between the single nontrivial predecessor and the concentric boundary of (GN14) there is now a piecewise linear map into $K_5$. The outer boundary has nontrivial cyclic reduction since the inner one does. By I §6.2 any simple cycle in the reduction supplies a crossing path for the midpoint of each edge. The inner square lies within radius

$$
 \sqrt2 k_0 t_i\le4\sqrt2\rho/\Lambda<\rho/\Gamma .
$$

Every edge on these paths excludes its two labels at good unit neighbours outside the additional annuli. The disk of radius three is available by the rectangle choice of I. Take $n=M_j$. Equation (GN12) is less than (GN2) because $\rho\ge\rho_j$. This contradicts the annulus claim just proved. It proves the induction.

At time $t_{l_j}$, a nontrivial boundary would have weight at least $2^{l_j}\ge2M_j$, impossible. We can therefore fill the surviving terminal squares by I §6.1 with the actual area cost already budgeted in I §7.2. Only these actual fillings are kept. The entire argument works in descending order of the families, giving (I3).

## 6. A planar graph at an explicit depth

Let $T_1=2$, $T_{i+1}=2^{T_i}$, and write $E_j$ for $j$ iterations of $x\mapsto 2^x$. Put

$$
 \begin{aligned}
 L&=T_7/2^{32},&
 u&=2^{\lceil(L-13)/2\rceil-6},\\
 Z&=(65568+u)^{2^{22}},&
 I&=E_3(Z-1),\qquad h_0=E_2(Z-2).
 \end{aligned}
 \tag{GN15}
$$

**Corollary.** The induced unit-distance graph on $\mathcal C_I^2$ has fewer than $T_{12}$ vertices and needs at least six colours. The same holds on $\mathcal S_{h_0}^2$ of [the branching construction, (BB16)](hadwiger-nelson-branches.md). For this second graph each coordinate has degree below $T_{11}$ and admits an integer polynomial and dyadic isolating interval with height and absolute endpoint data below $T_{12}$. In either case take an inclusion-minimal induced subgraph still needing at least six colours to obtain chromatic number exactly six.

### 6.1. Applying the growth result

Use all five families of the [fixed tower argument](hadwiger-nelson-plane-fixed.md), here called TT. The following changes to (TT3) suffice.

* Set $D_1=2^{-300}$. At each family set $M_j=n_j$, $R_j=D_j$ in (GN1) to define $\rho_j,B_j^0$.
* Take $t_j=[2^{-6}\rho_j]_2$ as in TT and put $D_{j+1}=[2^{-8}\min(t_j,B_j^0)]_2$. Here $[x]_2$ is the largest power of two at most $x$.

Use these $t_j$ as the half-sides $a_j$ of the filling lemma. Indeed $t_j<\rho_j/16$. With $B=D_6$ and $R_v$ as in (TT6) we have $R_v+\sum_{k>j}D_k<2D_{j+1}$, so all hypotheses about budgets hold. The angular arguments of TT §1 need only the chosen accuracy, separation ranges and radii at their prescribed times. In particular $t_j/4<b$ at every cycle request of upper separation $b$, since the divisor in (GN1) already includes $M_j\ge C(b)$ of (TT2). The earlier arguments do not require the original growth factor.

Now use the single list of [the sample-circle proof](hadwiger-nelson-plane-protected.md), (SC2)–(SC11), and use the present filling lemma in its assembly. The map and final five-chromatic test are exactly those of the [one-colouring argument](hadwiger-nelson-plane.md), §§5–6. This gives the same assertion that every raw step colouring has unit conflict greater than the minimum $\epsilon$ of the tolerances in (SC2), with the changed schedule.

### 6.2. Counting the depths

All scalars and their reciprocals through all five families, and $10U$ in §4 of the sample-circle proof, are now bounded by

$$
 2^{\,2^{20012}} < G_6=2^{\sqrt{T_5}}=2^{\,2^{32768}} .
 \tag{GN16}
$$

In fact start with $2^{4096}$ and use the ordinary operations of TT §5. A bound $X$ can be replaced by $X^4$ at each operation. In (GN1) use $(4M_j)^{1024}$ to bound the variable power from above and one to bound it from below. This needs one multiplication and ten squarings. The remaining factors, $B_j^0$ and both powers of two for rounding fit in 50 further ordinary operations per family. Thus the whole five-family count still fits the $10^4$ operations of TT §5. For example one can allocate 500 per family for (TT2)–(TT4) with (GN1), 500 per mask for (TT7), (O6) and its mesh, 250 per formula in (O7)–(O12) and (AA1)–(AA2), and 1000 more for (TT5)–(TT6) and the elementary bounds before the depth iteration. The 500 per mask cover the auxiliary Lipschitz constant by fixed powers and its mesh. The exponential definition of $\mu$ in (O5) has already been replaced in (TT5). Finally $(2^{4096})^{4^{10000}}=2^{2^{20012}}$.

The logarithmic calculation for each interval of (SC2) is unchanged. Hence

$$
 \log_2(1/\epsilon)<2^{10U}\le 2^{G_6}\le G_7=2^{\lfloor\sqrt{T_6}\rfloor}.
 \tag{GN17}
$$

In particular $\log_2(1/\epsilon)<T_7/2^{42}$. For $L$ in (GN15) we have $2^{11}2^{26}\sqrt{2^{13-L}}\le\epsilon$. Thus the [single shell](hadwiger-nelson-shell.md) at this depth satisfies (B8). Use the labelled coefficients in (B9), with objective gap $3/4$ and Fourier margin at least $17/80$. Equations (B10)–(B12) give normalized gap at least $1/u$. Since $\log_2 Z\le 2^{22}L<T_7$, the vertex bound $E_4(Z)$ from (BB2) is below $T_{12}$. The same inequality and $E_3(Z)<T_{11}$ give the claimed coordinate bounds for (BB16).

## 7. Arithmetic and checks

The time levels and the reductions of words are finite. Each call to a temporary filling is the finite cancellation procedure of I §6.1. The only new analytic tests are on bounded intervals or disks. The solution in (GN8) has a positive derivative lower bound in the unknown, so it has a uniform bisection modulus. The parameter exclusions in §3.2 use interval lengths with strict slack. One can use successive one-dimensional integrations by subdivision. For example, outside arbitrarily thin margins of the distance tests the decisions are constant under sufficiently small perturbations, by the explicit derivative bounds. The margins have arbitrarily small measure by the same projections that prove avoidance.

The integration of differing endpoint colours in §3.3 uses a translation and an integral of a set of pairs of points in two disks. In the application all colour sets are cell unions and the true exceptional sets use cell boundaries, squares and finitely many circular annuli. The corresponding area comparisons can be made by subdivision, as in I §8. Each finite chain in §4 uses a mesh chosen from the displayed parameters. Thus the proof has the same informal $\mathsf{ACA}_0$ interpretation as the previous filling lemma.

The [exact checks](../scripts/check_hn_growth.py) cover the scalar and tower comparisons, the four-edge equation in a range of examples and the weight induction on small partitions. These checks illustrate the finite calculations. The uniform binary transport, area estimates and topological inferences are paper arguments.
