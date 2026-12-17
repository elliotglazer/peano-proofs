# R39 interface, first working version

Companion paper supplement to R38. Use \cite[Theorem pw:threshold]{R38} etc with labels under that article. Local labels here use prefix pw5. The target is a sharper uniform common-law density guarantee on the binary ordered and symmetric square models, using PA and the conventions of R38. Use the same arity/preamble.tex as in R38.

## Shared terminology

W_n is the word cube of symmetric n-by-n binary matrices x, loops included, uniform word measure. Its size is 2^s, s=n(n+1)/2. Write e(t)=exp(2πi t). H is a finite abelian group with normalized quadratic P and nondegenerate polar B. For z in H^n let

\[
 T_z^P(x)=e\left(\sum_i P(z_i)x_{ii}+\sum_{i<j}B(z_i,z_j)x_{ij}\right).
\]

Identify z modulo Aut(H,P), taking one representative per orbit. Good labels have at least n^{3/4} positions outside every proper subgroup. Let Π_{P,n} be orthogonal projection onto the good waves in L²(W_n), and similarly with a one-time threshold factor c>0 or a subset. For a covariance Q with unit diagonal use normalized trace tr(2^{-s}Q Π_{P,n}) on the matrix space with ordinary matrix multiplication, equivalently E||Π_{P,n}X||² for covariance X with kernel Q. Use the law of normalized sign covariance X=(s−m)/√v, m=2a−1=−u, v=1−m² and sign random table s of mean m at each word. For the opposite kernel convention replace all scalar waves by conjugates. Our common kernel is real. For complex components use Q(x,y)=bar T(x) T(y), so the operator kernel is the transpose when testing T. In v-energies all means use real isometry classes stable under conjugation, or the sum of a conjugate pair.

## Section interfaces

* Price pw5:rows. Any fixed finite list of inequivalent (H,P) with c n^{3/4}-good labels modulo Aut(H,P) has absolute off-diagonal Gram row sums o(1), uniformly. Consequently the matrix of all included waves and orthogonal projection onto their span give the same quadratic tests up to o(1)∥f∥² uniformly. Cross estimates between different lists or disjoint orbits have operator norm o(1).
* Covers pgd:dephase, pgd:zero. Pull back the zero-mean normalized kernel as in R38 on independent block lengths uniform on [N_i,2N_i]. Dephase the first loop against all later data as N_1→∞ at fixed later lengths. For any good class, limsup_n of the successive upper limits N_1→∞ through N_n→∞ of projected energy on the zero component is zero. The same conclusion should hold for any normalized ordered kernel with exact first-loop dephasing in every suffix marginal. Please include this ordered formulation, since I will pass to an ordered limit by finite Ramsey selection before using it.
* Price pw5:charts. Starting with full laws of sign tables consistent on arbitrary restrictions, compress along fixed sizes M and then along hierarchically separated random lengths. Produce by finite Ramsey and compactness ordered consistent sign tables with exact first-loop dephasing of zero in each suffix and the uniform-label nonzero product covariance as in R38. Symmetrize over the site order for later random restriction. Establish pw5:energies. Good projected energy of s−m divided by v tends to exactly the corresponding component mass. The full Walsh mask, positive Walsh classes of rank 2 or 4, and constant are included using the ordered tail test and telescoping capped rank.
* Arrays po5:synthesis, po5:projection and po5:sharp, po5:sparse for T_z(x)=e(2zᵀxz/5), z∈F5^n with weight ≥n/10 modulo ±. Unconditional 4th control and, when collision at distances through J=ceil(n^{3/4}) tends to zero, sharp 4th ≤3M²+o(1), sparse ratio pair synthesis squared-norm o(1). Use M=Σ|a_z|². I use real t and coefficients from ±-representatives with |a_{2z}|=|a_z|.
* Price pw5:collision. With c_z=inner product coefficient above, I(n)=EΣ|c_z|⁴. Retain k≈n^{1/8} sites uniformly. Bessel on the exterior and Jensen give near-collision control by I(k)−I(n). Select n approaching limsup I. For ±2 near-pairs use c_{2z}=bar c_z. This part uses coherence of the full sign laws.
* Price pw5:split. Let h be the full binary negative rank-two Walsh projection and t the preceding F5 projection; it is convenient to take t as the synthesis from c_z, since this differs in L² by o(1). A_x=∥h∥², B_x=Σ|c_z|², N=A_x+B_x≤1+o(1), all with x here denoting the sign-table sample. A=E A_x, B=E B_x, q=A+B, r=1−q/v. Pass to limits along the selected sequence. The endpoint masses are A/v and B/v. D_j denotes unnormalized residual energy on positive classes, T_j the corresponding energy of (h+t)²−q after harmless replacement in the mixed term. Classes 0,2,4,m,5 have means at least μ_j=1,1/2,1/4,1/(2√5),1/5. The inequalities are
\[
 q(2u-(1+u)r)\ \le\sum_j\sqrt{D_jT_j},
 \qquad \sum D_j\le vr ,
\]
\[
 T_0\le E N²−q²,\quad T_2\le3A+vr,\quad T_4\le2E A_x²,
 \quad T_m\le4E A_x B_x,\quad T_5\le2E B_x² .
\]
Each D_j/v is bounded by the total weight of disjoint nonzero spectral components of mean at least μ_j. The substitution h→h_gr balances the Walsh masks for 2ht only, using L² smallness against ts, negligible h²t and vanishing h_gr t². The h² term itself always uses all full-rank masks.
* Grid residual classes and numerical optimization. For all other nonzero components gain ≥.138 over −1/2. This gives Δ=Re Z+.5 ≥ .138 r + .052 B/v + Σ_j(μ_j+.362)D_j/v. Please supply the numerical calculation and group classification by separate results, oriented toward the assumptions of pw5:split. Keep exact arithmetic and state the resulting lower thresholds with positive slack.
* Price pw5:common. Conclude the simultaneous common law by the PA feasibility argument of R38, strengthened to demand the entire laws of sign restrictions, including all joint table statistics.
