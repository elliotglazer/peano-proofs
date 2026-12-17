# One linear modulus and a monic reduction

Research note of 17 December 2026. The starting point is [WT-Q01–05](wt-stronger.md) and rational abc assembly 02, TeX SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. This is a local replacement for the short rows and a way to separate ordinary degree from energy. It does **not** by itself imply a four-level bound. The large energy of the elimination multipliers remains an issue. The note leaves the earlier manuscript unchanged.

## WT-L01. One modulus before the obstruction

Write the positive coprime pair as $(a_0,b_0)$ with $a_0\le b_0$, $c_0=a_0+b_0$ and $H=\log c_0$. Take $s,E,A,D,\Delta,\tau,L$ as in WT-Q with $L=2^{12s\log_2s}$, and $k>L^{1000}$, $H>2^{k^2}$. Use $P=p^{s-1}$ at a certificate prime. The degree-$L$ binary form $B_{\rm el}$ from the elimination can vary with $p$. For $p>L$, it is nonzero at $(1,-j)$ for at least one $j\in\{0,\ldots,L\}$. Indeed the specialization at $(1,-X)$ is a nonzero polynomial of degree at most $L$ and each root removes a linear factor. By the finite pigeonhole principle some fixed $j$ works for an unbounded family of certificate primes. This statement uses only number tests. Existence of the finite witness lists at a specified prime and a specified $j$ is arithmetical. If each $j$ had a last bound, induction on the finite menu would yield a common one. Select this $j$ before forming labels, Taylor matrices or any of the tests on the unbounded prime family. No bound on gaps between these primes is used.

Take integers $w_1,w_2$ with $w_1 b_0-w_2 a_0=1$ and $|w_1|\le a_0$, $|w_2|\le b_0$, by an inverse modulo $a_0$, using $(0,-1)$ if $a_0=1$. Set
\[
       t=b_0+j a_0,\qquad u=-w_2-jw_1 .
\]
Then
\[
  u a_0+t w_1=1,\qquad u b_0+t w_2=-j,\qquad
             e^H/2\le t\le (L+1)e^H.
\]
These are the only two row equalities needed for the entire binary form. With the same formulas at every label, write $x=(x_1,x_2)$, $w=(w_1,w_2)$, $B=B_{\rm el}$ and $V=B(1,-j)$. At the labels we have
\[
   V=u^L B(x)+t W,\qquad
   W=\frac{B(ux+tw)-B(ux)}t.
\]
Here $W$ is formed as a polynomial before specializing, by expanding the numerator and removing one factor $t$ in every term. It works also if a denominator in a rational interpretation would vanish. At the target $V$ is a nonzero field constant.

## WT-L02. A monic relation with a large gap

The linear $t$ need not be a power of the chosen digit base. Let $\theta=\lceil c_0^{1/k}\rceil$ and append the two entries
\[
        h=\lfloor\theta^{2k}/t\rfloor,\qquad
        r=h t-\theta^{2k}.
\]
In particular $|r|<t$ and $0\le h\le 2e^{H+1}$, since $2k e^{-H/k}<1$. Keep the mark and Bézout data from §§11.1–11.2. Use the original individual signed digit polynomials with base $\theta$ for $a_0,b_0,w_1,w_2,h,r$ and the mark data, using the linear formulas for $u,t$. For the six indicated entries the digit lengths are at most $k+3$, since $\log^+|v|\le H+\log(L+1)+2$. The digit formulas are linear in the digits with $\theta$ fixed. All record identities are equations over integers at the labels. Let $m_0=td$ and $D_0=1+D_d$, in the notation of §11. The new data have the bounds
\[
 \log m_0(z_*)\ge D_0 H-\log 2,\qquad
 \deg m_0\le kD_0+2\sum_\nu b_\nu+3,\qquad
 \|t\|_1\le (L+1)(k+3).
\]
The separate digit variables for $a_0,b_0$ ensure that the leading terms of $t$ survive for $p>L$. As before the coefficient norm bound for $d$ uses submultiplicativity and the lengths of the digit polynomials.

Put $U=Z_0^P$ in the scalar polynomials and denote the base slot of $\theta$ by $\theta_0$. On the product of label jets through weight $P/2$ in §11 we have
\[
       T_{\rm mon}:=\theta_0^{2kP}+r(U)\equiv h(U)t(U)
\]
since an ordinary expression in $U$ is constant on each jet. Crucially, $T_{\rm mon}$ is monic in $\theta_0$ and $r(U)$ has $\theta_0$-degree $\le(k+2)P$. The relation costs only two more digit lists. One could have divided by a general radix expression with top degree $kP$, but without the gap a single step could lower that degree by as little as $P$ and raise the other digit degree by as much. Many repeated steps would then consume the saving.

## WT-L03. Coprime helpers

Keep the bounds and order of choosing simulation primes in §12.3. Lift the mark factors $\widehat g_\nu$ as there, with their pairwise coprimality and with $\ell$ prime to their product. We need $\widehat a,\widehat b$ coprime as well as the required mark divisibilities. Work modulo
\[
    R=\ell^s\prod_\nu \widehat g_\nu^{\,2E}.
\]
Use $(a_0,b_0)$ modulo $\ell^s$, and prescribe $(0,1),(1,0),(1,-1)$ respectively when the mark is the first, the second or their sum, modulo the indicated power of each group factor. Choose $1\le\widehat a\le R$ in its class. For each prime dividing $\widehat a$ and prime to $R$ additionally require $\widehat b=1$ modulo that prime. The product of these extra primes is at most $R$, so $1\le\widehat b\le R^2$ suffices. All the two-variable classes at primes of $R$ already exclude a common divisor, and the mark quotients are integers with the original residues since the divisors are units modulo $\ell^s$.

Choose $v_1,v_2$ with $v_1\widehat b-v_2\widehat a=1$ of size at most $R^2$ in absolute value. Given least nonnegative residues $w_i^0$ of the old $w_i$ modulo $\ell^s$, correct the pair by adding
\[
       (1-w_1^0\widehat b+w_2^0\widehat a)(v_1,v_2).
\]
This preserves both residues and restores the identity. Lift $\theta,h$ by least residues, define $t,u$ by the linear formulas and set $\widehat r=\widehat h\,\widehat t-\widehat\theta^{2k}$. The residual digit of each entry can be adjusted as in §12.3. All equations now hold. Measuring log-plus sizes in units $\log\ell$, one has $\log R/\log\ell\le s+2EL$, the new $w_i$ have size at most $s+4(s+2EL)+3$ in these units and $\widehat r$ has size at most $2ks+s+2(s+2EL)+\log_2(L+1)+2$. These fit the old helper slack before setting digits. The argument uses no positivity condition on the new digits or nonzero helper value of $m_0$.

## WT-L04. Splitting the elimination relation

The gain in WT-Q04 is more than $0.03\tau$ before the $4A/k$ digit adjustment. In particular one may use $\deg f_\alpha\le k(D_d-4)P$ for the marked functions. For brevity write $\mathcal E_R P$ for the upper bound on the energy of each $R_\alpha$ before substitution. The old bound $\mathcal E_R\le sL$ suffices for the low representative degree below. The quotients $L_\alpha$ of §11.3 obey $\operatorname{en}L_\alpha\le 2As(2E+1)P$, since the formal substitution into $F_\alpha$ has degree at most $2A(2E+1)P$ and the Bézout factors are in $U$ alone.

If a marked function is nonzero at the target the old first branch uses this new $t$ unchanged. Otherwise on the label jets
\[
       d(U)V-m_0(U)W(U)\ \equiv\
            \sum_\alpha T_\alpha f_\alpha,\qquad
       T_\alpha=d(U)u(U)^L R_\alpha(x(Z)).
\]
Divide $T_\alpha$ by $T_{\rm mon}$ in $\theta_0$ and write
\[
       T_\alpha=A_\alpha+T_{\rm mon} C_\alpha,\qquad
       \deg_{\theta_0}A_\alpha<2kP .
\]
The energy of either output is at most $\mathcal E_R P$, since the division substitutes only base-slot monomials. A direct bound is $\deg T_\alpha\le 6kLP$ by $\deg d\le3kA+2L$, $\deg u\le k+3$ and $\deg R_\alpha\le LP$. Its digit degree away from $\theta$, counting all slots with their Witt weights, is at most $3LP$ since $\sum b_\nu\le L$, the $u$ digit expression is linear at fixed $\theta$, and $x(Z)$ is ring linear in its own digits. Each monomial replacement during division lowers $\theta_0$-degree by at least $(k-2)P$ and increases this other digit degree by at most $P$. Following any term down the reduction tree requires at most $7L$ steps. Therefore
\[
        \deg A_\alpha\le(2k+10L+\mathcal E_R)P
\]
after including the positive slots of $\theta$ by their energy. The total degree of $C_\alpha$ is at most $6kLP$ since the polynomial used in division has total degree $2kP$ and all lower terms have smaller degree.

The corrected pair is
\[
\begin{aligned}
 F_a&=d(U)V-\sum_\alpha A_\alpha f_\alpha,\\
 F_b&=m_0(U)\left(W(U)+h(U)\sum_\alpha C_\alpha L_\alpha\right).
\end{aligned}
\]
They agree on the indicated jets by $f_\alpha\equiv d(U)L_\alpha$ and the monic relation. Their common target value is $d(\bar z_*)V\ne0$ for all the retained sufficiently large $p$. The bounds give
\[
   \deg F_a\le k(D_0-1/4)P,\qquad \deg F_b\le kL^{30}P,\qquad
   \operatorname{en}F_\bullet
      \le \big(\mathcal E_R+2As(2E+1)\big)P .
\]
For the second degree bound use also $\deg W(U)\le 2L(k+3)P$ by its explicit expansion. Thus the original high degree of the binary form need no longer force a large $D_0$. The substitutions use no inverse of a label entry.

## WT-L05. Possible use of an asymmetric cost bound

One can place the higher ordinary degree on the second Taylor block alone. In §12.4 reverse the agreement expansion:
\[
   \Phi_a=F_a^T,\qquad
   \Phi_b=\sum_{0\le j\le2\rho T}
       \binom Tj F_b^{T-j}(F_a-F_b)^j .
\]
The omitted terms have index greater than $\rho TP$, and $m_0(U)^{T-\lfloor2\rho T\rfloor}$ divides $\Phi_b$. After the ordinary Taylor step through $2J$ one retains exponent $T-\lfloor2\rho T\rfloor-2J$ before the target Taylor restriction, with $J=\lfloor\rho T\rfloor$. Thus the loss in modulus exponent after the target restriction through $j_0\le J$ is at most $5\rho T$. The first block retains its degree saving without a term $2\rho L^{30}$. The second ordinary degree can stay large. The moving-base argument charges the positive-slot energy plus the fixed base remainders.

A potential change in the obstruction is to allow $\log\|S_2\|_\infty\le K_0 TH$ for large $K_0$ while measuring the net saving against $TH$ at the smaller scale. In the decomposition menu proof replace the positive sum bound $10h$ by $(K_0+7)h$ and $\alpha_0$ by $\sigma_0/(2(\sigma_0+2K_0+14))$. The same calculation there still gives the required negative sum $-\sigma_0h/2$. The resulting additive term costs only the logarithm of $K_0/\sigma_0$ up to constants. This local observation requires a separate downstream parameter check before use in an improved theorem.

Remaining issues for a further height improvement include the $\mathcal E_R$ contribution to the Witt degree, the number and treatment of radix digits, and transport scales. This note proves only the reductions above. No four-level implication is asserted.

