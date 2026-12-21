# The marked rows in the upper rank inequality

We use the running section numbers of *Arithmetic of the Birch and Swinnerton-Dyer rank conjecture*. EQ denotes *The Birch and Swinnerton-Dyer rank comparison in Peano arithmetic*. UC is *A signed comparison on one family of point sections*, PU is *Point sections and the upper rank inequality*, RC is *Two arithmetic comparisons for the rank of an elliptic curve* and SG is *A single signed test for the upper rank inequality*.

## 1. Which comparison to use

For a failure of the upper implication at \(j\) put \(r=j+1\), \(s=r+1\) and \(e=1/(128s^2)\). The failure need not be at the least index. In particular \(j=0\) is allowed. The use of XI 150.16 in XIV 209.7 is through its numerical list before choosing the new reference. Its assertion about a word with positive mass at positive least order is unnecessary.

There are two useful analytic orders. The earlier argument in XVI 244.5–244.8 and RC §§3–4 takes a scalar rectangle bound and a short elliptic comparison before choosing the points' stations. The argument in EQ §2 takes SG 1.1 and retains the scalar term of that same list on both sides of the comparison. In this second order one must test both station signs at each location, even though the mixed section uses only one experimental sign. The scalar kernel is evaluated on the positive envelope. Using it on the signed function changes the discrete terms at every pair of opposite signs.

In particular, the hypothesis of PU 1.1 with a freely supplied trace bound is not an output of the earlier analytic estimates. The lower part of a single station gives the trace required for the signed argument, as explained in §5 below.

## 2. Arithmetic origins of the point and phase data

The point count estimate used in SG and PU can be obtained in the finite arithmetic of smooth plane cubics as follows. At \(p\nmid 6\Delta\) let \(\pi\) be Frobenius. Write \(d(a)\) for the degree of an endomorphism, with degree zero for a constant. The identity
\[
 d(a+b)+d(a-b)=2d(a)+2d(b)
\]
follows by pulling back the divisor of \(x(P)-x(Q)\) along \(P=aZ+A,\ Q=bZ+B\). The zeros on the product are the diagonal and the graph of negation, each with multiplicity one by the two sheets of the abscissa away from ramification. The poles are twice the two origin fibers. These are all components, as is seen on the complement of the two fibers. The equality of divisors there extends with those pole multiplicities on the nonsingular product. Choose \(A,B\) so that no constant image \(P,Q,P+Q,P-Q\) is the origin. Only finitely many points are excluded in choosing each of the two translations over a finite extension. For example choose two distinct nonzero abscissas and points above them when all four exclusions are needed. This also covers equal or opposite maps. Equivalently the local equation at a branch point factors as the product of local equations for the two graphs times a unit. At a pole one first clears the two square poles. The calculation uses orders of rational functions on one cubic after substitution, including inseparable multiplicity.

Now \(d(1)=1,\ d(\pi)=p\) by the order of the local parameter at the origin and \(d(1-\pi)=\# E(\mathbb F_p)\). The fixed points are exactly the rational points over that field and are simple since \(d\pi\) on tangents is zero. The identity gives constant second differences \(2\) and \(2p\) in the two integer arguments of \(d([m]+[n]\pi)\). Using the values at \((0,0),(1,0),(0,1),(1,-1)\) gives
\[
 d([m]+[n]\pi)=m^2+a_pmn+pn^2 .
\]
At \((m,n)=(a_p,-2)\) this gives \(4p-a_p^2\ge0\). This proof uses no distribution of the traces. For powers one may use \(b_0=2,\ b_1=a_p/\sqrt p,\ b_{n+1}=b_1b_n-b_{n-1}\).

The modularity input gives two separate results. The weighted absolute sum gives the coefficient bound by retaining a single term. The full cusp transformation on the deleted level supplies XIV 209.1 for the window argument. A coefficient bound without this second measurement would leave the angular construction unsupported. Use the actual initial states, then the residual quotients with empty frame and matrix \((1)\), then the two-coordinate argument of VII 96.9. This is the order of EQ 2.4 and 6.1. On the empty frame the volume multiplier is one. VII 96.13 supplies the chart, its two-height rule and its rank rule on the same family. A histogram chosen separately for the moves of the point labels could give a different joint law.

For the rational height matrix, ML 2.15 controls the finite approximations to the quadratic form and ML 2.17 gives positivity of its principal determinants on independent lists. The height in XVI 244.1 is half the limiting logarithmic abscissa height. Take a rational approximation to an inverse triangular factor of the positive matrix, tested to strict tolerance, and clear all rows by one integer \(d_0\). If distinct heights are desired, first multiply row \(i\) by \(\sqrt{1+i e/(2s)}\) and use entry error below \(e/(8s)\). The diagonal gaps remain positive. Thus literal points \(Q_i\) have matrix \(H\), with \(G=H/d_0^2\) within \(e\) of the identity. Every repetition of an argument uses its original point. No division in the rational point group occurs.

One may take the translating frame from the phase group independently of the three ordered probes. In the normalizer take \(1,i',j',i'j'\) for the circle axis \(i'\) and any perpendicular imaginary unit \(j'\). The second-moment input in VII 96.11 excludes the single circle in this use. With \(b\) the direction specified by the menu and \(\kappa\) the later center, write \(z_q=\sqrt R\,\kappa\bar q\gamma\) and \(\delta=\langle b,\bar\kappa\rangle\). The two identities needed are
\[
 \sum_q\langle\gamma,qb\rangle\langle\gamma,q\bar\kappa\rangle=\delta,\qquad
 \sum_q\langle\gamma,qb\rangle\langle\gamma h,qb\rangle=\operatorname{Re}h.
\]
They follow from the real orthogonal coordinates of \(\gamma\bar b,\gamma\kappa,\gamma h\bar b\). The order of the multipliers matters.

## 3. One physical choice at each accuracy

Take the exceptional set and the uniform price constant from the old system before invoking SG. At precision \(n\ge128/\beta\), \(\beta=1/(16s)\), the unrounded map \(u\mapsto\bar a_E q u\bar q\) is orthogonal on each invariant piece \(E\). Rounding moves a vector by at most one, so the integer fibers have size at most \(5^4\). A cube about a prescribed direction has at least \((\beta/384)^4\) of the comparison count by IX 127.24. Summing the nonnegative charges at each individual mass width before selecting the entry preserves the bound \(5^4(384/\beta)^4 C_{1/2}\). This is also the place to select the common level in the requested half. Hereditary subtraction of the width term follows the selection. A fixed sign change on one station exchanges the two terms in its charge mean. Selecting an entry separately for each direction after doing that averaging would lose this bound.

For each prescribed finite enlargement fix the strict lower widths in scaled variables, the cap support lower bound \(\sigma_->0\), a sufficiently short log length \(\ell\), the auxiliary dyadic grid and then the depth numerators \(\delta_0,\delta'_0\). Fix the contact exclusions for this grid. Choose the common \(k=2^j\) on the trials of PU 6.4. For \(b\) discarded point-place comparisons one needs \(b+1\) spaced trials, since a given comparison eliminates at most one. Their starting exponent can be increased for all points using the least of the positive \(H_i=H_{ii}\). Take the physical thickness \(h_0\) last. For example the critical error of order \(h_0^2\) divided by \(h_0\ell\sigma_- (\delta_0/k^2)(\delta'_0/k^2)\) can then be arbitrarily small. No prime of the signed sum is deleted by this later choice.

Use span \((A_0+U_{ii}/d_0^2)/k^2\) at the physical vertical point \([k]Q_i\) with twist \(-A_0H_i\). The centered slope contribution is \(U_{ii}G_{ii}\). The external point is \(Q_i\). Centering the ordinary jet requires translating its pole as well. In the line of poles at the origin the uncentered jet still has the additional \(CH_i\) of XVI 233.4. For the one-height crossing at a fresh prime, each Galois or Frobenius transport fixes the rational point. The same integral Taylor prefix is used at the two ends by XVI 235.3 and 236.7. In an active triangle the age bound on a given coefficient row changes from \((t-\lambda y)_+\) to \((t+\eta-\lambda y)_+\). Where the former is positive this gives the full buffer \(\eta\). Intersect with the age box at intercepts \(\lambda d,\lambda d+\eta\). Only strips of width at most the respective containing heights divided by \(\lambda\) remain. The auxiliary active width can be chosen after that finite slope. The point test needs no two-height rule for two *point* packets. The two-height rule for the *scalar masks* is still needed on this family.

The actual interval consists of the preimage of the preceding annihilator and its intersection with the preimage of the moving annihilator. Pullback of the column holds on the intersection by the two individual pullbacks. The fixed rank difference gives the row on the generic sequence by subtraction. For strictness use the comparison with the physical row, then the recovery argument in [the correction](repairs.tex). Form the product rectangle before the common second adjustment. Its bottom is the sum of the faces with a single bottom. The extra parent in X 136.21 is \(T(u)\otimes T(1/u)\), of rank one. Its kernel factor has rank \(j_*=1-m_*/u>1/2\). Normalizing by \(1/j_*\) therefore enlarges the containing rank by less than two even as \(u\) increases. This is the bound used in EQ 2.9. The common integer frequency is chosen after listing the old bottom ranks and all reverse calls, including the pullbacks of image bottoms. The auxiliary width \(u\) comes after the frequency.

## 4. Recovery before integration

The affine identity on a pencil determines the difference of two nonnegative losses. At a single vertex, if \(K\) is the saturated kernel in the double middle \(V\), an integral row gives \(d(V)-d(K)\le d(R_2)\). A simple ordinary metric example illustrates the direction. Project the standard integer plane to its first coordinate with norm \(|x|/2\) on the target. This integral contraction has \(d(V)=d(K)=0,\ d(R_2)=\log 2\). The example illustrates the degree inequality alone. The upper bound in the arithmetic limit comes from X (136.19) applied before taking the supremum over representatives. This is the same recovery used at XVI 234.3, 235.6 and 238.4. The step using the integral row alone in XVI 241.2 needs this correction.

For an ordered test use the two offsets of XVI 238.4. The split horizontal rank at increment \(v a^2\) is \(16+v\). The doubled rank at zero is 32 and the outgoing rank at \(2a^2\) is 18. The two kernels therefore have total rank 28 in the source of rank 64. The real test has ranks 1 and 2. The rank checks precede passage to degree. In particular a preimage of a shifted solution of rank \(u\) in the parent with bottom \(B\) and ordinary factor \(V\) has rank \(u+|B||V|\). Write \(c\) for the shift. Its comparison value at the coefficient index is
\[
 f(z)+(|V|d(B)-uc)R(z)+|B|d(V)
\]
with the bottom taken at the identity. The two centered values, in the ordered coordinates of EQ §2, are
\[
 \begin{aligned}
 f_{0,\varepsilon}&=-2G_{ii}(R+1)-4\varepsilon G_{ii}\operatorname{Re}z_q,\\
 f_{\alpha,\varepsilon}&=-64G_{ii}R-2G_{ii}-8\varepsilon G_{ii}(\bar z_q)_\alpha
                                      &&(\alpha=1,2,3).
 \end{aligned}
\]
Use the same ordinary factors at every occurrence. In a receiving grade of mass \(m_D\) and moment \(M_D\), the bottom contributes
\[
 |B||V|d(D,w+c)+|V|d(B)M_D+|B|m_Dd(V).
\]
Subtraction leaves \(u d(D,w)+\int_D f\), since \(d(D,w+c)-d(D,w)=cM_D\). The reverse inequalities use the other sign with the same grades and endpoints. This calculation would have a residual term for an incorrect solution rank or a changed bottom. It also shows why no uniform continuity for the degree of arbitrary nearby subspaces is needed.

For fixed first offset use EQ 27.12–27.14 in the application of 23.3. If the upper pressure at an increasing penalty violates the requested margin on a large set, select the first offending numerical label there, using a default elsewhere. Every fixed smaller penalty violates the bound in the limit on this selector. This contradicts the recovered envelope of the same kernel. A strict lower violation can be witnessed at some integer strike at the given index. The tables of decisions are formed on the previously numbered system. II 14.2 is essential here, since the number of tested arguments can be nonstandard. For the passage to grades the first mesh uses this actual penalty. Clip the tails and then take the finer mesh. The absolute errors sum over the pieces, without division by the smallest grade mass. This calculation concerns the measured selectors and their arithmetically approximated labels only.

## 5. The small common subbox

For one occupied interval of height \(W_i=16M_i e^{b_i/2}\), every selected profile has relative height between \(1/4\) and \(13/16\). Take the entire angular subbox of height \(W_i/8\) and put \(m=\mu(B), M=\nu(B), C_0^2=\sup_{I_i}R\). Then \(0<m<\mu\) and \(m C_0^2/2<M\), since the log length is at most \(1/16\). At differing parent heights \(H,H'\), a fraction \(a\) in the first becomes \(aH/H'\) in the second. Apply VII 88.10 and 96.13 before subtracting profiles. The subbox mass is used for the focus only.

On a common grade take samples \(\xi=\sqrt{R_D}\bar\gamma_D q\bar\kappa\). The four samples satisfy \(\sum_q \xi\xi^{\mathsf T}=R_D I_4\) without assuming that the grade has invariant conditional phase. For the four columns \(P_\alpha\) write \(P(\xi)=\sum\xi_\alpha P_\alpha\). Polarization gives \(P(\xi)^*P(\xi)=|\xi|^2 I\) and \(P_0^*P(\xi)+P(\xi)^*P_0=2\xi_0 I\). Thus, for \(E=P_0X-P(\xi)Y\),
\[
 \|P(\xi)X-2\xi_0P(\xi)Y+|\xi|^2P_0Y\|^2=|\xi|^2\|E\|^2 .
\]
These two residual bounds permit moving the actual first column through the ordered pairing. With \(F_{\alpha\beta}=\langle P_\alpha Y_i,P_\beta Y_j\rangle\) the main term for \(\alpha>0\) is
\[
 2\sum_\beta(\xi_\alpha\xi_\beta F_{0\beta}
     -\xi_0\xi_\beta F_{\alpha\beta})+|\xi|^2F_{\alpha0}.
\]
Averaging over \(q\) gives \(R_D(F_{0\alpha}+F_{\alpha0})/2=0\). This uses unchanged external factors across the four tests. The error before division by \(M\) is at most \(\epsilon\sqrt{G_{ii}G_{jj}M}(\sqrt M+3C_0\sqrt m)\) by the two residual bounds and Cauchy–Schwarz. The factor after division is bounded by \(1+3\sqrt2\). The mesh may depend on \(M>0\).

By the pure rank comparison of UC 8.7 the vertical derivatives \(V^{(q)}\) are positive semidefinite with diagonal \(G_{ii}\). The horizontal rank rows vanish. In XI 153.12 and 153.14 the flat term is the *whole* vertical section on the strict open domain with zero quotient. The external column is common to the four measurements. Hence the three ordered terms in the alternating determinant disappear on averaging, giving
\[
 -\mathbb E d(S_{q,\chi})=\sum_{ij} V_{ij}G_{ij},\qquad
 V=\mathbb E_q V^{(q)} .
\]
Individual \(V^{(q)}\) need not be identified across tapes. With \(t=\operatorname{tr}G\), the diagonal identities give
\[
 |t-r|\le re\le 1/512,\qquad
 \sum V_{ij}G_{ij}\le r+1/512+r^2 e(1+e)<r+1/64.
\]
Here \(|V_{ij}|\le1+e\) by positivity. For the older lag test RC 5.1 uses only \(|V_{ij}|\le2\), a trace bound \(r+1/64\) and a separate error allowance \(3/4\). Its bound \(r+1/64+2r^2e\) on the contraction is weaker than the one used here.

## 6. A single comparison on the imposed profile

Use \(w>9\int e^{x/2}g+16s^2+1\), \(J^2>64sw\). The lower split \((-16sI,-(8s)^{-1}I)\) has section rank \(w-16st>\mu+1\), since \(t<s\). Its difference up to the mixed position has scalar determinant one. At the upper split the further change is a sum of \((JX_i-\chi Y_i/J)^2\). The lower map is onto generically on the *whole* imposed union. In the natural square write the restriction as \(e:X\to Y\) and the lower evaluation as \(z_-\). The generating maps give \(\operatorname{im} e=N(\operatorname{im}z_-)\) for the corresponding target row \(N\) onto \(Y\). In particular \(e\) has kernel of rank \(w-\mu\). The containing upper column puts that same kernel into upper copies of slope bound \(-\nu+t/J^2\). On the interval graph the remaining local length is the cokernel of that same restriction. Neither an inverse on a saturated image nor surjectivity of a diagonal through all the local evaluations is required.

For one prime the times at a given residue modulo \(\log p\) number at most \(1+B/\log p\), with \(B\) the total log span. A common duration \(D_p>NH(2\log p+B)\), for maximum frequency and height \(N,H\), dominates the sum of the lower rates times the heights. Work on a bar thick enough for the comparisons through this duration and project to the actual lower ages. On a row with increasing rates \(\eta_i\), lower ages \(a_i\), angular core and containing masses \(u_0,v_0\) and duration mesh \(b\), PU 6.5–6.7 give loss at least
\[
 u_0\sum_{i<j}\eta_i a_i a_j-
 (v_0 b+(v_0-u_0)D_p)\sum_i a_i.
\]
For the containing error the polygon area is at most \(D_p\sum_i a_i\). The mass discrepancy is therefore charged once on the row. Separate pairwise losses with a shared index could charge the same cokernel twice. The extra length after passing along \(d_*\) target pencils is at most \(d_*D\mu/N_*\) for total weighted duration \(D\) and \(N_*\) combinations. Indeed multiply all combinations other than one along successive steps. On the kernel of the reserved combination every other map is injective by the monic two-column test. All the other kernels are killed. Thus the kernels on each step sum directly. Equal target ranks give the corresponding sum bound for cokernels. Average over the same choices of the scalar at all occurrences, as in UC 9.6. The original graph and both split endpoints stay fixed as \(N_*\) increases.

On \(P_{q,\chi}=e^{x/2}(Ag-4\chi f\langle\gamma,qb\rangle)\) the sign cancels the linear terms in the local product. The pair \(x,x+y\), \(y=k\log p>0\), has smaller frequency \(e^{-x-y}\). Multiplication by the two profile weights leaves \(e^{-y/2}\). The angular factor averaged over four directions is \(4\operatorname{Re}(h_p^k)=2b_k\). The continuous term of \(A^2K_S(g)\) is \(\mu\nu\) by symmetrization. Thus
\[
 \overline{\Xi}-\mu\nu=-A^2K_S(g)+2\mathcal T_S(f).
\]
In the target degree the corresponding signed term is \(-2t\delta\int f\). The same \(\gamma\) and the same local rotation are used in all four comparisons on that row. The only center approximation costs \(t\beta^2\int f\le 3/(512s)\). Applying the determinant estimate to the restriction gives
\[
 2t\int f+2\mathcal T_S(f)
 \le \sum_{ij}V_{ij}G_{ij}+ A^2K_S(g)+C\sum_i M_i^2
       +3/(512s)+t(w-\mu)/J^2.
\]
The final two terms with an additional \(7/8\) sum to less than \(15/16\). Since \(|t-r|\le1/512\) and the contraction is at most \(r+1/64\), this contradicts SG 1.2, including \(s=2\). The argument selects no new coefficient index \(j\), no analytic first success and no shrinking tolerance for the signed test.
