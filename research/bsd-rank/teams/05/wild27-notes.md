# Keeping the prescribed types at level twenty-seven

The local work in 04, very-ramified.tex (`teams/04/very-ramified.tex`) gives the lifted order and tangent bound for \(v_3(j)=1\). To use a switched companion, the hypotheses away from three must allow additive primes of every kind, including the inverted quartic case at two. The proof in `teams/05/wild27.tex` uses the combined arguments of 13, quartic-away.tex (`teams/13/quartic-away.tex`) with the order-twelve cover in 04, wild-twelve.tex (`teams/04/wild-twelve.tex`).

## The finite choice of two characters

The starting residual representation, after the prescribed twist by \(-3\), has nonzero Kummer valuation. Its first level retains a three-line. The system with specified away types at that level is obtained by `teams/05/nodewild.tex` in the inverted case, or by the order-three pure type and tame type arguments in the other case.

Over the three-line one has the two additive characters \(A=ab,B=ac/3\bmod3\) of a matrix in \(\Gamma_0(3)\). They give the quotient \(P=\mathbf F_3^2\). The correction by \(\operatorname{diag}(1,l)\) multiplies both characters by \(l\bmod3\), hence the finite character calculation can use \(P\rtimes C_2\) at this label. If \(P_0\) is the product of the previously chosen projections away from three, each nonidentity \(u\in P\) has trace zero on \(P_0L\). Indeed each term in the trace expansion has order divisible by three. One copy of the \(G_3\)-fixed space survives the specified projections. Thus every character of \(P\) occurs with the same positive multiplicity. Pick a character with the required mixed kernel, and add its translate by the involution. The characters are opposite, so the sum is nonzero and gives the line and norm conditions. This is a characteristic-zero argument. Integral division by the group order would cause a problem in the lifting step.

## The integral operator at two

In the rescaled variable \(z\), the upper translation generates the quotient by either mixed line, so the zero norm condition forces every coefficient of index a multiple of three to vanish. This gives a route from the integral Fourier lattice to good Hecke operators even at auxiliary levels. It requires preservation of the Fourier lattice under the word at two, a separate question because the series lives on a wild cover.

The marked cusp has \(x=1/u\in3\mathcal O[[q^{1/2}]]\). Its equation gives the exact identity
\[
      4(1-x)(1-\lambda x)=(1-\lambda x^2)^2 .
\]
This is congruent to one modulo nine and its inverse cube root is integral by a formal equation with unit derivative. The rest of the cubic parameter uses a power of the bounded partition cube root in 13, b13k:valuation (`teams/13/quartic-away.tex`). The residual cubic has order prime to three at a tame cusp, so the valuation on the marked component has a unique extension. The three-line group preserves that component because the two old residue degrees differ. Boundedness of a holomorphic series follows from its quotient description and a monic equation formed using a full set of translates. The latter step only needs algebraicity of the other translates.

Only invariance under \(\Gamma_0(3)\) was proved. This suffices because, after taking the binary lifts trivial to enough ternary digits, a matrix of the word has first column a power of two times a primitive column whose lower entry is divisible by three. The unimodular factor therefore lies in this smaller group. The remaining upper substitution preserves integrality. After deletion away from three the good rows span the dual Fourier lattice, and the polynomial operator identity descends to the unramified ring. For the actual finite modules each element has a lift by the integral word \((\delta-1)\sum_{u\in J_\epsilon} u\) applied to a parabolic lift.

## Joint targets

A scalar comparison with a form at a different level is needed in the pure cubic induction. Keep the full base module on that target level with its faithful image before specializing. The direct sum of the comparison modules has orders with the same central involution at three. Any dual-number map after specialization can be composed with the preceding surjection. The resulting class lies in the prescribed one-dimensional space. The comparison therefore has the same cost as the curve target itself. The final crossing list involves only the primes away from three with multiplicative target and trivial residual inertia.

Combining this calculation with the switch in `teams/05/switch3.tex` treats exactly the two normalized input rows there having cubic field discriminant order three. The rows with cubic discriminant order five still require a different order and tangent calculation.
