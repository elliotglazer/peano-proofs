# Independent review of central-value separation

## Decision

The two inequalities and the certificate equivalence in `working/periods.tex`, lines 22–45, follow from a successful chart as constructed in 05 (`teams/05/proof.tex`). The duplication argument works on every strictly interior disk. There is no need to extend a selected branch of the inverse series through a singularity. The quadratic twist argument uses only the chart on the original equation, the full local and Fricke assertions for the twist, and a finite character calculation. I found no counterexample or incorrect constant.

I recommend making three conventions explicit.

1. Use Euclidean complex modulus throughout this section. 03 (`teams/03/proof.tex`) 32–34 uses the sum of the two absolute coordinate values for error propagation. That sum still bounds Euclidean error. It is not the norm in the statements \(|e^{i\theta}|=1\) or \(|g|^2=m\). 04 (`teams/04/proof.tex`) 1170–1177 uses the required Euclidean convention.
2. Distinguish the signed nonzero rational \(c\) in the differential from the positive Mellin scale \(\kappa=2\pi/\sqrt N\). Also distinguish the primitive \(F(z)\) from the Fourier kernel denoted by \(F(t)\) in `b05:fricke`. The exact identification of the central coefficient is given below.
3. In the arithmetic reading of `bper:point`, supply a named \(q\) together with rational \(r,R\) satisfying \(|q|\le r<R<1\). At the actual arguments the height formula gives these rational margins directly. For an arbitrary specified name, a strict inequality \(|q|<1\) gives a witness for the margin. The claim does not require a primitive recursive search that extracts a margin from an arbitrary name with no witness.

## Chart and local parameter

05 (`teams/05/proof.tex`) 25–45 states the full Fourier and Fricke consequences. For the differential data one uses the accepted record, specifically 312–326, 391–419 and 698–727. Its \(U,V,W\) are forms of the same weight with rational integer-power expansions and the tested identities. The leading terms yield
\[
   X=U/V=c^{-2}q^{-2}+\cdots,\qquad
   Y=W/V=-c^{-3}q^{-3}+\cdots .
\]
Set \(T=cq\sqrt{V/(c^2q^2U)}\) by the unit square root. Thus \(T^2=V/U\), \(Y=-T^{-3}\sqrt{Q(T)}\) and \(dX/(2Y)=dT/\sqrt{Q(T)}\). This sign works for negative \(c\) as well. The logarithmic derivative equation in 05 gives \(qX'=2cYf\) and therefore \(\mathcal L(T)=c\widehat F(q)\), as both constants are zero. This \(T\) differs from 05's \(-X/Y=T/\sqrt{Q(T)}\). Their linear terms agree and the computation uses the correct differential for the new coordinate.

### Inversion and duplication

Lines 72–96 are valid. The coefficient norm of \(Q-1\) at \(\rho\) is at most \(H\rho^4\le 1/4\). The nonconstant part of \(\mathcal L(T)/T\) has norm at most \(1/3\), so the inverse unit has norm at most \(3/2\), with the stated 2 allowing slack. The formal residue substitution sees only finitely many coefficients through any fixed output order. In fact
\[
 \operatorname{res}_T\mathcal L(T)^{-n}\,dT
  =[T^{n-1}]\big(T/\mathcal L(T)\big)^n=n[w^n]t(w).
\]
In the last equality one substitutes in \(w^{-n}t'(w)\,dw\). The \(w^{-1}\) term is preserved, and every other monomial is an exact differential over the rationals. The parity and tail estimate in the text give the stronger bound \(|t(w)-w|\le |w|/6\) on the closed small disk. A bound on the sum from order \(s\ge1\) is \((8/3)|w|4^{1-s}\).

For lines 121–143 write \(S=2PQ+T(PQ'-QP')\). The proposed \(T_2\) has derivative \(S/(P^{3/2}Q^{1/2})\), with the series roots normalized at one. Explicitly,
\[
 S=2+10AT^4+40BT^6-10A^2T^8-8ABT^{10}
       -(2A^3+16B^2)T^{12}.
\]
Squaring gives exactly \(4(P^3+16AT^4Q^2P+64BT^6Q^3)\). Thus \(T_2'/\sqrt{Q(T_2)}=2/\sqrt Q\), with the constant term fixing the sign. Integrating and inverting gives \(T_2(t(w))=t(2w)\) formally. Also \(D_2(1,T^2)=4T^2Q(T)\). This proves the homogeneous pair identity without any analytic use of \(1/P\).

### Arbitrary interior points

The distinction at lines 104–119 is essential. There are two uses of the duplication identity, with different variables.

* In \(\mathbb Q[[x]]\) substitute \(c\widehat F(x)/2^j\), which has zero constant term. By homogeneity each successive pair is a scalar series times \((1,t(2^i c\widehat F(x)/2^j)^2)\). Consequently the final pair satisfies \(V U_j^*=U V_j^*\) coefficientwise even if the unscaled composed series has a small radius.
* In the coefficient norm at \(R\), the initial scaled input has norm at most \(\rho/8\). The preceding tail estimate holds for this norm by submultiplication. The initial pair has norm at most one in each component. The total absolute coefficients of \(D_1,D_2\) are at most \(1+2|A|+8|B|+A^2\) and \(4H\), so \(C_{i+1}=32H^2 C_i^4\) suffices. For \(U,V\) use 05 (`teams/05/proof.tex`) 143–154 and 312–326. A coefficient bound \(C(n+1)^h\) gives norm at most \(Ch!/(1-R)^{h+1}\). If the supplied bound is for the expansion in \(q^{1/L}\), replace \(C\) by \(CL^h\) when passing to integer exponents. These bounds allow evaluation of the cross product at \(q\) with tail at most the corresponding norm times \((r/R)^s\).
* At the single point \(q\), every successive numerical argument through the last has modulus at most \(\rho/8\) by hypothesis. Evaluate the polynomial pair identity at these scalar arguments. Writing \(s_0=1\) for the multiplier, one has \(s_{i+1}=s_i^4P(t(2^ic\widehat F(q)/2^j))\). Since \(|t|\le\rho/4=1/(16H)\),
\[
  |P(t)-1|\le 2/16^4+8/16^6+1/16^8<1/2 .
\]
Thus \(|s_j|\ge 2^{-(4^j-1)/3}\), including \(j=0\). Cancel this known nonzero scalar in the cross product to obtain `bper:point`. This step remains valid at simultaneous zeros of \(U,V\). The proof only needs division by \(U\) at the special points of the gap argument, where it has a separate lower bound.

### Explicit arithmetic margins

For \(\operatorname{Im}z\ge h>0\) with rational \(h\), take \(r=(1+6h)^{-1}\), \(R=(1+r)/2\), and \(j\) the binary length of \(\lceil1+8|c|/(\rho(1-R)^2)\rceil\). These bounds suffice for the preceding computation. If \(C\ge1\) bounds a norm at \(R\), then
\[
 s=\left\lceil\frac{2^{v+1} C}{1-r/R}\right\rceil
\]
makes the geometric tail at most \(2^{-v-1}\), by \((r/R)^s\le(1+s(1-r/R))^{-1}\). Supply the other half to the finite arithmetic. In particular \(j\), its homogeneous iterations and \(s\) need no unbounded search. A small power-series tail together with the polynomial product estimate from 03 (`teams/03/proof.tex`) 36–62 justifies the equality between evaluating the scaled composed series and composing its evaluated arguments. For example first truncate the outer series using its coefficient norm tail, then for the resulting finite polynomial propagate the inner truncation error. All growth here may be large but is primitive recursive.

The equality of fixed names is a \(\Pi_1\) condition. To avoid induction on implications between name equalities, prove the formal cross product at each finite order by rational coefficients. In the numerical calculation fix \(q,j\) with the stated margins, and induct on \(i\le j\) on the equality of the two explicit expressions for the pair and the closed multiplier bound. This is a \(\Pi_1\) induction, which follows in \(\mathrm I\Sigma_1\) by reversal with a putative failing index fixed. The small disk hypotheses are fixed premises. For a variable-length group product one inducts on equality to the sum of the specified individual periods in exactly the same way. The algorithms can be run at any finite truncation on all codes. Their error bounds are asserted only under the supplied premises.

## Periods and the center

For a matrix \(\gamma=(a,b;c',d')\) of determinant one and the slash convention in 05 (`teams/05/proof.tex`) 136–142,
\[
  (F(\gamma z)-F(z))'=2\pi i\big(f(\gamma z)/(c'z+d')^2-f(z)\big)=0 .
\]
For a segment of height at least \(h\) and modulus at most \(Z\), the transformed height is at least \(h/(|c'|Z+|d'|)^2\). The moduli of the first two derivatives of the fractional linear map are bounded by \((|c'|h)^{-2}\) and \(2|c'|(|c'|h)^{-3}\) if \(c'\ne0\). Otherwise they are 1 and 0. Together with \(|A_n|\le n^2\), \(6<2\pi<8\) and the coefficient bound in 05 (`teams/05/proof.tex`) 143–154 these justify the segment argument and the stated bound at lines 180–188. The first eight alternating terms for \(4\arctan(1)\) already give the lower bound 3 for \(\pi\). For a product, evaluate at \(z=i\), then telescope using the same constant at the rational transforms of \(i\). Inverses change the sign.

At \(z=iY\), \(q=e^{-2\pi Y}\) lies between \(4^{-8Y}\) and \((1+6Y)^{-1}\) for \(Y\ge1\). With \(C_U\) a norm bound at \(1/2\) for \(U(q)/q^{e-2}\), the relative tail argument in lines 202–206 gives
\[
 |U(q)|\ge \tfrac12 |c|^{-2}4^{-8Y(e-2)}
 \quad\text{if}\quad 2q C_U\le |c|^{-2}/2.
\]
At \(\gamma iY\) multiply by \(|c'iY+d'|^k\ge1\). Both small input assumptions hold once \(|c F(iY)|\le\rho/16\), since \(|c\mu|\le\rho/16\). The two point identities and the common automorphy factor now yield equality of the two squared local parameters, and so equality of their moduli. The factor 4 in line 213 follows, without choosing the sign. The estimate \(|F(iY)|\le q/(1-q)^2\) then forces \(\mu=0\).

For a prescribed rational discrepancy \(\eta>0\) one may use
\[
 Y=1+\left\lceil\max(4|c|^2 C_U,64|c|/\rho,20/\eta)\right\rceil .
\]
Then \(5|F(iY)|<\eta\). Only after fixing this \(Y\) does one use the height \(Y/(c'^2Y^2+d'^2)\) at the transformed point. This validates the order of choices in lines 217–220.

### Exact normalizations for the two Mellin identities

At lines 225–238 a direct bridge to 03 (`teams/03/proof.tex`) and 04 (`teams/04/proof.tex`) removes any dependence on an implicit analytic continuation. Let \(F_0(t)=\sum A_n e^{-\kappa nt}\) with \(\kappa=2\pi/\sqrt N\). The chart's Fricke formula gives \(f(-1/(Nz))=-\epsilon Nz^2 f(z)\), so the derivative of \(F(-1/(Nz))+\epsilon F(z)\) is zero. The determinant-\(N\) transformation admits the same segment estimates, or one can use the derivative \(1/(Nz^2)\) and the height \(\operatorname{Im}z/(N|z|^2)\). The fixed point gives the constant \((1+\epsilon)F(i/\sqrt N)\). Rational approximants to that point with lower height \(1/(2N)\) suffice.

By 04 (`teams/04/proof.tex`) 712–727 and 774–783, success gives \(\mathsf G_8\) and \(A_4 B_4=Q_4 H_4\), also for the twists via the full local and Fricke data. By 03 (`teams/03/proof.tex`) 459–468 and 549–594, translation to the center and the units give
\[
 L_0=d_0/Q(0)=\kappa H(0)
 =\kappa(1+\epsilon)\int_1^\infty F_0(t)\,dt
 =(1+\epsilon)F(i/\sqrt N).
\]
The last equality is termwise integration on a compact interval and then the geometric tail bound. In particular this is precisely the full central value whose incomplete coefficient is being tested. It proves \(\epsilon C=C\), which is used in line 252 when solving the Fricke equation in the opposite direction.

## Cusp sums and twists

The matrix in lines 240–252 is integral of determinant one, with lower-left entry divisible by \(N\). Writing \(z'=mz/(1-\beta z)\), its action gives \((z+a)/m\) and \(-1/(Nz')=(\beta-1/z)/(Nm)\). Thus the sign of \(\mu(\gamma_a)\) is positive in the difference formula. For a prime \(l\nmid D\), the filtered coefficients in the unweighted sum are \(A_{ln}/n\). The contribution of \(l A_{n/l}/n\) sums to \(F(lz)\), so \(\sum\mu=(A_l-1-l)C=-h_lC\). The excluded \(a=0\) term in the matrix construction still contributes one \(C\) in the unweighted sum.

For the twist, 05 (`teams/05/proof.tex`) 879–891 and 948–974 give \(N_d=Nm^2\), \(\epsilon_d=\epsilon\chi(-N)\), \(A_n^{(d)}=\chi(n)A_n\) with \(m=|d|\). This includes negative \(d\equiv1\bmod4\). The quadratic character of squarefree odd \(m>1\) is primitive and nontrivial. For a nonunit frequency \(n\), multiply the argument by a nonsquare unit at one prime of \((m,n)\) and one elsewhere. This preserves the exponential and reverses the character. The unit frequencies give the stated transform by permutation. Summing squared moduli gives \(m\varphi(m)=\varphi(m)|g|^2\). No sign of the square root of the Gauss sum is needed. The primitive on the left must be evaluated at \(iy/m\), and there is no extra \(m\) or \(1/m\) in line 283 because the Fourier denominator is the original \(n\). The twisted form's own Fricke transformation now gives the same tail scale \(1/(Nmy)\). Inverses in the product of \(\gamma_a\) are valid for \(\chi(a)=-1\).

For an explicit common convergence argument, put \(m=l\) in the untwisted calculation and let \(u=e^{-2\pi/(Nmy)}\). After inserting the Fricke formulas the discrepancy from the asserted period identity is bounded by
\[
 (l+|A_l|+1)\frac u{(1-u)^2}
 \quad\text{or}\quad
 (m+\sqrt m)\frac u{(1-u)^2},
\]
respectively. This includes the \(a=0\) term and the \(F(lz)\) term in the first calculation. For either one use \(K=m^2+2m+1\), \(y=1/J\) and \(J=1+\lceil Nm(1+4K/\eta)\rceil\). Then \(u\le(1+6J/(Nm))^{-1}\) makes the discrepancy less than \(\eta\). All sums, powers, inverses and matrix products have primitive recursive length bounds, without any exchange of two limiting processes.

## Original test and the reduction

Write \(D'\) for the discriminant multiple \(6|\Delta|\) of the actual equation whose test is being run. At each omitted prime the full Euler polynomial at \(1/p\) is \(\#\widetilde E(\mathbb F_p)/p\) at good reduction and at least \(1-1/p\) otherwise, using the minimal model. Therefore \(Q(0)\ge1/\operatorname{rad}(D')\ge1/D'\), including nonminimal output equations. For \(T=B_* h_l\) or \(B_*m\), the displayed \(t_0\) satisfies \(2^{t_0}>\lceil4D'T\rceil\). Nonzero \(C\) gives
\[
 |d_0|=Q(0)|C|>1/(D'T)>4\cdot 2^{-t_0}.
\]
By 03 (`teams/03/proof.tex`) 266–290 the error is actually below \(2^{-t_0}/4\). Hence the strict success test holds. Zero \(C\) implies failure at every precision. The bound \(2^{-t_0}\) used in the argument is conservative and correct. A prime divisor of \(D+1\) works since \(N\mid D\). Taking the least prime divisor is a bounded operation.

The family statement follows by the exact decomposition in 05 (`teams/05/proof.tex`) 977–999. One fixes successful charts on the finite set of signed bad-support twists. For an input \(d=s m h^2\) the second signed factor is \(1\bmod4\) and coprime to the bad support of the selected chart. If \(|m|=1\), then \(m=1\) and one uses the original good-prime calculation. Scaling by the last square preserves all full local factors but may enlarge the set of omitted primes. Always calculate \(Q(0)\) or \(D'\) on the final equation. For fixed nonexceptional \(j\), the denominator reduction requires a finite list of bases before the same procedure. Only the externally verified finite chart list is needed in each such arithmetic proof. This does not prove that the bounded chart search succeeds uniformly on all input equations.

For [rank-arithmetic.tex](../../../../releases/bsd-rank-v1.0.0/rank-arithmetic.tex) 71–100 the consequences are precise.

* If \(\mathsf V(E,0,t_0)\) passes then the least witnessed index is zero. The empty tuple and \(t_0\) supply \(\mathsf W(E)\). The entire assertion \(\mathsf U(E)\) on this branch is equivalent to \(\forall w\,\neg\mathsf P(E,1,w)\), since an independent longer tuple has an independent first entry. The period calculation does not prove this absence.
* A failure eliminates index zero at every precision, so the index-zero clause of \(\mathsf U\) is automatic. If the root sign is \(+1\), the vanishing of the constant and the odd completed derivative additionally eliminate index one by `b03:split` and invertibility of the local factors. Thus \(\mathsf W\) on this subbranch requires at least two independent points. A root sign of \(-1\) forces the constant to vanish. No higher nonzero coefficient is certified at a bounded precision by this argument.
* In the rank-zero case of `prop:pr`, \(\mathcal R=1\) already satisfies the numerical inequality with \(K(E)=\lceil D'T\rceil\) on the nonzero branch. The equivalence in that proposition has additional hypotheses. The estimate by itself neither proves the exclusion of points nor gives a bound for a positive-rank case.

## Strengthenings

### One cutoff computed from the output equation alone

The search bound of 05 (`teams/05/proof.tex`) 692–705 supplies a useful uniform refinement of `bper:family`. Write
\[
 J=D^4,\quad C_*(D)=2^{16}\cdot163\,J!\,J^{3J}D,\qquad
 t_{\rm all}(E)=\operatorname{len}\!\big(256D H C_*(D)(2D+3)\big).
\]
For **any record accepted by that bounded search**, \(|c|\le C_*(D)\). Take \(l\mid D+1\), so \(h_l\le 2l+1\le2D+3\) by counting at most two ordinates and the point at infinity. Hence this \(t_{\rm all}\) works in the untwisted case, with no need to evaluate the chart to compute the cutoff.

It also works unchanged on the actual output equation of the family proof, even if the bounded search on that output has yet to be established internally. After the denominator reduction and the signed bad-support twist, call the accepted base \(E_b\). The output is \(E_b^{(m h^2)}\), so
\[
 D_{\rm out}=D_b |m|^6 h^{12},\qquad
 H_{\rm out}\ge H_b,\qquad
 C_*(D_{\rm out})\ge C_*(D_b).
\]
When \(|m|>1\), \(|m|\le D_{\rm out}\). Otherwise use \(h_l\le2D_b+3\) for the good prime chosen on \(E_b\). Thus the same displayed formula on the output dominates the required threshold in either case. The proof of `bper:main` applies directly with this larger \(t\). The decision procedure is just \(\mathsf V(E,0,t_{\rm all}(E))\), independent even of the choice of fixed family. Its correctness is uniform under \(\mathsf M(E)\), uniform on the families with the finite accepted lists, and unconditional in ordinary mathematics using classical completeness. An unrestricted larger chart with an arbitrary \(c\) outside the search bounds should retain the original dependence on \(|c|\).

### Smaller bounds when a chart is available

* For an unscaled twist with \((m,D)=1\), every newly omitted prime dividing \(m\) has additive reduction, hence local polynomial one by 05 (`teams/05/proof.tex`) 893–896. At the old omitted primes take
\[
 Q_-=\prod_{p\mid D}(1-|u_p|/p+v_p/p^2)\ge1/\operatorname{rad}(D)>0.
\]
The sign twist preserves \(v_p\) and \(|u_p|\). Thus the incomplete central gap is at least \(Q_-/(B_*\sqrt m)\) in the nonzero case. One may take
\[
 t=\operatorname{len}\big(\lceil 4 B_*\lceil\sqrt m\rceil/Q_- \rceil\big)
\]
for every such twist of that chart, omitting the factor \(m^6\) coming from the new discriminant. With additional scaling, charge omitted primes introduced by the scaling separately, or simply use the exact positive rational \(Q_{\rm out}(0)\) instead of \(Q_-\).
* For the base equation, use any nonempty finite list of good primes outside \(D\). A Bézout combination of the corresponding period products gives \(-\gcd_l(h_l)C\) as a single period. This replaces \(h_l\) in the inequality by the gcd, with no assumption on the eventual gcd over all primes.
* One can replace \(64H\max(1,|c|)\) in the separation proof by \(32K|c|\), with \(K\) the least positive integer such that \(|A|\le K^4\) and \(|B|\le K^6\). Use \(\rho=1/(2K)\). Then \(\|Q-1\|_\rho\le 1/16+1/64\), and \(|t(w)|\le1/(8K)\) on the small disk. The lower bound for \(P\) follows from \(2/8^4+8/8^6+1/8^8<1/2\). The condition on a small period is precisely \(|c\mu|\le\rho/16\). Every auxiliary bound remains primitive recursive. Keeping the original \(H\) for the norm growth under duplication is valid.

## Checks and scope

I independently multiplied the sparse multivariate polynomials for the squared duplication identity over the integers. The two sides have the same 18 nonzero monomials and highest \(T\)-degree 24. In exact rational series through order 32, I checked both inverse compositions and the homogeneous duplication pair for eight choices of \((A,B)\), including zero \(A\) and zero \(B\) in separate examples. For \(d\) equal to \(5,-7,-11,13,17,-19,-31,-35,65,77,-143\), I checked all 423 Gauss frequencies and the 11 squared moduli by polynomial reduction modulo the respective cyclotomic polynomials. The calculations used only in-memory standard-library arithmetic. They supplement the symbolic arguments above. I have not checked the independent proof of classical completeness of the chart search, and this review does not claim a formal derivation in a proof assistant.
