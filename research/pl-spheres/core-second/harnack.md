# CS-08 · A finite-parameter calculation for the trace estimate

[Review scope and version key](RESEARCH.md) · [A4 harnack.tex](../low/drafts/a4/harnack.tex) 23–161 · [C04 evolution.tex](../core/drafts/04/evolution.tex) 261–286, 316–369. This is an additional check on the curvature conventions and applicability of the variation formula. It supplies explicit remainders at the exact sign convention used in A4. It uses only the metric equation, connection formula, contractions and covariant commutations proved in C04. No assertion about a convergent sequence of auxiliary metrics is needed.

## CS-08a. Metric, inverse and connection

For clarity use time slot $0$, dimension $n$ in space, and spatial raising, lowering and traces by $g(t)$. The parameter $N$ is fixed for differentiation. Put

$$
 C=2t^2 R+nt,\qquad b=\frac{t^2}{N+C},\qquad c=\frac{\partial_t C}{2(N+C)},\qquad
 B=\operatorname{Ric}+\frac{g}{2t}.
$$

Then $C=2t^2\operatorname{tr}_g B$. The extra component of $G$ is $G_{00}=(N+C)/(2t^3)$ and $G^{00}=2tb$. The spatial components are $G_{ij}=g_{ij}/t$, with orthogonal time direction. Taking one derivative of the metric and using $g_t=-2\operatorname{Ric}$ gives, exactly,

$$
\begin{aligned}
 \Gamma^k_{ij}(G)&=\Gamma^k_{ij}(g),&
 \Gamma^0_{ij}(G)&=2b B_{ij},\\
 \Gamma^k_{i0}(G)&=-B_i{}^k,&
 \Gamma^0_{i0}(G)&=b\,R_i,\\
 \Gamma^k_{00}(G)&=-\tfrac12\nabla^k R,&
 \Gamma^0_{00}(G)&=-\frac{3}{2t}+c .
\end{aligned}
$$

Here $R_i=\partial_i R$. For instance $\partial_i C=2t^2R_i$ and $\partial_t C=4tR+2t^2\partial_t R+n$. At fixed positive time $c=O(N^{-1})$. It cannot be dropped when contracted with $df$ because $\partial_t f=N/(2t^2)$.

## CS-08b. Exact curvature slots

Let $S^N=t\operatorname{Rm}(G)$ with all four slots down, and $T_{ij}=S^N_{i0j0}$. The convention of C04 takes $R(X,Y)Z$ with $Z$ in the last slot and the test vector in the third. Therefore for third index $k$ spatial, the prescribed contraction in $t\operatorname{Rm}(G)$ is by $g_{k\ell}$, with no large $00$ component. Direct substitution gives

$$
\begin{aligned}
 S^N_{ijkl}
  &= R_{ijkl}-2b(B_{ik}B_{jl}-B_{jk}B_{il}),\\
 S^N_{ijk0}
  &= -\nabla_i\operatorname{Ric}_{jk}+\nabla_j\operatorname{Ric}_{ik}
             -b(B_{ik}R_j-B_{jk}R_i),\\
 T_{ij}
  &= \partial_t\operatorname{Ric}_{ij}+(\operatorname{Ric}^2)_{ij}
       -\tfrac12\nabla_i\nabla_jR+\frac{\operatorname{Ric}_{ij}}{2t}
       -c B_{ij}+\tfrac b2 R_i R_j.
\end{aligned}
$$

For the first two rows the extra products come from the contracted time index in $\Gamma^k_{i\ell}\Gamma^\ell_{j\cdot}-(i\leftrightarrow j)$. In the third row the spatial derivatives combine into the covariant Hessian. The other terms are
$g_{jk}\partial_t B_i{}^k +(3/(2t)-c)B_{ij}-(B^2)_{ij}+b R_i R_j/2$.
The derivative of the raised index supplies $2(\operatorname{Ric}^2)_{ij}$ in $g_{jk}\partial_t B_i{}^k$, along with $\partial_t\operatorname{Ric}_{ij}-g_{ij}/(2t^2)$. The coefficients of $g/t^2$ cancel by $-1/2+3/4-1/4=0$.

Now contract using $G^{-1}/t$. Each spatial Ricci component includes $2bT_{ij}$ from the time index. For the mixed ones the spatial derivative terms give $R_j/2$ by contracted Bianchi. For the time component $\operatorname{tr}_g\partial_t\operatorname{Ric}=\partial_t R-2|\operatorname{Ric}|^2$, so the scalar evolution gives the stated leading term. The three exact formulas are

$$
\begin{aligned}
 \operatorname{Ric}(G)_{ij}
    &=\operatorname{Ric}_{ij}-2b[(\operatorname{tr}B)B_{ij}-(B^2)_{ij}]
           +2bT_{ij},\\
 \operatorname{Ric}(G)_{j0}
    &=R_j/2-b[(\operatorname{tr}B)R_j-(B\nabla R)_j],\\
 \operatorname{Ric}(G)_{00}
    &=(\partial_tR+R/t)/2-c\operatorname{tr}B+\tfrac b2|\nabla R|^2.
\end{aligned}
$$

## CS-08c. Cancellation of the large potential

For $f=-N/(2t)$, the entries of $\nabla^2_G f+G/2$ are
$-N B_{ij}/(N+C)+g_{ij}/(2t)$,
$-N R_j/(2(N+C))$,
and $C/(4t^3)-N\partial_t C/(4t^2(N+C))$, respectively. In particular the last is
$-(\partial_t R+R/t)/2+c\operatorname{tr}B$.
Substitution proves the exact identity

$$
 E=\operatorname{Ric}(G)+\nabla_G^2 f+G/2,\qquad
 E_{ij}=2b[(B^2)_{ij}+T_{ij}],\quad
 E_{j0}=b(B\nabla R)_j,\quad E_{00}=\tfrac b2|\nabla R|^2 .
$$

It proves the error bound of A4 76–82 through every requested derivative in fixed coordinates on a compact positive-time box. Indeed $b,c$ and each of their fixed derivatives are $O(1/N)$ there, with denominator powers obtained by finite differentiation. The limiting formulas are taken coefficientwise at positive times. The subsequent cone argument uses estimates on the limiting tensor as $t$ approaches zero, so no estimate uniform in both $t$ and $N$ at zero is being inferred.

## CS-08d. Applicability of the evolution formula

At A4 96–114 the auxiliary metric has dimension at most four. C04 proves the variation of curvature in every fixed dimension. It needs no existence theorem for a Ricci flow in the auxiliary dimension. In varying the covariant curvature with variation $2E$ the metric derivative in lowering an index multiplies the bounded curvature endomorphism, and the connection variation is obtained from first covariant derivatives of $E$ and $G^{-1}$. The apparent large component of $G$ at a final lowering can be avoided altogether. Using curvature symmetries take the third index spatial, so that lowering and each discarded term are bounded by the fixed-coordinate estimates. Equivalently differentiate the lower-index connection variation, using $D^G G=0$. Hence the variation from $2E$ tends to zero.

Writing $X=\nabla^G f$ gives $X^0=tN/(N+C)$, $X^i=0$ in space and $D^G X=-\operatorname{Ric}(G)^\sharp-I/2+E^\sharp$. The metric variation $G+\mathcal L_X G$ is $-2\operatorname{Ric}(G)+2E$. For the covariant curvature the effect of constant scaling is $+1$ times the tensor, whereas the four $-I/2$ actions sum to $-2$ times it. After cancellation of the fixed-frame Ricci actions this leaves $(D_X^G-1)\operatorname{Rm}(G)$. Applied to $S^N/t$ its limit is $\widetilde D_t S-2S/t$. In the Laplacian the surviving contraction $tg^{ij}$ cancels the factor $1/t$ in curvature. The two surviving contractions in the quadratic term cancel both such factors. This checks the source of $+2S/t$ on the right side of A4 (lo:spacetime), including the sign.

The bounded derivatives assumed at A4 27–29 follow from co:shi on complete bounded slabs after moving the initial time slightly earlier. For the finite-origin consequence used in standard.tex 331–334 start at any $\alpha>0$ before the times in question, obtain $\partial_t((t-\alpha)R)\ge0$, and send $\alpha$ down to zero on the fixed positive-time slab. This avoids needing a positive amount of prehistory at time zero of a new solution. The ancient estimate has no such initial endpoint. For each earlier finite origin the comparison is applied on its own slab before moving the origin back.

The finite checks in [the diagnostic note](diagnostics.md) test these formulas on independent metric data. They are not premises of the calculations.
