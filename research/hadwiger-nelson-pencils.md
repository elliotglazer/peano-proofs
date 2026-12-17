# A finite pencil and annulus argument on the sphere

**Research draft.** We adapt [Nico Pelleriti, §§5, 7–8](https://lemmata.iol.berlin/three-space-nine). The aim is a positive quantitative gap on five-colourings of the unit sphere. We use (S1)–(S11) of the [four-colour estimate](hadwiger-nelson-sphere.md), (Q3)–(Q6) of the [spherical tests](hadwiger-nelson-rainbow.md), the [angular estimates](hadwiger-nelson-angular.md) and the [sector argument](hadwiger-nelson-sectors.md).

With $\sigma$ denoting probability area, write $C(f)$ for the monochromatic probability on a random ordered unit chord. For an axis uniform on $S^2$ and a height of density $2t$ on $[0,1]$, let $M(f)$ be the mean of the smallest of the five colour fractions on the resulting plane circle, measured by arclength. Set

$$
 E(f)=C(f)+M(f).
$$

**Claim.** The positive rational $\epsilon_5$ specified in §§1 and 5 satisfies $E(f)>\epsilon_5$ for every finite cell five-colouring. The proof works for measurable colourings as well. In particular it gives a numerical alternative to using the qualitative rainbow-circle theorem as a termination argument in (Q7).

The main geometric issue is the possibility of many small regions where four colours come together. We count only those regions whose boundary map winds around a cycle. A winding around five colours is excluded on the boundary circle itself. With four colours, projection from a distant point of the fifth colour gives a family of pencils of lines, each pencil consisting of the lines through one projected centre. Two pencils with the same frequent line profiles force three frequent pairs sharing a label. We show that all three pairs must then occur as edges in the graph of (Z3), which is impossible on a square. A packing bound and a finite list of annuli suffice.

## 1. Scheduling the hard colourings

We begin with a finite rule that turns the choices of radii and cutoffs below into a bound. All requested tolerances can be reduced to positive dyadic powers by rounding down. A request with tolerance $d\le1$ asks for a hard field on the depth-$v$ longitude and height partition of (S8) agreeing with the **final** hard colouring outside area $d$. The tolerance is fixed before $v$ is chosen. We use six requests in the angular estimates and two more for local purity. In addition there is one choice of a minimum cell occupancy and one energy interval for reserving cells.

### 1.1. The finite recursion

Use the dyadic averaging operators $P_j$ of §3 of the four-colour estimate, with cell diameter bounded by $H_j=12\cdot2^{-j/2}$. Begin at depth 1. An energy request of size $\Delta$ prepares $1+\lceil1/\Delta\rceil$ disjoint depth intervals. For each interval use its starting depth $v$ as the reply and run the rest of the construction starting at $v+1$. Its right endpoint is the largest terminal depth used in that continuation. Start the next interval one level later. Increasing the starting depth to any specified finite lower bound is allowed.

* For each of the first six requests with tolerance $d$ take $\Delta=(2^{-20}d)^2$.
* The occupancy stage specifies a medium depth $v_m$ at least as large as the current one. Write $P=4^{v_m}$ for its number of cells. Start $\theta$ at a positive dyadic power at most $2^{-16}$ times the minimum of the preceding tolerances, using the largest such power. Prepare $5P+1$ consecutive intervals $[\theta',\theta)$ as follows. Given $\theta$, use the occupancy bound $\omega=\theta/(64P)$ in the continuation. Run the whole continuation as described below. Choose $\theta'$ as the largest dyadic power at most $\theta^2\gamma_{\min}/2^{20}$, where $\gamma_{\min}\le1$ is the smallest requested upper bound on $E$ at its leaves. Then replace $\theta$ by $\theta'$ for the next trial. Each trial can start at the same depth $v_m+1$. For earlier energy requests return the largest depth over all trials.
* Within a trial first use an energy request of size $\Delta=\theta^3/(2^{14}P)$, with starting depth $v_*$ large enough that $\theta\,4^{v_*-v_m}/32$ is an integer. This depth is used for the reservations. For each of the two subsequent requests with tolerance $d$ take $\Delta=(2^{-20}d\theta)^2$.
* A leaf specifies a desired $0<\gamma\le1$ for the hard colouring. Take the least even terminal $l$ at least the current depth with $H_l\le2^{-8}$ and $40H_l^{1/8}\le\theta^2\gamma/2^{10}$.

The output of the entire construction is

$$
 \epsilon_5=\min_{\rm leaves}2^{-20}\theta^2\gamma .
\tag{H1}
$$

The four angular tolerances of (Z14) come first. After them compute the parameters in (J1) from $\mu,\zeta$ in (Z14). Write $h_J,d_J,t_*,\sigma_J$ for $h,d,t_*,\sigma$ of that formula. For the next two requests use §4 of the angular estimates with

$$
 \mathcal T=\{\sigma_J,h_J/4,d_J/16,t_*\},\qquad
 \eta=\min(\mu/4,\sigma_J).
\tag{H2}
$$

The sector obstruction applies to the conclusions of §1.2 there. In particular the required contact margins and the error for the two common neighbours are covered by (H2). No further angular approximation request depends on the annulus radii. The remaining instructions, beginning with $v_m$, are in §5. The intervening sections give the estimates explaining those instructions.

### 1.2. Verification of the rule

Suppose the input hard field $f^0$ satisfies $E(f^0)\le\epsilon_5$. For the first six choices use the energies $\sum_i\|P_j f_i^0\|_2^2$. These increase from at least zero to at most one. Their increments are sums of squared distances between the corresponding vectors of cell fractions. At each request some interval has increase below $\Delta$ by disjointness. Recurse into this interval. The terminal depth then satisfies the same energy difference bound from its starting depth.

At the medium stage some trial interval $[\theta',\theta)$ contains none of the $5P$ fractions of $f^0$. On each medium cell move all the colours of fraction less than $\theta'$ to a most frequent colour there, giving $f^1$. Call the remaining colours on the cell active. Their fractions are at least $\theta$. The area changed is at most $5\theta'$, and $E(f^1)\le E(f^0)+20\theta'$ by the two endpoint marginals for $C$ and the uniform spherical marginal for $M$. Now use the energies of $f^1$ to answer the reservation request and the last two requests. These operations occur within the earlier intervals.

In each medium cell reserve a fraction $\theta/32$ of its depth-$v_*$ cells for each active colour in turn, requiring that colour to have fraction at least $\theta/2$ on each reserved cell. Its mean guarantees eligibility on at least a fraction $\theta/2$ and earlier reservations occupy at most $4\theta/32$.

Use a common uniform number $U$ in $[0,1]$. On an ordinary probability vector take the first label of mass at least $(1+U)/10$. On a reserved cell place the reserved label first and use threshold $(1+U)\theta/8$. Apply these rules to $P_l f^1$ to get the final hard field $f$. On each medium cell every active colour occupies area at least $\omega$. In fact each of its reserved subcells contributes everywhere except where the terminal fraction drops below $\theta/4$. The total area of such failures is at most

$$
 (16/\theta^2)\Delta=\theta/(2^{10}P)
$$

by the reservation energy inequality. No other colour occurs there.

For the first six approximants apply the ordinary rule to $P_v f^0$. The expected disagreement area with $f$ is at most

$$
 10\sqrt{5\Delta}+100\theta'+5\theta/32<d/32 .
$$

The first two terms follow by testing each threshold crossing and bounding the integrated sum of absolute fraction differences, the last by charging all reservations. For the last two approximants apply the final rule on $P_v f^1$, using the same reservations. The expected disagreement area is at most $(10/\theta)\sqrt{5\Delta}<d/32$. Markov's inequality and the union bound give a common successful $U$. This requires only the finite list of threshold intervals.

Every selected label has terminal density at least $\theta/8$. Hence (Q6) gives

$$
 E(f)\le (8/\theta)^2 E(P_l f^1)
 \le (8/\theta)^2(\epsilon_5+20\theta'+40H_l^{1/8})<\gamma .
\tag{H3}
$$

Thus it suffices to rule out the resulting hard field with the precisions requested in §5.

## 2. Uniform estimates and choice of scales

Write $T$ for unit-neighbour averaging on $S^2$. As in (Z1), $G$ will be a set on which all unit chords are proper, $b=\sigma(G^c)$ and $W=1_{G^c}+\sum_i f_iTf_i$. Thus $\int W=b+C$, writing $C=C(f)$. For $0<\tau\le1$ and $0<h\le1/64$ call a pair $y,z$ bad for this test if it has different labels $i=f(y),j=f(z)$, has $|y-z|\le4h$ and satisfies

$$
 Tf_i(y)+Tf_j(y)>\tau\quad\text{or}\quad TW(y)>\tau.
\tag{H4}
$$

Use product measure $\sigma\otimes\sigma$ for these pairs. For a pair with two different labels within distance $4h$ that is not bad, the first endpoint is a witness for the corresponding graph edge at every pole within $B$ of it when $\tau\le\tau_0$.

### 2.1. A finite sum of neighbour-circle variations

Given $0<\delta,\tau\le1$ and a dyadic power $0<H\le1/64$, list

$$
 n=\left\lceil\frac{2^{22}}{\delta\tau^2}\right\rceil,\qquad
 h=H2^{-j}\ (0\le j<n),\qquad
 h_{\min}=H2^{1-n},\qquad k=\delta\tau h_{\min}2^{-10}.
\tag{H5}
$$

If $C+b\le k$, then for some listed $h$ the bad-pair measure is at most $\delta h^3$.

Here is a proof with a summable version of Pelleriti's Theorem 12. Put $g_i=Tf_i$. For the listed scales,

$$
 \sum_h h^{-3}\sum_i\iint_{|y-z|\le4h}|g_i(y)-g_i(z)|^2
                   \,d\sigma(y)\,d\sigma(z)\le2^{13}.
\tag{H6}
$$

To check this first use polynomials on the sphere. Averaging on the latitude of height $t$ relative to a pole acts on the degree-$l$ space orthogonal to lower degrees by the scalar

$$
 \lambda_l(t)=\frac1\pi\int_0^\pi(t+i\sqrt{1-t^2}\cos s)^l\,ds .
$$

Indeed powers of linear forms span homogeneous polynomials by expansion or polarization. For a fixed unit vector $a$, averaging $(a\cdot y)^l$ at pole $x$ gives a polynomial in $a\cdot x$ by integrating the longitude. Odd powers of the transverse cosine vanish. The highest coefficient is the displayed scalar, since the transverse square contributes $1-(a\cdot x)^2$. The operator is self-adjoint by reversal, so the lower-degree terms disappear on the orthogonal complement.

For $l\ge1$ we have $|\lambda_l(1/2)|\le4/\sqrt l$ by bounding the integrand modulus by $\exp(-3l\sin^2 s/8)$ and using $\sin s\ge2s/\pi$ on the first half. For chord length $d=\sqrt{2(1-t)}$ we also have $|1-\lambda_l(t)|\le\min(2,l^2d^2)$. In fact the complex base $z$ has $|z|\le1$, $|z-1|\le d$. In $z^l-1-l(z-1)$ the remainder is bounded by $\binom l2 d^2$ by telescoping twice. The mean of $z-1$ is $-d^2/2$.

For this degree and a fixed chord length $d$, squared variation contributes $2|\lambda_l(1/2)|^2(1-\lambda_l(t))$ times the original squared norm. The region $d\le4h$ has probability $4h^2$. After division by $h^3$ the resulting factor is at most $2^{11}\min(lh,1/(lh))$. Its dyadic sum is at most $2^{13}$. The constant degree has zero variation. Summing squared norms proves (H6). For finite cell indicators one may replace plane inequalities by linear ramps in narrow strips and approximate the ramps by one-variable Bernstein polynomials. The strips have explicit small area by the uniform height law, and the Bernstein error of a Lipschitz function on $[0,1]$ is at most its Lipschitz bound divided by twice the square root of the degree by the binomial variance. The listed sum is finite and averaging contracts $L^2$, so this approximation passes the estimate to the indicators.

To prove (H5), charging $Tf_i(y)>\tau/4$, $Tf_j(z)>\tau/4$ and $TW(y)>\tau$ costs at most $2^6h^2(C+b)/\tau$ by Markov and the cap area. On any remaining bad pair $|g_j(y)-g_j(z)|>\tau/2$. Use (H6) and select a scale with normalised variation at most $2^{13}/n$. This proves the assertion.

### 2.2. Two kinds of purity

For $0<r\le1/2$, let $p_i^r(x)$ be the chance of label $i$ at $Rx$ for a uniform rotation conditioned on $\|R-I\|\le r$. We use (S5)–(S6) and

$$
 |p_i^r(x)-p_i^r(y)|\le2^{12}|x-y|/r .
\tag{H7}
$$

Indeed right translation by a rotation taking $x$ to $y$ moves the operator norm distance to the identity by at most $|x-y|$. The mass $m_s$ of a rotation ball has derivative at most $s^2$ for $s\le1$. One can see this by mapping a uniform unit quaternion to its rotation. Left and right multiplications preserve area, so the law is uniform. If $\phi$ is the smaller angle to either real pole of the quaternion sphere, the distance is $2\sin\phi$ and the area density is $(4/\pi)\sin^2\phi$ on $[0,\pi/2]$. The derivative estimate follows directly. Divide the mass of the boundary strip by $m_r\ge r^3/128$ to get (H7), using the trivial bound one if $|x-y|>r$.

Here is the purity request used twice below. Given $0<\Omega,\xi<1$, request a hard approximant at depth $v$ with disagreement area at most $2^{-20}\Omega\xi$. Set

$$
 H=\text{largest dyadic power at most }\Omega\,2^{-v-12}.
\tag{H8}
$$

For any finite list of dyadic powers $r\le H$, there is a set of area at least $1-\Omega$ on which the actual label has fraction at least $1-\xi$ in **each** chord cap of radius $r$ from the list. Thus its rotation probability is at least $1-32\xi$ by (S5). The list may be specified after $H$.

Indeed remove the disagreement set and the $H$-neighbourhood of the approximant boundaries. The latter costs at most $4(2^v+1)H$ by the dyadic partition estimate in §3 of the four-colour argument. For each listed $r$ take a finite $r/2$-net. If a radius-$r$ cap has disagreement fraction greater than $\xi$, some radius-$2r$ net cap containing it has disagreement fraction greater than $\xi/4$. Greedily take disjoint such net caps in decreasing radius and remove their threefold enlargements. These cover all the bad caps and cost at most $36/\xi$ times the total disagreement area. This proves (H8). The deletions can be chosen by finite cell and cap tests. In particular, for one single radius $H$, if $C\le H^3 2^{-12}$ and $\xi\le2^{-10}$, the surviving set is proper on all unit chords by (S6).

## 3. Excluding five prescribed colours on a circle

We give two bounds. The first applies at one scale to all five positions. The second permits one exceptionally rare label close to a pole while the other four positions are almost pure on a larger scale.

### 3.1. Five nearly pure positions

Set $\alpha=2^{-7}$. Suppose five prescribed points $x_i$ on one plane section have $p_i^h(x_i)\ge1-5\alpha$ for each $i$, with $0<h<1/4$. Then

$$
 M(f)\ge2^{-108}h^7.
\tag{H9}
$$

Indeed write the circle at height $t\in[0,1]$ and change this height by at most $D=2^{-50}h^2$ in $[0,1]$, keeping the five longitudes fixed. Each movement has chord length at most $3\sqrt D$. By (H7) each new probability is at least $1-6\alpha$. With a common conditional rotation all five prescriptions therefore hold with probability greater than $1/2$. Under an unrestricted rotation their probability is at least $h^3/256$. It is at most the mean smallest colour fraction at the new height, since after the axis is fixed each prescribed position has a uniform roll. The allowed heights have $2t\,dt$ mass at least $D^2$. This proves (H9).

### 3.2. One exceptional pole

Suppose a circle passes through $p$ and four positions $x_1,\ldots,x_4$ each at distance at least $\ell$ from $p$, with $0<\ell\le1/2$. Suppose that on their chord caps of radius $H\le1/4$ these positions have four different prescribed labels with respective fractions at least $1-\xi$, where $\xi\le2^{-100}\ell^{10}$. Suppose also that the remaining label occurs on a set of area at least $m_0$ within chord distance $H/64$ of $p$. Then

$$
 v=2^{-10}H\ell,\qquad L_0=2^{-60}m_0v^6\ell^{11},
 \qquad M(f)\ge L_0^2/2 .
\tag{H10}
$$

Use the experiment with uniform height and five independent points given the circle. Its probability of realizing the five prescribed labels in order is bounded above by the unweighted mean of the smallest fraction. A lower bound $L_0$ in that experiment implies (H10), by deleting the interval $[0,L_0/2)$ and using $2t\ge L_0$ on the rest.

Equivalently use signed uniform height in $[-1,1]$ and uniform axis. The first point $p'$ is uniform on the sphere and, conditional on it, the axis $n$ is uniform. Indeed for fixed axis, uniform signed height and longitude give a uniform point. The circle is the plane through $p'$ with normal $n$. Restrict $p'$ to the indicated fifth-label set. Use a rotation taking $p$ to $p'$ with operator distance at most $H/64$ and transport the original frame by this rotation.

In stereographic coordinates from $p'$, with $p'$ serving as north pole, write

$$
 \Psi(X)=\frac{(2X,|X|^2-1)}{1+|X|^2},\qquad
 d\sigma=\frac{dX}{\pi(1+|X|^2)^2}.
$$

The transported points have plane coordinates of norm at most $2/\ell$. Their line has signed normal offset $b_0$ and orientation $\phi_0$, and write $s_i$ for the coordinate of each mark along the line measured from its closest point to the origin. All five scalar coordinates $b_0,s_i$ have magnitude at most $2/\ell$.

The uniform axis determines a line with normal angle $\phi$ and signed offset $b=n_3/\sqrt{1-n_3^2}$. Its density in $d\phi\,db$ is $1/(4\pi(1+b^2)^{3/2})$. The four remaining independent points on this circle have, in the along-line coordinate $s$, density at least $1/(\pi(1+|X|^2))$ by the length element and the upper circumference $2\pi$. Restrict the six variables $\phi,b,s_1',\ldots,s_4'$ to intervals of radius $v$ about their prescribed values. All resulting coordinates have norm at most $4/\ell$. Thus the joint density there is at least $2^{-52}\ell^{11}$.

For the uniform distribution on this parameter box, each prescribed mark moves by at most $4v/\ell$ in its transported plane, hence by at most $8v/\ell+H/64<H$ on the original sphere. For fixed $\phi$ the plane marginal in $(b,s_i')$ has density at most $1/(4v^2)$. Its density against $\sigma$ is therefore at most $2^{12}/(\ell^4v^2)$. The probability of missing the required colour is at most $2^{12}\xi H^2/(4\ell^4v^2)<1/16$ per mark. Thus more than half the parameter box succeeds, even though the four marks use a common offset. Multiplying the box volume and density by $m_0/2$ proves the required lower bound $L_0$.

## 4. Two pencils and three forced interactions

This is a planar calculation with ordinary Lebesgue measure, angles in radians and lines unoriented. Use the unit disk and parameters

$$
 0<\delta\le2^{-40},\qquad 0<d_0\le\delta^4,\qquad
 a_0=\delta^2,\qquad \rho=d_0\delta^{10}.
\tag{H11}
$$

Let $0<h_{\min}\le\rho/64$. A set $Y$ in the disk misses area at most $\rho^{20}h_{\min}^4$. It has four labels, each on area at least $\delta$ within the disk of radius $1/3$. Assume $Y$ and its classes are given by finite sign conditions. For each of $2^{16}+1$ distinct centres within distance $\delta^4$ of the origin, assume **every** line through that centre sees at most two labels on $Y$. The centres have pairwise distances at least $d_0$.

**Two-pencil lemma.** There is a label $c$ such that for every other label $j$ and every $h_{\min}\le h\le\rho/64$, the area of ordered $j,c$ pairs in $Y$ at distance at most $3h$ is at least $\rho^7 h^3$.

### 4.1. Two centres with a common list

The profile of a line is the set of labels it meets on $Y$. At a centre record the list of profiles occurring on a set of line angles of measure at least $a_0$ in a half-turn. There are fewer than $16$ possible individual profiles, hence at most $2^{16}$ lists. Two centres have identical lists. Translate and rotate to put them at $P=(0,0)$ and $Q=(d,0)$, where $d_0\le d\le2\delta^4$. We retain the original disk for the area conditions. Call a listed profile frequent.

Every frequent profile at $P$ intersects every frequent profile at $Q$. Indeed choose angles $\theta,\phi$ for such profiles, removing the pairs with any of

$$
 |\sin\theta|,\quad |\sin\phi|,\quad|\sin(\phi-\theta)|
$$

below $a_0/16$. A set of measure at least $a_0^2/4$ remains, since each one-variable exclusion has length at most $4a_0/16$. The intersection point of the lines is at distances $r,s$ from the two centres between $d_0 a_0/16$ and $16d/a_0$. It lies inside the disk. The angular pair determines the point injectively and the area Jacobian is $rs/|\sin(\phi-\theta)|$, by differentiating the two polar angle functions at the point. Thus the intersections occupy area at least $d_0^2 a_0^4/2^{10}$, greater than the omitted area. An intersection in $Y$ supplies a common label.

Each of the four labels belongs to a frequent profile. In fact the lines of infrequent profiles through either centre cover area at most $64a_0$ in the disk, by polar coordinates and radial length at most two on either ray. A pairwise intersecting list of sets of size at most two with union of size four has a common label $c$. If there is a singleton this follows at once. Otherwise take two distinct pairs $\{c,j\},\{c,k\}$. The fourth label must be paired with $c$, and a set meeting all three pairs must contain $c$. The three pairs with centre label $c$ therefore all occur.

### 4.2. Two labels on the same half-ray

Fix $j\ne c$ and take a label $k$ distinct from both. In the original radius-$1/3$ disk discard the infrequent lines through both centres and the strip at distance below $a_0$ from the line $PQ$. There remains area at least $\delta/2$ of each of $j,k$. At least $\delta/4$ of the $j$ area is on one side of the line. Reflect if necessary so this is the upper side.

Choose an upper point $X$ of label $j$ and a point $Y'$ of label $k$ in these remaining sets. Orient all sight lines towards the upper half-plane, even for a lower $Y'$. Write $\theta,\theta'$ for the angles to $X$ seen from $P,Q$ and $\phi,\phi'$ for the angles to $Y'$ in the same order. All four sines are at least $a_0$, since the distances to each centre are below $1/2$. The two oriented unit directions to either point differ in norm by at most $2d/a_0\le4a_0$.

Discard pairs with $|\sin(\phi-\theta)|<16a_0$. This loses at most $256a_0$ of the $k$ area for any fixed $X$, by polar coordinates. There remains product area at least $\delta^2/16$. The two cross differences $\sin(\phi'-\theta)$ and $\sin(\phi-\theta')$ have the same sign and magnitude at least $8a_0$. The signed distances to the two cross-intersections measured from the centre viewing $X$ are

$$
 \frac{d\sin\phi'}{\sin(\phi'-\theta)},\qquad
 -\frac{d\sin\phi}{\sin(\phi-\theta')}.
$$

Exactly one is positive. Thus a fixed choice of the two centres in order, call them $O,O'$, gives for at least $\delta^2/32$ of product area an intersection $Z$ on the same upper half-ray from $O$ as $X$. Both distances from $Z$ to the centres lie in $[d_0 a_0,d/(8a_0)]$.

The paired directions giving $Z\notin Y$ have angular product measure at most $\rho^{20}h_{\min}^4/(d_0a_0)^2$ by the same Jacobian. Integrating the radial variables for $X,Y'$, both below $1/2$ in absolute value, costs a factor at most one. Thus at least $\delta^2/64$ of product area remains. Each such $Z$ has label $c$ because its two lines have frequent profiles $\{c,j\}$ and $\{c,k\}$.

Let $\Theta$ be the upper angles of lines through $O$ with profile $\{c,j\}$. Use the radial interval $I=[\rho,1/2]$, entirely inside the disk along each ray. For $\theta\in\Theta$ write $J(\theta),C(\theta)$ for the ordinary radial lengths of labels $j,c$ in $Y$ along this part of the ray. We have

$$
 \int_\Theta J(\theta)C(\theta)\,d\theta
 \ \ge\ d_0 a_0\delta^2/64\ \ge\ 16\rho .
\tag{H12}
$$

Indeed, in the product-area integral keep the angle and radius of $X$ about $O$. Integrate out the signed radius of $Y'$ about $O'$ at cost at most one. Change its line angle to the distance of $Z$ from $O$. The absolute derivative is $d\sin\theta/\sin^2(\phi'-\theta)$ in the first orientation above, at least $d_0a_0$. The other orientation has the analogous formula. This change is injective since $Z$ determines its line through $O'$. Both original radial Jacobians are at most one. This proves (H12) with no passage to density points.

### 4.3. Counting close pairs

There is a set of angles $S\subset\Theta$ of length at least $12\rho$ on which $J,C$ both exceed $\rho$, since the other angles contribute at most $\pi\rho$ to (H12). Partition the half-turn and $I$ into intervals of lengths in $[h/2,h]$ by equal subdivision. At least $\rho/h$ angular bins meet $S$ in length at least $\rho h$. In fact the other bins cover at most $5\rho$ of $S$.

In each such bin restrict to angles in $S$. A radial bin there has area at least $\rho^2h^2/2$ because the polar radius is at least $\rho$. After the omitted area is subtracted at least $\rho^2h^2/4$ remains, all in $j,c$. Across the whole radial interval each label has area at least $\rho^3 h$ by the definition of $S$. There are at most $1/h$ radial bins. Thus each label occurs on area at least $\rho^3 h^2$ in some radial bin, and at least one of the labels meets that cutoff in every bin. Either one bin meets both cutoffs or two adjacent bins meet opposite cutoffs. All resulting pairs have distance at most $3h$, by the two radial widths and the angular width. The contribution per angular bin is at least $\rho^6h^4$. Summing proves the lemma.

## 5. The rest of the constants

All variables in the following list are computed within the current branch of §1. A dyadic downward rounding means taking the largest power of two at most the given positive value. In particular all required scale lists are finite.

**Medium cells and packing.** After the six angular requests take

$$
 R=B/8,\qquad t_0=R^{10}.
$$

For $v_m$ take the least even depth at least the current depth with $H_{v_m}\le t_0/256$. Carry out the occupancy and reservation stages in §1. Each occurring label in a medium cell occupies at least $\omega=\theta/(64P)$ in that cell, as an absolute area. Set $\delta=2^{-40}\omega$ and take the least even $v_0'\ge2$ with $H_{v_0'}\le t_0\delta^4$. Put

$$
 N=5\cdot 4^{v_0'}\,2^{16}.
\tag{H13}
$$

**Annular scales.** Let $A_1$ be the downward rounding of $2^{-16}\min(B,\omega,\delta^4)/(N+1)$. At $i=1,\ldots,N+1$ use (Z16)–(Z17) with outer radius $A_i/16$ to determine $a_i,\lambda_i',\beta_i'$. Take $A_{i+1}$ to be the downward rounding of $2^{-16}\min(A_i,a_i)$. Define

$$
 d_0=A_{N+2},\qquad \lambda_*=\min_i\lambda_i',\qquad
 \beta_*=\min_i\beta_i',\qquad \rho=d_0\delta^{10}.
\tag{H14}
$$

The minimum separation $d_0$ can be extremely small. The packing bound (H13) has already been fixed and does not need to be increased after (H14).

**Pencil test.** Use (H5) with $\tau=\tau_0$, error $\delta_1=t_0^2\rho^8$ and upper scale the downward rounding of $\rho/64$. Denote the smallest listed scale and budget by $h_1^-,k_1$. Set

$$
 \begin{aligned}
 \Delta_Y&=\rho^{20}(h_1^-)^4,&\ell&=2^{-30}t_0\Delta_Y,\\
 \xi&=2^{-100}\ell^{10},&
 \Omega&=2^{-20}\min(\omega,\beta_*,t_0\Delta_Y,\eta_4),
 \end{aligned}
\tag{H15}
$$

where $\eta_4$ is (S11). The seventh approximation request is (H8) with these $\Omega,\xi$. It fixes $H$. Its purity list will include $H$ and all scales of the next test. Denote its good set by $G_0$.

**Fine test.** Put

$$
 s_0=2^{-20}\min(H,d_0,\beta_*,\omega),\qquad \delta_2=2^{-48}s_0 .
\tag{H16}
$$

Use (H5) with $\tau=\lambda_*/8$, error $\delta_2$ and upper scale the downward rounding of $\delta_2$. Denote its minimum scale and budget by $h_2^-,k_2$. In (H10) use $H,\ell$ as above and $m_0=2^{-16}(h_2^-)^2$ to compute $L_0$.

**Proper subset and final budget.** Set

$$
 b_* = 2^{-12}\min(\beta_*,\Omega\tau_0,k_1,k_2).
$$

Use (H8) for the eighth request with $\Omega$ there replaced by $b_*$, and with $\xi$ there replaced by $2^{-10}$. Write $H_G$ for its reply and use only that radius for this request. The terminal budget in (H1) is

$$
 \gamma=2^{-12}\min\big(b_*,H_G^3,2^{-110}(h_2^-)^7,L_0^2\big).
\tag{H17}
$$

This completes the numerical rule for $\epsilon_5$. Only a fixed number of levels of nested recursion occurs. In particular the $N+1$ annuli of (H14) use the same six angular approximants.

For the rest of the proof let $f$ be supplied by §1. The eighth request gives $G$ proper on all unit chords, with $b\le b_*$. The bounds needed in (Z14)–(Z17) hold by (H14)–(H17). Both tests (H5) succeed. Use $h_1$ for a successful pencil scale and $h$ for a successful fine scale. At every point of $G_0$ the rotation probability of its label at $h$ is at least $1-32\xi$. This set is also pure in chord caps of radius $H$ for the pencil argument. We use the smaller missing area $b$ of the separate set $G$ in $W$ and the graph (Z3).

## 6. A finite map into a graph away from small caps

Triangulate the boundary of $[-1,1]^3$ by squares of side $2^{-24}h$ split into triangles on each face with matching edges on adjacent faces. Project radially to the sphere. Each spherical triangle has chord diameter at most $4\cdot2^{-24}h$ by normalization. At each vertex approximate the five values $p_i^h$ by a rational probability vector within $\alpha/16$ in each coordinate. Interpolate these vectors in the original planar face coordinates. Write $P_i$ for this continuous interpolation on the sphere. Normalize the five values $(P_i-\alpha)_+$ to sum to one, calling the resulting vector $B'$.

By (H7) the variation of $p_i^h$ on a closed triangle plus the rounding error is below $\alpha/4$. If $B_i'$ is positive anywhere on that triangle then $p_i^h>\alpha/2$ throughout. If $B'$ is a simplex vertex $i$ at a point, $p_i^h\ge1-5\alpha$ there.

### 6.1. Exceptional caps

For each triangle choose one of its vertices $u$. Consider all unordered pairs of labels which occur as positive entries somewhere on that triangle, possibly at different points. For each pair $i,j$ require a point $y$ within chord distance $h$ of $u$ with

$$
 Tf_i(y)+Tf_j(y)\le\lambda_*,\qquad TW(y)\le\lambda_* .
\tag{H18}
$$

Specifically mark the triangle if, for some such pair, the integral on the $h$-cap about $u$ of
$\big(\lambda_*/2-Tf_i-Tf_j-TW\big)_+$ is zero. If it is positive we get a witness with slack. In the zero case almost every first endpoint on the cap satisfies (H4) for this label pair at $\tau=\lambda_*/8$, since otherwise the sum would be at most $\lambda_*/4$. By (S5) the $h$-cap about $u$ has area at least $2^{-15}h^2$ of each of the two labels, using $\alpha/2=2^{-8}$. Almost every ordered pair between these parts is bad in the fine test.

Select greedily disjoint $h$-caps of marked vertices until maximal. By (H5) at most $2^{30}\delta_2/h$ can be chosen. Their concentric caps of chord radius $8h$ cover every marked triangle by interiors. Their total geodesic radius is at most $2^{34}\delta_2$. Merge intersecting closed caps, including tangencies. For radii $r,s$ use a centre on the shorter great-circle arc within $s$ of the first centre and $r$ of the second and take radius $r+s$. The triangle inequality gives containment. The final disjoint closed caps cover every marked triangle by interiors and have total geodesic radius below $s_0$. We may enlarge by an arbitrarily small amount within this slack if needed.

### 6.2. Boundary cycles

At any point outside these cap interiors, take a triangle containing the point. All its relevant pairs have witnesses (H18) within $2h$ of that point. They belong to the graph (Z3) there as $2h<B$ and $\lambda_*\le\tau_0$. Thus at most two labels occur on the triangle, by triangle-freeness. The map $B'$ now takes values in the complete graph on the five simplex vertices, represented by its vertices and edges. On any portion within $B/2$ of a fixed point $x$ all its occurring edges have witnesses in (Z3) for that same $x$.

At the centre of one of the merged caps the graph therefore contains the whole edge image of its boundary. Such a graph is either a forest, a square with an isolated fifth label, or a pentagon. Indeed a square precludes either diagonal by triangle-freeness. It also precludes an edge incident to the fifth label, by the excluded fifth sample in §1.1 of the angular estimates. A pentagon has no chord.

A boundary loop in a forest extends into the graph over the cap by contracting its tree one leaf at a time. A loop in a cycle extends into the cycle if its winding number is zero. For instance lift its successive edge positions to a real interval measured in edge lengths and contract the resulting closed path. In the isolated-vertex case use a constant map. A nonzero winding in the pentagon is impossible. Such a loop attains all five vertices. These positions on one circle have the probabilities of (H9), contradicting (H17).

Call a cap **critical** precisely when the boundary has nonzero winding about the square. Every other cap has the specified extension using only edges occurring in the boundary or its connecting tree. For zero winding on a cycle one may also use the full cycle of the local graph. In that case if the boundary misses an edge, the traversed connected proper subgraph is a tree and one can contract just that tree. We use extensions staying in the boundary image, allowing partial edges. This will ensure that the extensions on small caps still lie in a common local graph when needed.

## 7. A packing bound on the critical centres

We prove that any set of critical centres at pairwise chord distances at least $d_0$ has at most $N$ members. Suppose there are more. By (H13) choose $2^{16}+1$ in one depth-$v_0'$ cell, all with the same four labels on their critical squares. Name the remaining label 5. Fix one of these centres $x$.

Every one of the four labels occurs within distance $s_0+h$ of each centre on area at least $m_0$. Indeed the boundary loop reaches the corresponding simplex vertex. Use the $h$-cap there and (S5). In particular every label of the four occupies area at least $\omega$ within distance $t_0/128$ of $x$, by the medium cells and $s_0+h<t_0/256$.

The fifth label has area at least $\eta_4/4$ on the whole sphere. Otherwise merging it into another label would give conflict below $\eta_4$ by (H17), contradicting (S11). By (Z4) the fifth area within $B$ of $x$ is at most $(2C+b)/\tau_0<\Omega$. Choose a point $q$ of this fifth label in $G_0$ outside that ball.

### 7.1. The common projection disk

Project from $q$ with the chart of §3.2. Write $X_0$ for the plane coordinate of $x$ and use the normalized disk

$$
 U\longmapsto \Psi(X_0+(R/1024)U),\qquad |U|\le1 .
$$

Here $|X_0|\le 2/B$. Throughout the disk the area density against ordinary planar area lies between $t_0$ and one, and the chord distance between images is between $t_0$ and one times the planar distance. Indeed the squared density factor in the denominator is $(1+|X|^2)^2$ with $|X|\le3/R$, and

$$
 |\Psi(X)-\Psi(Y)|=\frac{2|X-Y|}
                   {\sqrt{(1+|X|^2)(1+|Y|^2)}} .
$$

The bounds follow using $t_0=R^{10}$ and $R\le2^{-20}$. The disk lies inside the $B/2$ ball about $x$. Its inner third contains the chord ball of radius $t_0/4$ by the lower bound on distances to its boundary. The projected critical centres are therefore within $\delta^4$ of the disk origin and still at pairwise distances at least $d_0$.

Retain in the disk the points of $G_0$ of the four labels, removing also the spherical $\ell$-caps about all the selected centres. Call this set $Y$. Its omitted planar area is at most

$$
 \big(2\Omega+(2^{16}+1)\ell^2/4\big)/t_0 <\Delta_Y.
$$

Each of the four labels retains area at least $\delta$ in the inner third by the lower bound $\omega$ on its spherical area there.

### 7.2. Why each line has at most two labels

A line through a projected critical centre lifts to a plane section through that centre $p$ and through $q$. If three of the four labels appear on this line in $Y$, choose a point in each and use $q$ for label 5. These four positions are at distance at least $\ell$ from $p$ and meet the cap-purity requirement of (H10) by (H8). The fourth square label occurs on area $m_0$ or more within $s_0+h<H/64$ of $p$. This contradicts (H10) and (H17). The assertion applies to every line, regardless of the size of the arclength sets of individual labels.

The two-pencil lemma with $h_{\min}=h_1^-$ now gives a label $c$ with three large close-pair counts at $h_1$. In the square at $x$ at least one of those three pairs, say $j,c$, is absent. All the corresponding ordered pairs from the lemma give spherical pairs at distance at most $4h_1$ in the $B$-ball about $x$. They are bad for (H4) at $\tau_0$, since otherwise they witness the missing edge at $x$. Their product measure is at least $t_0^2\rho^7 h_1^3>\delta_1 h_1^3$. This contradicts the pencil test. The packing bound follows.

## 8. An annulus with four crossings

### 8.1. Choosing one gap in the packing numbers

For $i=1,\ldots,N+2$ let $n_i$ be the largest number of critical centres at pairwise distance at least $A_i$. These are nondecreasing integers from 0 to $N$, so $n_i=n_{i+1}$ for some $i\le N+1$. Choose a maximally large $A_i$-separated list. Every critical centre is within $A_{i+1}$ of a member, since any further point at distance at least $A_{i+1}$ from all of them would contradict maximal size at the next scale.

Write $A=A_i/16$ for the outer radius used in (Z16)–(Z17) for this index. Each member $x$ of the list has all the critical caps of its cluster inside chord radius $a_i/16$ and all other critical caps outside $4A$. This follows from $A_{i+1}\le2^{-16}a_i$ and $s_0\le2^{-20}d_0$. Around each $x$ take an inner boundary circle at chord radius between $a_i/8$ and $a_i/4$, and an outer one between $A$ and $2A$. Both can avoid every merged cap. Each such cap excludes a set of radial values of length at most twice its geodesic radius, and these radii sum to less than $s_0$. The circles at different list members bound disjoint outer disks.

### 8.2. Some inner loop must have nonzero winding

Every such inner boundary maps into the square at its centre. More precisely its edges belong to the local graph there, and a loop in the isolated fifth label has winding zero. Suppose all inner loops have winding zero. Fill their disks as in §6.2, and also fill all merged caps outside these disks. The latter are noncritical. This gives a continuous map into the complete graph on the five vertices, agreeing with $B'$ off the filled regions. The argument includes the possibility of an empty list.

The sum of the geodesic radii of the modified disks is at most $s_0+N A_1<2^{-14}\omega$. The set of all unit neighbours of such disks has area at most twice this sum. Indeed a cap of radius $r$ about $p$ can only reach points whose scalar product with $p$ is within $r$ of $1/2$. Use the uniform height density.

Repeat the radial cube triangulation of §6 on a sufficiently fine subdivision and label every vertex by a largest entry of the filled map. Choose a mesh of diameter below $1/100$ on which the entries vary by less than $1/8$ across each triangle. Each assigned label stays positive throughout its triangle. Thus at most two labels occur per triangle.

Every monochromatic component in the edge graph has chord diameter at most $5/4$. Otherwise follow one of its paths from $u$ to a vertex farther than $5/4$ away. If needed first move from $u$ to the boundary of its modified disk along the path, obtaining a point $u'$ with movement less than $1/100$. The original map has a positive entry of this label there. Hence the label occurs in the radius-$h$ cap and occupies at least $\omega$ in a nearby medium cell. Choose a point $z$ of that label in the cell, in $G_0$ and outside the unit neighbours of all modified disks. The choice is possible by the area bounds, and $|z-u'|<1/100$. The path from $u'$ to the other endpoint crosses the unit circle of neighbours of $z$ outside the modified disks. At that crossing the corresponding rotation probability exceeds $\alpha/2$, while at $z$ it is at least $1-32\xi$. This contradicts (S6) since $C/m_h\le128\gamma/h^3<\alpha/4$.

Now replace every vertex of the triangulation by a representative vertex of its monochromatic component. Interpolate in the planar face coordinates of the original triangulation. Every image triangle lies in a line segment since two vertices assigned the same label in a triangle belong to the same component. Each vertex and its representative are within chord distance $5/4$. Thus each representative has positive scalar product with every point of its original triangle, since $5/4+1/100<\sqrt2$. This is impossible for a map whose entire image lies in finitely many segments.

For a finite crossing proof, start with the triangular facets joining the original spherical vertices by straight segments in space. They meet a generic ray from the origin exactly once in total, by radial projection. Their interpolated images miss a generic ray, since a segment spans at most a plane with the origin. The triangular prisms joining old and new triangles, subdivided using a common vertex ordering, avoid the origin by the scalar product bound just obtained. Summing the crossing parities of all prism tetrahedra identifies the two boundary counts, a contradiction. Degeneracies may be handled by arbitrarily small perturbations of the new positions preserving the strict separation from the origin and the positive distance of the new segments from the chosen ray, as in §3.3 of the [spatial argument](hadwiger-nelson-spatial.md).

Consequently the list is nonempty and some inner loop has nonzero winding.

### 8.3. Crossing each edge

Take such a centre $x$. The annulus between its two chosen boundaries contains only noncritical merged caps. On the annulus outside them the map takes values in the square at $x$, since every occurring edge has a witness within $B$ of $x$. Any isolated-vertex alternative is excluded by the nonconstant inner loop and connectedness of the annulus with finitely many disjoint disk interiors removed. Every intervening cap boundary has winding zero in the square. Indeed its image is in a tree or is a loop of zero winding in the same cycle.

For each of the four edges choose a generic point in its middle third. On each unfilled triangle its inverse image is cut out by a linear equation in the planar face coordinates wherever the two specified entries are positive. More explicitly the two entries before normalization are $P_i-\alpha$ and $P_j-\alpha$. On the whole triangle the other three interpolated fractions do not exceed $\alpha$, so $P_i+P_j\ge1-3\alpha$. The linear equation prescribing the edge ratio strictly between zero and one therefore forces both entries positive. Radial projection sends the resulting segments to great-circle arcs. Avoid finitely many values at vertices, constant pieces, boundary intersection vertices and tangencies with the circular boundaries. This gives finitely many disjoint arcs and loops, with arcs ending transversely on boundary circles. Within the unfilled surface they have a consistent transverse sign given by increase of the edge coordinate. Orient them using the orientation of the sphere.

The signed endpoint count on the inner boundary is the loop winding up to sign, hence nonzero. Each intervening cap has count zero. Match its opposite signs in pairs and connect the matched endpoints by paths inside the cap. After this matching some chain must join the inner and outer boundaries. Indeed oriented arcs ending on the same boundary cancel in the net count. The resulting finite connected path $K_{ij}$ starts within $a_i/4$ of $x$ and ends at distance at least $A$. At its starting point we have a witness (H18) within $2h$, so within $a_i$ of $x$.

Exclude $G_0^c$ and all unit neighbours of the intervening merged caps, a common area at most $\Omega+2s_0<\beta_i'$. Suppose $z$ is not excluded and has distances both below and above one to a path $K_{ij}$. It has a unit neighbour on the path outside the intervening caps. Both labels $i,j$ have rotation probability above $\alpha/2$ there. As before (S6) and purity at $z$ exclude both labels at $z$.

We now have the four connected sets, samples and common exceptional-area bound of §1.2 of the angular estimates. The smallness requirements on $C,b$ hold by (H17), and $\lambda_*\le\lambda_i'$. The conclusions there for (H2) contradict the [sector obstruction](hadwiger-nelson-sectors.md). This proves (H1).

## 9. Arithmetic and regularity details

The proof of the positive bound uses one finite preparation. For a finite input table, the angular approximation tests of (Z8)–(Z17), the degree cutoffs, (H5) and the area comparisons have the arithmetic interpretation of §7 of the [three-dimensional estimate](hadwiger-nelson-eight.md). Here are details concerning the additional choices.

* Use rational probability vectors at the triangle vertices as in §6. Haar probabilities there are integrals of finitely many sign tests in rotation charts. The numerator and denominator in each normalized threshold formula are piecewise linear in the planar parameters, with denominator at least $1-5\alpha$. Thus the maps used for counting crossings on the unfilled triangles can be represented with algebraic data.
* For the test before (H18), the field $f$ and the good set $G$ have boundaries in finitely many planes on the sphere, taking the boundary strips in (H8) to be the height and meridian strips used in the area estimate. Neighbour-circle averages of such indicators are continuous except at the finitely many poles where the circle lies in a boundary plane. At other poles one has continuity by moving the circle, since its intersection with the boundaries consists of finitely many points. The same argument applies to $T(f_iTf_i)$ because the extra discontinuities of $Tf_i$ are only finitely many points. A positive integral in the stated test therefore gives a strict witness on an open set and one may take it algebraic. For integration, one may use upper and lower subdivisions from the innermost circle outwards. The positive-part function changes by at most the sum of the changes of its arguments. The total unresolved volumes tend to zero by the fixed-dimensional chart bounds, or by removing small boundary strips for the uniform spherical marginals. Zero versus positive for these finitely many coded reals is an arithmetical decision of fixed complexity.
* Initial caps can use chord radius $8h$. During merging store sines and cosines of geodesic radii. They remain algebraic by addition, and a new centre can be found by moving the required geodesic distance on a shorter great-circle arc, or using the other centre when that arc is shorter. The small spare margin allows algebraic chord radii for all enlargements. The concentric annular boundaries avoid a finite list of closed intervals of total length smaller than their permitted ranges. They can be chosen to avoid finitely many additional exceptional radii for the arc decompositions.
* Line profiles in §4 require only areas and lengths of sets given by finitely many plane and circle tests after projection. For example, on a line split the possible displacements by the roots of the restricted polynomials and include the endpoints separately. Projection to the line angle can use one real variable on each rational circle chart, subdividing at changes in root order. The changes of coordinates used in (H10) and (H12) are on bounded charts with the indicated lower bounds away from singularities. The calculations can equally be verified by area sums on rectangles.
* The extensions needed for the contradiction of §8.2 have explicit finite descriptions. One may keep a constant value on the inner half of each disk, using the outer annulus for the contraction. The boundary pieces have bounded derivatives by their denominator bound. Tree contraction can be done one edge at a time. For a zero-winding loop, record successive edge lengths with signs along the boundary, giving a continuous real lift with equal endpoints. Interpolate the lift to its initial value and reduce modulo the cycle length. These operations provide a modulus on each annulus by subdivision of a finite list of arcs, since the distance to its centre there is bounded below. Thus a sufficiently fine mesh in §8.2 is available arithmetically. In §8.3 all crossings may be counted by ordering finitely many intersections. The net count of a generic edge value is the number of times a lift passes consecutive copies of that value, with signs. This gives the winding count used there.

The branch depth in §1 is fixed even though the numbers of children, the numbers of scales and the terminal grids grow very quickly. Every depth cutoff from (H1)–(H17) is obtained by primitive recursion on finite codes, with the earlier spherical schedules as inputs. None of these choices uses the location of an actual critical centre. For measurable input one uses just the same finite cell fractions in §1, since the hardening there gave a new finite table. The implication for finite tables and its bound do not require a general comprehension principle for measurable colourings.
