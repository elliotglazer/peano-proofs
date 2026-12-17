# One unweighted shell of lattice pairs

**Research draft.** A normalised certificate can be replaced by a single test counting agreeing pairs in an ordinary rational grid. The pairs have equal weight and are selected by two squared-distance comparisons. Their distances are close to one. The [transfer theorem](hadwiger-nelson-quantitative.md) then produces a graph whose edges have distance **exactly** one.

There are two results below.

* In every dimension one such unweighted grid estimates the least periodic conflict to prescribed accuracy. It has explicit size and requires no local weights from quadrature or optimisation. This gives a normal form for gapped colour-labelled certificates.
* In the plane there is a smaller mesh requirement for a different input, namely the two dyadic trials of Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph* (November 2026 manuscript). A new projection estimate gives a single test determined by an upper bound on the raw depth alone. There is no need to know the trial intervals to write its coefficients. This application assumes the deterministic geometric exclusion in that manuscript. The numerical choice of depth also uses its planning estimates.

Sections 1–2 and the projection lemma in §3 are independent of those assumptions.

Run [the scalar checker](../scripts/check_hn_shell.py) with `python3 scripts/check_hn_shell.py`. With `research/hn-radial/sphere3.json` as an additional argument it first verifies the two marked tetrahedra, then gives the equal-weight grid specification of (B3)–(B5). The local inequality on that larger grid is proved below. The program does not enumerate that grid or check the external geometric exclusion.

## 1. Two bounds for the spherical multiplier

In angular units let $J(x)=\Omega_2(x/(2\pi))$. We use

$$
 xJ(x)^2\le2/3,\qquad \sqrt{x}|J'(x)|\le1 \quad(x>0).
\tag{B1}
$$

Here is a rational proof. Put $v=\sqrt x J(x)$ and $q=1+1/(4x^2)$. The circle series $J(x)=\sum_{j\ge0}(-x^2/4)^j/(j!)^2$ gives $v''+qv=0$. Two energies move in opposite directions,

$$
 (v'^2+qv^2)'=q'v^2\le0,\qquad
 (v^2+v'^2/q)'=-q'v'^2/q^2\ge0 .
$$

At $x=3$ the partial sums through indices 6 and 7 enclose both series for $J,J'$ by alternation. They give $|J(3)|<261/1000$, $|J'(3)|<340/1000$. Hence the first energy at 3 is at most

$$
 3\left[\left(\frac{340}{1000}+\frac{261}{6000}\right)^2+
       \frac{37}{36}\left(\frac{261}{1000}\right)^2\right]<\frac23 .
$$

For $x\le3$ use the monotonicity of the second energy, and for $x\ge3$ that of the first. This gives $v^2+v'^2/q<2/3$ everywhere. For $x\ge1$ apply Cauchy–Schwarz to $\sqrt x J'=v'-v/(2x)$, whose square is at most $(2/3)(q+1/(4x^2))\le1$. For $x<1$ use $|J'|\le1$ by the integral.

For every $n\ge2$ this improves (23) to

$$
 \sup_{t\ge0}|\Omega_n(rt)-\Omega_n(t)|
 \le 2\sqrt{|r-1|}\qquad(1/2\le r\le2).
\tag{B2}
$$

Indeed $|J(rx)-J(x)|$ is bounded by both $\sqrt2|r-1|\sqrt x$ and $(1+\sqrt2)/\sqrt x$ for $x>0$. Their geometric mean suffices. Average the result over the projected radii in the first two coordinates, using (5) and the explanation after (23).

## 2. A uniform normal form for the local test

Let $\mu=\mu_{n,k}$ be the infimum of unit-distance agreement over periodic grid tables, as in [the universal construction](hadwiger-nelson-universal.md). Take $n,k\ge2$ and rational $0<\gamma\le1$. Set

$$
 h=\min\{1/(8n),(\gamma/32)^2\},\qquad
 T=\lceil32n/\gamma\rceil,\qquad p=\lceil256n/(\gamma h)\rceil .
\tag{B3}
$$

Use the $(pT)^n$ cell centres in $[0,T)^n$ at mesh $1/p$. Take every unordered pair whose distance belongs to $[1-h,1+h]$. Let $m$ be the number of these pairs, positive since exact unit steps occur. Let $b$ be the minimum over all $k$-assignments of the fraction of these $m$ pairs in agreement. All data up to and including $b$ are rational and given by bounded enumeration.

**Theorem.** One has

$$
 \max(0,b-\gamma/16)\le\mu\le b+\gamma/8 .
\tag{B4}
$$

In particular if a supplied certificate has normalised gap at least $\gamma$, then $b\ge7\gamma/8$. In this case a new certificate uses only $n,k,\gamma$. Put $\lambda=(k-1)/k$ and take

$$
 A=1/k-3\gamma/4,\qquad a=\lambda,\qquad z=\gamma/4,\qquad
 S(u,v)=\frac{\lambda}{2m}\,1_{\{u,v\}\ {\rm selected}} .
\tag{B5}
$$

Use $S(u,u)=0$. The local, objective and Fourier margins in (1)–(3) are at least $\gamma/8,\gamma/2,3\gamma/16$ respectively. In particular all vertices of this **input** grid are rational. The conclusion about a non-colourable **output** graph requires the exact rotation argument or its universal version.

**Proof of the lower bound in (B4).** For a local threshold $b_0\le b$, take $A=1/k-b_0$ and the $S$ of (B5). The local score is the agreement fraction less $b_0$. For $a=\lambda$ the objective gap is $b_0-z$. The Fourier side is

$$
 z+\lambda\left(\Omega_n(t)-\frac1m
        \sum_{\{u,v\}\ {\rm selected}}\Omega_n(|u-v|t)\right)\ge z-\gamma/16
$$

by (B2). Use $b_0=b$, $z=\gamma/16$ and (U7) if $b>z$. The normalised gap is $b-z$. If $b\le z$ the lower bound is trivial.

**Proof of the upper bound in (B4).** Extend a minimising table to the cells, obtaining the one-hot field $f$ on the box. Extend by zero on a torus of side $4T$. For $1/2\le r\le2$ let

$$
 C(r)=T^{-n}\int\mathbb E_\omega
         \langle f(x),f(x+r\omega)\rangle\,dx ,
$$

where $\omega$ is a uniform unit direction. This counts only pairs remaining in the box. At $r=1$ it differs from the conflict of the periodic extension of the table by at most $n/T$ by counting wraps. Its normalised Fourier masses are nonnegative and sum to one, since $\int |f|^2=T^n$. Thus $|C(r)-C(1)|\le 2\sqrt{|r-1|}$ by (B2). This calculation may use (U3)–(U5) with the one-hot vectors and zeros and the normalisation factor $4^n$, taking the finite approximation error arbitrarily small.

Let $V_h$ be the volume of the shell $1-h\le |y|\le1+h$. Integrate the agreement indicator over ordered pairs of points in the box with displacement in this shell. Divide by $T^n V_h$. By polar coordinates the result $I$ is a weighted average of $C(r)$ for $|r-1|\le h$. Hence

$$
 I\ge \mu-n/T-2\sqrt h .
$$

Replace membership of the displacement in the shell by the same test at the cell centres. Each displacement moves by at most $e=n/p\le h$. The numerator can change only in two layers, of radial thickness $2e$ each. Their combined volume divided by $V_h$ is at most

$$
 \beta=\frac{4e}{h}\le\gamma/64 .
$$

Indeed the denominator in radial coordinates has $\int_{1-h}^{1+h}r^{n-1}\,dr\ge2h$ by convexity. The numerator is at most $4e(1+2h)^{n-1}\le8e$ since $2nh\le1/4$. The same estimate applies without the agreement condition.

The rounded total, in the same normalisation, is $A_*=2mp^{-2n}/(T^n V_h)\le1+\beta$. The rounded conflict is $b A_*$. Thus $I\le b A_*+\beta\le b+2\beta$. Adding $n/T$, $2\sqrt h$ and $2\beta$ proves (B4). Polyhedral and annular integrations here can be read as rational grid bounds. On refinement, only strips along the finitely many cell faces and the two radial layers need to be discarded, with errors tending to zero by these same volume estimates. The angular averages are the polynomial moment limits of (5).

For an explicit uniform justification, on one orthant of an $N^n$ subdivision of a box at the origin, group the cells in chains whose indices differ by the all-ones vector. There are at most $nN^{n-1}$ chains by counting the initial cells. At most two consecutive closed cells of a chain can meet a fixed sphere centred at the origin, since at each step the new minimum radius is the previous maximum. This gives a vanishing boundary estimate also after translation and subdivision into orthants. The radial integration rule needed here follows on monomials. Put $I_\alpha(R)=\int_{|y|\le R} y^\alpha\,dy$ for a multi-index $\alpha$. Odd exponents give zero by reflection. Integrate $\partial_i[y_i y^\alpha(R^2-|y|^2)]$ along the coordinate lines. Summing over $i$ and substituting back gives

$$
 I_{\alpha+2e_i}(R)=\frac{\alpha_i+1}{n+|\alpha|+2}R^2 I_\alpha(R) .
$$

Subtract at $R=1\pm h$ and use $I_0(R)=R^n I_0(1)$. The resulting moments are those of the spherical rule of §3.1 of the main proof with radial weight proportional to $r^{n-1}$. Apply Taylor to the finite Fourier approximation above. Both the grid and the moment argument have uniform arithmetic codes as $n$ varies.

Finally a supplied gap implies $\mu\ge\gamma$ by (U7). Use (B4) and then the preceding local and Fourier calculations for $b_0=3\gamma/4$ to prove (B5). For the Boolean form use (22) with weights $1/m$. This gives a second choice of finite search in place of (C1) of [the search argument](hadwiger-nelson-search.md). It involves just one unweighted maximum $k$-cut instance at each requested precision. The proof of (B4) uses no all-character transfer. That transfer is used to turn a positive lower endpoint into an exact unit-distance graph.

## 3. What changes under cell averaging in the plane?

On a square torus tiled by squares of side $d$, let $P_d$ average on those cells. Let $T_1$ be averaging by a uniformly random unit displacement. For any step field $f$ with scalar or Euclidean values,

$$
 \|(1-P_d)T_1\|_{2\to2}\le\sqrt d/2,\qquad
 \left|\langle f,T_1f\rangle-\langle P_df,T_1P_df\rangle\right|
       \le\sqrt d\,\|f\|_2^2 .
\tag{B6}
$$

The inner product can use ordinary area throughout.

To see the first bound, for smooth $v$ one has

$$
 \|(1-P_d)v\|_2^2\le (d^2/8)\|\nabla v\|_2^2 .
$$

Indeed the one-dimensional integral of the squared deviation from the mean is $d^{-1}\int_{0<x<y<d}|v(x)-v(y)|^2\,dx\,dy$. Bound the squared difference by $(y-x)\int_x^y|v'|^2$. Integration in $x,y$ gives the weight $t(d-t)/2\le d^2/8$ on $|v'(t)|^2$. For two coordinates use the orthogonal decomposition $1-P_xP_y=(1-P_x)+P_x(1-P_y)$ with the commuting coordinate projections.

Write $u=(1-P_d)g$. The constant mode of $u$ vanishes. On any finite set of nonzero angular frequencies $\xi$ choose the trigonometric polynomial $v$ with coefficients $\widehat u(\xi)/|\xi|$, zero off that set. Use Fourier coefficients with orthonormal normalisation. Then

$$
 \sum_{\xi\ {\rm selected}}\frac{|\widehat u(\xi)|^2}{|\xi|}
   =\langle u,v-P_dv\rangle
   \le \frac d{\sqrt8}\|u\|_2\|\nabla v\|_2
   \le \frac d{\sqrt8}\|u\|_2^2 .
$$

By (B1), $\|T_1 u\|_2^2\le 2d\|u\|_2^2/(3\sqrt8)<d\|u\|_2^2/4$ for nonzero $u$. One can apply this first to product Fejér means, whose Fourier weights are at most one. They converge in $L^2$ for the step functions here by the elementary strip estimate in [the three-space argument, §2](hadwiger-nelson-eight.md). The averaging operator is a contraction by Jensen. Taking adjoints gives the first part of (B6). Use $T_1-P_d T_1 P_d=(1-P_d)T_1+P_d T_1(1-P_d)$ for the second. No bound on the number of cells or labels enters the norm.

## 4. The five-colour input at one depth

Here are the exact hypotheses on the planar geometry for the two-trial schedule. There is also a [single-colouring proof](hadwiger-nelson-plane.md) of (B8), with a different explicit depth from (M1) and (M7). One can use that depth and go directly to (B9). Both routes give the same coefficient formulas. Use $D=[-4096,4096]^2$, $M=|D|=2^{26}$, and dyadic levels counted from the whole square at level zero. For a probability field $f$ on $D$ put

$$
 \mathcal E(f)=\int_D\mathbb E_\omega
       \langle f(x),f(x+\omega)\rangle\,dx ,
$$

extending by zero. The torus of side $4\cdot8192$ used in (B6) has no wrap interaction with another copy of $D$.

**Geometric input.** Let the two trials have, within trial $t$, $J_t$ disjoint intervals of levels $[j,l]$ with coarse tolerance $\kappa_t$ and terminal allowance $E^*_{tl}$. Let $L_0$ be the actual raw depth, at least all terminal depths, and $s_0=2^{13-L_0}$. At level $j$ write $p^j=P_{2^{13-j}} f$ for the five colour fractions of a raw assignment $f$. A passing interval satisfies

$$
 \sum_{i=1}^5\|p_i^l-p_i^j\|_1<\kappa_t,\qquad
 \mathcal E(p^l)\le E^*_{tl}.
$$

Assume no assignment to the $L_0$ grid has at least one passing interval in **each** trial. This is the deterministic part of Przybocki, §§3–5 and Appendices B–D, used as explained in §7.3 of the main theorem. The numerical requirements are

$$
 J_t>5M^2/\kappa_t^2,\qquad
 \epsilon\le E^*_{tl}/(8M),\qquad
 2\sqrt2\,d\le(\epsilon/128)^2,\quad d=2^{13-l},\quad 0<\epsilon\le1 .
\tag{B7}
$$

Here $\epsilon$ is allowed to vary with the interval. These are weaker than or equal to the planning conditions in §§1–2, D.1.3 (p. 116) and D.2.2 of that manuscript. Use the scheduled allowance itself in (B7). The stronger terminal mesh (24) of the main theorem is unnecessary here.

**Conflict bound.** For every five-colour step colouring $f$ of $D$, on any grid,

$$
 \mathcal E(f)>1720M\sqrt{s_0}.
\tag{B8}
$$

First take an assignment on the actual raw grid. The increases of $M^{-1}\sum_i\|p_i^j\|_2^2$ over the intervals of one trial sum to at most one. Each increase equals $M^{-1}\sum_i\|p_i^l-p_i^j\|_2^2$ by orthogonality. Cauchy–Schwarz and (B7) give an interval passing the coarse test in each trial. In a trial with no passing interval, one such terminal field satisfies

$$
 \mathcal E(p^l)>E^*_{tl}
    \ge 1024\cdot 2^{3/4}M\sqrt d>1722M\sqrt d .
$$

The last comparison follows by fourth powers. Use (B6) on the raw one-hot field with squared norm $M$. Its own conflict exceeds $1721M\sqrt d\ge1721M\sqrt{s_0}$.

For arbitrary $f$, choose one independent random label per original raw square according to $P_{s_0}f$ on that square. The expected conflict is exactly $\mathcal E(P_{s_0}f)$ because two points a unit apart cannot lie in the same raw square by (B7). This is a finite product of label laws. Apply the preceding bound to every outcome and (B6) once more to get (B8). In particular no assumption about the geometry on a padded grid has been made. Restricting a periodic table to translates of $D$ and averaging the translates also gives $\mu_{2,5}\ge1720\sqrt{s_0}$.

**Explicit coefficients.** Now use just an integer $L\ge L_0$. Set

$$
 s=2^{13-L},\qquad q=\lceil(L-13)/2\rceil,\qquad
 r=2^{-q},\qquad r\le\sqrt s\le\sqrt2\,r .
$$

Take the centres of the $4^L$ cells of side $s$ in $D$. Select every unordered pair $e$ of centres whose distance is in $[1-2s,1+2s]$. Put

$$
 w_e=\frac{s^3}{2048Mr}=2^{2+q-3L}\quad\text{on selected pairs},
 \qquad W=\sum_e w_e .
\tag{B9}
$$

Unselected pairs have weight zero. This is an arithmetic formula even for $W$. With $N=2^L$, the number of selected pairs is half the sum of $(N-|i|)(N-|j|)$ over $|i|,|j|<N$ satisfying $(1-2s)^2\le s^2(i^2+j^2)\le(1+2s)^2$.

For each $x$ in a cell $Q$, the directions with $x+\omega$ in another cell $R$ have normalised angular measure at most $s/4$. Indeed their pairwise chords have length at most $\sqrt2 s$. Set $\beta=2\arcsin(s/\sqrt2)\le\pi s/2$ by convexity of arcsine on $[0,1/\sqrt2]$. Unwrap the directions about any one of them in $[-\beta,\beta]$. Since $2\beta\le\pi$, every pairwise difference in this interval is its shorter angular separation, hence at most $\beta$. The whole set fits in an arc of length $\beta$. Also, the two centres differ from unit separation by at most $\sqrt2 s$. Thus each ordered pair contributes at most $s^3/4$ to $\mathcal E(f)$, and a nonzero contribution requires a selected pair. By (B8), after combining the two orders,

$$
 \sum_e w_e1_{\rm same}\ge \frac{\mathcal E(f)}{1024Mr}
           >1720/1024=215/128 .
\tag{B10}
$$

For each first cell the entire second cells lie in an annulus of radii $1\pm3s$, of area $12\pi s<48s$. Thus there are at most $48/s$ per first cell. It follows that

$$
 W\le\frac{12}{1024r},\qquad
 \sum_e w_e\sup_t|\Omega_2(|u_e-v_e|t)-\Omega_2(t)|
 \le 2\sqrt{2s}\,W\le3/64
$$

by (B2), with $u_e,v_e$ the two centres. All uses of $s\le1/16$ follow from (B7).

Use one local test with

$$
 A=W/5-1,\qquad S(u,v)=S(v,u)=2w_{\{u,v\}}/5,\qquad
 S(u,u)=0,\quad a=4W/5,\quad z=1/4 .
\tag{B11}
$$

The local score is weighted agreement minus one. Its margin exceeds $87/128$. The objective gap is $3/4$ and the Fourier side is at least $1/4-(4/5)(3/64)=17/80$. Formula (22) applies with $b_0=1$ and the nonnegative weights (B9). Thus this is a genuinely labelled certificate. If one keeps the smaller threshold $3/4$ from (27) instead, the gap is $1/2$.

**Graph without even the edge count.** The normalised gap of (B11) is $3/(4W)\ge64r$. Consequently use $\delta=64r$ in (U8)–(U10). For the [root grid](hadwiger-nelson-compiler.md) in (G2) it suffices to use

$$
 X=65568+2^{q-6},\qquad B=E_{11}(X),\qquad
 V=\mathcal R_B^2 .
\tag{B12}
$$

Here $E_0(x)=x$, $E_{j+1}(x)=2^{E_j(x)}$ and $q>6$ by (B7). Join all pairs at distance exactly one. A minimal induced subgraph with no five-colouring has chromatic number exactly six. This also describes the degree and height bound without having to evaluate any of the shell sums.

**Where the absolute depth comes from.** Write $T_1=2$, $T_{i+1}=2^{T_i}$. If the planning count of Przybocki, §§6–6.1 and D.2–D.3, is taken as input as well, one may set $L=T_{32}$ in (B9)–(B12). The initial state is bounded by $T_7$. The twelve geometric blocks, including the two searches, cost at most two levels each by the stated estimates, and one further level is allowed for final polynomial bounds. This gives $7+2\cdot12+1=32$ for the raw depth. The later seven blocks in that manuscript pay for its own shell rotations and vertex count. They play no role in (B12). The planning count is a bound for that particular schedule. The mere inequalities (B7) do not put an upper bound on the depths.

This last application supplies explicit formulae conditional on the cited geometric inputs. With these inputs, §6 of the [fixed-height proof](hadwiger-nelson-sparse.md) gives fewer than $T_{41}$ vertices for the universal support and fewer than $T_{45}$ vertices for (B12). These bounds use that proof's sparse construction. The full planar boxes give the larger alternative $B=F_2(F_1(X))$ of (G2).

## 5. Compiling finite near-unit diagrams

Here is a version one can run on a list of **rational** approximate points. The output includes a full labelled Fourier certificate in the format of [the radial checker](hadwiger-nelson-compiler.md), an exact [compass graph](hadwiger-nelson-compass.md) and, when a short reconstruction succeeds, a small exact induced subgraph. The input points themselves need not have a single unit pair.

Take a finite comparison list of distinct unordered pairs $e$ on the points, with positive rational weights $w_e$, squared distances $q_e\in[1/4,4]$ and $W=\sum_e w_e$. One may give all pairs in one shell of width at most $1/2$, weighted equally. Supply a positive rational $b$ and check

$$
 \sum_e w_e1_{c(u_e)=c(v_e)}\ge b
 \quad\text{on every assignment of the }k\text{ labels}.
\tag{B13}
$$

This is a bound on the cost of the whole partition. In particular $b\le W/k$ by independent uniform labels. A branch of the finite search need keep only one unused colour name, since all unused names are interchangeable. At a partial assignment add to its cost, for each unassigned site, the least cost of assigning it a label against its **assigned** neighbours. This is a lower bound on every completion, since all ignored pair weights are nonnegative. A bound reaching $b$ prunes the branch. Otherwise try all used labels and at most one fresh label on the next site. At a leaf the full cost is known. Induction proves the test even when the weights are unequal.

Put $\lambda=(k-1)/k$. Round $\sqrt{|q_e-1|}$ up on a mesh of step $2^{-p}$ to $d_e$, by integer square root with an exact remainder test. The program uses $p=64$ by default. Take

$$
 R=2\lambda\sum_e w_e d_e,\qquad z=(b+R)/2,\qquad
 g=(b-R)/2,\qquad a=\lambda W .
\tag{B14}
$$

Require $R<b$. Use $A=W/k-b$ and give pair $e$ the single coefficient $\lambda w_e$, split equally across the two matrix entries. The local test (1) is (B13) and the objective in (2) is $-g$. For all frequencies the Fourier side is

$$
 z+\lambda\sum_e w_e\big(\Omega_n(t)-\Omega_n(\sqrt{q_e}\,t)\big)\ge z-R=g,
$$

since $|\sqrt{q_e}-1|\le |q_e-1|$ and (B2) holds in every dimension. There is no high-frequency cut to choose. The normalised gap is $g/W$. Thus (K1)–(K2) give the graph with $u=\lceil W/g\rceil$. This proof needs no solution of the simultaneous equations making every selected edge exactly unit on the same vertices.

For the one-depth test (B9), keep the sharper direct shell estimate (B10)–(B11) and its explicit coefficients. The geometric proof there supplies the local inequality instead of a search over assignments. The following small executions illustrate the mechanism in (B13)–(B14).

### 5.1. Reproduction and optional recovery

Run [the near-unit checker](../scripts/hn_near.py) with Python 3.9 or later. Use integers or rational strings for each point coordinate and for `agreement`, the value $b$. Give either `width` for all pairs in the closed shell or `pairs` with entries `[i,j,weight]` using zero-based indices $i<j$. The output records the checked local threshold, distance error, rational gap and coordinates of the certificate. Its `graph` field is the uniform symbolic graph. With `--recover-height` the program also attempts a short exact construction on the same number of points.

```console
cd research/hn-near
python3 ../../scripts/hn_near.py bipyramid.json --recover-height 128 --output result.json
python3 ../../scripts/hn_near.py bipyramid.json --recover-height 128 --replay bipyramid-output.json
python3 ../../scripts/test_hn_near.py -v
```

To make the examples we deliberately perturbed the [three known layouts](hadwiger-nelson-root-grid.md) onto the rational grid with denominator $10^{12}+1$. Each input uses width $10^{-9}$ and $b=1$. Each has **zero pairs** at exactly unit distance and both margins exceed $499/1000$. The program reads only these rational data. The following counts come from the saved replays at height 128 and coordinate tolerance $10^{-9}$.

| Input | $n$ | $k$ | Selected pairs | Exact output edges | Instructions | Output |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Seven points](hn-near/spindle.json) | 2 | 3 | 11 | 11 | 52 | [Replay](hn-near/spindle-output.json) |
| [Nine points](hn-near/bipyramid.json) | 3 | 4 | 19 | 19 | 76 | [Replay](hn-near/bipyramid-output.json) |
| [Fourteen points](hn-near/fourteen.json) | 4 | 6 | 57 | 57 | 40 | [Replay](hn-near/fourteen-output.json) |

**How the small outputs are found.** For an approximate coordinate $x$ try a nearby small rational. Otherwise try to recognise $x$ or $x^2$ as a root of $at^2+bt+c$ with bounded integer coefficients, $a>0$. For each $a,b$ choose the nearest integer to $-at^2-bt$ at the central value. If the transformed interval has radius at most $r$ around $t$ and the height limit is $H$, the polynomial varies by at most $H(2|t|+r+1)r$. This gives a cheap rejection test. Require opposite signs at the transformed endpoints. They choose the branch of the quadratic formula, and in the squared case the sign of $x$ chooses the last square root. An interval containing zero can already use the rational zero.

The procedure then writes an actual register program. It recomputes **all** pair distances by the exact signed arithmetic of §8 of the compass proof. No rounding tolerance is used in this final test. Covering every selected pair implies the palette exclusion by (B13), and the program also checks the subset directly by colour search. The recovered graph need not be unique. This optional search can miss a short construction. Its failure has no effect on the certificate or the general graph bound.

The [regression tests](../scripts/test_hn_near.py) compare weighted pruning with exhaustive enumeration, compare the certificate arithmetic with an independent Taylor check and verify each recovered edge list against the polynomial-root calculation. Translating one layout by a small rational of larger denominator defeats this short recognition rule while leaving the whole Fourier certificate's gap and uniform graph unchanged.
