# PA-02 · A finite proof of the common limit for count laws

17 December 2026 UTC. This argument is optional for the purely finite size distribution. It is a scalar variant of the signed descent at R37, [§15](../../higher-bias/phases.tex), with the exact finite sampling variance from [pa:variance](../window.tex). Neither an exchangeable representation nor the phase classification is needed in this step. In particular it can be applied after a separate finite kernel approximation.

Suppose \(b_0,b_1,\ldots\) is a sequence of complex numbers of modulus at most one. Suppose that for every \(n\) and rational \(\eta>0\) a single probability mixture of deterministic degree-\(d\) phases \(F\) on \(n\) sites satisfies
\[
  |b_k-\mathbb E_F m_k(F)|\le\eta\quad(0\le k\le n),
  \qquad m_k(F)=\binom nk^{-1}\sum_{|S|=k}F(S).
\]
Here \(F(S)=\prod_{I\subseteq S,\,|I|\le d}z_I\), \(|z_I|=1\), and the empty factor is allowed. Finite mixtures suffice by approximation on the finite list of tests. The conclusion is that all averages of \(b_k\) with respect to laws on nonnegative integer counts whose total variation distance to their unit translate tends to zero tend to one common limit. When \(b_0=1\) and the phases in the approximations have \(F(\varnothing)=1\), its distance from \(2^{-d}\) is at most \(1-2^{-d}\) by choosing one list of sufficiently late, well separated uniform intervals in Theorem pa:finite at each positive tolerance. The estimates below are finite inequalities, so the assertion of convergence can also be used just as a Cauchy criterion.

## Finite signed descent

Take \(0<\gamma_d<1\) rational and put \(\gamma_{m-1}=\gamma_m^2/4\) down to zero. Choose \(0<\rho\le\gamma_0/4\). Use a finite list of pairs of probability laws \((\mu_i,\nu_i)\) of finite support on positive counts. Write \(\sigma_i=(\mu_i-\nu_i)/2\), of total mass zero and absolute mass at most one. Let \(s_i\) be the largest count in the two supports. For \(i<j\) require that both laws at \(j\) have all counts at least \(s_i/\rho^2\) and each has distance in total variation at most \(\rho/2\) to its translate by any \(0\le a\le s_i\). These separation hypotheses survive passage to sublists.

On at least \(4\max_i s_i\) sites set
\[
        B_i(F)=\sum_a\sigma_i(a)m_a(F).
\]
At degree \(m\) at most \(D_m\) indices can satisfy \(|B_i|>\gamma_m\), where \(D_0=0\), \(R_m=\lceil 16/\gamma_m^2\rceil\), \(D_m=R_m^3\max(1,D_{m-1})\). All claims are uniform over the phases and the ambient size. The zero case is exact by the signed zero mass.

Indeed if there are more, the \(R_m^2\) equal grid squares in the complex unit box give a last such index \(j\) and at least \(R_m\max(1,D_{m-1})\) earlier violations \(i\) in its square. Thus \(\Re(B_j\overline{B_i})>\gamma_m^2-3/R_m\). At each \(h\) in the \(j\)-th supports choose a uniform \(h\)-subset \(H\). On its complement use \(G_H(A)=F(A\cup H)\overline{F(A)}\), of degree at most \(m-1\). For an earlier \(a\), condition a uniform disjoint \(a\)-set \(A\) on the union. The exact sampling estimate of pa:variance bounds
\[
 \left| \mathbb E G_H(A)-m_{a+h}(F)\overline{m_a(F)}\right|
                       \le\sqrt{a/(a+h)}\le\rho.
\]
With both signed laws the total error is still at most \(\rho\). Translation of the later signed law by \(a\) costs at most \(\rho\) in absolute mass. Thus
\[
 \left|\sum_h \sigma_j(h)\,\mathbb E_{H:|H|=h} B_i(G_H)
                       - B_j(F)\overline{B_i(F)}\right|\le 2\rho .
\]
The remaining sites suffice for every earlier index, even after further descent. Average over the selected earlier violations in the square. On the left, the modulus of the sum involving \(G_H\) is at most \(\gamma_{m-1}+1/R_m\), by first applying induction with each individual \(H\) fixed. In contrast the real part of the product average exceeds \(\gamma_m^2-3/R_m\). This is impossible since
\(\gamma_{m-1}+4/R_m+2\rho\le 5\gamma_m^2/8\). This completes the finite induction.

## Consequence for the sequence

If the Cauchy criterion fails for one sequence of laws, or two such sequences give separated limits, then after taking a real or imaginary part and one common sign there are arbitrarily late pairs whose signed half-difference against \(b\) exceeds \(4\gamma_d\) for some fixed \(\gamma_d>0\). Each law gives vanishing mass to any fixed finite initial interval. Indeed the one-step total variation bounds the mass of every single point, by comparing probabilities of initial intervals. By translation and telescoping the distance to any fixed translate also vanishes. Thus for any prescribed finite list length one can choose the pairs successively far enough out to meet the requirements above with room. Truncate away the finite initial segment and sufficiently high tails, then normalize. Both the signed separation and all finitely many translation tests can be met with strict margins, e.g. by first requiring the translate distances at most \(\rho/4\) and making each approximation to total variation less than \(\min(\rho/16,\gamma_d/8)\). Rational finite masses can be used by the same approximation.

Choose length \(J>D_d/\gamma_d\), then apply the common mixture hypothesis with \(n\ge 4\max_i s_i\) and \(\eta<\gamma_d\). The signed tests still have a common component larger than \(2\gamma_d\). Yet for each individual deterministic phase, \(J^{-1}\sum_i|B_i|\le \gamma_d+D_d/J<2\gamma_d\), a contradiction after integration. This argument needs one common finite mixture for each requested finite list. Pointwise existence of unrelated witnesses for each \(k\) is insufficient.

This proves convergence and agreement by elementary finite tests. For the arithmetic version a common Cauchy name is supplied by any one fixed law sequence, e.g. uniform intervals \([N,2N]\), using the least threshold for each rational tolerance. Alternatively keep the quantified eventual tests without selecting this name. The separation depth uses one finite coded list and the explicit recursions above. The argument does not identify the limits with biases of particular groups or classify cases of equality.
