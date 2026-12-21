# Review of the trace-zero bridge and the Taylor growth criteria

I checked the mathematical implications in `working/elkies.tex` and `teams/04/proof.tex`. I found no invalid implication in the bridge, `b04:integer` or `b04:triangle`. The main edition should make the coefficient separation precision explicit, distinguish the two central tests, and state exactly which local factors identify the split integral. Below I also give a finite proof that a sufficiently long single passing Fricke grid already implies the integer bounds for any prescribed indices, even if the grid data vary with the requested indices.

This is a mathematical review. It checks the interfaces with the algebra, lattice and reduction theorems, without independently reproving their internal arguments. Line numbers are local to the original manuscript directory. I used the following SHA-256 values.

| File | SHA-256 |
| --- | --- |
| `working/elkies.tex` | `7ab81ea9718cfda64232eef7bd31f0cff7152f6896bc020bdac0d21ce045da01` |
| `teams/03/elkies-series.tex` | `b6e4cc76d673b5add230b5030e4a049b2e404adbec708ea7e22803786249f076` |
| `teams/03/proof.tex` | `702dd6bb502dac4702c245b5e3a3fab3b23ca01fb12dd321b525f0996f4c9d66` |
| `teams/04/proof.tex` | `389f62531079172211d3986f2d86652a320b186e72a2cd19a6cbdced79249ff8` |
| `rank.tex` | `33437e01115c5b6f81786e65a67433ca1b64ab059ff4c67d4d86c719ce9594be` |

## Trace-zero bridge

### Auxiliary prime, lines 29–81

At the last disagreeing index \(j\) the separation is at least
\(2W^j(\sqrt2-\sqrt{B_0}/(W-1))>5/2\) for \(W=4B_0,\ B_0\ge5\).
Rounding the roots, then the sum, loses less than \(1+1/(4(W-1))\).
Thus \(v/M=h-1/M\) lies strictly between the top two signed sums. This proves the negative sign of \(U\) even if the top sum is extremely close to an integer. Independent sign changes in the polynomial ring prove integrality. Neither linear independence of radicals nor an assertion about the degree of the splitting field in characteristic zero is required. The displayed discriminant and norm bounds follow already from \(|\theta_\sigma|<W^{s+1}\).

Since \(d\) is even, \(-U\equiv-1\bmod M\). A prime divisor \(\ell\equiv3\bmod4\) is coprime to \(M\), so the linear root from \(v/M\) is legitimate and the entire reduction is separable. For clarity construct the quadratic field by taking a nonsquare \(a\) by finite search and adjoining \(Z^2=a\). The nonzero squares form a subgroup of index two by counting opposite pairs. Every nonsquare is \(a\) times a square, so every \(p_i\) has a square root in this one field. Frobenius changes a fixed set of signs, and fixation of one of the distinct sums forces that set to be empty. The fixed elements are exactly the prime field, by counting roots of \(X^\ell-X\). All searches have the bounds claimed.

### Laurent series, lines 99–171

The hypotheses match `teams/29/elkies-algebra.tex` 24–41 and `teams/02/elkies-lattice.tex` 11–21. Use rational \(\tau=i\ell m\), \(\zeta=\exp(2\pi i/\ell)\), \(t=\exp(-2\pi m)\), \(q=t^\ell\). There is no arbitrary complex inverse selection. The expansion in `belks:qdisc` applies even to the heights \(m\ge1\). For the small-radius norm argument only sufficiently large \(m\) are used.

**Suggested insertion after line 133.** Write \(A(z)=zJ(z)\). The right side of `belk:prod` multiplied by \(t^{2\ell^2}\) is

\[
 \left(A(t^{\ell^2})-t^{\ell^2-\ell}A(t^\ell)\right)
 \prod_{a=0}^{\ell-1}
 \left(A(t^\ell)-t^{\ell-1}\zeta^{-a}A(\zeta^a t)\right).
\]

Every factor has constant one. This proves the leading sign and exponent and explains the cutoff \(2\ell^2\) through the constant Laurent term. At \(r=1/2000\) each factor costs at most \(72\) in absolute coefficient norm since `belks:qdisc` gives \(C=36\) already at \(1/160\). Extra shifts by nonnegative powers cost at most one.

For the determinant equality, the evaluation matrix \((\zeta^{ij})\) has inverse \((\zeta^{-ij}/\ell)\) by the finite geometric sums. For \(0<a<\ell\), `belks:trig` gives \(|1-\zeta^a|\ge2/\ell\) after choosing the centered residue. This also justifies cancellation in the rotation argument that eliminates all nonmultiples of \(\ell\). Equivalently, in the integral determinant every selected permutation has total column index equal to total row index, forcing the net shift to vanish modulo \(\ell\). These arguments operate on finite Laurent polynomials. For each requested coefficient one may shift as displayed and truncate the power series at the requested shifted degree.

**Precision at lines 135–155.** For the cleared shifted difference the bound \(L\) in the draft follows from this factorization. If \(w\le v\) is the first nonzero integer coefficient, choose

\[
 m=\operatorname{len}\!\left(1+\left\lceil 2(L+1)r^{-v-1}\right\rceil\right).
\]

The tail is at most \(Lt^{w+1}r^{-w-1}<t^w/2\). The discrepancy is therefore at least \(t^w/2\), without an inverse of a small unknown number. The coarse bounds in `belks:trig` give \(2^{-16m}<t<2^{-m}\), so absolute precision \(16mv+3\) on the cleared shifted expression suffices. This confirms the revised exponent at line 155. Backward error propagation for the finite tables is given in `teams/02/elkies-lattice.tex` 418–431. The coefficient argument uses a first discrepancy in a bounded *integer* list. It never tests equality of a general real name.

The triangular recovery of the coefficients of \(\mathcal D_\ell\) from \(q^{-2\ell}\) through \(q^0\) works over the integers because \(A(0)=1\). In reduction at \(\ell\) use the basis \(1,T-1,\ldots,(T-1)^{\ell-1}\). Multiplication is triangular with constant diagonal \(J(q)-J(t)\). Its determinant is \(J(q)^\ell-J(q)\), and the signed first factor reduces to \(J(q^\ell)-J(q)\), the same expression. The identity holds for every coefficient by finite stabilization. The leading Laurent term makes polynomial substitution injective over \(\mathbb F_\ell\).

### Sign, lines 173–227

The integer factor search works even for repeated factors. There are at least \(d+1\) nonroots in the proposed list for a polynomial of degree \(d\). Divisor values at those inputs are nonzero and bounded by the corresponding absolute values of the input polynomial. Monicity of \(P,R\) survives reduction, so \(\bar P\bar R^2\) a nonzero square implies \(\bar P\) square by factor parity and its leading coefficient. This also handles common factors of the two reductions.

On \(iy\) the unpaired heights are \(\ell y,\ell/y\), with positive real \(q\). On \(1/2+iy\) the finite-index pairing is \(a\mapsto-1-a\) with one fixed index. Translation of \(\ell\tau\) by an integer and the determinant-one map \(z\mapsto(z-1)/(2z-1)\) for the fixed index give heights \(\ell y,\ell/(4y)\) with negative real \(q\). All four exceed \(H+3\) for the intervals of `belks:interval` under the stated lower bound on \(\ell\). In each case the two real factors have the same strict sign, all conjugate pairs contribute nonnegative squared moduli, and the outside minus sign gives \(\mathcal D_\ell(j(\tau))\le0\). No separation from a zero of a conjugate pair is needed. Given a positive rational value \(\mathcal D_\ell(X)\) with polynomial Lipschitz bound \(K\), take \(b\) with \(2^{-b}(1+K)<\mathcal D_\ell(X)\) to obtain the contradiction. All choices have explicit rational margins.

At line 226 one can write \(n=\operatorname{ord}_X R\). Then \(m=2n+\operatorname{ord}_X P\), with the latter order either zero or one by squarefreeness. The two rational perturbations force even \(m\) and negative leading coefficient, so \(c=P(X)([z^n]R(X+z))^2<0\). This covers \(R(X)=0\) and \(m=0\).

### Reduction and prime selection, lines 231–293

For \(A=0\) the prime congruent to \(2\bmod3\) is available because \(N_0!-1\equiv-1\bmod3\). For \(B=0\) the same reasoning works modulo four. The generic construction ensures \(p>B_0\ge N_0\), \(p>|a|,b\), and \(p>|a-1728b|\). These integers in the last exclusions are nonzero in the generic case. Hence the model is smooth and the reduction of \(a/b\) avoids both special values. The construction requires squarefreeness of the polynomial \(P\) over \(\mathbb Q\) and allows repeated prime factors in \(V\). If \(\ell\nmid V\), the nonsquare character selects a prime with negative symbol, excluding all small primes. The floor-sum proof of reciprocity counts the rectangle without lattice points on its separating diagonal, since the odd primes are distinct. Thus \((-\ell/p)=(p/\ell)\) for \(\ell\equiv3\bmod4\).

A monic irreducible factor \(g\mid P\) with \(\bar g(a/b)=0\) gives the homomorphism \(\mathbb Z[\alpha]\to\mathbb F_p\) by \(\alpha\mapsto a/b\). Characteristic-zero separability gives odd multiplicity of \(\alpha\) in the diagonal even if different factors coincide after reduction. An explicit curve for `belka:main` is \(y^2=x^3+3kx+2k\) with \(k=\alpha/(1728-\alpha)\). Its invariant is \(\alpha\). Section `teams/13/extension.tex` 19–36 explicitly accepts the minimal-polynomial test and both \(p=\ell\) and \((-\ell/p)=-1\). The first branch must be retained. In the ordinary reduction contradiction a scalar action on a cyclic group of order \(p^2\) would give \(x^2\equiv-p\bmod p^2\), impossible since \(p\mid x\). A test only on \(p\)-torsion would lose this branch.

## Independent review of the Taylor growth arguments

### Input bounds and analytic comparison

I checked `teams/04/proof.tex` 15–448, 449–813 and 817–1107 in addition to the two last theorems. The beta polynomial inverse and its radius norm are compatible, with \(R=r+4\) and bound \(R e^{3R+3R^2/4}\). The kernel comparison costs \(1/B\) at radius \(1/2\). Clipping *before* estimating the large norm costs at most another \(1/B\) there. At radius \(r\) the dyadic exponent is \(j(r-2)-\lfloor j^2/8\rfloor\), so completing the square gives the claimed \(2^{33+r+2(r-2)^2}D^{3r-5}\). In particular the strong bound is a sum over a whole prefix and can be used at radius six in `b03:first`. At radius eight the original finite coefficient estimate uses \(2^{k+1}M_r/B=2^{-b-5}\) in addition to the direct logarithm and truncation error. The finite grid leaves enough slack in the scalar approximation, mesh, Fourier tail and rounding errors. The four-node estimate and the signed Abel variant also give the displayed sublinear bound. The all-zero artificial traces obstruction is consistent with the distinction between the local trace bound and continuation.

The bounds \(1/D\le c^2\le64,\ |u_p|,|v_p|\le p\) suffice for these growth arguments. They alone do not supply central units. For example \(u_p=p,\ v_p=0\) satisfies the parameter bounds and gives \(Q_p(1/p)=0\). The stronger alternatives in `teams/03/proof.tex` 415–427 hold for actual minimal local data, including primes of good reduction omitted because of a nonminimal displayed equation. For these alternatives \(Q_p(Y)\ge1/p\) on \(0\le Y\le1/p\), by comparing with \(1-pY+pY^2\) or \(1-Y\). This gives a uniform gap also along the real path \(1\le s\le4\).

The extraction of one full datum in `b04:uniform` uses the bounded list of prescribed scales and local choices exactly as stated. A coded list of strict failure witnesses for all candidates follows by \(\Sigma_1\) induction. The free grid \(c_*\) with changing denominator does not itself give that list. The finite calculation below avoids that issue for the two integer bounds.

### Repeated sums, lines 1109–1314

The recurrence gives \(|R_h(n)|\le n^{h+2}\). For finite cutoffs, the first-difference identity has the precise endpoint

\[
 (1-q)\sum_{j=1}^N R_{h+1}(j)q^j
 =\sum_{j=1}^N R_h(j)q^j-R_{h+1}(N)q^{N+1}.
\]

It is safe to add this line at 1147. The last term is bounded by \((h+4)!t^{h+4}/N\) from the degree-\((h+4)\) exponential bound. The same bound controls the tail of the order-\(h\) series by comparison with \(\sum_{j>N}j^{-2}\). Thus the passage to the identity of names is uniform in \(h\). For \(N=4B(h+4)!T^{h+4}\) the first tail costs \(1/(4B)\), and the truncation at \(X\) costs \(24T^4/X\). Each compares to the full sum independently.

At \(q=e^{-1/t}\), the main term carries \(t^{r+1-h}=t^{3-r}\) and factor \(8^{2r-1}2^{r+1}(r!)^2=2^{7r-2}(r!)^2\). Multiplication by \(t^{r-5}\) leaves \(t^{-2}\), giving \(D^{-3}\) after integration from \(D^3\). This matches `b04:twonorm` and all shorter requests by monotonicity. For \(r=8\), \(h=14\) gives precisely \(\binom{n-j+13}{13}\) and \(D^{22}\).

For the converse, multiplication by \(V=(1-z)^{-1}\) in the truncated algebra is the prefix-sum matrix. The derivative of \(e^a\|e^{-aV}\|_2^2\) is indeed \(-e^a(\sum y_i)^2\). The finite exponential of the nilpotent part justifies differentiation and a compact rational derivative estimate, uniformly in the truncation length. The choice \(2W\eta\ge K^2+1\) implies \(|1-u/W|\le1-1/(2W^2)\le\rho^2\). The Fourier tails of both series together are bounded by \(M_0/N\) at \(\rho=1-1/(4W^2)\). One first cuts off the Fourier index before evaluating the exponential of the reciprocal. The large norm of that one exponential is then harmless. Equality of the initial coefficient segment is a \(\Pi_1\) induction assertion. The real inputs \(z\to0\) are dyadics with known inverse bounds.

In the arc calculation \(u=dw/c\) has real part at least \(1/(8n)\) and modulus at most \(7D^3\). The transformed sum costs \(2r!D^{3r-2}n^r|w|^{2r-2}\), since \(\sum|q_d|d^{r-2}\le D^{2r-1}\) and \(c^{2-2r}\le D^{r-1}\). On the positive arc square the separate estimates \(1/n\le2(1-a)\) and \(|\theta|\le2|1-U|\), and use \(a\ge1/4\). They give \(|w|\le4|1-aU|\). On the negative arc \(|w|\le7,\ |1+aU|\ge1\). Both have \(|1-q|\ge1/(2n)\). The primitive in lines 1300–1305 and total mass at least two justify orthogonality for all integer indices. Extraction costs \(a^{-n}=e<4\), leaving \(2e8^h<8^{h+1}\). No implicit inverse of an arbitrarily small unnamed quantity occurs.

### Triangular sums, lines 1316–1414

The input is exactly \(|R_2(n)|\le2^{10}D^6 n^{9/5}\). At \(q=1-1/v\) the moment estimate costs \(3v^{14/5}\) and multiplication by \((1-q)^2\) gives the exponent \(4/5\). The Abel tail \(128/v\) fits in the stated \(C=2^{12}D^6\).

The reverse argument handles the extreme local case \(|a_p|=p\) by the signed recurrence \(b_{j+1}=p(b_j-b_{j-1})\), preserving \(2b_j\le b_{j+1}\le p b_j\) for \(p\ge5\). The excluded local sums satisfy \(S_e\le1+(p^{-1}+p^{-3})S_e\), hence \(S_e\le8/3\le p^2\) also at \(p=2\). Factoring the indices into excluded and coprime parts gives \(|F(z)|\le D^2(c\Re z)^{-2}\). In the transformed sum the \(d^2\) cancels, leaving \(D^2\sum |q_d|c^{-2}\le D^6\). This proves the claimed bound on the two arcs.

For explicit quadrature control, \(|f|,|f_N|\le n^2\) by the first geometric moment, so the error in \(|f|^2\) is at most \(2n^2\cdot24n^4/N\) using `b04:sumgen` at \(h=0\). Finite orthogonality therefore gives the stated \(16n^3\) bound. For \(L=\lfloor n^{1/5}\rfloor\), \(\delta=1/L\) lies between \(n^{-1/5}\) and \(2n^{-1/5}\), including \(n=1\). The positive tip has mass at most \(\delta\), and its cost is at most \(128D^6n^{9/5}\). The remaining fourth inverse moment is at most \(1+16(\delta^{-3}-1)/3\le7n^{3/5}\). The other contribution is at most \(\sqrt{112}n^{9/5}\le12n^{9/5}\) by Cauchy–Schwarz. Thus \(e(128D^6+12)\le2^{10}D^6\). The fifth power gives exactly the proposed integer inequality.

## Additional finite consequence of a passing Fricke grid

Here is a way to remove the fixed-candidate requirement **for the integer bounds**. For each \(n\ge1\) and \(r\ge4\) there is a primitive recursive \(J=J(D,n,r)\) such that the unrestricted finite test \(\mathcal F(E,J)\) of `b04:sample` implies both `b04:riesz` at \((r,n)\) and `b04:tri` at \(n\). Thus all the grids imply both families even when the choices of sign, scale and local coefficients vary with \(J\).

Use \(h=2r-2\), \(\eta=1/(8n)\), \(K=7D^3\). In the notation of `b04:complex` choose \(W\ge2\) integral with \(2W\eta\ge K^2+1\), and retain \(\rho,M_0\) from lines 1211–1229. Here \(W\) is the center of the analytic disc and is independent of the rounding denominator in `b04:sample`. Put
\[
 \xi=\frac{1}{4D^3(2n)^h}.
\]
Choose \(k\ge1\) with \(M_0\rho^k\le\xi/3\), for instance \(4W^2\operatorname{len}(1+\lceil 3M_0/\xi\rceil)\). Choose a dyadic \(0<x\le1/(2k)\) so small that
\[
 k\,2^{k-1} M_0(k/\rho)^k x\le\xi/3,\qquad B_x=k(2/x)^{k-1}.
\]
Choose \(J\) with \(V_J\ge W,\ P_J\ge6B_x/\xi\). The binary length of \(1+\lceil\max(W,6B_x/\xi)\rceil\) suffices since \(V_J,P_J\ge2^J\). These choices precede the candidate.

Extend a passing candidate's coefficients by the local recurrences, which agree with its whole supplied prefix by convolution uniqueness. Keep its exact rational \(c_*\). Lines 528 and 570 give the full Fricke residual at most \(2/P_J\) on \([1,V_J]\). Form \(D_0(z)=L(z)-H(z)\) as in `b04:complex` for this candidate. The norm bound \(M_0\) there uses only coefficient growth and the scale bounds. At \(z_i=ix,\ 0\le i<k\), the real argument \(u_i=W(1-z_i)\) lies in \([1,W]\). Therefore \(|D_0(z_i)|\le 2/P_J\), using the residual times \(u_i^{-2}\). The polynomial of its first \(k\) coefficients has values there of modulus at most \(2/P_J+M_0(kx/\rho)^k\). On \(|z|\le1\) each Lagrange weight has modulus at most \((2/x)^{k-1}\), by the node spacings. On \(|z|\le\rho^2\), adding the Taylor tail gives
\[
 |D_0(z)|\le B_x(2/P_J+M_0(kx/\rho)^k)+M_0\rho^k\le\xi .
\]
All estimates apply to the same candidate through the whole pair of arcs.

For \(u=dw/c_*\) in the extraction above we have \(|1-u/W|\le\rho^2\). The approximate transformation costs at most \(D^3\xi\) for \(f(q)\) and at most \(D^3(2n)^h\xi\) after dividing by either \((1-q)^h\) or \((1-q)^2\). Extracting the coefficient costs a further factor \(e<4\). This adds less than one to the final real bound for either integer sum. In the triangular proof keep the exact \(L^2\) estimate on the complementary arcs and include the transformation error only on the tip. The slack in \(2e<8\) and \(e(128D^6+12)<2^{10}D^6\) absorbs one in both estimates. For instance \(e<3\) suffices. This proof uses finite interpolation followed by the same uniform norm estimates and finite quadratures. It gives no exact sign or conductor shared by different grids.

## Applicability to the two rank inequalities

The source `rank.tex` 246–263 uses vanishing through \(m-1\) of the **full** Taylor coefficients. Its lines 280–300 and 61786–61806 specify the Euler factors, completion and split derivatives. In the arithmetic draft, `rank-arithmetic.tex` 71–97 and 384–405, put \(A(m)=\exists w\,\mathsf P(E,m,w)\) and \(B(m)=\exists j<m\,\exists t\,\mathsf V(E,j,t)\). With the empty tuple, prefix restriction and one witness below \(J\), `b01:logic` gives
\[
 \mathsf U\ \longleftrightarrow\ \forall m\,(A(m)\Rightarrow\neg B(m)),
 \qquad
 \mathsf W\ \longleftrightarrow\ \forall m\,(\neg B(m)\Rightarrow A(m)).
\]
The proof uses \(\Sigma_1\) minimization of the witnessed index over all precisions. For the original test `b01:seed` already gives a witness at the draft bound by finite arithmetic. The analytic interpretation requires additional input.

* **Original predicate.** `b04:integer` for all \(n\) at \(r=8\) supplies \(\mathsf G_8\) and hence `b03:cert`. For the draft's full \(\mathsf G\) over every \(r\), use the repeated-sum conditions for all \(r\), all decay grids, or full Fricke data. Checking a bounded range of integers at radius eight establishes only the coefficient requests within its proved finite range.
* **Triangular criterion.** `b04:triangle` yields `b04:weak` with \(d=5,\ C=2^{12}D^6,\ \rho=31/10\). Use its longer \(\widetilde{\mathsf V}\) and its own \(J\) in *both* rank statements. Under the additional \(\mathsf G_8\), conversion of a success to the other predicate at the **same index** costs just \(t\mapsto t+1\). Indeed the errors at precision \(t\) are bounded by \(2^{-t}/4\) and \(2^{-t}/8\). The two \(J\)'s can differ because each exceeds the common least witnessed index.
* **Why the distinction matters.** A radius-\(31/10\) norm alone cannot justify the unmodified cutoff. For example take \(K=\operatorname{len}(2^{576}D^{19})+5\) and the polynomial \(B(Z)=1-(-Z/3)^K\). It has \(B(-3)=0\) but its strict prefix of length \(K\) takes value one there and passes the original threshold at \(t=1\). Its norm is \(1+(31/30)^K<M'\) at the triangular parameters since \((31/30)^{20}<2\). This is a test of the norm argument only. It makes no claim about realization by a curve.
* **Full series and split integral.** Supply the genuine omitted factors and convolution identity. Then \(L=Q^{-1}d\) and \(\widehat H=A L\) have the same vanishing prefixes as \(d\). To identify the particular split formula \(H\), supply \(A_4B_4=Q_4H_4\) and the true scale \(c=2\pi/\sqrt N\). `b04:mellin` proves this identity from full rational Fricke data. `b05:main` part 1 supplies the required local alternatives, scale and identity on success of its finite modularity test. Its parts 2–3 distinguish ordinary existence, fixed standard instances and the indicated twist families from a uniform arithmetic proof of success. The implication \(H_j\ne0\Leftrightarrow d_j\ne0\) at an arbitrary index does not follow from multiplication by a unit. A success gives some success at an index \(\le j\) in the other family. Restrict a matched tuple to that prefix, or an excluded tuple to one more than that prefix. At the first witnessed index the leading-term identities apply directly.

For the weaker radius the transfer can be made quantitative without assuming \(\mathsf G_8\). Use the constants of `teams/03/proof.tex` 447–466 and 549–628, writing \(C_{\rm tr}\) for its transfer constant. Replace \(R\) by \(R'=\max(R,4d)\), use final radius \(1/R'\), and translate first to \(1/(4d)\). The input majorant is \(M'\) at \(\rho=3+1/(2d)\), and \(A_4,Q_4,H_4\) have their stated bounds at \(7/2\ge\rho\). The ratio \((3+1/(4d))/\rho=1-1/(12d+2)\) controls all translated tails. For the finite residual variant take
\[
 p=t+\operatorname{len}((R')^j j! C_{\rm tr})+4,\quad
 T'=aM'+q b_H,\quad
 K'=(12d+2)(\operatorname{len}(T')+p+2).
\]
With the residual bound \(2^{-2K'-p-2}\) on \(k<K'\), the translated prefix costs at most \(4^{K'}2^{-2K'-p-2}\), and the rest at most \(T'2^{-K'/(12d+2)}\). The same finite inverse estimates and success transfer follow. For \(d\) as an integer parameter here, distinguish it from the series \(d(X)\). The local inverse transfer to the full germ uses no split residual. Identification with the split derivative requires the additional identity just described.

### Remaining mathematical inputs

For the trace-zero prime at `rank.tex` 1148–1177, 43068–43094, after fixing the exceptional set \(S\) and an upper integer bound \(L_0\ge L>0\), take \(N\ge\max(S\cup\{5,4^{20L_0}\})\). Then \(P>N\) has \(\log P>20L\), since \(e<4\). The prime can be chosen after the other fixed data and before the finite layout. Uniformity of the score estimates over such layouts is a separate requirement. In particular the common laws, score lower bound and summed clipping/averaging estimate at lines 1288–1328 and 1645–1664 still need arithmetic replacements to derive \(\mathsf U\) by this route.

For \(\mathsf W\) the zero-order case uses the empty tuple. For positive order the input of lines 43692–43752 is the common restriction system and kernel excess controlled by that order, including the \(C_E b^2/L\) error. The passage to independent directions, simultaneous returns, and thresholds at 61602–61610 must still be obtained uniformly before extracting points. Neither the calibration nor the trace-zero selection produces these hypotheses. The rank implications at 246–263 and the search at 61819–61824 must not be used circularly. Finiteness of the Tate–Shafarevich group enters a later application, as distinguished in lines 843–849 and 61701–61718.

## Independent finite checks

I ran small exact integer and rational calculations in memory. For \(\ell=5,7,11,13\) I formed \(A=E_4^3/(\Delta/q)\) from divisor sums. For the norm product I used Newton identities on \(C=T^{-1}A(Tt)\) with
\[
 \operatorname{tr}(C^k)=\ell\sum_{n\equiv k\bmod\ell}[t^n]A(t)^k\,t^n.
\]
Every division in the Newton recurrence was exact. I formed the normalized product above, checked support on multiples of \(\ell\), removed the descending monomials \(q^{2\ell-i}A(q)^i\), and checked the six additional coefficients through \(q^6\). All residuals vanished. The degrees were \(2\ell\), all leading coefficients one, and the only nonzero residues were \(1,-2,1\) at \(2,\ell+1,2\ell\). The maximum coefficient bit lengths were respectively 157, 222, 421 and 497. These primes test the formal product and congruence. They are below the sign proposition's range.

The finite first-difference endpoint was checked for \(1\le N\le40,\ 0\le h\le23\), \(q=9/10\) and \(a_j=-j\) for \(j\equiv1\bmod3\), \(a_j=j\) otherwise. All 960 comparisons passed. I checked the prefactor equality and \(2^{7r-2}(r!)^2\le2^{2(r+4)^2}\) for \(4\le r\le500\), the eleven-term upper bound for \(\pi\), \((11/4)^{13}<2^{20}\), and \((31/30)^{20}<2\) by exact arithmetic. These supplement the uniform arguments above.
