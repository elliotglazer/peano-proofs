# A finite lower bound for four-colour conflict on the unit sphere

**Research draft.** This is the spherical input to the [eight-colour application](hadwiger-nelson-eight.md). On the unit two-sphere in three-space, let a random unit chord have a uniform first endpoint and a uniform second endpoint on its circle of neighbours. We give a candidate explicit constant $\eta_4>0$ such that every measurable four-colouring gives a monochromatic chord with probability **greater than** $\eta_4$. Only finite cell colourings, including intersections of a spatial grid with a translated sphere, are needed for the arithmetic application. For completed surface measure take Borel representatives, which preserve conflict since each marginal is uniform.

The qualitative obstruction and the use of the two-step walk come from [Pelleriti, *Unit-distance colorings of Euclidean three-space*, §3](https://lemmata.iol.berlin/three-space-coloring), following the measurable sphere obstruction of Malen cited there. We use four successive scales of approximation and an odd return on a neighbour circle. Merely knowing that one irrational rotation admits no measurable alternating two-colouring gives no uniform lower bound on the proportion of violations.

## 1. Two estimates on the sphere

Write $\sigma$ for normalised surface area, $N(x)=\{y:x\cdot y=1/2\}$, and $T$ for averaging over $N(x)$ with normalised arclength. This operator is self-adjoint by chord reversal. For a vector of colour fractions $f=(f_i)_{i=1}^4$ write $\mathcal C(f)=\sum_i\langle f_i,Tf_i\rangle$. Hard colours have $f_i$ equal to their indicator functions.

### 1.1. The two-step kernel

After two steps from $x$, height $t$ in direction $x$ has the law of $1/4+(3/4)\cos\phi$ for uniform angle $\phi$, by resolving the second step along the first endpoint and perpendicular to it. Longitude is uniform. Since the sphere has height density $1/2$, the kernel against $\sigma$ is

$$
 K(t)=\frac{2\,1_{-1/2<t<1}}{\pi\sqrt{(1-t)(t+1/2)}}
\tag{S1}
$$

with zero value off the open interval. Put $u=\min(1-t,t+1/2)$ in this interval. Then $K(t)\le1/\sqrt u$, $|K'(t)|\le u^{-3/2}$, and the mass with $u\le b$ is at most $2\sqrt b$. Hence for every $x$ and a set $E$ of area $e$,

$$
 T^2 1_E(x)\le4\sqrt e.
\tag{S2}
$$

For $e>0$ split at $b=e$, using $e/\sqrt e$ on the complement. Area zero follows by the same estimate with arbitrarily small $b$.

Let $P_l$ average on a finite partition into cells of chord diameter at most $H\le2^{-8}$. A function $h$ bounded in absolute value by one with zero mean on each cell satisfies

$$
 \|T^2 h\|_\infty\le8H^{1/4},\qquad
 \|Th\|_2\le3H^{1/8}.
\tag{S3}
$$

For fixed $x$ the height varies by at most $H$ on each cell. Cells meeting the inner endpoint strips $0<u\le\sqrt H$ contribute in total at most $2\sqrt{\sqrt H+H}$, including any cells crossing the endpoints. On the remaining cells inside the support subtract a constant kernel value on each, using oscillation at most $H(\sqrt H)^{-3/2}$. Cells outside the support cost zero. This proves the first estimate. The second follows by self-adjointness. In particular

$$
 \mathcal C(P_l f)\le\mathcal C(f)+32H^{1/8}
\tag{S4}
$$

by taking $h=f_i-P_l f_i$ and moving $T$ onto this difference in each of two terms per colour.

### 1.2. Purity from local rotations

For $0<s\le1$ let $\mathcal D_s$ be the rotations of operator distance at most $s$ from the identity. Under uniform rotation write $m_s$ for their probability. One can generate a rotation by a uniform first column and a uniform perpendicular second column, with the third chosen by orientation. This law is left invariant. Its inverse law is right invariant, and the product of independent samples of the inverse law and this law has each law by conditioning in the two orders. Thus it is also right invariant.

For any fixed $x$, the image $Rx$ is uniform and, given it, the remaining roll is uniform. A chord ball $B_s(x)$ has area $s^2/4$. Conditional on the image, two admissible rolls differ by a planar rotation of chord at most $2s$, giving conditional probability at most $s$ by the chord-angle inequality. Conversely, images within $s/2$ can be attained by a rotation of norm distance at most $s/2$, followed by a roll of angle at most $s/2$ in absolute value. This roll event has probability at least $s/8$. Consequently

$$
 s^3/128\le m_s\le s^3/4,\qquad
 \Pr\{Rx\in E\mid R\in\mathcal D_s\}
 \le 32\,\frac{\sigma(E\cap B_s(x))}{\sigma(B_s(x))}.
\tag{S5}
$$

Fix a hard colouring $c$ and use $p_i^s(x)$ for the conditional probability of label $i$ in (S5). If its chord conflict is $\gamma$, then on **every** unit chord $xy$,

$$
 p_i^s(x)+p_i^s(y)\le1+\gamma/m_s .
\tag{S6}
$$

In fact a common unrestricted rotation of $xy$ is a random chord. Conditioning costs at most the reciprocal probability of the conditioning event.

Set $a=2^{-14}$ and $b=2^{-20}$. Say a point is pure at scale $s$ if one label has probability at least $1-a$, and very pure if it has probability at least $1-b$. Two points at distance at most $s/2$ with probabilities at least $1-6a$ on their respective labels must have the same such label. Indeed if $Vx=y$ with $\|V-I\|\le s/2$, the rotations $R$ at $x$ and $RV^{-1}$ at $y$ agree on the image for every $R\in\mathcal D_{s/2}$. The two exceptional sets have total mass at most $12a m_s<m_{s/2}$ by (S5). The same comparison using nested rotation balls shows that a point pure at scales $s$ and $s/2$ has the same pure label at both.

## 2. Nearly alternating neighbour circles

Successive points on $N(x)$ a unit apart differ in angle by $\theta$ with $\cos\theta=1/3$ since its radius is $\sqrt3/2$. For every $s\in(0,1]$ put

$$
 L_s=\lceil32/s\rceil,\qquad B(s)=32L_s3^{L_s},\qquad
 \tau(s)=1/(16(B(s)+1)).
\tag{S7}
$$

There is an odd $m\le B(s)$ for which $m$ forward steps on any such circle move a point by at most $s/2$. To see this, $z=(1+2i\sqrt2)/3$ is not a root of unity, since then $z+z^{-1}=2/3$ would be a rational algebraic integer. Among $0,2\theta,\dots,2L_s\theta$ modulo $2\pi$ two are within $2\pi/L_s$. For their difference $2d\theta$ the nonzero circular angle $\beta$ in absolute value is at least $3^{-L_s}$, since $1-\operatorname{Re}z^{2d}$ is a positive multiple of $3^{-2d}$ and $1-\cos\beta\le\beta^2/2$. Starting at $\theta$ and adding the signed increment at most $\lceil2\pi/\beta\rceil$ times brings the angle within $\beta$ of zero. The resulting odd step count satisfies (S7).

Consider dyadic scales $s_1>s_2>s_3>s_4$. For now assume a hard colouring satisfies $\gamma\le2^{-30}s_4^3$, so the error in (S6) is at most $b$ at every scale used. Suppose for $i=1,\dots,4$ there are sets $E_i$ of area at most $e_i$ such that outside $E_i$ the actual colour is very pure at **every dyadic scale** from $s_i$ down to $s_4$ inclusive. The required area bounds are as follows. All quantities in each row are known before choosing that row's $s_i$.

| $i$ | $d_i$ | $\alpha_i$ | $e_i$ |
|---:|---:|---:|---:|
| 1 | $1/16$ | $1/16$ | $(d_i\alpha_i/16)^2$ |
| 2 | $1/16$ | $\tau(s_1)$ | $(d_i\alpha_i/16)^2$ |
| 3 | $\tau(s_2)$ | $1/16$ | $(d_i\alpha_i/16)^2$ |
| 4 | $\tau(s_2)$ | $\tau(s_3)$ | $(d_i\alpha_i/16)^2$ |

**First pair of scales.** Fix any $x$. For all but a fraction at most $1/16$ of $y\in N(x)$, the fractions of $E_1,E_2$ on $N(y)$ are at most $\alpha_1,\alpha_2$ respectively. Indeed by (S2) and Markov, failure for index $i$ costs at most $4\sqrt{e_i}/\alpha_i=d_i/4$.

Every such $y$ is pure at every dyadic $s$ between $s_2$ and $s_4$. Otherwise two labels each have frequency at least $a/3$ there. On $N(y)$ outside $E_2$ neither can be the actual label by (S6), since $a/3>2b$. Neighbouring points at unit chord outside $E_2$ must have distinct labels by the same inequality. They therefore alternate between the other two labels.

Take the odd return $m$ for $s_1$. A uniform start on $N(y)$ gives a chain of $m+1$ points all outside $E_2$, with both endpoints also outside $E_1$, for some choice of start. The excluded fraction is at most $(m+1)\tau(s_1)+2/16<1$. The endpoints must have different labels by alternation. They are within $s_1/2$ and very pure at $s_1$, a contradiction. Only the two endpoints needed the coarser purity test.

**Second pair of scales.** The same argument using rows 3 and 4 shows that for every $x$, all but a fraction at most $\tau(s_2)$ of $y\in N(x)$ are pure at $s_4$. The two passes supply different error budgets on the same circle.

**Final circle.** If some $x$ has two labels of probability at least $2a$ at $s_4$, the pure points of $N(x)$ at $s_4$ must avoid both labels in their pure choices, and adjacent pure points must alternate these choices. Here we use the high-probability labels, which can differ from the colours at the individual points. Choose the odd return for $s_2$. By the second pass all $m+1$ points can be made pure at $s_4$, and by the first pass both endpoints can also be made pure at every dyadic scale from $s_2$ to $s_4$. The same union bound applies. The endpoint labels agree at $s_2$ by closeness, and agree with their respective labels at $s_4$ by nesting. This again contradicts alternation.

There is an equivalent way to select the final chain using only integrals of the explicit sets $E_i$. At its two endpoints count $T1_{E_i}/\alpha_i$ for $i=1,2$, and at each of its $m+1$ points count the same terms for $i=3,4$. By (S2) the expected sum is at most $2(1/32)+(m+1)\tau(s_2)/2<1$. Any choice with sum below one passes all the needed tests. This avoids forming a measurable set by quantifying over the smaller scales.

Thus at every $x$ one label has probability at least $1-6a$ at $s_4$. It is constant on the sphere by the comparison at distance $s_4/2$ and subdivision of great-circle arcs. This contradicts (S6) at any unit chord.

## 3. Preparing all four scales in advance

Use longitude divided by $2\pi$ and rescaled height $(1+t)/2$ as coordinates in the unit square. Their law is uniform. Partition into dyadic squares of side $2^{-j}$, with consistent half-open boundary conventions, longitude zero at both poles and the uppermost height included in the last bin. These partitions are nested. The induced chord diameter is at most $H_j=12\cdot2^{-j/2}$ since the horizontal radius changes by at most $2\cdot2^{-j/2}$ and the angle by at most $2\pi 2^{-j}$. A chord neighbourhood of width $s\le1$ of the partition boundaries has area at most $4(2^j+1)s$, by the height strips and the great circles containing the meridians.

The following finite tree fixes the constant. Start row 1 at depth 1 with previous scale $s_0=1$. A call at row $i$ and starting depth $j$ knows the chosen earlier scales. Compute $e_i$ from §2 and set

$$
 \Delta_i=(2^{-42} e_i)^2,\qquad J_i=1+\lceil1/\Delta_i\rceil .
\tag{S8}
$$

Prepare $J_i$ disjoint intervals successively. For the first one let $j_i=j$. For each one choose the largest dyadic power $s_i$ with

$$
 s_i\le\min(s_{i-1}/2,\ e_i\,2^{-j_i-6}).
\tag{S9}
$$

* For $i<4$, run the entire next row starting at $j_i+1$, with this choice of $s_i$. Use its last terminal depth as the right endpoint of the current interval.
* For $i=4$, take the least even $l>j_4$ with

$$
 H_l\le2^{-8},\qquad 32 H_l^{1/8}\le2^{-38}s_4^3 .
\tag{S10}
$$

Use $l$ as the right endpoint. Record this leaf's value $2^{-38}s_4^3$.

In either case start the next interval at one plus the right endpoint. Return the final right endpoint after $J_i$ intervals. Define

$$
 \eta_4=\min_{\text{all leaves}}2^{-38}s_4^3 .
\tag{S11}
$$

This is a positive rational defined by fixed-depth primitive recursion. All powers and comparisons in (S7)–(S11) are integer or rational calculations after clearing roots. For example (S10) is met as soon as $2^{l/2}\ge\max(12\cdot2^8,12(32\cdot2^{38}/s_4^3)^8)$.

Suppose an initial hard colouring $f$ has $\mathcal C(f)\le\eta_4$. Write $f^j=P_j f$ for its four fractions on the level-$j$ cells. The energies $\mathcal E_j=\int\sum_i(f_i^j)^2$ lie in $[0,1]$ and satisfy

$$
 \mathcal E_l-\mathcal E_j=\int\sum_i(f_i^l-f_i^j)^2\quad(l\ge j)
$$

by cell averaging. At row 1 choose an interval with increase below $\Delta_1$, using disjointness and (S8). Recurse inside that interval. Thus along the selected branch the **same** terminal $l$ satisfies $\mathcal E_l-\mathcal E_{j_i}<\Delta_i$ at every row. No desired accuracy there depends on a scale chosen subsequently.

**One hard colouring.** For a probability vector $p$ pick the first label with $p_i\ge u$, with a common threshold $u$ uniform on $[1/8,1/4]$. The probability of different choices on $p,p'$ is at most $8\|p-p'\|_1$ by the union bound. At each row the expected disagreement area of the hard fields from $f^l,f^{j_i}$ is therefore at most $16\sqrt{\Delta_i}$. Markov and the union bound choose one $u$ giving disagreement area at most $2^{-34}e_i$ at every row. This selection needs only finitely many threshold intervals. Denote the terminal hard field by $c$, the other four by $c_i$. Whenever $c$ chooses a label, its terminal fraction is at least $1/8$. By (S4), (S10) and (S11), its conflict is at most

$$
 64\,\mathcal C(f^l)\le64(\eta_4+32H_l^{1/8})\le2^{-30}s_4^3 .
$$

**All intermediate scales at once.** At row $i$ put $D_i=\{c\ne c_i\}$. Exclude this set and the $s_i$ neighbourhood of the boundaries at $j_i$. For $s=s_i,s_i/2,\ldots,s_4$ also exclude the centres of all caps $B_s(x)$ with $D_i$ fraction greater than $b/32$. Off the excluded sets, (S5) implies that $c(x)$ is very pure at every one of these scales.

Here is a finite cover for the last exclusion with no factor for the number of scales. For each $s$ take a finite $s/2$ net by one point in each sufficiently fine dyadic cell. Keep radius-$2s$ caps at these net points if their $D_i$ fraction is greater than $b/128$. Every bad radius-$s$ cap is contained in a kept one, since the area increases by a factor of four. Greedily take disjoint kept caps in nonincreasing order of radius. Their threefold enlargements cover all kept caps by the triangle inequality. Their total enlarged area is at most $(9\cdot128/b)\sigma(D_i)$. Use these enlargements in the exceptional set $E_i$. Then (S9) gives

$$
 \sigma(E_i)\le(1+1152/b)2^{-34}e_i+4(2^{j_i}+1)s_i\le e_i .
$$

This verifies the four hypotheses of §2 and gives the contradiction. The whole preparation, including the smallest allowed chord conflict, is independent of the original colouring.

## 4. Arithmetic scope

For the application it suffices to take $f$ given by finitely many rectangular cells in three-space restricted to a translated sphere. Longitude cells at dyadic angles have algebraic boundary planes. All threshold choices above reduce to finite lists of real comparisons. The final exceptional sets use finite caps, cells and their boundary strips. The cap and frame estimates are ordinary finite-dimensional integrals. Equivalently, (S1) can be integrated after removing endpoint strips with the explicit loss in §1.1. The same cap, height and angle parametrisations give the chord and rotation laws without a compactness argument over colourings.

For readers tracking the $\mathsf{ACA}_0$ claim, the relevant integrals here and in the three-dimensional application use bounded sets cut out by polynomial inequalities in fixed-dimensional charts. One may use rational stereographic coordinates on spheres and rational rotation charts, cutting off the chart tails by the cap measure, and the elementary height-angle descriptions for product laws. To approximate a bounded indicator integral, clear positive denominators, discard identically zero polynomials after testing their coefficients, and subdivide compact chart boxes using interval enclosures. The unresolved volume tends to zero for each remaining polynomial. Induct on the number of variables by excluding a small neighbourhood of the common zero set of its coefficient polynomials, then use the univariate root bound on the remaining fibres. A direct sublevel estimate is given in the [three-dimensional argument](hadwiger-nelson-eight.md). The final chain selection in §2 requires a point at which a sum of circle averages is strictly below one. In the finite cell case take the partition boundary neighbourhoods to be the height and meridian strips used in their area bound. Then $E_i$ has boundary in finitely many planes on the sphere. The function $T1_{E_i}(y)$ is continuous except possibly at the finitely many $y$ for which a whole neighbour circle lies in one of these planes. Elsewhere the intersection consists of finitely many points, and nearby circles differ in membership only on arcs of vanishing total length, by rotating them into one another. Thus the strict inequality holds on an open arc of the starting circle, since its mean is strictly below one. Algebraic choices suffice for algebraic centres. The preceding two selections merely avoid finitely many arcs and points on a circle. Even for a coincident boundary plane, membership is decided there by the remaining finite comparisons. Boundary conventions on an identically zero relation are handled before subdivision. Finitely many such decisions, including comparisons with real parameters, use arithmetical comprehension. Only the verification of inequalities uses these integrals. The bounds in (S7)–(S11) and the graph construction require no oracle for them.
