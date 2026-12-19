# Variable surgery scales and positive tests in the three-dimensional flow

## Claim and scope

For the dimension-three implication $C_3(K,w)\Rightarrow\exists u\,M_3(K,u)$, consider the passage from the analytic estimates to an internally finite history of cuts. I check the parameter choices in §§16–22 and the uses of those estimates in §§13 and 23. The main point is the quantifier order. The bound excluding canonical failure must be independent of the peak factor $D$, while the bound producing accurate crossing strips may depend on the already chosen $r,\delta,m$. The latter estimate is needed for **real**, possibly nonrational, length scales. The only actual surgery scale is rational and constant along a history.

The result below is conditional on the geometric estimates at the stated interfaces. It supplies the quantitative assembly, a uniform transfer on one mesh cell, and a replacement for the first and last exact level choices on the retained annulus. No step assumes an algorithm deciding nonexistence of a PL identification, or an operation extracting the earliest point of an arbitrary closed set.

**Texts checked.** The reference P is [PL spheres v1.29.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex) at `6edd00c8bd8b5f804e899241593ad09293353378`. The other sources are the developing [geometric estimates A](../A.tex), [compact histories B](../B.tex), [geometric working notes](../A-notes.md), [history working notes](../B-notes.md) and the [initial feasibility check](../FEASIBILITY.md). Line references and SHA-256 values refer to the copies examined here. Later revisions may extend the papers.

| Text | SHA-256 |
| --- | --- |
| P | `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090` |
| A | `b54ca43336e95bdd1d811b1d2cfc8ad942920a3ebce5451861f4cde9a71d8ad5` |
| B | `724f57bf745ef6777e95f53bca77913c7a2a78b23afc2f76418b88ea2a623ee9` |
| [Evolution](evolution.tex) | `414b36bec273e852885a9781526f7423d81563bacd68e3222b66c5eeaa0ff051` |
| A notes | `3ac3dbe5854910b5affd2826b5be13fdb0fac435ec236a56d01d5f25663e4b76` |
| B notes | `19bc1a577bd3af29042429dd3606def03c3697eab8b1575ae84b26a7dbbc5b22` |
| Feasibility | `8edf670dd07d1822854915ea74524ced5b245cb5a7787e9fe999b8c569295c5e` |

To check the two applications independently of edits elsewhere, the UTF-8 SHA-256 with one LF per line is `20240550150d87cfd0fa060bc80640fdedb3d431d3d2c22568f2d32f756451fc` for A 2030–3125 and `1236bea4fb4e5621b86b46e136a7f3173eb8b26a7ec82cb8329dfa3ea511750d` for B 1845–2984.

Write $\mathcal T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. I use A, `A:search` (lines 39–158), and the rules at lines 160–270 for upper examples. In particular, the conclusion of a search application is a primitive recursive bound **for the given fixed list of formulas**, proved sufficient in $\mathcal T$. Different applications may give different functions. The positive tests below are existential number tests with finite verification from the supplied names, in the sense of B, `B:charts`. B, lines 30–91, supplies compact closed witnesses, strict barriers and the elementary distinction between an attaining point for a continuous minimum and a least point of a closed set. All finite choice, checking and induction below are in $\mathcal T$ unless an upper example is explicitly mentioned.

## 1. The two geometric bounds needed

Set $a=r^{-2}$. Write $\mathcal N(e,c)$ for the strict canonical condition of P 4733–4823 and B 2049–2076, 2279–2325, with spatial orders through six. Thus a neck uses a buffered chart and an unchanged past of length $\ell^2/10$ with a margin at its initial end. A cap needs just its terminal spatial collar and the scalar and intrinsic diameter bounds on its ball. Put
$$
 F=\{R<a\}\ \cup\ \mathcal N(\epsilon,C),\qquad
 W=\{R<2a\}\ \cup\ \mathcal N(2\epsilon,2C).
$$
At equality in a threshold the geometric alternative is required. A strict cover of a compact parameter domain by either union can be certified by a finite list of local successes. Work on the specified side at a marked event.

* **Canonical estimate.** After fixing pinching constants $K,L$, a startup scalar bound $S$, a lower volume constant $\kappa$ and the canonical parameters $\epsilon,C$ with the template and model slack below, take an integer $N$ such that
  $$
       1/r,\quad r/h,\quad 1/\delta,\quad m,\quad
       \text{length retained in units of }h
                  \ \ge N
  $$
  exclude a terminal failure of $F$ on a history with $W$ throughout. Here the history is in the nonstandard PL case of P 6052–6161, with simply connected slices, the stated marked transitions, pinching and volume bounds, accurate strips including the two preceding units, and positive elapsed time on the last smooth piece. The old stopping maximum is in $(2D,3D)h^{-2}$ with arbitrary $D>10$. One can instead retain $F$ on earlier complete pieces and weaken only the last piece. Section 2 below needs this latter version at most. The stronger demand is the one in A 2529–2590. Its integer $P_0$ is the startup bound $S$ of §3, separate from the bound on one smooth piece in §2.
* **Crossing estimate.** At fixed $r,\epsilon,C,\kappa,K,L$ and fixed requested strip quality, obtain $h_*>0$, $D_*>10$ such that, for every $0<\ell\le h_*$, every point $p$ on a minimizing segment $[x,y]$ with
  $$
        R(x)\le 2a,\qquad R(p)\ell^2=1,\qquad R(y)\ell^2\ge D_*
  $$
  centers the strip of scale $\ell$. This uses $F$ throughout the history up to that time and the pinching and volume bounds, as in A, `A:cross`, lines 2114–2140, and P 5253–5416. In particular this separate estimate can use $r,\delta,m$ as inputs. It does not require cut thresholds from the same estimate as prior hypotheses.

For the crossing application of `A:search` take demand $n$ with $0<\ell\le1/n$ and $R(y)\ell^2\ge n$. Include a real name for $\ell$ and, if needed, an integer $p_0$ with $\ell\ge1/p_0$. Equality at the middle point and minimality of the segment are closed tests. Failure of a strict strip test is universal over finite witnesses. There is no restriction that $\ell$ be a rational in the upper example. If the demand bound is $b_*$, take $D_*\ge\max(11,b_*+1)$ and $h_*\le1/(b_*+1)$. This gives a rectangle of valid scales and peak factors **simultaneously**. The identical demand argument for the first estimate uses $N>b_{\rm can}$ and the five displayed inequalities at this one $N$. No monotonicity of either extracted function in its arguments is needed. The value of $D$ is part of the varying example for the first estimate. Feeding $D_*$ into $N$ would introduce a circularity.

Here are the numerical margins for the backward induction in A 2194–2250. Write $a_j=j/100$. At time $-a_j+1/200$ the improved upper scalar tests are $(3+3a_j)^{-1}\le R\le2$. In the indicated strong neck $q/\ell\le1.01$, hence $\ell^2/10\ge1/(20\cdot1.01^2)>1/50$. Going back $1/50$ covers the needed $1/200+1/100$ with margin. The bound $(6+6a_j)^{-1}\le R\le4$ on this added part suffices for $(10+10a_{j+1})^{-1}\le R\le4$. The old bound suffices on the rest. Similarly the terminal upper bound $5/3$ allows a neck duration exceeding $1/100$ at the initial step. In A 2045–2098 the upper finite arrays are indexed by rational tuples of code at most the demand. Every old $j$ gives an old code for its duration, scalar bounds and any fixed old radius, irrespective of the actual number of transitions or their indices. Hence the universal quantifier on old radii reads a $\Pi^0_1$ condition on the lower atomic table. The closed compact choices for a failed survival test and the later finite choices of scalar-violation bits use a fixed number of stages.

For the compact volume hypothesis one can use B, `B:entropy`, lines 1852–1966. With the specified cutoff $\psi$, the test $V(x,s)\ge\kappa s^3$ uses a continuous integral. The implication at dense centers and times in B 1950–1965 has a strict antecedent and a closed consequent. A violation is witnessed by two strict tests. To recover the implication for a radius $r'$ with weak curvature bound, take $s<u<r'$, so the tapered maximum multiplied by $s^2$ is at most $(s/r')^2<1$. Approximate on the same side and let $s$ increase to $r'$. This gives the ordinary lower bound since the cutoff is supported inside the ball. No history entry has to decide equality of volumes.

## 2. A uniform cell lemma for the last smooth piece

**Lemma.** Suppose a compact smooth piece has its metric bounds, inverse bounds and moduli, with the earlier marked history specified. There is a positive rational mesh size $\Delta$ from these data and $r,\epsilon,C$ alone such that, if a slice at $s$ is covered by $F$, the entire cell $[s,s+\Delta]$ in this piece is covered by $W$. No complexity bound on the successful charts at $s$ is needed.

**Proof.** Take $P_0\ge1$ above the absolute scalar bound on the piece. Use the moduli to make the changes in the scalar, gradient norm and $|\Delta_gR+2|\operatorname{Ric}|^2|$ less than
$$
           a/(100C),\qquad a^{3/2}/100,\qquad a^2/100
$$
respectively at a common point. At a time $t$ in the cell with $Q_t=R(p,t)\ge2a$ we have $Q_s>a$ and $0.99<Q_t/Q_s<1.01$. The derivative tests at $s$ therefore imply the tests with $2C$ at $t$. On a cap the scalar changes by less than $Q_s/(100C)$ everywhere. With metric change of relative norm at most $1/100$ the intrinsic diameter increases by at most $\sqrt{1.01}$. This gives both cap tests with $2C$. Shorten the collar from its inner end, keeping its outer boundary.

For a strong strip or a cap collar in a witness at $s$, the scalar comparison on the spatial neck gives
$$
             (2P_0)^{-1}\le\ell^2\le2C/a .
$$
Indeed $R\ell^2$ is between $1/2$ and $2$ there, and $R\ge Q_s/C$ on the collar. Set $g_0=g_{\mathcal Z}(0)$ and $G=\ell^{-2}\phi^*g_s$ for the neck map. For $E=\ell^{-2}\phi^*(g_v-g_s)$, $s\le v\le t$, there is an absolute numerical $D_6$ with
$$
 \max_{j\le6}|\nabla_{g_0}^j E|_{g_0}
 \ \le\ D_6(1+2C/a)^3
              \max_{j\le6}|\nabla_{g_s}^j(g_v-g_s)|_{g_s}.
$$
The right side is evaluated at the image point. With $G$ as connection and norm on the left, the order $j$ term equals the corresponding target norm times $\ell^j$. For the conversion, differentiating $G^{-1}G=1$ in $g_0$ through order five bounds the inverse derivatives, since $G\ge g_0/2$ and its positive derivatives through six are bounded by one. For instance use $B_0=4$, $B_{j+1}=2^{20}(1+B_j)$, by the Leibniz rule with at most $2^5$ subsets and one last inverse factor. Derivatives of the connection difference $G^{-1}*\nabla_{g_0}G/2$ (the sum of the three Christoffel terms) through order five are bounded by $B=2^{20}(1+B_5)$. For $\nabla_{g_0}^i\nabla_G^j E$, $i+j\le6$, convert the innermost $g_0$ derivative, then use Leibniz on the connection terms. There are at most eight tensor slots and $2^5$ subsets at one step. The initial change of norm costs at most $16$ in ranks through eight. Thus $D_6=16[2^{20}(1+B)]^6$ suffices. Equivalently the coordinate proof of P 6340–6358 uses derivatives of $\phi$ through seven.

Require in addition
$$
       2P_0\Delta < \epsilon/100,\qquad
       \max_{j\le6}|\nabla_{g_s}^j(g_v-g_s)|_{g_s}
          <\frac{\epsilon}{100D_6(1+2C/a)^3}
$$
uniformly for points and times in the same cell. These are available from the supplied bounds by the connection formula, or by bounding time derivatives in the fixed finite atlas. For a strong strip compare the shared part of the past at the **same absolute times**. Its cylinder parameter decreases by $d=(t-s)/\ell^2<\epsilon/100$. The new cylinder metric dominates the old one, has the same connection, and differs by $2d\,g_{S^2(1)}$, of norm at most $2d$ and parallel. On the added final portion compare to $g_0$ using the preceding inequality. The result is strictly within $2\epsilon$ on the shorter central strip. Its initial time has moved forward and the unchanged margin survives. A collar uses just the spatial comparison, translated axially on its outer half. This proves the lemma.

**Use in the failure argument.** Start a smooth piece with $F$ on its initial slice. If its full compact cover test fails, make a mesh as above. Decide the finitely many existential tests for $F$ covering the closed prefixes through the mesh endpoints by the maximum simultaneous success argument of A 176–189. Thus there is a first unsuccessful cell and its left endpoint has $F$. The negation of a finite subcover gives an uncovered point on that cell by the compact tree of B 35–51. Its time is strictly after the left endpoint. All earlier cells have $F$, the lemma gives $W$ throughout this cell, and the marked point has $Q\ge a$. Restrict the proof history to this named terminal time. Its final duration need not be a rational restart time. A 3043–3125 uses this argument with decisions on individual cells, which gives the same first unsuccessful cell as the prefix tests. Its lower scale bound $(2CK')^{-1}$ is weaker than the one above with $P_0=K'$. The negative decision bits and the point occur only in the contradiction argument. This avoids the earliest closed failure selection of P 6314–6330. A zero length piece already satisfies the assertion from its initial slice.

## 3. Constants before and during the no-failure argument

**Startup.** Use $L>K+1$ and P 4618–4638. At $R\ge16L$ the magnitude $\nu$ of a negative least sectional curvature cannot exceed $R$, since $\log(16)>2$ and $\nu(\log(\nu/L)-1)>R$ if $\nu>R$. All sectional eigenvalues then lie in $[-R,5R/2]$ by their sum $R/2$. The Ricci eigenvalues are $R/2$ minus these entries, so $|\operatorname{Ric}|\le C_0 R$ with $C_0=4$, in agreement with B, `B:pinch`, lines 2027–2043. Take an integer $S>\max(16L,1,\max R_{\rm initial})$. Up to $t_0=1/(4C_0^2S)$ the comparison $S/(1-2C_0^2St)$ gives $\max R\le 2S$ on the initial smooth part. To apply the strict barrier, increase the initial value and coefficient slightly, apply B, `B:barrier` at first possible contact, then let both increases decrease to zero. Only points with $R>S$ enter. Take $r^{-2}>4S$ and $h<r$. No earlier cut can intervene by its old maximum, and no failure occurs in this interval. In failure units the available duration is at least $Q t_0\ge t_0/r^2$. This uses no bound on $D$ from above.

**Choice of $C$.** Fix the absolute chart tolerances for the attachment and entropy first. Use B, `B:entropy` at loss allowance one for the history and the separate constant for the doubles. One can decrease $\kappa$ to a positive rational below both, including any fixed losses required on taking limits. Choose $\epsilon$ so small that the spatial neck estimates still hold for $10\epsilon$. Take the noncompact model bound at $\epsilon/4$ (A 1707–1741, P 4999–5025) and the late template bound at $\epsilon/4$ (A 2277–2310, P 5705–5778), with $0<b<1$ marking the start of that late range. For $0\le t\le b$ the scale $\sqrt{1-t}$ is between $\sqrt{1-b}$ and one. To make the early far-end test of P 6126–6139, a fixed initial axial half-length $3/\epsilon$ and prior cylindrical times down to $-1/5$ suffice in the end coordinates. Indeed the required half-length is $2\sqrt{1-t}/\epsilon$ and the prior time is $t-(1-t)/10$. The norm conversion through six derivatives after the indicated pullback and scaling is bounded in terms of $b$. Choose the initial pole distance $B_{\rm end}$ large enough for this strip to stay in the cylindrical end at zero and to have error below $\epsilon/4$ after rescaling. Now take the early compact cap constant on the initial ball of radius $B_{\rm end}+1$. Neither $B_{\rm end}$ nor $b$ requires $C$. At a limiting point of distance exactly $B_{\rm end}$ the compact test has a buffer. The early outer alternative uses the old accurate history before creation, in the same coordinates. A strict margin below $-1/10$ in scaled time is available.

**Inner template times.** For A 2349–2448 take $v=1-\theta$ and integers $\rho_0>L_*+2+8/v$, $S_0>\rho_0+2+8/v$. Each of the two exponential errors at $\rho_0$ in `A:double` is below $v/2$ since $e^x\ge1+x$ for $x>0$. Hence $c=v/(2\rho_0)$ is valid in the linear lower bound for the warping function. Before the test stop $R\le2P$, nonnegative sectionals give $\operatorname{Ric}\le Rg$, so lengths shrink by at most a factor $e^{2P}$ through time $\theta$. Requiring the integer half-barrel length $N_{\rm dbl}>S_0\,4^{4P}$ more than suffices to keep the equator beyond $S_0$. This condition is on the example in the stop estimate. It is imposed after choosing $P$ above that estimate's bound. For the subsequent comparison $C_k e^{-J_{\rm dbl}/4}$ on a specified smaller ball take $J_{\rm dbl}$ above its buffer requirement and $4(1+C_k/\alpha)$ to make the error below $\alpha$, then enlarge $N_{\rm dbl}$ to exceed $J_{\rm dbl}+2$ as well. These lengths are internal to constructing the template. The numerical stop and comparison bounds are inputs from A. Neither length constrains the surgical collar.

In A 2450–2505 the late-time test excludes simultaneous failure at $t\ge1-1/n$ and $C_*=n$ for $n$ beyond one numerical bound. Take one $n\ge2$ beyond it and put $b=1-1/n$. This establishes the starting time of the late regime before choosing $B_{\rm end}$ or increasing $C_*$. The early cap and outer choices in A 2507–2523 can enlarge $C_*$ since enlarging it preserves every established test.

Here is a bound for the immediate cap alternative in P 5934–5972 and B 2431–2445, 2539–2572. By B, `B:cap`, lines 2080–2199, and P 5477–5500, 5526–5531, take an absolute $U\ge10$ with, in $h$ units, marked cap path diameter at most $U$, scalar in $(U^{-1},U)$, and both derivative quantities in the canonical test bounded by $U$. Enlarge $U$ for the accurate cylinder, using only its fixed small error and the derivative orders through six. For depth up to $20/\epsilon$ include the entire new ball and use the collar with retained axial depths $[29/\epsilon,31/\epsilon]$. The cap diameter is at most $U+100/\epsilon$ in these units by traveling to the seam. Scalar ratios are bounded by $U^2$ and the normalized derivative quantities by $U^3$. Thus $100U^3/\epsilon$ suffices for the immediate cap. Take $C$ larger than twice all the preceding neighborhood constants and the cylinder derivative bounds. In particular $C$ does not depend on the eventual contact radius below.

If a retained old witness reaches the change, its center is within $C'h$ of a seam with, for example, $C'=100(1+C^2+\epsilon^{-1})$. At contact $Rh^2\in(1/2,2)$. A cap center hence has $Q\ge(2Ch^2)^{-1}$ and the cap diameter is at most $\sqrt2 C^{3/2}h$. A neck has $\ell\le2h$ and explicit axial and transverse diameters. Use continuity and the same slack if a buffer must be shrunk. A shortest path from the seam of length $\le C'h$ cannot exit its long strip if the disjoint collars reach well beyond $2C'+10/\epsilon$. The retained point is on the retained side there by separation. At axial depth beyond $20/\epsilon$ recenter the original stronger strip to obtain a strong $\epsilon$-neck with the required time margin. At smaller depth use the common cap just described. A witness missing the changes with a buffer transfers directly. These arguments give **$F$ immediately after the cut**, and also the full cover of a temporarily capped piece with all old scalars above $a$.

**Sizes in the segment estimate.** In A, `A:dist`, let $C_d$ be the supplied canonical constant, which can be $2C$, and $A_d$ the length in base units. The bound $c_0r\le q(w)$ in `A:two-sided` can use any small rational $c_0$ with $c_0^2 C''_{A_d}<c q_0^3$, $q_0=1/(8C_d)$, by the anchor and polar inequalities there. The anchor remains independent of the final small cutoff since $|q(0)-q_0|\le\eta$, $|q'|<10^{-5}$ and its distance from the start is $100q_0$. Thus the radius and time $c_0/100,c_0^2/100$ of the rescaled test, and then $r_*,d_*$ for the deficit bound, precede the choice of $\delta_{\rm seg},\eta$. Specifically let $l=1+\lceil C_1/d_*\rceil$, take $r_1<\min(r_*,q_0/16)$ and $r_j=r_1/5^{j-1}$, and choose
$$
  0<\delta_{\rm seg}<\min(q_0/10^4,r_l/8),\qquad
  0<\eta<10^{-7}\delta_{\rm seg}.
$$
The annuli are disjoint and lie where the common cutoff is one. If $Y>100 C_d\eta^{-2}$ and $Q>L\exp(2+20\eta^{-2})$, the stated deficit inequalities give $C_1\ge l d_*>C_1$. For the numerical threshold one may replace the exponential by $4^{\lceil2+20\eta^{-2}\rceil}$. This local $\delta_{\rm seg}$ depends on distance data. It is separate from the construction error $\delta$ for the accurate strips.

**Using $W$ on the final piece.** In terminal units $2a/Q\le2$. The estimate of A, `A:dist` (P 5103–5115), applies at the base with constants $2\epsilon,2C$, since all normalized scalar values $\ge2$ have the weak geometric alternative. From a later anchor of normalized scalar $F_0>2$, the needed threshold $2F_0$ is still above two. The length allowance for an earlier segment of length $A$ in terminal units is $A\sqrt{F_0}$. For a high endpoint $Y$, the intermediate level $Y/(10C)>10C$ used in P 6409–6417 excludes both endpoints even with scalar ratios $2C$, for the base of scalar one. Transfer of a spatial neck to old limits can use $4\epsilon$. In cap units the weak threshold is $2(h/r)^2$. Thus for $H>2$ in both normalizations the differential estimate wherever $R>H$ is $|\partial_tR|\le2C R^2$. Use a step $\sigma\le 1/(8CH)$ in P 6180–6195 and 6369–6384. The reciprocal estimate gives $R\le 4H/3<2H$. The shorter step $1/(16CH)$ in A 2615–2639 and 2777–2791 thus has additional room. On that step $1/R$ can lose at most $1/(8H)$ while $R\ge H$. The estimate holds on both sides of all unchanged passages. One may apply the strict barrier to the rational reciprocal comparison on the fixed compact product. For the shortened-slab argument of the geometric notes, choose a grid step $1/(32CH)$ so even one and a half steps fit. The model or template at the end still has to produce the original strict $(\epsilon,C)$ test.

**Recent creation.** At a contact as in A 2709–2775 and P 6239–6294 let $S'>10(1+K')$ bound absolute scalar on the traced product in terminal units. Write $\lambda=h^{-2}/Q$ and let $c_*>0$ be the lower scalar bound on the marked new cap in its own units. Then $\lambda\le S'/c_*$. The path from the observation to the contact at the creation slice has length at most
$$
              A e^{10(1+K')\tau}\sqrt{S'/c_*}
$$
in cap units, by integrating the metric equation. Add the bounded cap diameter and room for first exit to obtain one fixed initial template ball. In particular no lower bound on $\lambda$ was used to obtain this ball.

At $\theta=1/2$ let $H_{1/2}>2$ bound the cap-unit scalar on the persistent product through $\min(u,1/2)$, where $u\le\lambda\tau$. The terminal scalar in cap units is $1/\lambda$. Consequently
$$
 \lambda\ \ge\ \lambda_-=
       \min\left\{\frac1{2(1+\tau)},\frac1{2H_{1/2}}\right\}.
$$
Indeed a smaller value forces $u<1/2$ and $1/\lambda>H_{1/2}$. Next take $\theta=1-\lambda_-/[4(S'+1)]$. If $u\ge\theta$, persistence and P 5705–5708 yield scalar at least $1/[2(1-\theta)]$ in cap units, hence at least $2(S'+1)$ in terminal units, impossible. So $u<\theta<1$. In the pair argument both uses of persistence have old time parameters. These local $\theta$ and $H$ never enter the initial choice of $C$ or the external no-failure bound. In particular a possibly very large product curvature bound $K'$ creates no circularity.

**A single backward step length.** Here is a quantitative version of the anchor argument in the geometric working notes, lines 19–30. It makes explicit which bound must be chosen before the induction index. Let the terminal shadow be complete noncompact with scalar $\le K_0$, $K_0>2$, and uniform terminal normal radius $0<i_0\le1$. On an already bounded slab $(-a',0]$ of length $a'\le T'$ in terminal units, assume the indicated nonnegative curvature, parity and Harnack estimates. The horizon $T'$ is any fixed old rational, independent of the physical stopping horizon. The trace comparison gives $P(s)=K_0a'/(s+a')$ as an upper scalar bound on the open slab. Cutting off parallel variations on lengths $b'=1/\sqrt{P(s)}$ at the ends gives
$$
   \int\operatorname{Ric}(\dot\gamma,\dot\gamma)
       \le 4/b'+2b'P(s)=6\sqrt{P(s)}
$$
on a minimizing segment. For a shorter segment of length less than $2b'$ just use its length times $P(s)$. Thus the backward distance increase is at most $12\sqrt{K_0}a'$ by integration. Put $D'=20(1+T')(1+K_0)$. This bounds the distance increase on every such open slab.

At a point of earlier scalar $R>4$, a transferred spatial neck or the collar of a cap has middle point offset and scale both at most $100(1+C)^2/\sqrt R$, with slack, by the $2C$ bounds. For this assertion take a fixed old point first. The upper scalar is within a factor two, the collar scalar is at least the center scalar divided by $2C$, and the connecting path has length bounded by the cap diameter. The strip and path stay on a sufficiently large old domain because the limiting earlier metric dominates the terminal one. Transfer of spatial middle strips only needs the $4\epsilon$ comparisons of A 1408–1438 and parity. Choose $B>4$ so that $100(1+C)^2/\sqrt B<10^{-4}i_0$. Take a terminal minimizing segment of length $2l$, $l=10^4(D'+1)$, with midpoint $p$. If $R(p,s)>B$, take the nearby middle sphere. The two earlier legs from its middle point to the endpoints have lengths $u,v\in[l-1,l+D'+1]$, and the endpoint distance $w$ is at least $2l$. Hence
$$
  1+\cos\bar\alpha
   =\frac{(u+v-w)(u+v+w)}{2uv}
   \le\frac{4(D'+1)(l+D'+1)}{(l-1)^2}<1/10 .
$$
The hinge comparison gives actual cosine at most $\cos\bar\alpha$. The two long legs therefore go out opposite ends. The separating sphere fits inside a terminal normal ball of radius $i_0/2$ missing both endpoints, an impossibility since a path can be moved to the outside of that ball. Thus the earlier scalar at $p$ is at most $B$ throughout.

Write $L_d(A_d)\ge1$ for the endpoint ratio bound of `A:dist` at $2\epsilon,2C$ and the fixed pinching data. For an old scalar level $\alpha\ge4$ put
$$
     G(\alpha)=2\alpha\left(1+L_d(\lceil 2\alpha(D'+3)\rceil)\right).
$$
All earlier points within distance $D'+2$ of one at level $\alpha$ have scalar at most $G(\alpha)$. Indeed the upper base scalar in terminal units is within a factor two and its actual unscaled value exceeds every old lower demand. The length in base units is bounded by $(D'+3)\sqrt{2\alpha}$, and the required high part has the weak geometric alternative. Pass the resulting inequality to the shadow. Thus with $\alpha_1=2B+2$, the radius $D'+2$ ball about $p$ has scalar at most $G(\alpha_1)$, by taking an intermediate hit if necessary. Choose $F_1>10C G(\alpha_1)$. If any earlier scalar exceeds $10C G(F_1)$, a minimizing path from $p$ to that point meets level $F_1$ at distances $>D'+2$ from both endpoints. Its cap alternative upstairs is impossible by the scalar ratios and `A:excess`. The three limiting distances have zero excess and the collar scale has a positive old lower bound. The tiny spatial neck therefore separates the two endpoints. Even a middle point shifted by less than $10^{-3}i_0$ suffices, since the excess is then below $2\cdot10^{-3}$, both legs exceed one and the same hinge test applies. Both endpoints are outside the terminal normal ball since distance can decrease by at most $D'$. This is again impossible.

Take an old integer $H>2(K_0+10C G(F_1)+1)$. This bound is independent of the old slab length $a'$ and of the preliminary curvature bound used to obtain that slab. For $T'>0$ use $k>32CH T'$ and step $s_0=T'/k$. At stage $j$ require unchanged products with scalar at most $2H$ on all old terminal balls through $js_0$. At $j=0$ start at the terminal slice. For $j>0$ the preceding improvement applies at $js_0-s_0/2$ units into the past and gives upper scalar below $H$ there on each old ball. Only a further $3s_0/2<1/(16CH)$ is needed. This is within the extension allowance of A 2777–2791. The predicate at $j$ is the universal test of A 2045–2098. No induction on the existence of a varying global bound is involved.

**Comparison with A 2875–3045.** The constants there are also sufficient. The half-length $1000(D_T+2)$ has $4(D_T+1)/(1000(D_T+2)-1)<0.004$. The second pair of legs each have length $\ge D_T+2$ and scale $<i_0/100$, so even these have length exceeding $1000$ in neck units. Its $U(v)$ uses an upper starting scalar in $[v,2v]$. The argument $2v(D_T+3)$ dominates $(D_T+2)\sqrt{2v}$. The strict choices $F_0>U(2B+4)$, $K_T>2+\max\{U(F_0),10CF_0,K_0\}$ leave room both for endpoint approximations and for an intermediate level in $[F_0,2F_0]$. A cap there would have all scalars at most $4CF_0$ and at least $F_0/(2C)$, excluding both endpoints by those bounds and $F_0>10C(B+1)$. In A's notation $H$ is the bound on the entire provisional slab and $H/2$ on the improved earlier face. With $\sigma<1/(100CH)$ we have $3\sigma/2<1/(16C(H/2))$, exactly the required extension margin. When $T/\sigma$ is integral the last application reaches $T$ with no limiting operation.

## 4. A rational schedule for all actual cuts

**Quantitative assembly lemma.** Assume the two bounds of §1 and the preceding fixed template/model choices. The following single schedule is sufficient for every branch, including prefixes of variable length. With primitive recursive bounds for the two estimates, all choices after fixing their numerical inputs and the displayed local margins are primitive recursive. One need not extract a program for finding all the analytic input constants from scratch to iterate the certificates.

1. Choose the rational horizon $T$ using B, `B:horizon`, before any choice of surgery parameters. Fix the absolute chart data and the small gradient target $\delta_*$ of §6 below. Choose $\kappa,\epsilon,C$ as in §3. Fix an absolute rational upper error bound $d_0>0$ and a fixed spatial support length $Z$ for the attachment and degree-one map, decreasing $d_0$ for the curvature, chart and annular gradient comparisons. The absolute error may in particular be taken below both positive bounds $1-e^{-2f(z_0/3)}$ and $1-(1-\xi)^2$ in B 2173–2188. These data do not involve $h_0$ or $D$.

2. Get $N\ge2$ as in §1. Choose a reciprocal integer $r$ with $r^{-1}>N+4S$, and an integer $m\ge N+10$. Choose an integer
   $$
     J>10^3(1+N+C'+\epsilon^{-1}+Z+d_0^{-1}),\qquad
                    \delta=J^{-2}.
   $$
   If a smaller absolute error or larger support length was required, use the smaller $d_0$ or larger $Z$ in this single choice. The full strip half-length is $J^2$. The disjoint collar half-length $J/10$ is greater than $N$, $Z$ and $2C'+30/\epsilon$. Even $20J$ lies deep inside the full strip. The collar disjointness follows from center separation $>Jh$ because a collar lies within distance $(2J/10+10)h$ of its center. In particular expanding old balls for persistence can be taken on the retained side. This checks the length demand after simultaneous cuts, where the full charts may overlap.

3. Apply the crossing estimate at $r$ with spare room, for instance error $\delta/4$, half-length $4/\delta$, order $m+1$ and the required past $[-2,0]$ with an initial buffer. After obtaining its $h_*,D_*$ choose
   $$
           0<h_0<\min(h_*,r/100),\qquad
           M=2h_0^{-2},\qquad D>4\max(D_*,U,10).
   $$
   Now $C_M$ of §6 and $B_0=4C_0^2 DT=64DT$ are fixed.

4. Take $h=1/H$ where the integer $H$ exceeds
   $$
       1+100/h_0+(N+1)/r+16M+
                     C_M(1+T)(1+B_0).
   $$
   Then $h/r<1/N$, $h^2 M<1/8$, $Dh^{-2}>S$, and
   $$
          C_M(1+T)h^8(1+B_0 h^{-2})
                \le C_M(1+T)(1+B_0)h^6 <1 .
   $$
   Starting or restarting with scalar maximum $\le Dh^{-2}$, §3 gives a spacing of $h^2/(64D)$ before any stop with maximum $>2Dh^{-2}$. Thus $1+B_0h^{-2}$ bounds the number of jumps, including the first. A rational stop in the open band $(2D,3D)h^{-2}$ admits strict witnesses even when equality to one of its boundary levels is undecidable. The alternative of reaching $T$ uses the compact evolution result. The entropy allowance works on any supplied prefix before canonicity on the new smooth interval is proved. Neither the number of pieces in a transition nor the number of branches occurs in this estimate.

For the scalar stop in Evolution 962–985, 1030–1077 and B 2935–2949, write $P_*=Dh^{-2}$. The monitor $\max R$ starts below $2P_*$. While it is below $3P_*$, each sectional eigenvalue is between $-3P_*$ and $15P_*/2$ by the pinching argument in §3, giving $|\mathrm{Rm}|\le30P_*$. Choose the sample target $5P_*/2$ and error and mesh oscillation each below $P_*/10$. These meet the two strict three-error margins. At a first successful sampled vertex the maximum is above $2.4P_*$. The entire prefix through this vertex stays below $2.7P_*$ by the preceding left endpoints. With no success the same upper test works up to $T$. A stop exactly at $T$ is a completed branch for the finite horizon contradiction. The slot length used in the analytic restart argument is distinct from the surgery scale $h$.

Larger integers in these four steps can always be specified by adding one to a rational ceiling. This realizes the order in B 2872–2919 and P 6599–6676 with strict slack. In particular there is no second request to increase $m$ after fixing $D$, or to increase $C$ after fixing $h$.

## 5. Replacing exact level choices in the retained annulus

Write $A_0=h_0^{-2}$ and $E=h^{-2}$. These letters are local to this section. I use P 5043–5101 for the spatial short-cut and separation estimates, and P 5881–5917 for the separation by selected strips.

Use a packing net of the supplied compact slice at mesh less than $Jh/4$ to bound the number of centers at distances $>Jh$. Maximize the length of a witnessed list of numerical accurate strips subject to these open distance tests. Existence of a maximum length follows by existential induction exactly as for the finite truth table. A middle point supplied by the stronger crossing conclusion at scale $h$ is within $2Jh$ of a selected center. Otherwise numerical approximation with the spare margins appends a center. No negative maximality certificate is required.

B 2522–2537 makes two choices on each compact **old** piece with boundary, one from each of the following pairs.
$$
 \min R<7a/4\quad\text{or}\quad \min R>5a/4,\qquad
 \max R<7DE/8\quad\text{or}\quad \max R>3DE/4 .
$$
The alternatives overlap. Use the first low test to supply a point $x$, the second peak test to supply a point $y$. These lie away from the seams by the scalar bounds. A segment joining such points reaches $R=E$ by continuity. At every such level the crossing hypothesis holds since $R(y)>3DE/4>D_*E$. The selected strip within $2Jh$ is crossed within $10Jh$ of that level as in P 5898–5911. Its endpoints are outside the strip by scalar comparison. The separation argument gives no piece with both marks. A piece with the second low alternative has all old scalars $>a$, so the immediate test and the spatial covering lemma of P §20 give a PL identification after temporary capping. Retaining a low piece $U_0$ with the incident branches carrying no peak mark therefore leaves old maximum $<7DE/8$. The new balls have maximum $\le UE$ with $U$ denoting the absolute cap bound of §3, below $DE/4$. Every actual discarded branch has a peak witness. Since the pre-cut maximum exceeded $2DE$, a peak exists, so a retained low piece has at least one incident branch to discard.

**Annulus lemma (B 2588–2675).** Each actual cut has the oriented annulus of P 5992–6041 with outer collar $R<3A_0/2<M$ and inner collar $R>3E/4$. It suffices to choose one exact meeting of a prescribed separating sphere and one finite scalar mesh. No least hit of $E$ or greatest preceding hit of $A_0$ is needed.

Fix the cut sphere $S_1$ facing one discarded branch, take $y$ with its peak mark and $x$ low in the retained central piece. A minimizing segment $[x,y]$ meets $S_1$. Every selected sphere it meets is crossed once by the axial test, as the endpoints are outside all the strips. The dual tree makes the meeting $z$ on $S_1$ the first such crossing. It is unique and may be named by the closed intersection test. The distance on the segment from $x$ to $z$ exceeds $20Jh$ since exit from the full strip costs at least $J^2h/2$. Take $w$ exactly $20Jh$ before $z$. The whole interval $[w,z]$ lies in the central part of the original chart at $S_1$ and has $0.9E<R<1.1E$ there.

At **any** point with $R=E$ preceding $z$, the selected crossing within $10Jh$ occurs no earlier than $z$. Hence there is no such point in $[x,w]$. Since $R(x)<E$, the intermediate value test gives $R<E$ on $[x,w]$. In particular $R(w)>0.9E>2A_0$. On this compact segment use a finite mesh with oscillation less than $A_0/100$ in a cell and vertex approximations within $A_0/100$. Let $u$ be the last mesh vertex with computed scalar $<5A_0/4$. The first vertex qualifies, the last does not. Comparing with the next vertex gives
$$
         1.22 A_0<R(u)<1.27 A_0,\qquad
                         A_0<R<E\text{ on }[u,w].
$$
For each point $p$ in the latter interval $\ell=R(p)^{-1/2}\in[h,h_0]$, with $R(y)\ell^2\ge R(y)/E>D_*$. Thus the uniform crossing estimate applies. On $[w,z]$ use spatial recentering in the chart at $S_1$. At $u$ the accurate collar has $R<1.5 A_0$. At $z$ use $S_1$ itself. The change of $q=R^{-1/2}$ from $>0.88h_0$ to $<1.01 h$ and $|\nabla q|<10^{-5}$ implies more than the separation $10(q(u)+q(z))$ in P 5053–5058. The segment orientation starts at $x$ as required.

For clarity the finite chain in P 5079–5101 can decide whether to finish with remaining length $<66q$ or to continue with remaining length $>64q$. In the latter case step by a rational length between $39q$ and $41q$. Its remaining length is $>23q$ in the previous units. By the variation bound the last step therefore still exceeds ten times the sum of its endpoint $q$'s, since for a step of length $d$ this sum multiplied by ten is at most $20q+10^{-4}d$. All intermediate steps also satisfy the inequalities. Throughout $q>h/2$, so a numerical upper bound for the segment length gives a finite step bound. Mesh the segment by an affine parameter if its length is real, using rational parameter increments with the same strict length tests. For the finitely many centers use positive strip or spatial-chart witnesses with room. The chain covers the closed region between the two end sections by P 5087–5101. The explicit rounding allowances in B 2621–2635 work as well. With errors below $10^{-3}\min q$, continuing at computed remaining length above $65q$ leaves more than $24q$ in starting units after allowing $65\cdot10^{-3}q$ for the comparison and $40\cdot10^{-3}q$ for the step, plus the endpoint rounding errors. This gives the annular chart and gradient controls with the prescribed absolute accuracy, using the buffered cap charts wherever another performed cut intrudes as in P 6030–6041.

## 6. One taper and the information in a restart

An explicit reserve for B, `B:taper`, lines 1840–1850, is available with the same scalar formula on all retained annuli. On their union use
$$
            \theta=(\pi/2)\chi(R/M)\zeta(h^2R),
$$
with $\chi$ smooth, nondecreasing, zero through $5/4$ and one from $2$ on, and $\zeta$ smooth nondecreasing, $s^2$ for $0\le s\le1/4$ and one from $2/3$ on as in B 2675–2704. Fix $A\ge2$ bounding $|\chi'|$ and $s|\zeta'(s)|/\zeta(s)$ for $s>0$. These are absolute. Use $\pi/2$ on and near new caps and zero beyond the annuli. At the outer boundary the common formula vanishes in a collar by $R<M$. The strict overlap bounds $R/M<5/4$ and $h^2R>2/3$ in B 2706–2725 give certificates of exact agreement with the constants. At an actual cut it is already $\pi/2$ in a collar by $R>3h^{-2}/4$ and $h^2M<1/8$. At a truncation by another performed cut, that cut has its own inner collar. Thus even on an overlap all nonconstant formulas agree, and the pasted function is smooth. Where the support is nonzero the fixed chart hypothesis holds, with closure in buffered charts.

Choose $\delta_*\le 1/(16A)$ in $|\nabla R|\le\delta_*R^{3/2}$ and put $C_M=10^5 A^4 M^5$. On $R\le 2M$ in the annuli, $h^2R\le1/4$ and
$$
 |\nabla\theta|
 \le 2h^4(A R^2/M+2R)R^{3/2}
 \le 24(A+1)M^{5/2}h^4 .
$$
On $R>2M$ we have
$$
 |\nabla\theta|
 \le 2A\delta_* \sqrt R\,\zeta(h^2R)
 \le 2A\delta_* \sqrt R\,\sin\theta .
$$
Using $\sin(\pi u/2)\ge u$ for $0\le u\le1$ gives
$$
           4|\nabla\theta|^2
        \le \tfrac1{16}R\sin^2\theta+\tfrac12 C_M h^8
         < \tfrac12 R\sin^2\theta+C_M h^8
$$
on the positive-scalar patches. The target is strict also on the constant zero part. This has no cost proportional to the number of cuts or annuli. It explains why it suffices to certify a finite cover by formula patches, high or low constant patches with agreement on overlaps, support charts and a strict derivative test. The geodesics and all the decisions used to prove existence of those patches need not recur in the history code.

**Logical bookkeeping.** The following distinctions in B, `B:prefix` (2739–2862) and `B:transfer` (2921–2985), apply to a nonstandard number of transitions too.

* B 2770–2791 fixes the initial presentation, parameters and $0=t_0<t_1<\cdots<t_j<T$, with $t_j\le t_{\rm end}\le T$ for an attempted extension. This rules out a zero remaining horizon at a restart. A record can include finite interval enclosures for the strict stop range, the chosen buffered strips and their separation, unchanged collars and past times, old scalar classifications, the capped pieces, retained unions and the old-to-new maps, the taper checks and any affirmative PL identifications. A check of $F$ on a completed piece is also positive. The signed functions and total extensions in B, `B:survivor-test`, lines 2203–2275, allow passage across a variable number of transitions by a single finite composition. In particular on a closed ball the open alternatives $d>a'+\eta$ or $s>\eta$ on compact chart copies certify a common survival neighborhood. If they fail for every rational $\eta>0$, a compact closed witness has $d\le a'$, $s\le0$. This is a local proof choice. For a marked source face and a variable far endpoint, an affirmative certificate may specify a prefix of changes with the next omitted change strictly beyond the endpoint. Check survival through every included change. This includes contacts at equality, as required on a closed interval.
* Maximality, absence of a strip, failure of a whole cover, the first failed cell, and the lack of a PL identification may be used in proving the step. They are not required as affirmative record entries. A strongest available list of positive answers to finitely many questions exists by maximizing the number of distinct simultaneous successes. It is legitimate to use that list in the proof even if its negative bits have only universal verification. No choice of such lists simultaneously at all future nodes is used.
* For a fixed record, propagate the scalar and pinching conditions, entropy on the countable tests, and the compact volume implications by the universal checks of B 1894–1906, 1950–1965 and 2038–2043. The smooth equations and identifications come from the supplied constructions. For the next smooth interval these bounds are available before applying §2. Consequently the canonical result at the end gives a genuine positive cover usable by the crossing argument. Requiring it on earlier completed pieces and post-cut slices avoids an induction asserting existence of witnesses under an arbitrary universal invariant.
* In the branching version, give a PL identification or proceed under the hypothesis that the current manifold has none. B, `B:cut`, lines 2455–2481, 2567–2586, allows the simple rule of keeping a child for **every** piece with a low witness and supplying a PL identification for every piece with the other chosen low test. A low piece may already be standard. Its enlarged child need only meet the positive cut conditions. The finite list of positive child records can be collected by existential induction, using a fixed list of pieces and the recorded marks. The required PL implication is B, `B:topology` and P 5929–5932, 5974–5981. A standard enlarged child gives a standard central capped piece by cutting it apart, while standardness of the parent would force all the indicated capped retained sides to be standard. Thus a current nonstandard child has only nonstandard ancestors. If all pieces are identified, gluing gives the old identification. Negative PL predicates need never be certified along the tree. The common depth bound allows existential induction on the existence of a finite tree with positive records, separately from universal induction along a given record.

## Finding

I find no numerical dependence on $D$ in the canonical argument, nor any need for a later enlargement of $\epsilon,C$ after obtaining the crossing constants. The changes needed relative to the PA choices are the mesh lemma in §2, the doubled differential constants on the last piece in §3, application of the crossing estimate to real scales, and the level replacement in §5. A 2121–2140 explicitly allows every real scale and a numerical witness for its positivity. Exact maximality or an unproved negative PL mark in the restart predicate would also go beyond the positive induction. The positive cut outputs in B include the §5 replacement and require neither negative test.

A, `A:canonical` (3049–3125), takes exactly the last-piece assumptions of B 2951–2968 and is uniform over $D>10$. The earlier changes to the PA argument are present in the reviewed versions, so this check requires no further TeX amendment. The analytic estimates, geometric compactness, PL comparisons and finite evaluator are used at the indicated interfaces. I found no unresolved numerical or order-of-choice issue there. This review is limited to the numerical choices and their use in the history.

**Follow-up on revisions.** I also checked the changed parameters in A at `80cc5dcefdfce500b3864fa186a787125f24baa9d4c55ac46f6d6416dab35161` and the updated B notes at `aced9b047bae049b5be9f56d8a28c0ab34ed76c553b037f6260dde7997280afe`. Earlier line numbers above continue to refer to the table at the start. In this revision A 2115–2121 includes an affirmative survival question on a dense set before choosing a contact point in the forward direction. A strictly positive survivor persists in a neighborhood by continuity, and the closed signed-domain selection can then use that affirmative bit independently of the eventual surviving mark. A 3030–3034 makes the earlier times of the two high-scalar contradictions rational and interior. This also works for the estimates in §3 here, since both contradictions begin with strict inequalities, preserved on a sufficiently short interval by continuity. A 3095–3108, 3172–3185 now explicitly checks the demand at $J/10$ and leaves $D$ free. The revised B notes at 107–121 use the same order as §§4–6. These changes preserve the conclusion.
