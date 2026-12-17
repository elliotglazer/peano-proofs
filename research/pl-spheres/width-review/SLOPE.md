# Curvature and the signed exponent estimate

These checks address [J1](../join/drafts/01/pl-spheres.tex) 3374–3583, equivalently [stress](../low/drafts/a4/stress.tex) 1–210. The required regularity and arithmetic tests are in [WR-04–06](TAILS.md), the transfer through a transition in [WR-01–03](DEGREE.md).

## WR-07 · Two sphere estimates and an explicit trace constant

Use the round unit source and its area $4\pi$, the prescribed smooth three-dimensional target metric, $e=|du|^2/2$, $M=du^\top du$, $J^2=\det M$, $a=(1+e)^{p-1}$ and $l=(p-1)/(1+e)$. A stationary map has tension $\tau=-l\,du(G)$, $G=\nabla e$. The identity
\[
\Delta e=|\nabla du|^2+\langle\nabla \tau,du\rangle+2e-2KJ^2
\]
uses the source Ricci tensor equal to its metric and two skew curvature contributions from the target. The last product is the curvature numerator and extends through lower rank. Taking $b=a/(e+\eta)$, $\eta>0$, and integrating by parts once gives
\[
2\int b(KJ^2-e)=\int b(|\nabla du|^2-|\tau|^2)
                  + b'(|G|^2-\langle\tau,du(G)\rangle).
\]
The derivative of $b$ is with respect to $e$. Smooth approximation in $W^{2,4}$ suffices after this integration since $du$ is continuous and the second derivatives are in $L^4$. In normal frames write the trace-free Hessian as $(A,B;B,-A)$ and $du$ as the pair $X,Y$. The two components of its contraction with $du$ pair $(A,B)$ with the orthogonal vectors $(X,Y),(-Y,X)$, each of squared norm $2e$. Hence
\[
 |T|^2=2(|A|^2+|B|^2)\ge |G+lMG/2|^2/(e+\eta).
\]
At a differential zero both sides have a well-defined interpretation. Dividing the integrand by $b$ and using $b'/b=l-1/(e+\eta)$ gives exactly
\[
\left(|T|^2-\frac{|G+lMG/2|^2}{e+\eta}\right)
+l|G|^2+\tfrac12 l^2\langle MG,G\rangle+\frac{l^2|MG|^2}{4(e+\eta)} .
\]
The sign is nonnegative. Since $J^2\le e^2$ and the zero set has area zero for a nonconstant stationary map by WR-06, $\int aKJ^2/e\ge\int a\ge4\pi$. There is no assumption that $u$ is harmonic or conformal.

For the stress tensor $S=a(M-eI)$, $\operatorname{div}(aM)=a\,de$ by contraction of the tension equation and Hessian symmetry. Thus $\operatorname{div}S=df$ where $f=((1+e)^p-1)/p-ae$, $f'=-ea'$, and $|f|\le(p-1)ae$ by integration. In a conformal source chart $\lambda^2(dx^2+dy^2)$, trace-freeness cancels the Christoffel terms, so for $Q=S_{11}-iS_{12}$,
\[
 \partial_{\bar z} Q=\lambda^2\partial_z f .
\]
On a fixed unit stereographic disk the reconstruction
\[
 Q=\partial_z\partial_{\bar z}^{-1}(\lambda^2 f)
   -\partial_{\bar z}^{-1}((\partial_z\lambda^2)f)
\]
is legitimate even though the chart is unbounded. A direct check uses a radial cutoff $\chi_R$ equal to one through radius $R$, zero beyond $2R$, $|D\chi_R|\le C/R$. Apply the compactly supported identity to $\chi_R Q$. The extra terms are Cauchy transforms of $(\partial_{\bar z}\chi_R)Q$ and $-(\partial_z\chi_R)\lambda^2 f$. On the remote annulus the kernel is $O(R^{-1})$, $Q,\lambda^2 f=O(R^{-4})$ at the fixed regular map and the area is $O(R^2)$. Each such error is $O(R^{-4})$. The main inputs converge in $L^2$ for the second derivative multiplier and in $L^1$ for the local integral bound on the Cauchy kernel. Thus there is no untracked holomorphic summand or nonuniform integral over infinity. The decay constants may depend on this particular map since this argument establishes only the identity.

Apply the local $L\log L$ estimate in WR-06 to $\lambda^2 f/(p-1)$ and the integral estimate $\sup_w\int_{|z|\le1}|z-w|^{-1}\,dz<\infty$ to the other term, using $|\partial_z\lambda^2|\le C\lambda^2$. For $e\ge1$, $\log(2+\lambda^2(1+e)^p)\le C\log(1+e)$ uniformly for $1<p\le11/10$ since $\lambda\le2$. For $e<1$ the weighted integral is bounded by a constant times the area. Finally $|S|\,dA=\sqrt2 |Q|\,dx\,dy$. Two disks give
\[
 \int a|M-eI|\le C(p-1)(1+\partial_p E_p)
\]
with an absolute constant. In particular no chart derivative constant of the **target** remains in this estimate.

**Independent target trace formula.** Let the squared singular values be $e+b,e-b$ with $0\le b\le e$. Use orthonormal image axes $u_1,u_2$ and normal $u_3$, choosing a completion at rank one. Write $K_{ij}=K(u_i,u_j)$ and let $H$ bound $|K_{ij}|$. Then for $e>0$ a direct expansion gives
\[
 \operatorname{tr}_{S^2}u^*\operatorname{Ric}
 -\frac12 Re-\frac{K_{12}J^2}{e}
 = b(K_{13}-K_{23})+\frac{b^2}{e}K_{12}
 \ \ge -3 H b.
\]
The equality uses $J^2=e^2-b^2$ and $R=2(K_{12}+K_{13}+K_{23})$. At rank one the left is independent of the choice of completion since $J=0$ there. At zero take the continuous value zero. The factor three is optimal for this algebraic estimate with $H$ a sectional bound and error measured in $b$, by $K_{12}=K_{13}=-H$, $K_{23}=H$, $b=e$. It is more than sufficient for the manuscript's unspecified multiple of $H|M-eI|$, since $|M-eI|=\sqrt2 b$. The numerical jet tests in [CHECKS](CHECKS.md) distinguish the two- and three-factor bounds, including rank one.

## WR-08 · The negative derivative and a failed alternative

After fixing the whole finite history, bound the curvature on it by $H\ge1$ and choose
\[
 p(t)=1+\alpha\exp(-At),\qquad 0<\alpha<\varepsilon_0,\qquad A\alpha\le1 .
\]
Take $A$ large enough compared with $H$ times the absolute stress and trace factors in WR-07, including the factor $p\le11/10$. The same parameters work on both sides of every cut in that history. At a fixed nonconstant stationary sphere the metric contributes $-p\int a\,\operatorname{tr}u^*\operatorname{Ric}$ and the exponent contributes $-A(p-1)\partial_p E_p$. The derivative term absorbs the whole nonconstant stress error. The additive loss is at most $A\alpha\le1$. Using the scalar lower bound $R\ge-3/(2(t+c))$ gives an upper bound
\[
 -4\pi p+1+\frac{3p}{4(t+c)}E_p
 \ \le -2\pi+\frac{9}{10(t+c)} E_p.
\]
Indeed $ae\le(1+e)^p-1$ because $(1+e)^{p-1}\ge1$. The direction of the moving exponent is essential.

I tested whether the full untruncated logarithmic term automatically converges on a strongly convergent sequence. It does not. Choose an even integer $m\ge10$ so $p=1+1/m$ is in the required range. Put $n=2^k$, $A_k=2^{mn^2/2}$, and $r_k^2=2^{-(m+1)n^2-k}$. In local source coordinates take a bump $A_k r_k\phi(x/r_k)$ in one target coordinate, where $\phi$ is smooth with compact support in the unit disk and nonzero constant gradient on the half disk. Its supremum tends to zero as $2^{-(n^2+k)/2}$. The $2p$-power of its derivative has integral $O(r_k^2 A_k^{2p})=O(1/n)$, while the logarithmic derivative of the energy on the inner half disk alone is at least $c\,r_k^2 A_k^{2p}\log A_k^2\ge c' n$. Metric comparisons stay bounded on the small charts. This construction also perturbs any fixed regular map by working in a chart on a smaller disk. The added gradient dominates the bounded old gradient on the inner disk and strong convergence remains true. At a stationary limit the derivative norms still tend to zero by continuity at the fixed exponent. This exhibits a real obstruction even for nearly stationary sequences to claiming convergence of the untruncated logarithmic derivative from strong Sobolev convergence.

For the actual one-sided argument fix time $t$ and assume an upward discrepancy at arbitrarily small positive increments. The metric evolution and monotonicity of $E_p$ in $p$ give a forward estimate $E(t+h)\le e^{Lh}E(t)$ on every individual map in a smooth piece. Differentiating at fixed $p$ and using $ae\le(1+e)^p-1$ proves this estimate, which also bounds the infimum. So the increments may be chosen rational by approaching a strict violating increment from the left. After obtaining $\rho_j$ for derivative tolerance $1/j$, choose such an increment $h_j\downarrow0$ sufficiently small. A path at $t$ with maximum $\le W(t)+h_j^2$ and the tightening conclusion has a slice $u_j$ with later energy at least $W(t+h_j)-h_j^2$. This gives
\[
 e^{-Lh_j}(W(t+h_j)-h_j^2)\le E_{p(t)}(u_j,g(t))\le W(t)+h_j^2 .
\]
The assumed lower discrepancy at $t+h_j$ puts the left side above $W(t)-\rho_j$ after decreasing $h_j$. Thus the maps are nearly stationary at the **one** fixed $p(t)$ and converge strongly along a subsequence to a stationary sphere $u$ at the strictly positive level $W(t)$.

For each $j$ the width quotient is bounded above by the corresponding map quotient plus $2h_j$. Vary first the metric with $p(t)$ fixed. The quadratic remainder is $O(h_j^2)(1+E_{p(t)})$ by bounded smooth dependence of the metric on the compact slab. Strong convergence passes the first derivative in the integral by the same growth estimates as in WR-05. For the exponent increment $\Delta p_j<0$ the remaining quotient is
\[
 \frac{\Delta p_j}{h_j}\int_0^1\int (1+e_j)^{p(t)+a\Delta p_j}
                                      \log(1+e_j)\,dA\,da,
\]
where $e_j$ is computed at the later metric. Replacing the nonnegative integrand by its minimum with any fixed $B$ raises this expression. The clipped function of $e\ge0$ is uniformly continuous in $e$ and the exponent on the fixed range, since for sufficiently large $e$ all such functions are already constant at $B$. Uniform value convergence and strong gradient convergence give convergence of $e_j$ in measure. Integrals of the bounded clipped expressions therefore converge, uniformly in $0\le a\le1$. More concretely, on the set where $|e_j-e|$ exceeds a fixed positive tolerance the cost is at most $2B\|e_j-e\|_1$ divided by that tolerance. Elsewhere the common modulus applies. Remove the clipping only at the regular limit map, whose gradient is bounded. This yields exactly the upper inequality required, despite the bump example.

## WR-09 · Integration with jumps

Write $\beta=9/10$ and $G(t)=(t+c)^{-\beta}W(t)+\pi(t+c)^{1-\beta}/(1-\beta)$. At an interior starting time in a smooth piece the upper right derivative is at most $-\pi(t+c)^{-\beta}$. For precision, taking an upper limit of a product does not require two-sided continuity of $W$. Expand the increment as
\[
 (t+h+c)^{-\beta}\,[W(t+h)-W(t)]+
 ((t+h+c)^{-\beta}-(t+c)^{-\beta})\,W(t)
\]
plus the elementary additive increment. The first multiplier is positive and converges. The first quotient is bounded above, and a subsequence tending to $-\infty$ would only lower the upper bound. The affine upper estimate $G(t+h)\le G(t)+C h$ on a closed piece follows from the forward exponential bound and boundedness of $W$ there.

Suppose $G$ rose above its starting value. Choose a strict intermediate rational level and take the infimum of rational times exceeding it. A real exceedance gives rational exceedances approaching it from the left by the forward affine estimate, even if the real exceedance occurs at the last time. That estimate also keeps the infimum a positive distance from the initial time. Approaching it from the left gives an upper bound by the level. Exceedances approaching from the right give the reverse inequality. Thus the infimum itself cannot be a strict exceedance, and arbitrarily close positive increments contradict the strictly negative upper right derivative. All tests concern rational time cuts or the evaluation at the single resulting named time. No hypothesis of absolute continuity or of a critical map measurable in time is needed.

By WR-03 the same $G$ cannot increase at the actual cuts. Finite induction on endpoints now gives
\[
 (T+c)^{1/10}\le c^{1/10}+\frac{c^{-9/10}}{10\pi}\,W(0).
\]
One fixed smooth initial sweepout at exponent $11/10$ gives the upper bound on $W(0)$ independently of $H,A,\alpha$ and of the subsequent number or scales of operations. The only global choice made after the finite history is given is of auxiliary constants for the analysis. The finite horizon needed for constructing that very history was already available. The contradiction with [third](../low/drafts/a4/third.tex) 20–118 therefore has the required order of quantifiers.
