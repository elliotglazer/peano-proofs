# Adversarial reading of the marked-line argument

18 December 2026 UTC. This is a second reading within the author team, covering [contact.tex](../../contact/contact.tex), SHA-256 **d25ae37e1657c76cd1b0450a2a5e88b37c00a3a9804a3222ce87ef41f38e6250**. Its input is [arithmetic.tex](../arithmetic.tex), SHA-256 **ba93cbd0389b3abe30206d6bea4343c12e9bf6ee4ff9260768ee0b8cb4ce45fc**. The earlier [contact record](../../contact/verification.md), [arithmetic record](../verification.md) and this [digest list](sources.sha256) identify the versions. The following numbers are line references to the contact source at the hash above.

**Verdict.** I found no unresolved mathematical condition between the hypotheses of v:co:product and the use of v:ar:obs. In particular the degree of the exceptional polynomial can be fixed before its coefficient tolerance. The two changes of weight in elimination, the high-slot costs of the correction, the construction of one simultaneous label per prime, and the use of a single matrix at arbitrarily large certificate primes are accounted for below. No change in a numerical threshold or theorem statement is needed. AC-F1 records a minor clarification of the choice of an integer. This is an informal author check in the indicated scope. It gives neither a formal proof nor independent review of the full theorem.

## AC-01 · The common cutoff, lines 50–128

For \(m=2r\) the three possible kinds of expression in the count all use exactly \(m\) Witt vectors. The last kind removes one \(Y_{i_0}\) and inserts \(G\). Omitting this removal would leave an extra free base exponent and spoil the common count. All substitution maps have ring degree at most \(2E+1\) after the linear changes. Their scalar degrees are bounded by \(C_0 D'\). In v:ar:witt the product and sum laws bound the energy of slot \(j\) by \(jp^j\), even when the ordinary ring polynomial has high degree. Thus a column of energy \(e\) contributes nothing to any row of energy greater than \(e\). This orientation is necessary to discard equations above a cutoff when keeping only columns below it. The bound \(e_{\max}=(s-1)C_0D'\) applies to both axes. The strictly positive differences of the powers of \(\omega\), together with its terminal power, recover the weighted comparison from cumulative counts. A successful cutoff gives strictly more unknown coefficients than equations over the same \(\mathbf F_p\).

## AC-02 · Uniform dimension estimate, lines 117–174

With \(w_j=p^j,\ t=D'/h_s,\ u_j=q_j/(1-q_j)\), the capped tail law gives the mean \(u_j(1-q_j^L)\) and second moment at most \(2u_j^2+u_j\). The inequalities
\[
 t/(jw_j)-1\le u_j\le t/(jw_j),\qquad q_j^L\le t/(Ljw_j)
\]
follow by the binomial inequalities for the reciprocal and for \(1-1/t\), valid since \(t\ge P\). The possible mean loss compared with \(\sum t/j=D'\) is at most
\[
 \sum_j w_j+\frac{t^2}{L}\sum_j\frac1{j^2w_j}
 \le 2P+2t^2/L <3P.
\]
The sum of weighted second moments is at most \(4t^2+2Pt\le6t^2\). Independence eliminates cross terms in the variance. Since \(3P\le\tau D'/(8m)\), atypicality implies deviation from the mean by more than \(\tau D'/(8m)\). Summing the centered squares over \(m\) vectors gives precisely the stated \(\gamma\).

The atom at the endpoint \(L\) has a different probability normalization. It lies outside every counted list. It also lies outside every typical list since one positive exponent equal to \(L\) already exceeds the allowed total. Thus for the input lower bound we may multiply weights by the single factor \(\prod_j(1-q_j)^m\). Typical positive exponents consume at most \((m+\tau/4)D'\). The independent base exponents through \(\tau D'/(2m)\) consume at most another \(\tau D'/2\). Their number per vector is at least \(\tau D'/(2m)\), including exponent zero. On the prohibited side each base exponent has at most \((C_0+1)D'\) choices. The comparison on lines 168–172 therefore applies to all \(1+2N\) expressions. The dyadic bound on \(h_s\) can be used first, with no \(p\) in the choice of \(s\). Increasing the integer \(A\) later leaves every inequality in force.

## AC-03 · Divisibility including all requested derivatives, lines 176–224

The individual weight lower bound \((1-\tau)D'\) in every original or pair vector and the total bound \((m+\tau)D'\) imply the upper bound \((1+m\tau)D'\). In a pair expression each occurrence of \(U_i\) contributes \(e_{\nu i}\) times its weight to \(G\) after substitution. This follows by separate homogeneity in a product of Witt vectors, and setting one \(Y_{i_0}\) equal to 1 leaves this \(G\)-weight intact for each surviving term. Surviving monomials contain at least \((1-\tau)d_\nu^* D'\) of \(G\)-weight. Removing the positive slots costs at most \((1+\tau/(4m))D'\), giving at least \((d_\nu^*-1-\epsilon/2)D'\) base powers since \(d_\nu^*\le2Er\).

Restoring the omitted vector requires a polynomial injection. For \(G\mapsto GR\) the base goes to \(G_0R_0\), so the order bound remains true. Applying the change of the \(Y\)'s with \(G\) fixed gives the same expression. For the formerly omitted vector the substitution \(Y_{i_0}\mapsto R^e\) is triangular with nonzero successive leading coefficients since \(0<e<p\). Each additional \(Y_i\) has a triangular substitution with diagonal \(R_0^{e_{\nu i}p^j}\) in slot \(j\), including \(e_{\nu i}=0\). These coefficients are nonzero in the polynomial ring. Thus the original coefficients of each forbidden power of \(G_0\) vanish. Testing on the finite set of \(\mathbf F_p\)-points instead would lose this implication.

For the coefficient of \(\Xi^\alpha\Delta^\beta\), scaling both increments by \(c'=[G_0]^{2E+s}\) multiplies it by exactly \(G_0^{(2E+s)(\mathrm{wt}(\alpha)+\mathrm{wt}(\beta))}\). The pure-slot law is essential for the word “exactly”. Write \(c'=(G-(G-[G_0]))^{2E+s}\). Every surviving summand has at least \(2E+1\) powers of \(G\), since \((G-[G_0])^s=0\). This absorbs the two scaled increments in the first coordinates after the unimodular change. Complementary coordinates remain unrestricted. The loss on unscaling is bounded by \((2E+s)(2ms+1)P\le \epsilon AP/2\). This leaves \(b_\nu P\) whenever \(b_\nu>0\). For \(d_\nu^*=1\) the required bound is empty.

## AC-04 · Removing a slot, lines 232–305

In the two highest slots the penultimate linear increment gives \(T'=\partial_z-z^{p-1}\partial_Y\), including the sign of the carry. It is the invariant derivative of weight \(P/p\). The \(p\)th iterate is a derivation by the binomial identity and sends \(Y\) to \(-(p-1)!=1\), \(z\) to zero, and all other generators to zero. Hence \((T')^p=\partial_Y\) as an operator. For a first dependence among \(F,T'F,\ldots,(T')^dF\), the span before the first dependent row is stable because the derivation preserves the coefficient field excluding \(Y\). It would then contain \(F,\partial_Y F,\ldots,\partial_Y^dF\). The leading coefficients of these ordinary derivatives are nonzero since \(d<p\). Their \(Y\)-degrees are distinct, a contradiction. No linearity over the coefficient field has been assumed of \(T'\).

Adding polynomial multiples of the other columns to column zero preserves the determinant. Expansion along that column now produces the full rows with cofactors that do not use the chosen last slot. The determinant degree is bounded by \((d+1)a_jP\le a_{j+1}P\), and every multiplier introduced costs at most this much. A term of order at most \(d\) adds at most \(dP/p\) to the derivative weight. The derivative with respect to a new vector cannot reinsert an eliminated last slot of a different vector into the determinant. After \(m\) eliminations the degree, multiplier and derivative bounds in lines 302–305 follow from \(\sum_{j<m} a_j<p\). The case \(d=0\) is simply a one-row determinant.

## AC-05 · Lowering the scale, lines 307–349

Write \(H'=\sum U^I H_I^p\) by reducing each exponent modulo \(p\), keeping coefficients in the prime field. The quotient by the separate \(p\)th powers of the increments has both bases in lines 315–321. Indeed the triangular differences and inverse differences have zero constant in the increments, so preserve their individual-power ideal by Frobenius. The subsequent addition of constants is a triangular linear basis change. It need not be a quotient-ring automorphism. Each step is graded when coefficient variables have their own slot weights. Hence the inverse matrix has entry weights bounded by the same maximum \(m(P-1)\). This expresses \(H_I^p\) as a combination of the invariant derivatives of \(H'\) within that bound for both coefficients and derivative weights.

Apply the shorter-length assertion to a nonzero \(H_I\) starting at \(a_m\), which uses the same recurrence tail and satisfies its strict prime threshold. Frobenius on the shorter identity multiplies its two budgets by \(p\). Comparing increment coefficients yields the invariant derivative indexed by \(p\beta\). The total derivative weight is at most \(P+m(P-1)+2m(s-1)P\le2msP\). The multiplier budget is at most
\[
 P\left(\sum_{j=1}^m a_j+m+J'-m+\sum_{j=m+1}^{J'}a_j\right)=R_0P.
\]
Composition adds derivative weights and differentiation of a multiplier never increases its degree. These are the precise rules needed from v:ar:witt. The finite matrix diagnostic AC-X1 checks the two-slot step with a nonzero carry.

## AC-06 · Form values and a single charge per prime, lines 351–438

A marked primitive row and its determinant-one completion both have coefficients of log size at most \(\mu H\). If the second coefficient is zero, take the other row \((0,a')\) when \(a'=\pm1\). Otherwise the displayed residue choice gives a second row within the same bound. Nonzero values at the primitive pair follow by dehomogenization and v:co:avoid, including a nonzero constant for the mark at infinity. Expressing the original marked forms after the inverse change costs at most \(2L_H\) in log maximum of coefficients. The maximum valuation is computed on the original primitive point before rescaling.

For two distinct marks, applying the adjugate gives \(|\det|e^{h_i}\le2e^{\mu H}\max|M(z_i)|\) for that pair. Thus only the minimizer can have log absolute value below \(h_i-L_H\). Subtracting the chosen two coordinates leaves \((d_i-2)h_i-d_i L_H\) as a lower bound. At a counted prime a discarded form and the maximizing form both have value divisible by the discarded power. Primitivity forces that power into their determinant. At the same prime the unordered pairs so charged are distinct. The total loss is at most \(\sum_i\binom{d_i}{2}\,2L_H\le d_+^2 L_H\). This remains true if many different lines meet marks at the same prime. Summing the upper size bound on all forms gives \(S\le S_+H\).

For \(a(q)=1\) the reduction to the profile has no loss. Otherwise it loses at most \(\sum_i(v_i-a e_i)+a-1\le(r+1)\max_i v_i/E\). The subtraction of \(a\) in \(a(d_\nu^*-1)\) is made once across all lines. With the fixed tie rule the forms and exponents give at most \(N\) profiles. Complete the same primitive row the same way on repeated occurrences. Their grouped factors are pairwise coprime, bounded in total logarithmic size by \(S\), and supply all divisibilities after rescaling.

## AC-07 · Simultaneous rescaling and the weighted saving, lines 440–501

Fix a candidate coefficient row of sup norm \(\le e^{2cH}\). One nonzero multihomogeneous component remains nonzero under the separate unimodular changes. The fixed pair degrees determine the missing exponents in the affine chart, so dehomogenization cannot turn this component into the zero polynomial. Its height bound is
\[
 2cH+\log l+D L_H\le 3\sigma H/4 .
\]
Its value at \(y\) is nonzero by v:co:avoid. The corresponding coefficient of the rescaling polynomial is nonzero after clearing the nonzero denominators. The degree sum for all rows is at most \(D3^l e^{2clH}<e^{\lambda H}/2\le\lfloor e^{\lambda H}\rfloor\). The strict step uses \(2cl\le\lambda/4\) and \(3\lambda H/4>2D3^l\), available from the explicit lower bound. The finite grid argument gives common scalars.

On violation, the determinant and real-place losses together, profile rounding, and scaling cost at most \(\delta/8\) each after division by \(H\). The initial excess exceeds \(\delta\), leaving more than \(5\delta/8\) and hence more than \(\delta/2\). The coordinate bound \(w_{x_j}\le W+3\) follows from \(\lambda\le1,\ \mu\le1,\ H\ge1\). Now
\[
 D_d/A>\sum_j w_{x_j}+\delta/2-2\epsilon S_+
 \ge (1+\epsilon)\sum_j w_{x_j}+\delta/4
\]
since \(A\ge1/\epsilon\) and \(\epsilon(2S_++mW_+)\le\delta/4\). This also ensures a nonempty list. Directly \(b_\nu\le 2ErA\), giving both coarse upper bounds.

## AC-08 · Rows, digits and the order of choices, lines 503–634

For the dual lattice, if \(\|b\|_2<e^{2cH}\) then \(|b\cdot a_x|\le l e^{(2c+DW_+)H}<e^{MH}\le t\) since \(2c\le1/4,\ M>DW_++2,\ H>\log l\). Integral divisibility by \(t\) forces exact zero. The simultaneous grid choice excludes this unless \(b=0\). Thus the shortest dual length is at least \(e^{2cH}/t\). Applying v:ar:lattice in rank \(l\) gives the desired basis because \(cH>2l\ge\log(l2^l)\). Reducing \(u\) modulo \(t\) leaves the row unchanged and bounds \(|w'_\beta|\le1+|x^\beta|\). The requirement \(H>2KM/c\) gives the crucial improved bound \(w_{v_\beta}\le M-c/2\).

The Bézout products each have log size at most \(D_+H\), with gcd one since no prime divides all of them. A list of length one has product 1 by the empty product convention. Sequential gcd steps allow log coefficient bound \(ND_+H\). Each marked quotient is bounded by its numerator, of log size at most \(WH+L_H+\lambda H\). Each \(w'_\beta\) has log size at most \(DW_+H+\log 2\). Together with the row and divisor bounds this verifies the choice of \(R_+\) before \(K\). Every recorded integer except \(\theta\) has at most \(K w_{a'}+1\le KR_+\) digit positions, using one position for zero. The labels use at most \(F_+\) positions since there are \(m\) coordinates, at most \(N(r+2)\) pattern entries and exactly \(l(2l+1)\) row entries. With a distinct variable per position each digit polynomial has one top monomial with coefficient 1. Therefore the degree of \(m_0\) is unchanged modulo every prime. This will be needed when dividing out \(h_b\) from the ordinary polynomial before producing \(G\).

## AC-09 · Simultaneous jet divisibility, lines 636–700

The prime threshold can exclude the already fixed nonzero integer \(m_0(z_*)\) and the determinant of the chosen rows. It is available for arbitrarily large primes. The polynomial \(f\) and the multipliers may depend on \(p\). In each derivative the individual degrees are still bounded by \((1+\epsilon)AP\) by separate homogeneity with the increments. Substituting \(x_j(Z)\) therefore gives degree at most
\[
 (1+\epsilon)AP\left(K\sum_j w_{x_j}+m\right)
 \le \big(K(D_d-A\delta/4)+2mA\big)P .
\]
The energy bound \(saP\) is taken before substitution by v:ar:witt.

Use \(\Delta_i=M_{\nu i}(x(Z))-g_\nu(Z)^{e_{\nu i}}y'_{\nu i}(Z)\) as a **Witt difference**. It vanishes at each label because the integer equations hold under the integer map. The order of slot \(j\) is at least \(p^j\). Merely subtracting the two raw \(j\)th coordinates would lose this conclusion in the presence of a carry. Truncation to \(\Delta\)-weight through \(P\) therefore preserves more than the required \(P/2\) jets. Dividing the retained expression by \(G_0^{b_\nu P}\) before substitution is polynomial by AC-03. Its degree is at most \(A_1P\), its energy at most \(sA_1P\), and substitution costs at most a factor \((2E+1)KR_+\) in degree and no factor in energy. The base factor becomes \(g_\nu(U)^{b_\nu}\).

Each \(U=Z_0^P\) is constant on these jets since the increment is a \(P\)th power. The imposed Bézout relation consequently holds on every jet. Multiplication by the complementary product and summation give \(f_\alpha\equiv d(U)L_\alpha\) with coefficients \(q_\nu(U)\) costing at most \(KR_+P\) in degree and zero in energy. This argument makes no division by the value of any \(g_\nu\) on a helper.

## AC-10 · Nonvanishing and correction, lines 702–767

If a derivative is nonzero at the target, \(t(U)f_\alpha\) remains nonzero since \(p\nmid m_0(z_*)\). In that branch its degree is at most \((K(D_0-A\delta/4)+2mA)P\). The inequality \(A\delta/4\ge2\omega_0\) with \(K\omega_0\ge2mA\) suffices. The second representative \(m_0(U)L_\alpha\) has the required degree and energy by AC-09 and the definition of \(C\).

Otherwise \(B_{\rm el}(x(U))\) vanishes at the target modulo \(p\). Its formal coefficient vector indexed by \(\mathcal J\) remains nonzero, even if a polynomial happens to represent the zero function on a finite set. The short integer rows still form a basis modulo this \(p\), hence one row \(V\) evaluates nontrivially. The row equations at **every** label yield
\[
 dV-m_0W'\equiv \sum_\alpha d u R_\alpha(x(Z))\, f_\alpha .
\]
Put \(T_\alpha=duR_\alpha(x(Z))\). The total degree bound on each \(T_\alpha\) is \((B_0+1+R_0)KR_+P=C_2KP\), and the energy is at most \(sR_0P\). Splitting monomials as \(A_\alpha+t(U)C_\alpha\) with \(\deg_{\theta_0}A_\alpha<KMP\) preserves both bounds. For the sharper bound on \(A_\alpha\), separate its monomials into three groups of variables.

| Group | Weight bound in the low piece |
|---|---|
| Base slot of \(\theta\) | Strictly less than \(KMP\) by the split. |
| Other slots of \(\theta\) | At most \(sR_0P\) since each unit of weight costs at least as much energy. |
| All digit slots | At most \((B_0+1+R_0)P\). With the slots of \(\theta\) fixed, every \(x_j\) is Witt-linear in digits. The \(d,u\) factors use at most \(B_0+1\) ordinary digit factors before taking \(P\)th powers. |

The sum gives \((KM+E_1)P\), independently of \(K\) in the excess term. Subtracting the low part from \(dV\) and using \(f_\alpha\equiv dL_\alpha\) in the remaining part gives \(m_0(W'+\sum C_\alpha L_\alpha)\) with a plus sign. At the target the subtracted part vanishes while \(dV\ne0\). The first representative has the required degree since \(c/2\ge2\omega_0\), \(A\delta/4\ge2\omega_0\) and \(K\omega_0\ge2mA+E_1+B_0+1\). The second costs at most \((M+B_0R_++C_2+C_1+R_+)KP\) in degree. Both energies are bounded by \(s(A_1+R_0)P\) since sums take maxima and the base-only factors cost zero. These are all within the chosen \(C\).

## AC-11 · Target matrices, lines 769–865

The point-dependent rational \(d_a\) can be chosen from the indicated approximation. The error interval after subtracting \(3\omega_0/8\) is contained in \([D_0-\omega_0/2,D_0-\omega_0/4]\). Neither this choice nor \(D_0\) enters the size of \(Q,n\). We have \(0<d_a<C,\ d_b=C\) and \(\deg m_0\le K D_0+B_0\le K(C-1)\). Thus \(L_\bullet\ge J\). The translated monomials through \(j_0\) span the jet space, and the factors \(h_\bullet\) are units there over \(\mathbf Q\), so both target blocks have full column rank. Their row supports are disjoint by construction.

For \(\rho T>9\), \(j_0=\lfloor\rho T/2\rfloor\ge\rho T/3\). Each ratio \((L_\bullet+i)/(j_0+i)\) is at most \(D_1T/j_0\) since \(L_\bullet\ge j_0\), \(L_\bullet\le D_1T\). Also \(f'\le F_+<T\). These imply both binomial bounds. With \(\sqrt T>4(F_++1)(D_1+1)\), the estimate \(1+F_+(D_1+1+\sqrt T)\le T\) follows immediately. Thus \(\log r_{\rm mat}\le T\) and \(\log(r_{\rm mat}/d_{\rm mat})\le n\) with \(n\) fixed before \(T\).

The row coefficient sum costs at most \((KR_+)^{B_0T}\) before translation. After translation use \(\log(1+x)\le\log^+x+\log2\), \(x\ge0\), and \(\lceil Kd_\bullet T\rceil+J\le(Kd_\bullet+1)T\). At the target the two constant losses together are at most \((B_0KR_++2D_1)/H\le\omega_0/32\). The second block restricted through \(j_0\) contains at least \(T-2J-j_0\ge T-3J\) constant factors \(m_0(z_*)\) in every integer summand. Consequently the normalized log saving, using the first maximum and the second gcd, is at most
\[
 -\omega_0/4+1/K+\omega_0/32+3\rho C
 \le -21\omega_0/128<-\omega_0/8 .
\]
This gives the strict order at infinity as well as the minimum sum. Replacing \(H\) by \(H_{\rm obs}=(C+1)H\) converts the saving to \(\zeta=\omega_0/(8(C+1))\).

## AC-12 · Supply of simulation primes, lines 869–896

Let \(Y=e^{-400X}H_{\rm obs}\). For \(u=\lceil e^{2Y}\rceil\), \(\binom{2u}u\ge2^u\) by multiplying \((u+i)/i\ge2\) for \(1\le i\le u\). A prime contributes at most \(\log(2u)\) by the factorial valuations, so the lower bound on the prime count follows from \(\log(2u)\le3Y\). The elementary inequality \(e^{Y/2}>6Y\) follows already from \(Y^2/8>6Y\) when \(Y>100\). As \(\log 2>1/2\), this gives more than \(e^{3Y/2}\) primes. Among the primes of log size at least \(Y\), at most \(S_+H/Y<e^{400X}\) divide the \(g_\nu\). Removing also at most \(e^Y\) smaller integers leaves more than \(\lceil e^{901X}\rceil\) by \(Y\ge e^{1000X}\) and \(X\ge2\). The upper log size \(3Y\le e^X Y\) and chosen cardinality are strictly within v:ar:obs.

## AC-13 · Simultaneous lifting, lines 898–945

Only \(g_\nu\) must be units at \(\ell\). Lift them successively with residue 1 at the product of previous lifts. The product size in units of \(\log\ell\) then satisfies \(u_{j+1}\le 2u_j+s,\ u_0=0\), giving \(u_N\le(2^N-1)s<G_+\). Lifting each \(x_j\) to a multiple of the product raised to \(2E\) costs at most \(s+2EG_+\). Each quotient is integral and in the required residue class by division by an \(\ell\)-unit. Its size is at most \(X_++2\) since the two marked coefficients cost at most one each by \(2L_H\le Y\).

The complementary products \(P_\nu\) have sizes at most \(B_0G_+\) and gcd one. Writing \(c\cdot P=1\), the update \(q^0+(1-q^0\cdot P)c\) gives an exact solution in the same class, since \(1-q^0\cdot P\equiv0\bmod\ell^s\). The parenthesis costs at most \(s+B_0G_++N\), the added product at most another \(NB_0G_+\), and the final sum at most another one. This verifies the displayed bound including \(b_\nu=0\). Exact row reconstruction costs \(1+s+\max(DX_+,KMs)\). All entries are reconstructed before the last step on digits. A higher digit contribution costs at most \(KR_+s\), and at most \(KR_+\) terms enter the last signed sum. This yields precisely the allowance \(L_+\). The coefficient of the units digit is identically one, even when the new \(\theta\) is zero. No inversion of \(\theta\) occurs. AC-X3 exercises this boundary, including repeated residues of separate divisors.

## AC-14 · Integer simulation columns, lines 947–980

Translation from \(z_\ell\) to \(z_*\) uses the sign \(z_*-z_\ell\). A term of order \(|R|>J\) contributing to a restricted column \(\alpha\) has at least \(J+1-j_0\) powers of this difference. Since \(s\ge2\), \(s(J+1-j_0)\ge\rho T\ge b_{\rm sim}\). The integer identity therefore survives the truncation and subsequent reduction of the translation matrix. It gives **one** helper per prime. Using columns only through \(j_0\) at a helper would typically fail this congruence, as in AC-X2.

At most \(r_{\rm mat}\) summands enter any matrix entry. The two row supports are disjoint. Using \(\log r_{\rm mat}\le T\), the norm bound and \(b_{\rm sim}\le T\) yields exactly the allowance \((D_1(L_++1)+B_0KR_++2)T\log\ell\). The numerical constant also dominates \(L_+\). It is chosen at most \(n\le e^{9X}\) before \(H,\mu\). Thus log sizes are at most \(e^{-390X}H_{\rm obs}\) for the label and \(e^{-390X}TH_{\rm obs}\) for the probe, with room to spare for the required \(e^{-150X}TH_{\rm obs}\).

## AC-15 · Product jets and the common certificate, lines 982–1081

An omitted term of the binomial expansion has index greater than \(jP/2>\rho TP\). The retained degree in the first block is at most \(K(D_0-\omega_0+2\rho C)TP\le Kd_a TP\) since \(2\rho C\le\omega_0/64\). The second degree bound is immediate and both energies are at most \(CTP\). The common constant at the target is a nonzero \(T\)th power.

Removing \(m_0(U)^T\) first in block \(b\) is essential for the ordinary factor. This factor has zero energy. Because degree and energy add on nonzero products over the polynomial ring, restoring the factor separately to each residual monomial still respects the original bounds. Base exponents of the remaining \(m'\) contribute at most \(f_{\rm lab}(P-1)\le TP\). In the two independent increments the identity \(U-Z'=\xi_0^P-u\) allows at most \(J\) factors of either type, so all surviving terms are retained at \(2J\). A Taylor coefficient of order at most \(2J\) uses at most \(2J\) nonconstant factors of the \(T\) restored copies. Thus \(h_b(Z')\) divides the ordinary polynomial itself, even at a helper for which \(h_b(\bar z)=0\). Division preserves the Witt degree and decreases the ordinary degree by exactly the prescribed degree of \(h_b\) on nonzero quotients, by AC-08.

Only at the target is the common product jet inverted. The inverse is the finite geometric series in the nilpotent increment ideal. Translating the retained polynomial representative back to the ambient variables preserves both degree bounds. The entries of \(G\) are polynomials over the prime field of degree at most \((C+2+\rho)TP\le C_*TP\). Every needed ordinary coefficient is present since \(J+Kd_\bullet T-\deg h_\bullet\le L_\bullet\). Multiplication by each integral Taylor block extracts the coefficients of the same product jet in all columns through \(J\). At the target the restricted first block gives the identity. At every helper their difference vanishes, hence so does its product with the fixed integer translation matrix. No local unit at any helper is required. AC-X2 checks this with a zero product jet at one helper.

## AC-16 · Arithmetic order and interface, lines 1083–1138

The dyadic estimate for \(s\), integer \(A\) and the recurrence for \(a_{J'}\) only use \(r,(d_i),W,\delta\). All bounds used after \(\sigma\) and before \(K\) involve no digits, point, height or prime. In particular \(\omega_0=\min(c/4,A\delta/8,1/4)>0\) fixes \(C_*,\rho,\zeta\) before the arithmetic thresholds. The choice \(k=K\) can be increased before \(Q\). Then \(Q\) can dominate \(F_+\), and \(Q^2\mid n\) permits enlarging \(n\) for both matrix and helper estimates and \(4/\rho\). This last lower bound gives \(e^{-10X}\le1/(1+10X)\le\rho/4\).

The first three entries of the final \(H_0\) list with the first three upper bounds on \(\mu\) imply
\[
 (d_++d_+^2)(\mu H+\log2)<\delta H/8,\qquad
 D(\mu H+\log2)+\log l<\sigma H/2 .
\]
The next three bounds give the strict grid comparison, transference and the digit bounds. Those involving \(F_+,\rho,D_1,\omega_0\) give exactly AC-11. Finally \(H>4^{1400X}\) gives \(Y>e^{1000X}\), and \(\mu\le4^{-400X}/4\) gives \(2L_H\le Y/2+2\le Y\). All choices are rational operations, integer powers and terminating finite searches. The real comparisons on a proposed violating example use the arithmetic approximation convention. They do not enter the computation of a floor of an unknown real in the generator for \(D,\mu,H_0\).

| Requirement of v:ar:obs | Verified input |
|---|---|
| Parameters and dimensions | \(s\ge2\), rational \(C_*=C+4,\rho=\omega_0/(128(C+1)),\zeta=\omega_0/(8(C+1))\), \(H_{\rm obs}=T\), \(f=f_{\rm lab}\), \(r=r_{\rm mat},d=d_{\rm mat}\), and AC-11, 16. |
| Ordered probes and an integral target | AC-08 gives \(\|z_*\|_\infty\le\theta\le e^{2H_{\rm obs}/K}\). AC-11 gives the rank, order, maximum and saving via v:ar:minimum. |
| Simulation data fixed before \(p\) | AC-12–14 give the distinct primes, cardinality, both congruences, sizes and the single integral probe per prime. The label equations are exact by AC-13. |
| Same \(G\) at the target and every helper | AC-09, 10 and 15 with only finitely many exclusions of \(p\), since the target and determinant of the rows were fixed beforehand. For every proposed lower cutoff a prime divisor of a sufficiently large factorial plus one exceeds it. |

All parameters may be internal integers of the arithmetic argument. No assertion of uniformity has been extracted from a family of fixed-\(s\) derivations. The elimination proof uses induction on \(s\) with polynomial data represented by coefficient lists. The prime count, grid estimate, finite matrix operations and quotient calculations all admit number induction.

## Findings and suggested clarifications

| ID | Test or concern | Disposition at the reviewed hash |
|---|---|---|
| AC-F1 | Lemma v:co:aux says to choose \(s\) and \(A\) without explicitly repeating the word “integer” on line 68. The energy cutoff and the recurrence require an integral choice. | The conditions on \(A\) are only lower bounds. Take the ceiling of their maximum including \(1/\epsilon\), giving the required integral choice. The theorem is supported as written. For editorial clarity the sentence can say “choose integers \(s\ge2\) and then \(A\ge1\)”. |
| AC-F2 | Could the capped probability atom or the inverse change of basis invalidate the weighted count? | The endpoint lies outside every relevant positive-slot list. AC-02 checks the strict comparison. AC-05 establishes the inverse over the polynomial coefficient ring, with simultaneous weight bounds. AC-X1 rejects the wrong carry and truncation. |
| AC-F3 | Is nonvanishing lost in the second branch, or can positive slots of the digit base absorb the degree saving? | AC-10 proves the pairing over the chosen prime field and the independent bounds on the three variable groups. Only the low part is subtracted, and all its target derivatives vanish. The repaired representative keeps \(dV\ne0\). |
| AC-F4 | Can one simply reduce all recorded entries modulo a simulation prime? Must \(\theta\) or \(h_b\) be a unit there? | Direct reduction can break the Bézout equation and the row identities. AC-13 and AC-X3 require only the \(g_\nu\) to be units. AC-15 and AC-X2 show that division by \(h_b\) is polynomial and the inverse jet belongs only at the target. |
| AC-F5 | Are the additional Taylor columns, the degree \(2J\), and a simultaneous certificate needed? | AC-14–15 explain the role of each. In AC-X2 deleting columns and lowering the cutoff give explicit failures. The same formal coefficient array there is evaluated at all labels. |

These findings concern the proof as supplied and possible incorrect simplifications. No numerical or mathematical repair was required at the stated scope. The review does not evaluate the later use of the marked-line theorem in the Jacobian or geometric arguments.

## Diagnostic examples and reproduction

[Program](contact_checks.py) · [Recorded output](contact_checks.txt) · [File hashes](sources.sha256)

All three computations use exact integer operations and finite polynomial dictionaries. They are diagnostic examples, with deliberately small parameters that do not purport to satisfy the global obstruction thresholds. The universal assertions above do not depend on a computation.

* **AC-X1.** In the lowering step from length three, take one shorter two-slot vector, with \(p=2,3,5\). The matrices express all translated monomials with both exponents below \(p\) in the individual-power quotient. The program constructs the full polynomial matrix and its inverse, multiplies in both orders and checks the exact coefficient weights. Omitting the carry gives a wrong inverse. Replacing individual cutoffs by a total-degree cutoff below \(p\) loses the \((p-1,p-1)\) basis element.
* **AC-X2.** Take \(s=2,\ p=P=13,\ T=12,\ \rho=1/5,\ J=2,\ j_0=1,\ m_0(U)=U\), and the integer target 1. Use \(F_b=U(1+Z_1)\), \(F_a=F_b+(Z_0^p-Z_0)^7\). They agree through weight \(P/2\) at every integer label, yet are distinct formal polynomials. The test constructs the amplified pair, separates the base powers, divides the ordinary factor, inverts the target product jet and translates the inverse back using the length-two Witt law. It then constructs both rows of one **formal** coefficient matrix before evaluating them at six helpers \(1+\ell^2\) for \(\ell=2,3,5,7,11,17\). At the label 26 the ordinary factor is a nonunit and the common product jet vanishes. All 24 entries of the six helper products vanish as jets. The integer translation is checked at precision \(\ell^4\). Using a sum in place of a difference fails in 15 helper entries. Dropping the extra columns fails 922 tested integer congruences counting repeated row occurrences. Removing the last retained order \(2J\) fails the target product-jet identity.
* **AC-X3.** Four coprime initial divisors in each case, including one exponent zero, yield two lines of marked quotients. The program lifts the full set of divisor, coordinate, quotient, Bézout and sample row equations. It verifies all digit residues, exact new values and elementary size bounds. In two examples the digit base reduces to zero and three different divisors have the same residue. In the third all four divisors lift to one. Naive residue choices fail the gcd or the exact Bézout requirement on the test list.

From this directory, with Python 3.9.6 and no extra packages, the following commands check the hashes and regenerate the diagnostic result.

```sh
LC_ALL=C shasum -a 256 -c sources.sha256
python3 -I -B contact_checks.py | cmp - contact_checks.txt
```

The two first examples also gave the same outputs in an initial run before repeated evaluations of the same translated monomial were cached.
