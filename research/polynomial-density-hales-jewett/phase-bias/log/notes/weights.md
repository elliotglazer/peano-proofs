# From the mixed fourth moment to a scalar inequality

This is an edited development note for the [weighted calculation](../weights.tex). The symbols for the sign table, its averaging law, the component masses, $Z_0,Z_2$ and $T_j,D_j$ are those of the mixed projection proposition. Each estimate uses only finitely many scalar moments of the joint data before passing to the selected subsequence.

## Preliminary bound and the cyclic correction

Write $u=1-2a$, $v=1-u^2$, $z=1-r=q/v$ and $y=B/v$. The relevant projected real sum is $g=h+t$, with $h$ on the negative binary planes and $t$ on the negative fifth-root classes. In the limit $\mathbb E g^3=0$. An initial calculation assumed gain at least $.138$ on all remaining components. With $\gamma_j=.362+\mu_j$, Cauchy and the inequality $2c\sqrt{D T}\le\gamma D+c^2T/\gamma$ give
\[
 \Delta\ge .138r+.052y+2cz[2u-(1+u)r]
   - c^2\left(\frac{z-vz^2}{1.362}
       +\frac{3(z-y)+r}{.862}+\frac{2(z-y)}{.612}+\frac{4y}{.585}\right).
\]
Here $T_0\le q-q^2$, $T_2\le 3A+vr$ and $A_s+B_s=N\le1$ in the limiting moment comparisons. The last two entries charge the $A_s^2$, $A_s B_s$ and $B_s^2$ terms. In particular $2/.562<4/.585$, so the combined $B_s$ charge suffices. At $c=.054$ the coefficient of $y$ is positive, and at $a=.31$ the resulting minimum over $r$ exceeds $.0519$. This already passes the density test at $.31$.

In the cyclic-five calculation one must retain the relation between the leading coefficient and the allowed translations of the completed square. Treating the third and fourth powers of the primitive root as possible shifts for either leading square class loses information. For leading square the nontrivial shifts are exponents $1,4$ and the unshifted mean is positive. For leading nonsquare the shifts are $2,3$ and the unshifted mean is negative. Every genuine shift therefore gives positive real part. The unshifted negative class alone is needed. At seven the analogous square classes determine the signs of the imaginary Gauss sums. This gives the sharp floor $-1/\sqrt8$ on the remaining classes, including cyclic order four. The calculations in the final text use the rational relaxation $-.354$.

## Conditional fiber gain

The term charged by $T_2$ in the preliminary bound is large because a full plane contains three lines. On an affine fiber with negative character $q_C$ the conditional means of the sign in the two halves are $\bar s+X_C\pm Y_C$. The two halves have equal weight. Thus $|Y_C|\le1+\bar s+X_C$. Omitting $X_C$ from this bound is invalid, even on very small finite fibers. We retain it by
\[
 X_C Y_C^2\le (1+\bar s)|X_C||Y_C|+X_C^2.
\]
One Cauchy comparison consumes $2c$ of the coefficient of $D_2$. A second comparison pays $c$ more to center at $c_C=\mathbb E_xY_C$. Indeed $\mathbb E_x X_C=0$, and $-4c c_C\mathbb E_x X_C(Y_C-c_C)$ costs at most $c\mathbb E_x X_C^2+4c c_C^2 H_C$ with $H_C=\mathbb E_x h_C^2\le1$. The remaining weighted cost for the three lines is $3F\mathbb E[(1+\bar s)^2 N]$. The additional rank-one energy has a separate, disjoint reserve of $.354L$ because its normalized energy can only come from the zero-mean components. The numerical choice ensures $4c+4F<.354$.

## Why keep the constant pairing signed?

The first version of this argument used $Z_0\le\sqrt{D_0(q-q^2)}$. The numerical result improved after keeping $Z_0$ exactly. This also makes it important to use Cauchy on each sampled table. Put $\lambda=q/(1+m)$. Since $s$ is a sign,
\[
 \mathbb E_x(1+s)(g-\lambda)^2
 \ \ge\ \tfrac12\left(\mathbb E_x(1+s)(g-\lambda)\right)^2 .
\]
The right side gives $\tfrac12\mathbb E[(N-\lambda(1+\bar s))^2]$ after passing to the joint scalar limits. This lower estimate is safe at $\bar s=-1$ and at $N=0$. The common scalar $\lambda$ is chosen using only the unconditional limit. It does not require selecting a new parameter for each table.

Set $U=N-q$, $V=\bar s-m$. Then $Z_0=\mathbb E UV$. Keeping $-c\mathbb E[(U-\lambda V)^2]$ means the fluctuations of $N$ pay for their own contribution to $J\mathbb E N^2$. The entire residual quadratic in $U,V$ is nonpositive even after omitting $-c\lambda^2\mathbb E V^2$. This leaves just
\[
       .146r+2c(1-r)[2u-(1+u)r]
          -3F(1+m)^2(1-r)-Jv(1-r)^2.
\]
The numerical search used rough real values of $c$ and an extra parameter splitting the two Cauchy comparisons. Taking that parameter equal to $c=3/40$ gives short exact coefficients $F=45/5032$, $J=45/2416$. At $151/500$ this proves the strict comparison for a common law with threshold $1/20000$. Applying exactly the same polynomial at $a=3/10$, $r=9/25$ would leave a negative count lower bound. The [arithmetic check](../checks/weights.py) exhibits this failure explicitly. Further improvement needs stronger estimates or different parameters. Nothing about the actual possibility of an independent family at density $3/10$ follows from the failure of this relaxation.
