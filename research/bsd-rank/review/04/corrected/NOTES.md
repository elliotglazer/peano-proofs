# Signs, classical hypotheses and deleted modularity

## The ordinary argument and its limits

For a positive determinant matrix the weight-two slash is multiplication by the determinant and division by the square of the bottom linear factor, followed by evaluation at the transformed argument. In this convention \(W_N^2=-NI\) acts trivially. The invariant area integral gives unitarity for cusp forms. For \(M\mid N\), \(Md\mid N\) and \(e=N/(Md)\) one has
\[
 (h(dz)|_2 W_N)(z)={1\over Nz^2}h(-d/(Nz))
                  ={e\over d}(h|_2W_M)(ez).
\]
The translates of lower-level forms are therefore preserved as a space. Their orthogonal complement is preserved too. For \(p\nmid N\), conjugation by \(W_N\) permutes the determinant-\(p\) matrices used at ML 2662–2670, since
\[
 W_N^{-1}
 \begin{pmatrix}a&b\\Nc&d\end{pmatrix}W_N
 =\begin{pmatrix}d&-c\\-Nb&a\end{pmatrix},\qquad ad\equiv p\pmod N .
\]
It also normalizes the determinant-one subgroup. This proves commutation on left classes. The good joint eigenspace in the new part is a line by the explicitly stated hypothesis. Its Fricke eigenvalue \(\lambda\) has square one. At \(z=it/\sqrt N\) the slash equals \(-F(1/t)/t^2\), so \(\epsilon=-\lambda\). This argument has no need for a local sign convention at a bad prime.

For the optional universal standard success implication, use the spanning premise at each level \(M\mid N\), with the auxiliary \(L\) of ML 2531, so that the common rational columns span. Indeed summing column \(j\) against \(\zeta^{-j}/L\) keeps only \(u=1\) in ML 2618–2621. This gives the sum over the subgroup stabilizing the level, which after division by its order is the invariant projection. Clearing the column denominators gives a full lattice of integral forms. The lattice of all integral forms embeds in the finite prefix by ML 2472–2482. Every prime operator acts integrally, also at a bad prime where the second term is absent. Consequently the conjugates of every normalized prime eigenvalue occur in this space.

For an eigenvector with zero constant term and first nonzero coefficient at \(n\), the equation at \(n/p\) forbids \(p\mid n\). If \(|\lambda|>p^2+1\), the ratio of absolute coefficients from \(n\) to \(np\) exceeds \(p^2+1\). From any ratio larger than \(p^2\), the next one is at least \(|\lambda|-p/p^2>p^2+1-1/p\). This contradicts the quadratic estimate coming from the divisor counts for the weight-one factors. With nonzero constant the eigenvalue is \(p+1\) or \(1\). The recurrence and multiplicativity give \(|a_i|\le i^3\) in every embedding. For the determinant \(C\) in ML 3093, subtracting the row of the orthogonal integral congruent form leaves \(C\) unchanged and factors out \(n_f\) in algebraic integers. The rank of that minor is at most \(J_*\). The norm of \(C/n_f\) gives
\[
  m_f\le n_f\le J_*!\,J_*^{3J_*}.
\]
With the assumed isogeny degree and differential identity, the pole and area estimates of ML 3104–3170 now give the advertised finite search. Success of a supplied trace involves no search bound proof. The same distinction applies to the finite signed twist tests at 3281–3303 and 3981–4005.

## The eight invariants and the implication for PA

Theorem at ML 41179–41308 uses the two direct exceptional forms for \(0,1728\), and the theta series with \(p=5,13\) for the other six rows. If \(a=A/A_i,\ b=B/B_i\), equality of the nonexceptional invariants says \(a^3=b^2\), so \(t=b/a\) has \(t^2=a,\ t^3=b\). Extract the \(p\) part of odd valuation and absorb an arbitrary rational square. Neither a classical parametrization nor a preassigned number of twist tests is involved.

The even character conductor case is important here. At two, a ramified odd twist changes \(c_6\) from \(-1\) to \(1\) modulo four, incompatible with unit \(c_4\) on an integral model. An even twist changes the \(c_4\) valuation by two modulo four. Thus both ramified cases have Euler polynomial one. Since the input short model has \(v_2(c_4)\ge4\), its discriminant order exceeds the original unit-\(c_4\) order by at least twelve, enough for the proposed level. At the odd ramified primes other than \(p\), valuation six modulo twelve suffices.

For \(N=2p^2,\ N'=CM^2\), let \(H\) be the matrix of ML 41283–41287 and put \(h=(1+xCy)/M\). For odd \(M\) one has \(C=N\) and
\[
 H W_N^{-1}=\begin{pmatrix}h&x\\Cy&M\end{pmatrix}.
\]
For even \(M\) one has \(C=p^2\) and
\[
 H W_{p^2}^{-1}=
 \begin{pmatrix}
 xC+2h & x(C+1)/2+h\\
 C(M+2y)& M(C+1)/2+Cy
 \end{pmatrix}.
\]
Both lie in \(\Gamma_0(N)\) since \(Mh-xCy=1\). In the second display the factor \(M+2y\) is even. This explains why the two signs are computed with different operators. The unit permutation \(x\mapsto -(Cx)^{-1}\) multiplies the character by \(\chi(-C)\), giving the eigenvalue in ML 41300 and once again its negative in the analytic reflection.

This proof uses the explicit invariant lists, theta calculations, local results in §4 and their stated unrestricted twists. The forward references at 6171, 14464 and 22057 therefore introduce no circularity. In particular the last of them uses the direct full factors and the unconditional implication at 4783–4793. For the general PA theorem the separate route in ML 62272–62288 first constructs the deleted series, then uses the lower shear and \(N(D)\mid72D^3\). Its prime set is exactly the set dividing \(6|\Delta|\). It requires neither the success of the optional bounded test nor any assertion restoring all missing Euler factors.

## Reproducible arithmetic and source checks

The first part checks source locations and both twisted slash formulas. The second part calculates the level-eleven certificate of ML 2921–2992 in the ring with \(q^{55}=0,\ Z^{11}=1\), projecting by the rational trace only after multiplication. It checks the exceptional point counts on the displayed general model. At 11 the singular point is included in the count, giving the split trace \(1\).

**Editorial transcription of the finite checks.** The [original](../../../versions/original/modularity.tex) and [corrected](../../../versions/corrected/modularity.tex) sources have 62,337 lines apiece. Their LF SHA-256 digests are `f40bfde220fb1d03f68ccbc4224702529a60b019101c15f02e5e9150ddba3ee5` and `1bc103d7a09644fc095eccb88a191c9cee11cbdd401ea39927b7a3aed1bea28d` in that order. The 113 changed lines are confined to these inclusive ranges in ML.

2348–2358, 2362–2368, 3035, 3038–3063, 3065–3088, 3101–3103, 3133–3146, 3173–3176, 3282–3283, 3970–3974, 4003–4004, 4791–4792, 6170–6174, 14461–14464, 16954–16956, 22057–22059, 41187–41189.

The locations of labels, environments, headings and counter commands agree. The 973 labels are unique and the 4,807 ordinary references have targets. The references to `b15r:fixed` are at 6171, 14464, 22057 and 41323, those to `b05:classical` at 2348, 3973, 15486 and 40688. There is no reference to `b05:fixedj` and no use of `b02m:split`, `b02m:lift` or `b05:allcurves` at 40669–41308.

For \(p=5,13\), take \(N=2p^2\), \(M=3,4,7,8,12,24,28,56,84,168\) and each invertible \(x\bmod M\). Set \(C=N\) for odd \(M\), \(C=p^2\) otherwise, and \(y=-(xC)^{-1}\bmod M\). With \(R_x=\left(\begin{smallmatrix}M&x\\0&M\end{smallmatrix}\right)\), use
\[
 H=\begin{pmatrix}xC&-(1+xCy)/M\\ MC&-Cy\end{pmatrix},
 \qquad W=\begin{cases}
 \left(\begin{smallmatrix}0&-1\\N&0\end{smallmatrix}\right)& M\ \text{odd},\\
 \left(\begin{smallmatrix}-C&-(C+1)/2\\2C&C\end{smallmatrix}\right)& M\ \text{even}.
 \end{cases}
\]
The 268 checks give \(\det H=\det W=C\), \(HW^{-1}\in\Gamma_0(N)\) and \(R_x\left(\begin{smallmatrix}0&-1\\ CM^2&0\end{smallmatrix}\right)=M H R_y\).

For level eleven use the digits of ML 2921–2992 with indices \(1,i,-1-i\). Multiply in the displayed ring before taking the trace. If \(t_j\) is the coefficient at \(Z^j\) of a word of length \(h\), its column is \(110(11t_0-\sum_j t_j)/22^h\). The weight-two combination is \(f=(5[12]-[11])/7260\). Its coefficients from 0 through 30 are
`0, 1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1, -2, 4, 4, -1, -4, -2, 4, 0, 2, 2, -2, -1, 0, -4, -8, 5, -4, 0, 2`.
The Fricke combination gives \(-f\) through degree 6, and the Hecke relations hold for \(p=2,3,5\) at \(0\le n\le6\).

Use the column order `222233, 222255, 134555, 113335, 233334, 333355` with coefficient vectors
\(2(695,44,7,-237,-457,-508)/219615\) for \(U\) and \((-5,-8,-112,87,-98,22)/605\) for \(W\).
Set \(V=f^3,\ A=-31\cdot432,\ B=-2501\cdot432\).
The leading terms are \(36q,-216,q^3\), respectively, for \(U,W,V\).
The discriminant is \(-11^5 6^{12}\). The checks with \(\theta=q\,d/dq\) give
\[
 W^2V=U^3+AUV^2+BV^3,\qquad
 3(\theta U)V-3U(\theta V)=WVf\pmod{q^{55}}.
\]
The product \(6\cdot11\cdot7260\cdot219615\cdot605\cdot22\) has prime support \(2,3,5,11\). For each such \(p\), subtracting the number of affine solutions of \(y^2+y=x^3-x^2-10x-20\) from \(p\) gives the coefficient \(f_p\).
