# Notes on the two arithmetic rank comparisons

These notes use the notation of EQ, revision 14. The upper implication is U and the point-producing implication is W. Their common input is the original arithmetic system. The point-producing implication uses the witness at the least successful order. The upper implication can start at any successful order.

## Two uses of strictness

For a relation \(\mathcal R_j\subset S_j\oplus T_j\) put \(A_j=\mathcal R_j\cap S_j\), \(I_j=\operatorname{pr}_{T_j}\mathcal R_j\). With \(C_p\) the upper degree envelope at symmetric rank penalty \(p\), the number
\[
 J_j(p)=C_p^{S_j}(A_j)+C_p^{T_j}(I_j)-d(\mathcal R_j)
\]
bounds the nonnegative sum of the two price errors. This follows from supermodularity with the source axis. Suppose the source and target are admissible, the graph recovers and the limiting map is strict. Then
\[
 \inf_p\lim_j J_j(p)=d(\ker b)+d(\operatorname{im}b)-d(S)=0.
\]
Thus both degrees recover. The fixed-price limit precedes the infimum. An index-dependent approximation to the infimum alone would leave open the possibility of an upward jump. The example in EQ 27.5 exhibits this failure for vanishing generic rank error.

For U make this comparison twice.

1. On the original coefficient apply the split calculation of EQ 27.12–13, including the physical comparison to the actual Taylor quotient. This gives the centered degree for every numerical selector. It precedes the second displacement and the slot induction.
2. On the receiving product induce the full vertical image preimage of the first arrow of each pure pencil. The two losses are multiplied separately by the moment \(M_D\). Tensor with the unchanged external factors. The strict split extension then applies on the receiving limit. The proof in [repairs.tex](repairs.tex) gives this second comparison and the even sums explicitly.

For W the old sign calculation has a further check. At fixed rational substitution the unrestricted generator word has the two opposite matrices through \(-D,0,D\), where \(D=4x^2+4y^2\). The two-arrow inequality bounds the upper price excess at zero by \(2P_{F(-D)}(p)+2H_{F(D)}(p)\). Only these split neighbors need uniform tail control in the last passage. At the earlier relation passage the graph argument is used before taking a kernel, as in EQ 27.11. The preceding negative vertex belongs to the completed word. It does not introduce a negative tape.

## Signs, positions and units

The point is divided by \(d_0\) in each row. With \(H_i=\widehat h(Q_i)\), set \(h_i=H_i/d_0^2\). The physical label is \([k]Q_i\), whereas the ordinary external point is \(Q_i\). The identity
\[
 (A_0+u/d_0^2)k^{-2}\widehat h([k]Q_i)-A_0 H_i=u h_i
\]
explains both the order of normalization and why only the vertical term acquires a frequency multiplier. A pole at the origin and a pole translated with the jet give different degrees. The centered argument uses \(z-[k]Q_i\) and the pole divisor \(N[[k]Q_i]\). In origin coordinates the section is read at \(x_0+[k]Q_i\). The uncentered divisor \(N[O]\) contributes the additional \(CH_i\) per jet rank.

For an imaginary coordinate \(e_\alpha\), the chosen ordered offset is \(8a^2+8b^2+\tau[b,\mu]\). Use \(-2(x-\varepsilon\tau a)^2\) there. Changing \(\tau\) changes both bracket signs. Keeping the two contributions together gives the odd term \(-8\varepsilon h_i\operatorname{Re}(e_\alpha z_q)\). The real row uses \(-2(x+\varepsilon\mu)^2\) and the coefficient \(-4\varepsilon h_i\). This distinguishes the two signs on a fixed profile from the independent sign of an imposed station.

For \(m=\int_D1\), \(M=\int_D R\), the ordered even coefficient at one offset is
\[
 28d(D,w)-64h_i M+2m(d_\tau(0)-2d'_\tau(0)).
\]
The derivative refers to the \(a^2\) increment. The horizontal sum of the parenthesized terms is \(-2h_i\). In particular the ordered sum over the two values of \(\varepsilon\) has coefficient \(-4h_i m\), and the recovered single unsigned part has coefficient \(-2h_i m\). Interchanging mass and moment changes even the pure terms.

## Numerical representatives of the old rows

The following refinements preserve the constants in EQ 2 and 6.

* An exact tie in the choice of a quaternion trial vector can be avoided. On the chart use an error \(1/(4n)\). Apply a rational approximation of operator error \(1/(8n)\) to the candidate of norm between \(n/2\) and \(3n/4\), then round its four entries. The norm error relative to the orthogonal map is at most \(9/8\). Normalization and the chart give an error at most \(2(9/8)/(n/2)+1/(4n)<5/n\). Inputs with one rounded output have diameter at most \(9/4\), so \(5^4\) still bounds a fiber. For the shell selection, a \(\beta/2\)-net with displacement at most \(\beta/20\) leaves covering radius \(11\beta/20\). The frame average takes place in the original coordinates.
* At dyadic order \(2^n\), take a finite rational prime set containing all places below the old exclusions. For \(r\) rows and a set of size \(b\), \(r(1+b)+1\) spaced trials suffice, allowing the infinite place in the count. Each point-place pair rules out at most one trial by PU 6.4. The rational denominators of the abscissas of \([2^n k]Q_i\) supply the good contact primes. At a good odd prime the dyadic grid reduces injectively. This gives at most one charging label per point. Two different points at the same residue still have separate complementary decompositions.
* Choose the actual physical thickness after \(k\), with the critical loss divided by the actual mass and depths. In particular \(h^2/(h\ell\sigma dd')\le h/(\ell\sigma_-dd')\). An exclusion needed only at a later matching window leaves the retained contact list unchanged.
* For the local polygon at a prime, include all contributing powers on the common row subdivision. A power with shift larger than the diameter of the support contributes zero. The sum of the column durations is bounded by the duration in EQ 1375–1381, where the numbers here are source lines. Angular core errors and the duration mesh are charged on the containing bar. The cost of a newly specialized comparison is computed with its actual saturated source and target.

## Widths and the order of the choices

At fixed coefficient index first retain both endpoints of every imposed profile, all repeated occurrences and the bottom for every image quotient. Use the whole union in the term \(N(B,w+c-\mu)\) and the vertex displacement in \(N(B,c-t)\). For a prescribed finite list include the indicated fixed translates of the latter. Once the old bottoms are known the reverse calls decrease to zero. The new factor is chosen afterwards.

For the rational U widths a single factor suffices. Choose a large integer frequency \(q\) for the common shift \(c'=c_0+qM_*\). Choose rational \(c\in(c',c'+\delta)\), retaining the same factor. The reverse calls can only improve, and the centering error grows by at most \(\delta\) per rank. Normalize by the exact rank of the auxiliary interval. Use the same \(c\) in the induced width and in the shifted kernel. For an original real width retain that width and use the integer construction in EQ 23.4, or the rational increments in EQ 26.8 with the old radix maps.

The first pressure comparison is at an original, bounded width. Continuing a test to an auxiliary width uses the old commuting graphs and directed contraction under pullback. The depth of the return is bounded in terms of the two original effective widths and the rounding allowance, independently of the growing displacement. Choosing a pressure constant at the growing width could invalidate the bound multiplying a vanishing directed error.

At a fixed coefficient choose the strike before the coarse mesh, then the slope cutoffs on its actual grades, then the finer mesh. The bottom rank is included in the preimage rank. For W a possibly small rank defect is retained in the coefficient of every unbounded shift. This also explains why one-sided estimates can use ordinary convolution on the added factor. The tilted calls for the old selected system still have their original hypotheses.

## Two forms of arithmetic choice

A generic rank expression in the numbered source can be passed as a reference to the next tilted call without first recovering the expression's degree. Adaptive interval optimizations have a different proof. The pressure is computed by a clamped whole-parent call using the already known two boundary degrees. The error is bounded by the sum of the two positive envelope errors at the boundaries. For the visible stable pressure keep the single common gauge and all the prescribed section tests. This separates the initial ambient tables of EQ 26.9 from the successful-prefix test of EQ 23.13.

At a jump use \(F+|\cdot|/k\) with value \(H_k\), keeping the unperturbed value \(H\). Uniform upper control on the rank and a \(k^{-3}\) witness on the simultaneous prefix yield the greatest rank \(\inf_k k(H_k-H)\). Supermodularity gives inclusion of every other optimizer. At first-prime times a common mesh error is paid once against the rank of the individual subcut, independently of flag length. The maximum at a specified center is formed before a detector word is chosen. The lower call gives a rank bound on that prefix itself. All later primes for that center use that very prefix.

The numerical programs, their supplied tables and fixed section decisions are different objects in this argument. Induction on a program runs on records over tables already read. It does not recursively introduce a new limit or a new answer predicate per program node. This is the PA interpretation of II 14.22. No quantitative rate for finite joint realization follows from it.
