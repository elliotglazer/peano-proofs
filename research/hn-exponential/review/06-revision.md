# Review 6, addendum. Uniform arithmetic in D18.3

**Reviewed version.** D18.3 of *Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions*, SHA-256 `9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c` for `double.tex`. This is a second review of §§10.1–10.6, focusing on the strengthened exponential bound, the changes to the analysis, and the passage from \(\mathsf{ACA}_0\) to PA.

**Verdict.** The revised proof resolves the two concerns about the line argument and omitted Fourier modes in the first report. I find no remaining choice principle beyond arithmetical comprehension in this part of the argument. Subject to the cited lattice transfer, the new bound
\[
 \chi(G)=2^{4\lfloor d/4\rfloor-6}+1>2^{d-9},
 \qquad |V(G)|<2^{2^{7d^2}}\quad(d\ge16)
\]
is supported, with the claimed rational coordinate bounds. The two finite arguments below make explicit why neither the line selection nor the estimate at infinity requires an additional principle.

## Interpolation and cutoff

For fixed \(v\), each occupied line section in the lemma is a finite union of intervals up to endpoints. Sorting the grid crossing times gives an affine formula for the occupied length on each piece of a finite polyhedral partition of the starting box. A zero component of \(v\) simply fixes the corresponding index along the segment. If the length equals the cutoff on a whole piece, the strict bad-set inequality omits that piece. The integrated bound for the bad set uses only the last \(\alpha r\) of occupied length on each segment.

Even the exact threshold \(|f(t)|\le2A(x)/\alpha\) in line 960 permits **rational nodes**. After any \(j\le\ell\) exclusions, the occupied interiors outside the closed excluded intervals have length at least
\[
 \alpha r-2j\sigma\ \ge\ \alpha r-2\ell\sigma\ >\ \alpha r/2 .
\]
If \(A(x)>0\), length times \(2A(x)/\alpha\) would exceed \(rA(x)\) were the function everywhere at least this large in absolute value. Some interior point therefore satisfies the strict upper bound, and so does a rational point by continuity. If \(A(x)=0\), the function vanishes on every occupied interior. Thus all nodes can be found by arithmetic searches. The integrated inequality contains no selected node as a parameter. The proof does not need a measurable choice of tuples in \(x\) or \(v\).

The simplex identity is correct including the normalization. Integration in \(u_\ell\) gives the upper face with first node \(t_\ell\) and the lower face with first node \(t_0\), divided by \(t_\ell-t_0\). Subtracting the two rational expressions on the left gives exactly the same recurrence. For formal induction use every ordered subtuple of the fixed node list, since the first upper-face tuple need not be sorted. Sorting is only needed for the denominator estimate. The simplex volume \(1/\ell!\) cancels the factorial in passing to a mean.

These integrals can be coded simultaneously. At order \(j\) bound \(|f^{(j)}|\) and \(|f^{(j+1)}|\) on \([0,r]\) by \(M_j,M_{j+1}\) from the finite trigonometric sum. On cubes of mesh \(1/H\) in \([0,1]^j\) the integrand oscillation is at most \(jrM_{j+1}/H\). Cubes touching the oblique face lie in \(|\sum u_i-1|\le j/H\), of volume at most \(2j/H\) by slicing in one coordinate. Charging these cubes by \(2M_j\) supplies a uniform mesh bound for \(j\ge1\). The order-zero case is evaluation. Hence equality of the integral formulas is arithmetic in the fixed input codes, with no iterated choice of intermediate points.

The explicit hypothesis \(0\le kB\) justifies the omitted-mode estimate. With \(N=\nu 2^{6D^2}\), the squared tail is bounded by \((\nu/N)^2\sum|\widehat X|^2\le(\nu/N)^2\). If \(\eta\le2^{-6D^2}\), the cost terms are bounded by \(2^{-D^2+6D+4}\) and \(2^{1-5D/2}\), each below \(2^{-2D-5}\) already at \(D=16\) and increasingly so thereafter. No limiting choice of projection depends on a colouring.

## Sharp midpoint bound and variation

At a node the product vanishes. Otherwise the symmetric extension by whole cells adds only nonnegative midpoint errors. The possible positive error change on the outer pairs is at most \(4h^2/3\), smaller than the inner loss \(4h^2\) for \(h>0\). At zero the exact error on \([-N,N]\) is
\[
 2\ln\frac{(2N)!}{4^N N!}-2N\ln N+2N
     =\ln2+2(R_{2N}-R_N).
\]
The strict decrease of \(R_n\) follows by integrating \(1/x\) on \([n,n+1]\) and using strict midpoint convexity there. This proves the strict bound \(\ln2\) for every finite \(N\ge1\).

For the variation let \(H(t)=(t-x)w(t)-F(t)+F(x)\). Its signs at \(-1,-1/2,0,1/2,1\) are respectively \(+,-,\ge0,\ge0,-\). At the two half points this follows from the maximum of the density there. At zero it follows from its minimum on the central interval. On the negative pieces \(H\) first decreases and then increases. On the right tail it decreases. Central positive monotonicity of \(g\) follows from its interval average, also across \(t=x\). This allows the trough at \(0\) when \(x=0\) and the second peak at \(1/2\) when \(x=1/2\).

The two peak and intervening trough bounds give
\[
 \frac{p_1p_2}{b}\le
 \frac{(3/4)(2\sqrt3/\pi)}{3/(2\pi)}=\sqrt3,\qquad
 g(-1)g(1)\ge \frac{7}{15}\frac{3}{7}=\frac15 .
\]
Adding the four monotone variations of \(\ln g\) gives at most \(\ln15\). The half-cell bound therefore costs \(\tfrac12\ln15\). Together with the midpoint estimate this is precisely the factor \(2\sqrt{15}\). Only a finite-partition bound is needed. The turning points, if wanted, are described by rational cuts in the monotonicity intervals of \(H\).

## Phase, energy and the final constant

The inclusive phase count retains its strict upper bound. At a zero \(j_i\le2\nu\) this gives \(i-1/2<\nu(1-F(\nu/j_i))\), hence \(r_i>\nu/j_i\), including the possible terminal zero. In the revised uniformity paragraph the bound \(p_0^2Y(1)^2\) is for \(Y'^2+p^2Y^2\). For the denominator in the angle derivative use also
\[
 Y'^2+p^2Y^2=p\{(V_w-bV)^2+V^2\}\le 2(V_w^2+V^2),
\]
since \(p\le1\) and \(0<b\le1/2\). This gives an explicit positive bound there. The density satisfies \(w(t)\ge(1-|t|)/\pi\) on both the central part and the tails. Thus \(F(v)-F(u)\ge(v-u)^2/(4\pi)\) by integrating \(\min(t-u,v-t)/\pi\). A single arithmetic lower-cut predicate for each family suffices to collect all crossings or all quantiles, with equality at the right endpoint decided by the order relation on Cauchy codes.

For the new tail estimate the signs of the energy derivatives are correct. In particular
\[
 Y_0'(1)=J_0(1)/2-J_1(1)\in[-1/8,-7/128],\qquad
 E_0(1)\le\frac{12261}{16384}.
\]
The two shears and quarter turn have combined norm at most \((1+a_n)^2\). Squaring and multiplying over \(0\le n<\nu\) gives \(\exp(4\sum a_n)=\exp(2\nu^2/t)\) as an upper bound on the squared amplification. At the starting index \(Y_0^2+Y_0'^2\le E_0(t)\le E_0(1)\). At the final index \(E_\nu(s)\le E_\nu(t)\le Y_\nu(t)^2+Y_\nu'(t)^2\).

The limit in the paper is valid. A completely finite alternative is to take \(t=\max(s,1024\nu^2)\). Then \(e^{2\nu^2/t}\le512/511\) by comparison with the geometric series, so
\[
 E_\nu(s)\le\frac{12261}{32\cdot511}
            <\frac{12264}{32\cdot511}=\frac34 .
\]
For \(s\ge2\nu\) the coefficient of \(Y_\nu^2\) is at least \(3/4\), proving \(|J_\nu(s)|\le1/\sqrt s\). The product estimate consequently costs at most \(2\sqrt{15}\,e/\sqrt2=e\sqrt{30}<15\). The new \(B=15\cdot2^{-2\nu}\) and \(k=2^{2\nu-4}\) give \(kB=15/16\) exactly.

## Conservation and data

The revised \(k=2^{D-6}\) remains a numerical function of \(d\). The order and coordinate estimates use the same \(u=2^{6D^2}\), and the induced subgraph search still consists solely of integer tests. Neither the new power of two nor the replacement integral changes the first-order coding or the applicability of AC-1. This is a mathematical audit of the interpretation, without a formal proof-assistant derivation.

The twenty thresholds and cutoffs in §§10.5–10.6 are unchanged. The explicit zero-padding convention agrees with the independent first-pass check. That calculation covers the coefficient file with SHA-256 `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c`. The new publication link names `public-v1.40.0`, which was absent from the local tag inventory at review time. The numerical verdict applies to the identified bytes. I have not verified availability of that publication link.
