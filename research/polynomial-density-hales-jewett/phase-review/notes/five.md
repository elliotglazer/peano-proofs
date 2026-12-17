# CR-C01 · A supplementary three-site test for a cyclic group of order five

The shorter two-site integer test in [the cut argument](../../phase-walsh/cut.tex) is the manuscript route. This independent three-site construction records the attempted obstruction by conjugate linear relations. It distinguishes the cyclic component from sign tables and any mixture of that component with pure binary quotients. It does not supply a better numerical bound for arbitrary residual components.

Let $\zeta=\exp(2\pi\mathrm i/5)$. Use sites $0,1,2$ and put
\[
\begin{split}
 A&=(X_1-X_2)(1-X_0)(1+Y_{01})(1+Y_{02})(1-Y_{12}),\\
 B&=(X_1-X_2)(1+X_0)(1-Y_{01})(1-Y_{02})(1+Y_{12}).
\end{split}
\]
In these multilinear polynomials the variables are single-site and two-site phases. A monomial is a binary word chart entry. Set $r=\sqrt5-2$, $r'=-\sqrt5-2$. On $X_i=\zeta^{4u_i^2}$ and $Y_{ij}=\zeta^{3u_i u_j}$ one has $A=rB$. Here $u_i$ are residues modulo five. If any label is zero or $u_1^2=u_2^2$, both sides vanish. Otherwise in the ratio $A/B$ each sign change of $u_i$ negates exactly two factors of the form $R(a)=(1+\zeta^a)/(1-\zeta^a)$ or their inverses. The ratio is unchanged. Exchanging the last two sites also leaves it unchanged. Hence it suffices to take $u_1=1,u_2=2$ and $u_0=1,2$. The ratios are respectively $R(3)/R(4)$ and $R(2)/R(1)$, equal since $R(-a)=-R(a)$. Writing $t=\zeta+\zeta^{-1}=(\sqrt5-1)/2$ gives $R(2)/R(1)=t/(2+t)=\sqrt5-2$. Applying the substitution $\zeta\mapsto\zeta^3$ gives
\[
          A=r'B\qquad(X_i=\zeta^{2u_i^2},\quad Y_{ij}=\zeta^{4u_i u_j}).
\]
There are 32 choices with $B\ne0$. On binary masks from two-dimensional labels, $X_i=-1$ at nonzero labels and $Y_{ij}=1$ if a label is zero. Thus $X_1\ne X_2$ forces $Y_{12}=1$ and one of $Y_{01},Y_{02}$ to be one, so $A=B=0$ on every such mask.

For a sign assignment evaluate a polynomial by replacing each **monomial** by the assigned sign of its word. This uses a linear functional on the table, not a product rule for the signs. The two polynomials have the same 32 monomials with coefficients $1,-1$. Their coefficients agree on 16 monomials and disagree on 16. Hence $A=2(a+b), B=2(a-b)$ for integers $|a|,|b|\le8$. In particular $A-r'B=0$ forces $A=B=0$. The quadratic expression $\E|A-r'B|^2$ is a linear test of the sign kernel, so a mixture supported on binary masks and the normalized cyclic component of coefficient two cannot be a sign kernel if the cyclic component has positive weight: its expectation of $|A-r'B|^2$ vanishes while that of $|B|^2$ is positive. Apply the test at independent uniform residues, e.g. after the grouped limits of the quadratic construction. The argument does not assume individual components of a sign kernel to be sign kernels.

For a quantitative finite diagnostic, [five.py](../checks/five.py) also tests
$|A-rB|^2\le\varphi^{16}|A-r'B|^2$ on the $17^2$ possible pairs, with $\varphi=(1+\sqrt5)/2$. Multiplying through by two gives the check
\[
 2205x+5\cdot987 y+(2209y+987x)\sqrt5\ge0,\qquad
 x=(A+2B)^2+5B^2,\quad y=2B(A+2B).
\]
The only nonzero equality pairs are $(5,8),(-5,-8)$. This auxiliary enumeration is not used in the qualitative argument. The recorded controls detect replacing one algebraic conjugate by the other.

