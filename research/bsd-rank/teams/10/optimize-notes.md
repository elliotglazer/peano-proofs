# Working notes on the half-space estimate

These are calculations behind `teams/10/optimize.tex` and `teams/10/perturb.tex`. The two files continue the angular comparison (`teams/10/interaction.tex`). The estimate under study is I (4.122), with a log side increase coming from the covering radius when the final descent takes place in embedding coordinates. All the lists, tolerances, orders and packet counts here can vary inside the number model.

## Which price is minimized

Use one arithmetic family for ordinary costs and for the marker substitutions in the splitting inequality. First impose the upper allowances and then minimize below the feasible upper height, imposing the marker inequalities during minimization too. The extremal lowering argument for a nonterminal output still gives its individual upper estimate in this class. In the first calibration we use no terminal substitutions in the actual comparison of a given packet with high packets. This leaves all those comparisons valid for the same minimal height. Only after the sharp upper supply has been proved can we minimize below this height again under ordinary inequalities alone, if the ordinary application requires it.

The point matters for a lower bound on heights of descendants. If the height used in the calibration differed arbitrarily from the one used to split the original inputs, there would be no reason to subtract that lower bound inside the budget. Our order is ordinary, marker and Gaussian inequalities together, then preliminary high packets, then calibration, then the two perturbations, then sharp supply, then the charged angular comparison.

## Finite differences in two parameters

Write $D_z=m1_{maI_z}$ and $H_z=q1_{qaI_z}$ with $I_z=(x-z,y+z)$ and $m=Lq$. For the finite basis log side $w$ one uses $B_D(w,s)=\inf(aX+s(w-e/d))$. On enlarging the band some competitors are lost, and the entropy subtraction grows for the remaining ones. The correction $g(z)=a\mu_{D_z}w$ makes $B_{D_z}(w,s)+g(z)$ nondecreasing, because the entropy term now enters as $(s+a\mu_{D_z})(w-e/d)$ in addition to $ah$. The variation on a mesh can be bounded using only this monotonicity and the elementary modulus on $g$. This gives one-dimensional numerical means of the finite-width objectives.

The opposite secants of b01:gsecants avoid any choice of derivative. At $s=jS/N$ use the forward step $S/N$ on the higher order and the backward step $(1-\eta)S/N$ on the lower. The input expansion shifts by $10cr\eta jS/N$. Extending each translated interval first gives the common right interval $J'$ because the increments there all have nonnegative sign. Only then do we telescope. The penalty is exactly the length ratio $1+\eta$ times the step ratio $1/(1-\eta)$. The missing leftmost upper-order step is at most $LwS/N$. We can make this small at the single width currently being tested. There is no common mesh requirement as the widths grow.

The quantitative gain is the availability of a mean bound for *each* finite width from the same lower-order information. Taking a width limit under the integral would introduce an unnecessary operation.

## An endpoint that handles jumps

A fixed bound on each mean does not alone give a single rational endpoint working simultaneously at every width. In particular, a decreasing sequence of closed intervals can shrink to an irrational endpoint. Divisibility does give a useful order on the widths. Take $u_n=L\log(n!)$, $f_n(z)=B_{D_z}(u_n,S)$ and $g_n(z)=a\mu_{D_z}u_n$. The $f_n$ increase in $n$. Suppose the mean is at most $A$, and let $A'>A$.

For rational $v$ remove the open intervals $z>v$ on which $f_n(v)+g_n(v)>A'+g_n(z)$. Every such interval is genuinely bad. A finite union of removed intervals is bad at the largest width used, so its total length is at most $A|J|/A'$. There is an uncovered point by the arithmetical finite-cover bisection. However an arbitrary survivor might still be bad. For example take a jump at $j$ and put $g(z)=bz$, $f(z)=0$ to the left and $f(z)=(1-b(z-j))_+$ from $j$ onward. The corrected function is nondecreasing and the point $j$ passes every rational test from its left even though $f(j)=1$.

With $K$ the complement of the removals, the problematic points must be isolated on their right within $K$. For each rational cutoff $u$ take the largest survivor at or below $u$ if one exists. It is obtained by the same bisection always preferring the right half without a finite cover. Remove small neighborhoods of these points and of the two endpoints of $J$, with total length less than a quarter of the uniform remaining length. The new bisection still succeeds. At its survivor $z$, the original $K$ accumulates from the right. Hence for $z<v<z'$ with $v$ rational and $z'$ in $K$ we have

$$

## Why the other perturbation is needed

For large target slope $t$ we compare the residual packet with a full lattice cube narrower by $b$. The width loss enters through $C\lambda b/m$. The first construction permits $b$ of order $mg$. That is enough for the initial range up to $(A_1/\lambda)^{20}$. Beyond this the coefficient $1/m$ in the final logarithm matters. The translated marker construction at the first $O(mg)$ positions gives $b=2+2g$ regardless of the order. Its cost bound $Cg^2(\eta+(\rho^4+\Delta)/\eta)$ can be used at the starting slope $s=t^{4/5}$ with $\eta=t^{-3/5}$ and $\rho=t^{-3}$. The term multiplying $\Delta$ then moves to the left with at least $s/2$ remaining. One obtains $\Delta\le t^{-6/5}$ for large enough $t$ before any common vanishing error. Thus $F(t)\le F(t^{4/5})+C\lambda\log(t)/m+Ct^{-1/5}$. The logarithms total at most $5\log t$. The inverse powers, starting at the last value above the transition and going backward, have ratio at most $1/2$ and first term at most $(\lambda/A_1)^4$.

The last passage to a prescribed side uses $t=A\epsilon^{-2}$. The entropy tolerance consumes the ordinary $F(t)/t$ bound with a factor two in reserve, and the excess uses $a\mu_D$ comparable to $\lambda$. Full calibration is needed for the implication from a small objective divided by $t$ to a small deficit. The inequality $X\ge0$ alone would lose $aQ_D/(mt)$, which has no usable absolute uniform bound here.

## A fully rational finite alternative

At a prescribed width take the slope step $\Delta=S/N$. The lower order shifts in b01:gsecants can land on exact endpoint mesh points. Take $K=\lceil N/(10c\eta S)\rceil$, $h=r/K$ and use $R_0=Nh/(10c\eta S)$ in that lemma. At the $j$-th step, $10\beta=jh$ exactly. The mesh from $1$ through $K+N$ lies in the right enlargement. Summing the lower-order increments over the shifted rows and extending to every row gives the factor $(1+N/K)/(1-\eta)\le(1+\eta)/(1-\eta)$.

One can majorize every natural log error by $D+\lceil\log_2(N/j)\rceil$ with $2^D\ge4/(cr\eta S)$. To bound the sum of the ceilings count how many $j$ satisfy $2^k j<N$. This is at most $N/2^k$, giving an extra $2N$ across all $k$. The least row satisfying the resulting mean bound is found by bounded search. This gives b10:ofinite in IΣ₁ on rational tables, including the effect of rounding down on a common mesh. The implication is uniform in the number of rows, widths and orders. For the PA form with a common endpoint, an arbitrary finite disjoint union of $b$ deleted intervals of total length $l$ contains at least $Kl/r-2b$ points. Let the row count grow at fixed width and use the same survivor construction as before. This avoids any integration across endpoints once the lower-order bound is uniform pointwise.
f_n(z)+g_n(z)\le f_n(v)+g_n(v)\le A'+g_n(z').
$$

Let $z'$ decrease toward $z$ at each fixed $n$. The continuity needed is only that of $g_n$. This construction uses two explicit arithmetical finite-cover predicates. Once the endpoint has been selected, tags on it require just the rational closed interior ranges.

## One small slope replaces an almost everywhere assertion

The dyadic comparison actually gives $F(s)\le F(s2^{-k})+Cs\log(2/s)$ for every finite $k$, as soon as the perturbation and finiteness at some positive slope are available. For each tolerance choose the expansion interval small for the continuity of $Q$, choose $\eta$ small for the factor $(1+\eta)/(1-\eta)$, and then choose a single positive slope $S$ so small that the finite-width means are below $aQ_D+\epsilon$. At the common endpoint just obtained, $mF(S)$ is at most a fixed multiple of $\epsilon$ by basis comparison. Taking $s2^{-k}\le S$ suffices. Nothing requires one expansion to work for an infinite list of tolerances.

One must descend to the *fixed* target width before weakening to the central tag. The difference in $a\mu$ multiplies the actual entropy, which is unbounded with the width. At fixed width the lattice count bounds that multiplier even with arbitrary translated cubes. We can shrink the expansion as much as needed there, take the infimum, then let the prescribed target width grow. This is also the reason the induction needs only rational outer endpoints at previous orders. Enclosing an interval by rational outer endpoints before weakening is legitimate at a given width. The induction does not quantify over all arithmetical cuts or use a truth predicate of variable complexity.

For preliminary calibration the high order $m$ is a power of two with $t^3\le m\le 2e^{t/2}$. Finite averaging at $S=1$ on a length comparable to $e^{-5t}$ supplies $aX,H_*=O_F(mt)$. The three improvements of b08:boosted have parameters fixed large, $\sqrt t$, and $3t$. The added cost at the last step is bounded by $O_F(mt+t^2me^{-\sqrt t}+t^3)$ and the deficit is below $e^{-t}$. This gives $X=O_F(m^2e^{-t}t)$ as needed for the weaker version of b10:isigned. This is a separate route to the first calibration. Using (4.122) to obtain it would make the later proof circular.

## Which copies must stay together

Given the matched inputs $Z,V$, treat all their stations as a block. Apply the meeting by sums to that block and the $L$ lower packets. Repeat the entire alignment synchronously, with identical positions, until each station receives enough lanes for the noise alphabet. An individual lower packet never has to separate part of an old port from the rest. Independent lattice cube pads can be assigned to the original entries first. Their comparison on a repeated packet is then the repeated comparison on the original.

The bit terminals for a translated marker are isolated readings, one tuple per infinite place and occurrence. In computing the residual identities the ordinary port stays where it is and there is no duplicate base. Append the duplicate only when applying the terminal allowance. It is redundant for the motions of the observed records against that fixed carrier. If it had been inserted before the signed tests of the residual port, an advance and a retreat could have had different slopes.

A second issue arises at division. A bounded *average* shortfall can put the entire entropy loss on one station of relative size $1/k$. Such a station alone may fail the bounded-deficit premise of calibration. Give the height division one output list of all the noise vectors of the same octave of the same marker block, across stations. Each vector is exposed whole and has its own cap. The aggregate packet has bounded deficit and the same value of $Q$ in every lane. This justifies subtracting its calibrated height. Individual bit slopes are still used in the coupon with their actual occurrence weights.

## Why the low pad indices are enough

Use $v=n\log P+v_0$ and $N=P^{nL}$. The prefix bound is $UN$ with $U$ independent of $n$. Insert a lattice point $r_0$ with all real coordinates between $U+1$ and $R_0-U-1$. At log side $w=\log(NR_0 2^J)$ the high bits specify integral multiples of $NR_0$. In the specialized sum the remaining term in each coordinate is in $[N,NR_0-N]$ up to error at most $N/2$. This gives the bits with a strict decoding margin. The log count of the datum and all high bits is at least $d(w-\log N)-\nu-d\rho^{10}$.

Choose the finite interval of possible $J$ before $\tau$. The largest $n$ with $P^{nL}R_0 2^{J_0}\le \exp w_*$ leaves a ratio below $P^L$. Increasing $J$ by at most $\lceil L\log P/\log2\rceil$ leaves a ratio below two. At fixed $\tau$ the output alphabets are finite, including the uncontrolled embeddings for a single-embedding product. Take common denominator clearing in *both* versions, then round the coefficients in that sublattice. Even a huge error bound from the other embeddings costs $o_n(N)$ because it is fixed before $n$. Use a real target for the mask even on an imaginary coordinate, then multiply its coefficient at that embedding by $\sqrt{-1}$ in the rounding target.

On the continuation replace each mask by its center in $PO$ and one fresh $P$-digit. A slightly longer than $\log P$ sensor band permits division into interior subbands of Frobenius dilates. The branch reduction at a place over $P$ gives vanishing modulo $(J,P)$ for the scalar digit because the center contribution is divisible by $P$. The digit is therefore quiet at the final state. Revealing the mask difference has a root mean square bound from the original noise vector. The centers cancel in the translated case. The normalizations $b_*-\ell$ are essential because the pad entropy only cancels the installation cost.

For a full lower pad, all that is additionally revealed after the specialized sum is the index in its residue fiber. The high bits are quiet. The changed high tokens are quiet, and the intermediate ones give $Nr_0$ modulo quiet signals. Thus $Y_0+Nr_0$ is quiet and the prefix has level at least $e_{\rm ram}nL$ over $P$. The exact prefix computation gives at least $e_{\rm ram}n$ in each lower signal. The pad differences were read, so the pad residues are quiet. Together with each revealed index they recover the full pad. Quietness now propagates through the separate prefix, then through $r_0$, the centers, the old masks and all auxiliary labels.

The index loss per pad is $\le dv_0-\nu+d\rho^{10}$, so subtracting all indices from the entropy before the last two readings leaves

$$
d(w-\log N)-\nu+L(dv-\nu-\ell_H)-L(dv_0-\nu)
=dw-\nu-L\ell_H.
$$

The net error fits in $dm\rho^4$ because $L\ell_H-\ell_D=O(mc)$ at $c<\rho^{11}$. The quietness claims are evaluated again at the final holdings. A previous small positive depth could be lost in a long forward motion.

## The cancellation in the low-cost perturbation

With $p=a\mu_D$, the energy difference is bounded above by $-p\Delta+\sum p_i l_i/(dm)$ plus small errors, where the nonnegative shortfalls satisfy $\sum l_i\le dm(\Delta+\rho^9)$. Estimating by $\max p_i$ alone would usually leave a positive multiple of $\Delta$. Instead choose rational $p+\rho^5/2<y_*<p+\rho^5$ and $p_i\le y_i<p_i+\rho^5/10$, taking zero for the fresh bits. Copy $Z$ to $M_0-y_*$ and the input readings to $M_0-y_i$. In an Exact term each of the $m$ slot factors has fraction $(1+O(e^{-t}))u_i/m$ and coefficient $p/u_i+O(e^{-t})$. The dependence on $u_i$ cancels before summing. Prefix terms have every coefficient $p+O(c)$. The resulting weighted mean of the $y_i$ is below $y_*$ by at least $\rho^5/4$.

Fix the alphabets first, then a split prime excluding the finitely many denominators and differences. At the identity component the first residue determines each lane's value. For each fixed integer multiplier $h$ of all copy distances use the first digit transport estimate on a fine grid of the shell. A positive leaf lower endpoint $r$ gives valuation at least $hr(M_0-y_i)$ by the new holding. The strict surplus makes the sum of these lower bounds exceed the desired threshold at the upper endpoint of each output cell. The mesh and the requested depths can depend on $h$. Hence the extra copy of the perturbation costs zero locally. The old cap uniformly bounds the global increment, and homogeneity forces it to vanish. The subgradient inequality in the observation order now gives

$$
\sum p_i l_i\le M_0\sum l_i-(M_0-y_*)dm\Delta
\le dm((p+\rho^5)\Delta+M_0\rho^9).
$$
