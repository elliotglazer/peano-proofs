# PRL-03 · Tangent bounds at both endpoints

17 December 2026 UTC. The [modulus estimate](moduli.md) gives a polylogarithmic total cost. A new argument should give **bounded total cost for every fixed degree**, hence $O_d(1/J)$ average error for disk, real and near-real. The essential new comparison is to run the upper-end estimate at the same degree on the squared phase. It controls the common imaginary offset in a saturated derivative. This note records the proof before constants and paper assembly.

Use normalized unit phases and $L=1$. Intervals $[t_i,2t_i]$ with $t_{i+1}\ge4t_i$, ground set at least $4t_J$. Write $c=2^{-d}$, $a=1-2c$, $b_i=x_i+iy_i$, $u_i=|b_i-c|^2-(1-c)^2$, $p_d=2-2^{-d}$, and use constants depending only on $d$. For the induction prove
\[
 \sum_i (u_i+c^2 y_i^2)_+\le C_d,
 \qquad
 \sum_i (|y_i|-K_d(1-x_i))_+^{p_d}\le C_d,
 \qquad
 \sum_i (|y_i|-K_d(x_i+a)_+)_+^{p_d}\le C_d .
\]
Degree one follows from the sum of distances to $\{0,1\}$ in [the first proof](../intervals.tex). For $d\ge2$, the real deficit sum $\sum(-a-x_i)_+$ is bounded by the previous disk estimate using the sign partition of that proof. We handle the two tangent bounds before the new disk estimate.

**Upper end.** Use $H$ at $j>i$, $F_H=F(H)$ and $v_i=b_i(G_H)$ with the normalized derivative on earlier sizes. The sampling error $\eta_i$ is summable at fixed $j$. We have
\[
  \mathbb E F_H(1-v_i)=b_j(1-\bar b_i)+O(\eta_i).
\]
Write $X_i=1-x_i\ge0$, $D=\mathbb E(1-\Re v_i)$. Then
\[
  D\le X_i+|y_i y_j|+2\sqrt{X_jD}+\eta_i
       \ll X_i+X_j+\eta_i+\tfrac12D
\]
where the coefficient $1/2$ is obtained before absorbing $D$. Use $|y_i|^2\le2X_i$. Consequently
\[
 |y_i|\ll_d X_i+X_j+\eta_i+\mathbb E\rho_i,\qquad
     \rho_i=(|\Im v_i|-K_{d-1}(1-\Re v_i))_+ .
\]
Indeed replace $F_H$ and $b_j$ by 1 in the identity, at errors bounded by $2\sqrt{X_jD}$ and $2\sqrt{X_jX_i}$ respectively. Partition nonzero $X$ dyadically. For $i$ within a bin take $j$ last in it. Then $X_j\le2X_i$. Choose $K$ large to cover the terms in $X_i$. Induction gives $\sum_{i<j}\mathbb E \rho_i^{p_{d-1}}=O_d(1)$. Thus the sum in each bin of the positive excess to the power $p_{d-1}$ is bounded, including the last term. The factor $|y_i|^{p_d-p_{d-1}}\le(2X_i)^{(p_d-p_{d-1})/2}$ sums geometrically across bins. This proves the upper-end estimate. It applies also to $F^2$ since the degree is unchanged.

**Lower end.** Put $X_i=(x_i+a)_+$. For earlier $i$, later $j$ and $w=v_i-2c=R+iS$, write
\[
 E_i=(|w|^2-a^2+4c^2 S^2)_+,\qquad
 \rho_i=(|S|-K_{d-1}(a-|R|)_+)_+ .
\]
Since $1-\Re v_i=a-R$ and $\Re v_i+(1-4c)=a+R$, the two tangent estimates on the derivative give $\sum\mathbb E \rho_i^{p_{d-1}}\ll_d1$. We also have $\sum\mathbb E E_i\ll_d1$. Set
\[
 D=X_i+X_j+y_i^2+y_j^2+\eta_i+\mathbb E E_i .
\]
The shift comparison gives
$\mathbb E F_H w=b_j(\bar b_i-2c)+O(\eta_i)$ with real part at least $a-O(D)$ when $x_i,x_j\le0$. Hence
\[
 \mathbb E|w-a\bar F_H|^2+4c^2\mathbb E S^2
   \le \mathbb E E_i+2a(a-\Re\mathbb E F_H w)\ll D .
\]
This yields $\mathbb E(\Im F_H)^2\ll_d D$ and by Cauchy
\[
 \mathbb E R\Im F_H=\tfrac a2\Im\mathbb E F_H^2+O_d(D).
\]
Also $\mathbb E(a-|R|)_+\ll_d D$ since $a^2-R^2=(a^2-|w|^2)+S^2$ and the expected positive part of $a^2-|w|^2$ is at most $\mathbb E E_i+2a(a-\Re\mathbb E F_H w)$. Thus $\mathbb E|S|\ll_d D+\mathbb E\rho_i$. For the upper-end excess $\zeta_j$ of $F^2$ we have
\[
 |\Im\mathbb E F_H^2|\le 2K\mathbb E(\Im F_H)^2+\zeta_j,\qquad
 \sum_j \zeta_j^{p_d}\ll_d 1 .
\]
Taking imaginary parts now gives
\[
 |a y_i-y_j|\ll_d D+\mathbb E\rho_i+\zeta_j
                     +(-a-x_i)_++(-a-x_j)_+.
\]
The real overshoots on the right are summable. This is the desired first-order constraint.

Discard indices where an overshoot or $\zeta_i$ is a fixed small multiple of $|y_i|$ or larger, charging their $p_d$ powers to the bounds just obtained. Require $X_i\le \epsilon_d |y_i|$ since otherwise the lower tangent excess at the final chosen slope vanishes. The constant $\epsilon_d$ may be taken arbitrarily small after fixing the upper tangent constant. When $|y_i|$ exceeds a fixed small threshold $\tau_d$, the number of such remaining indices is bounded. Indeed $u_i=y_i^2-2(1-c)(x_i+a)+(x_i+a)^2\ge y_i^2/2$ for $\epsilon_d$ small enough. Then the diagonal squared derivative surplus $|b_i|^2|b_i-2c|^2-a^2=(a+u_i)^2-a^2+4c^2 y_i^2$ is bounded below by a fixed positive number. Bin $s_i=|b_i|^2$ on a fixed fine mesh and test against the last member as in [the relative bins](moduli.md). This gives the required cardinality bound by the summable derivative errors.

For the remaining indices use bins of $|y_i|$ with ratio at most $1+c$. With $j$ last in the bin, $|a y_i-y_j|\ge c |y_i|$ since $1/(1+c)\ge1-c$. Taking $\tau_d$ and $\epsilon_d$ sufficiently small, also in the discard thresholds, allows every term above involving $X$, $y^2$, overshoot and $\zeta$ to be absorbed. Thus
\[
 |y_i|\ll_d \eta_i+\mathbb E E_i+\mathbb E\rho_i.
\]
Sum the $p_{d-1}$ powers within the bin and the remaining positive power geometrically across bins as before. This proves the lower tangent claim. There is no need for $X_j$ to be comparable to $X_i$.

**Stronger disk.** If $u_i+c^2 y_i^2>0$ and $|y_i|$ is bounded below, then the diagonal surplus above is at least $2c^2 y_i^2$, hence the fixed-mesh count applies. Otherwise, for $-a\le x_i\le1$, one has
\[
 (1-x_i)(x_i+a)<(1+c^2)y_i^2.
\]
Thus the nearer of the endpoint distances is $O(y_i^2)$, with an absolute constant since $1+a\ge1$. For small enough $|y_i|$ the appropriate tangent positive excess is at least $|y_i|/2$. The tangent bounds give a bounded sum of $y_i^2$. For $x_i<-a$ we use the lower tangent bound directly and the summed real overshoot. This proves the full induction.

Logarithms in bins are dispensable for arithmetic. When a length-$J$ list is given discard all bins below $J^{-2}$ in the chosen variable at a constant cost. Rational subdivision of one dyadic bin into $O(2^d)$ parts suffices for the ratio $1+c$ in the lower proof. Upper and lower scales use rational powers $p_d$. For a version with integer constants and only rational tests use polynomially large powers of the previous constant at each degree, so the bound on all intermediate constants still has fixed exponential height. The parameters at a given degree are fixed before its tests on the arbitrary finite list. The iteration uses only the normalized derivative, keeping denominators under control.
